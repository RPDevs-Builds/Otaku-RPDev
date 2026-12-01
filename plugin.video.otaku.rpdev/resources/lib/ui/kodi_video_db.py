# -*- coding: utf-8 -*-
"""
    Otaku Add-on - Read-Only Kodi MyVideos Database Helper
    Extracted from ui/player.py (Wave 1) to unify Kodi 22 dynamic video DB
    resolution (`control.get_database_name('video')`) with highest-numbered
    `MyVideos<NNN>.db` fallback and strictly read-only SQLite URI (`?mode=ro`)
    queries for persisted per-file subtitle delay.
"""

import os
import re
import sqlite3
from pathlib import Path

import xbmcvfs
from resources.lib.ui import control

KODI_VIDEO_DB_RE = re.compile(r'^MyVideos(\d+)\.db$', re.IGNORECASE)


def find_kodi_video_db(db_dir=None, get_db_name_fn=None):
    """Return absolute path to the active Kodi MyVideos<NNN>.db, or None.

    When ``db_dir`` is omitted (normal runtime) or ``get_db_name_fn`` is
    explicitly supplied, queries Kodi 22's ``control.get_database_name('video')``
    first and validates that the resolved filename exists inside
    ``special://database/``. Falls back to scanning for the highest-numbered
    ``MyVideos<NNN>.db`` file in the target directory.
    """
    try:
        target_dir = db_dir or xbmcvfs.translatePath('special://database/')
    except Exception:
        target_dir = ''
    if not target_dir or not os.path.isdir(target_dir):
        return None

    # 1. Prefer Kodi 22 C++/JSON-RPC active database name when querying default DB dir
    if db_dir is None or get_db_name_fn is not None:
        resolver = get_db_name_fn or control.get_database_name
        try:
            db_name = str(resolver('video') or '').strip()
        except Exception:
            db_name = ''
        if db_name:
            candidates = [db_name] if db_name.lower().endswith('.db') else [f"{db_name}.db", db_name]
            for cand in candidates:
                if os.path.basename(cand) == cand:
                    full_path = os.path.join(target_dir, cand)
                    if os.path.isfile(full_path):
                        return full_path

    # 2. Fallback: scan target_dir for highest-numbered MyVideos<NNN>.db
    best_num = -1
    best_path = None
    try:
        for entry in os.listdir(target_dir):
            m = KODI_VIDEO_DB_RE.match(entry)
            if not m:
                continue
            num = int(m.group(1))
            full_path = os.path.join(target_dir, entry)
            if num > best_num and os.path.isfile(full_path):
                best_num = num
                best_path = full_path
    except OSError:
        return None
    return best_path


def read_subtitle_delay_ms(candidate_paths, db_path=None, find_db_fn=None):
    """Read Kodi's persisted per-file SubtitleDelay (ms) from MyVideos<NNN>.db via strictly
    read-only SQLite URI (?mode=ro). Returns int ms or None if unavailable/unset."""
    if not candidate_paths:
        return None
    norm_candidates = []
    seen = set()
    for raw in candidate_paths:
        val = str(raw or '').strip()
        if not val:
            continue
        for variant in (val, val.split('|', 1)[0].strip()):
            if variant and variant not in seen:
                seen.add(variant)
                norm_candidates.append(variant)
    if not norm_candidates:
        return None

    finder = find_db_fn or find_kodi_video_db
    target_db = db_path or finder()
    if not target_db or not os.path.isfile(target_db):
        return None

    conn = None
    try:
        abs_db = os.path.abspath(target_db)
        db_uri = f"{Path(abs_db).as_uri()}?mode=ro"
        conn = sqlite3.connect(db_uri, uri=True, timeout=1.0)
        cur = conn.cursor()
        placeholders = ','.join('?' for _ in norm_candidates)
        sql = (
            "SELECT s.SubtitleDelay "
            "FROM settings s "
            "JOIN files f ON f.idFile = s.idFile "
            "JOIN path p ON p.idPath = f.idPath "
            f"WHERE (p.strPath || f.strFilename) IN ({placeholders}) "
            f"   OR f.strFilename IN ({placeholders}) "
            "ORDER BY s.idFile DESC "
            "LIMIT 1"
        )
        row = cur.execute(sql, norm_candidates + norm_candidates).fetchone()
        if row is None or row[0] is None:
            return None
        return int(round(float(row[0]) * 1000.0))
    except Exception as e:
        control.log(f"Player: Read-only MyVideos SubtitleDelay lookup failed: {e}", 'debug')
        return None
    finally:
        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass
