# Otaku-RPDev Complete Feature Reference

Comprehensive capability inventory for the **Otaku-RPDev** quad-addon suite, written for both **end users** (workflows, settings, UI dialogs) and **developers / LLM agents** (module paths, `@Route` endpoints, WindowXML templates, SQLite tables, and extension seams).

> **Related Docs:** [README.md](../README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [CONFIGURATION_GUIDE.md](CONFIGURATION_GUIDE.md) · [DATA_MODELS_AND_STATE.md](DATA_MODELS_AND_STATE.md) · [TESTING.md](TESTING.md) · [CONCERNS.md](CONCERNS.md) · [AGENTS.md](../AGENTS.md)

---

## 1. Suite Architecture & Quad-Addon Overview

Otaku-RPDev ships as four coordinated Kodi add-ons (targeting Kodi 20/21 Nexus/Omega and Kodi 22 Piers):

| Add-on ID | Current Version | Role | Entrypoint(s) & Inventory |
|---|---|---|---|
| `plugin.video.otaku.rpdev` | `v6.9.7` | Primary video add-on: catalogs, scrapers, debrid, player, watchlists, 8-provider subtitle engine, WindowXML UI | `default.py` (+ thin `service.py` shim); `145` `.py` modules, `42` 1080i skin XMLs, `20` window controllers, `10` settings categories (`431` settings: `312` visible + `119` level-4) |
| `service.otaku.rpdev` | `v1.2.1` | Dedicated `xbmc.service` background daemon + shared `xbmc.python.module` leaf infrastructure (`otaku_service/*`) | `service.py`, `resources/lib/otaku_service/` (`10` `.py` files total); `3` settings categories (`61` settings: `30` `SERVICE_SETTING_IDS` + `31` actions) |
| `service.subtitles.otaku.rpdev` | `v1.1.1` | Native Kodi `xbmc.subtitle.module` companion bridging Kodi's OSD Subtitle Settings (`Window 10153`) to Otaku's 8-provider subtitle engine + HLS render nudge | `service.py` (no `default.py`); `2` settings categories (`29` settings: `24` `SUBTITLE_SETTING_IDS` + `5` actions) |
| `context.otaku.rpdev` | `v1.0.50` | Global `kodi.context.item` companion adding `18` widget-aware contextual actions, read-only API key store (`info.db`), and studio/genre artwork packs | `default.py`, `info.db` (table `info`); `494` deduplicated studio PNGs/style (`coloured`/`white`) + `21` genre PNGs |

```mermaid
flowchart LR
    KodiUI["Kodi Lists & Home Widgets"] -->|"Context Menu (18 actions)"| Context["context.otaku.rpdev v1.0.50"]
    Context -->|"Container.Update / RunPlugin / PlayMedia"| Main["plugin.video.otaku.rpdev v6.9.7"]
    KodiOSD["Kodi OSD Subtitle Dialog (10153)"] -->|"action=search/manualsearch/download"| SubSvc["service.subtitles.otaku.rpdev v1.1.1"]
    SubSvc -->|"Imports subtitles/* & owns 2-category settings"| Main
    Main -->|"Reads ?mode=ro"| InfoDB["context.otaku.rpdev/info.db (API keys)"]
    Main -->|"Reads ?mode=ro"| MyVideos["Kodi MyVideos*.db (SubtitleDelay)"]
    Svc["service.otaku.rpdev v1.2.1"] -->|"xbmc.python.module leaf infra (otaku_service/*)"| Main
    Svc -->|"Pre-prune migration, 15m OAuth/retry loop, Otaku-Mapping-DB v2.8 sync"| Main
```

---

## 2. `plugin.video.otaku.rpdev` — Primary Video Add-on (`v6.9.7`)

### 2.1 Discovery, Catalogs, Menus & Episode Enrichments

- **Multi-Source Anime Catalogs** (`Main.py`, `OtakuBrowser.py`, `AniListBrowser.py`, `MalBrowser.py`, `AnimeSchedule.py`):
  - **Airing Calendar** (`airing_calendar`): weekly airing schedule enriched with episode counts and synopses.
  - **Curated Lists**: Last / This / Next Season Airing; Trending, Popular, Top Voted, and Favourites across Last Year, This Year, Last Season, This Season, and All Time.
  - **Faceted Filtering & Search** (`routes/search.py`):
    - Year & Season browser (`browse_year_season`, `browse_year/*`, `browse_year_filter/*`) with offline `mappings.db` + `anime_metadata.db` (`Otaku-Mapping-DB` v2.8) support.
    - Genre & Format directories (`Main.py`).
    - Persistent Search History (`search`, `remove_search_item/*`, `edit_search_item/*`, clear-history routes).
  - **Visual AniChart Browser** (`windows/anichart.py`, `anichart.xml`): custom grid view for seasonal discovery with opt-in Kodi 22 `ControlVideoWindow` muted inline trailer previews (`interface.anichart.inline_trailers`, `NF-15`).
  - **Deep Anime Metadata Views**: Recommendations (`find_recommendations/*`), Franchise Relations (`find_relations/*`), Chronological Watch Order (`watch_order/*`), Reviews (`anime_reviews/*`, `view_review/*`), and Statistics (`anime_statistics/*`, `anime_statistics.xml`).
- **Home, Menu Customization & Skin Shortcuts Safety** (`windows/menu_order.py`, `routes/history.py`, `ui/control.py`):
  - Reorderable and toggleable main-menu & category items (`menu_order.xml`, `menu.mainmenu.order`).
  - **Skin Shortcuts & Modal Dialog Protection**: `control.draw_items()` removes `closeAllDialogs()` and checks `is_interactive_video_nav()` so `Files.GetDirectory()` calls from `script.skinshortcuts` (*Customize Main Menu*), Home widgets, or active modal dialogs never dismiss dialogs, mutate view modes, stall smart-scroll, or pop up changelogs.
  - **Last Watched** banner (`add_last_watched`, `addon.last_watched`) and **Watch History** (`watch_history`, `clear_watch_history`, `clear_last_watched`, `remove_watch_history/*`), with automatic `Container.Refresh` + settings cache clear on playback stop/end so Kodi Home Screen widgets update immediately.
- **Multi-Indexer Metadata & Episode Badges** (`resources/lib/indexers/`, `resources/lib/endpoints/`):
  - **7 Indexers**: `otaku.py`, `otaku_next_up.py`, `jikanmoe.py`, `anizip.py`, `kitsu.py`, `simkl.py`, `anidb.py`.
  - **15 Endpoint Modules**: `anilist.py`, `mal.py`, `malsync.py`, `tmdb.py`, `tvdb.py`, `anidb.py`, `simkl.py`, `mdblist.py`, `fanart.py` (with `_sanitize_art_url` space escaping), `animeschedule.py`, `teamup.py`, `anime_filler.py`, `aniskip.py`, `anime_skip.py`, `introdb.py`.
  - **Spoiler Shield**: `interface.spoilers.hide_thumbs` replaces unwatched episode thumbnails with show fanart/poster; `interface.cleantitles` masks unwatched episode titles/plots.
  - **Airing Countdown & Dub Badges**: `[Airs Tomorrow]` / `[Airs <Day> in Nd]` badges and upcoming dub release timestamps (`endpoints/__init__.py:get_second_label`).
  - **Filler / Canon Episode Tagging** (`indexers/__init__.py`, `endpoints/anime_filler.py`):
    - Appends colorized `[CANON]` (limegreen), `[MIXED]` (yellow), `[FILLER]` (red), and `[RECAP]` (orange) badges when `interface.filler.badges` is enabled.
    - Classifies `Manga Canon`, `Anime Canon`, `Mixed Canon/Filler`, `Filler`, and `Recap`, and defaults untagged episodes in sparse filler-mapped series (e.g., *Bleach* via `mappings.db` `filler_ranges`) to `Canon`.

### 2.2 Multi-Source Scraping, Filtering & Relevance Pipeline

Orchestrated by `MetaBrowser.get_sources()` and `pages/__init__.py` (`Sources.getSources`):

| Category | Active Modules (`resources/lib/pages/`) | Key Capabilities |
|---|---|---|
| **Torrent (6)** | `nyaa`, `animetosho`, `nekobt`, `torrentio`, `bitsearch`, `piratebay` | Parallel episode + `show_pack` queries, hash deduplication, single-batch `Debrid().torrentCacheCheck()`, direct ↔ `translate.goog` failover (`nyaa`, `animetosho`) |
| **Hoster / Usenet (1)** | `easynews` | Cached-only stream search via Easynews credentials |
| **Embed / Direct (5 active)** | `hianime` (`ryu`/`volt`/`ayame` via `megaplay_extractor`/`megacloud_extractor`), `anikoto`, `animepahe`, `gogoanime` (`provider.gogo` / `provider.gogoalt`), `watchnixtoons2` | Domain-agnostic URL parsing, dynamic mirror selection, AnimePahe healthy `animepahe_mirrors` + `translate.goog` rotation (`900s` per-mirror cooldown + FlareSolverr CF 403 fallback), MAL-sync slug lookup, 24h `(mirror, mal_id) -> anime_id` binge cache (`hianime`), embed intro/outro skip hints |
| **Defunct Stubs (3)** | `animixplay`, `aniwave`, `animekai` | Kept as 0ms `[]` no-op stubs for backward compatibility |
| **Cloud & Local (2)** | `debrid_cloudfiles`, `localfiles` | Inspects user debrid cloud folders and configured local media directories |

- **Title Isolation, Scoring & Series Profile Precedence** (`ui/source_utils.py`, `ui/part_filter.py`, `pages/__init__.py`):
  - `isolate_show_title()` + `score_title_candidate()` (0–200 scale; exact `>=140`, derivatives `<=40`).
  - `expand_sequel_season_aliases()` applied both pre-Debrid (`filter_sources()`) and post-Debrid (`sortSources()`).
  - `part_filter.filter_sources()` drops Chinese hardsubs, wrong parts, and batch mismatches.
  - `sortSources()` enforces audio filtering, 4-tier relevance gating, and **strict Series Playback Profile precedence** (`preferred_group` and `preferred_provider` outrank global release-group settings and SmartPlay `last_played_profile` when matches exist, falling back safely to available sources whenever an override or `excluded_groups` filter yields 0 matches) before quality/size/provider ordering.
- **Interactive Source Select & Rescrape Parity** (`windows/source_select.py`, `windows/sort_select.py`, `windows/filter_select.py`):
  - `Source Select` (`source_select.xml` / `source_select_alt.xml`) displays cached episode sources if present, or scrapes with the full `30s` ceiling and disabled early-exit so slower embed providers (`HiAnime`) appear reliably.
  - `Rescrape` runs the identical scrape pipeline after clearing `episode_sources`, `season_pack` cache, `AdaptiveCircuitBreaker`, and `domains` mirror failure cooldowns.
  - Supports view cycling (`Both` / `Cached` / `Uncached` / `Embeds`), custom sort presets (`sort_select.xml`), and release filtering (`filter_select.xml`).
- **Network, WAF & Circuit Breaker Resilience** (`otaku_service.circuit_breaker`, `otaku_service.connectivity`, `ui/client.py`, `ui/domains.py`):
  - `AdaptiveCircuitBreaker` (`Window(10000)` persisted; `300s -> 900s -> 3600s` tiers + `HALF_OPEN` recovery) paired with the 15s `ConnectivityGate` (`otaku.dns_gate_until`) and `client.bypass_connectivity_gate()` isolation for subtitle provider pools.
  - FlareSolverr integration (`returnOnlyCookies: False` for JA3/JA4 TLS parity), fast-fail Turnstile negative caching, HTTP 429 `Retry-After` backoff, and live `domains.json` mirror refresh (`refresh_hianime_domains`).

### 2.3 Debrid, Cloud Management & Downloading

- **7 Supported Debrid / Cloud Backends** (`resources/lib/debrid/`):
  - `RealDebrid`, `Premiumize`, `AllDebrid`, `DebridLink`, `TorBox`, `EasyDebrid`, `Easynews` (with `debrid_cache.py`, `debrid_cloud.py`, `debrid.quota_guard` stalled-transfer pruning `NF-17`, and opt-in Tier-3 `debrid.lazy_cache_probe`).
- **Cloud File Manager** (`routes/cloud.py`):
  - Routes: `my_cloud`, `my_cloud/*`, `play_cloud_file/*`, `cloud_create_folder/*`, `cloud_rename_item/*`, `cloud_move_item/*`, `delete_cloud_item/*`, `cloud_purge_stalled/*`.
- **Download Manager** (`windows/download_manager.py`, `download_manager.xml`):
  - Queue and monitor local downloads from source selection or resolver.

### 2.4 Playback, SmartPlay, Failover, Skip Automation & Subtitles

- **Playback Routes & TMDb Helper Bridge** (`routes/playback.py`):
  - `play/*`, `play_movie/*`, `playback_options/*`, `tmdb_helper` (resolves TMDb IDs to Otaku playback).
  - **Unaired Episode Guard**: prompts confirmation before scraping future-dated episodes.
- **SmartPlay, Zero-Wait Pre-Resolved Playback & Mid-Stream Failover** (`ui/player.py`, `windows/resolver.py`):
  - Reuses cached season packs across binge episodes (`smartplay.reuse_season_pack`).
  - Background pre-scrapes the next playable episode (`_get_next_playable_episode()`) during active playback, runs `resolve_silent()` (pruning failing lead candidates and saving remaining sources), and hands off directly via `_try_preresolved_handoff()` (with idle `>30m` URL re-probing).
  - **Automatic Failover (`NF-11`)**: `WatchlistPlayer` rotates to backup candidates on `startup_error`, `premature_eof`, `playback_error`, or `buffer_stall` (`stagnant_cycles >= 6`, i.e. `30s` stalled playback). On `buffer_stall` with `0` backup candidates available, it skips tripping `AdaptiveCircuitBreaker` so Kodi can reconnect cleanly.
- **Binge UX, Filler Auto-Skip Parity & EOF-Safe Skip Automation** (`windows/playing_next.py`, `windows/still_watching.py`, `windows/skip_intro.py`):
  - `PlayingNext` (`playing_next_*.xml` across 7 skin themes: `default`, `af`, `af2`, `ah2`, `auramod`, `az`, `tb`) + `StillWatching` (`still_watching.xml`) binge safeguard.
  - **3-Tier Chapter & OP/ED Skip Priority**:
    1. Kodi 22 native demuxer chapters (`Player.GetChapters` JSON-RPC)
    2. Pre-probed container chapters (`ffprobe`)
    3. Community skip timestamps (`AniSkip`, `Anime-Skip`, `IntroDB`) with per-series `intro_offset_s` / `outro_offset_s` adjustments.
  - **EOF-Safe Seeking (`_safe_seek_time`)**: Checks active playback and catches Kodi's EOF `RuntimeError` across intro/outro auto-skip seeks in `_run_unified_episode_monitor()`, preventing aborted `keepAlive()` cleanup and `CPythonInvoker` thread leaks.
  - **Scene Marker Jumper** (`step_scene_marker/*`, `scene_markers`): jump to next/previous chapter or skip marker interactively.
  - **Filler Auto-Skip & Kodi `autoplaynextitem` Playlist Replacement**:
    - `WatchlistPlayer._ensure_otaku_playlist()` detects when Kodi's *Play next video automatically* (`videoplayer.autoplaynextitem`) pre-populates `PLAYLIST_VIDEO` (`playList.size() > 1`), trims trailing unfiltered directory items via `Playlist.Remove` JSON-RPC, and rebuilds through `build_playlist()` (`otaku.playlist.built_mal_id`).
    - Shared `_load_merged_filler_map()` (combining `mappings.db` `filler_ranges` + `indexers.get_show_filler_data()`) and `_get_next_playable_episode()` ensure identical filler skipping across `build_playlist()`, `_trigger_background_prescrape()`, and binge-mode `Up Next` notifications (`Skip Filler & Recap` vs `Skip All Including Mixed` vs `Keep All Episodes`, safe-preserving the queue if all remaining episodes are filler).
- **Audio & Subtitle Intelligence v2** (`ui/player.py`, `ui/embed_extractor.py`, `resources/lib/subtitles/`):
  - **Dual BCP 47 / ISO 639-2 Stream Matching** (`is_language_match`): works uniformly on Kodi 20/21 (`jpn`/`eng`) and Kodi 22 (`ja`/`en`), plus single-track HLS Dub detection (`otaku.active_source_is_dub`).
  - **8 Built-in Subtitle Providers** (`subtitles/services/`): `opensubtitles`, `subdl`, `subsource`, `podnadpisi`, `bsplayer`, `addic7ed`, `jimaku` (`jimaku.cc`, Japanese-only short-circuit via `anilist_id -> mal_id -> kitsu_id -> title`), and `animetosho` (JSON `.ass`/`.srt`/`.xz` attachment extraction).
  - **Resilient Auto-Download, Season Pack Demotion & S1E21+ Multi-Season Search**:
    - Raises `MAX_AUTO_ATTEMPTS = 10` (with URL deduplication and per-candidate rejection diagnostics), demotes Season Packs (`score -= 0.5`; tries all non-pack `auto_identified` candidates before up to `MAX_PACK_ATTEMPTS = 3` packs), supports long-running `S1E21+` multi-season queries across OpenSubtitles, SubDL, SubSource, standalone episode-number matching, and AnimeTosho 3-digit zero-padded + title/episode fallback, all isolated via `client.bypass_connectivity_gate()`.
    - `_trigger_auto_subtitle_download()` honors explicit Series Playback Profile subtitle/mode overrides even during English Dub playback; sparse `<45`-cue Signs-only `.vtt` sidecars auto-upgrade to Full Dialogue when requested.
    - Strips SDH brackets/speaker prefixes while preserving ASS `{...}` override tags (`subtitles.strip_sdh_tags`), detects 25fps PAL speedup drift (`rescale_subtitle_timestamps`), and complies with Kodi 22's `CDVDFactorySubtitle::CreateParser()` contract (BOM/whitespace stripping, cue validation, hour-less VTT promotion, HTML/JSON rejection with origin fallback, and `g_directoryCache` visibility sync).
  - **Chapter-Aligned Calibration & Kodi OSD `SubtitleDelay` Persistence**:
    - `detect_chapter_aligned_subtitle_offset_ms()` (`subtitles.auto_calibrate_chapters`, bounded `±3s..±12s`) supports OP-at-0s episodes (`intro_start <= 2.0s`) via leading OP-end gap alignment with ASS Title/Sign false-positive guards, synchronized with async `AniSkip`/chapter markers.
    - Reads Kodi's in-player `SubtitleDelay` strictly read-only (`?mode=ro`) from `MyVideos*.db` (`settings.SubtitleDelay`) on stop/end and saves it non-destructively via `database.update_series_sub_offset()` so timing tweaks carry across episodes without double-shifting on replay.
- **Per-Series Playback Profiles & Release-Group Sorting/Filtering** (`windows/series_profile.py`, `series_profile.xml`, `routes/tools.py:series_profile/*`, `routes/tools.py:select_release_groups/*`):
  - Per-show SQLite `series_overrides` (`SyncDatabase.SCHEMA_VERSION = '1.0.17'`, 11-row `SeriesProfileDialog`) for Audio Language, Subtitle Language, Subtitle Mode (`Full Dialogue` / `Signs & Songs` / `Smart Pair`), Preferred Provider, Filler Auto-Skip Mode, Cour `episode_offset` (isolated from scrobbling), Intro/Outro skip offsets (`-30s` to `+30s`), Subtitle Timing Offset (`sub_offset_ms`), **Multi-Select Preferred Release Groups** (40 empirically harvested groups + custom entry; intra-tier `+25` boost with configurable `Equal Boost` vs `Strict Selection Order` tie-breaking in `Settings > Sort & Filter`), and **Multi-Select Excluded Release Groups** (safe filtering with unfiltered fallback when no alternatives remain). Also accessible via 1-click `SourceSelect` context actions and global defaults under `Settings > Sort & Filter > Release Group Sorting and Filtering`.
- **Kodi 22 "Piers" Native APIs (`hasattr`-guarded with Kodi 20/21 fallbacks)**:
  - `NF-16` Standby & CEC background throttling (`general.standby_throttling`), `NF-15` muted `ControlVideoWindow` inline AniChart trailer previews (`interface.anichart.inline_trailers`), `DV`/`HDR10`/`HLG` badge surfacing (`detect_hdr_type` + `setHdrType` + `ListItem` mirrors), and Android TV launcher deep links (`@Route('deeplink/*')` with 10s NTP-clamped stale `VIEW` intent replay guard).

### 2.5 Multi-Tracker Watchlist Sync & Progress

- **4 Watchlist Flavors** (`resources/lib/WatchlistFlavor/`, `WatchlistIntegration.py`):
  - `AniList`, `MyAnimeList`, `Kitsu`, `Simkl` (plus optional external `script.trakt` bridge via `trakt.enabled`).
  - OAuth login modals (`wlf_auth_anilist.xml`, `wlf_auth_mal.xml` with 300s idle watchdog), status browsing (`watchlist/*`, `watchlist_status_type/*`), `next_up` / `next_up_pages/*`, Watchlist Manager (`watchlist_manager/*`), and episode status actions (`marked_as_watched`, `marked_as_unwatched`, `mark_previous_watched`).
- **Multi-Tracker Engine & SQLite State (`malSync.db`, `SCHEMA_VERSION = '1.0.17'`)**:
  - Stores `shows`, `episodes`, `shows_meta`, `show_data`, `watchlist_cache`, `watchlist_activity`, `anilist_enrichment`, `activities`, `series_overrides`, `scrobble_retry_queue`, and SQL view `v_watchlist_items`.
  - Conflict resolution via `watchlist.sync.conflict_policy` (`highest_progress`, `primary_wins`, `latest_updated`), persistent `scrobble_retry_queue` for HTTP 429/5xx failures (`Retry-After` + exponential backoff), **Watchlist Telemetry** (`watchlist_telemetry`), and **Cross-Watchlist Drift Auditor** (`watchlist_drift_auditor`).

### 2.6 Settings Architecture, Tools & Diagnostics

- **10 `settings.xml` Categories in `plugin.video.otaku.rpdev`** (`431` settings: `312` visible + `119` level-4): `General`, `Providers`, `Scraping`, `Playback`, `Subtitles`, `Sort & Filter`, `Accounts`, `Watchlist`, `Menu Customization`, `Context Customization` — with 1-click shortcuts (`open_service_settings`, `open_subtitle_service_settings`) into the companion add-ons' settings dialogs and transparent 3-way routing inside `ui/control.py` (see [CONFIGURATION_GUIDE.md](CONFIGURATION_GUIDE.md)).
- **Tools, Diagnostics & Tri-Profile Backup** (`routes/tools.py`, `ui/settings_manager.py`):
  - `setup_wizard`, `clear_cache` (`clear_cache.xml` / `clear_scrapers_cache` / `clear_debrid_cache` / `clear_metadata_cache`), `export_settings` / `import_settings` (`settings_backup.xml`, unified tri-profile backup/restore covering all 3 settings add-ons + `series_overrides`), `vacuum_databases`, `check_db_integrity`, `rebuild_database`, `database_stats`, `scraper_stats`, `system_health_diagnostics` (`textviewer.xml`, including `Correlated Metadata` row), `inspect_mappings/*`, `completed_sync`, `clean_settings`, `toggleLanguageInvoker`, `toggle_ipv6`, `toggle_http2`, `webpdb_trace`, `ui_review_window/*`.

---

## 3. `service.otaku.rpdev` — Background Service & Shared Infrastructure (`v1.2.1`)

Dedicated `xbmc.service` daemon and `xbmc.python.module` shared library (`10` `.py` files: `service.py` + `resources/lib/otaku_service/{__init__,circuit_breaker,connectivity,daemon,metrics,migration,safe_json,sqlite_pool,sync}.py`):

- **Zero-Plugin-Import Leaf Infrastructure (`xbmc.python.module`)**:
  - Houses `metrics.py` (`OTAKU_METRIC`), `safe_json.py`, `connectivity.py` (`ConnectivityGate` + `bypass_connectivity_gate()`), `circuit_breaker.py` (`AdaptiveCircuitBreaker`), `sqlite_pool.py` (thread-local WAL/RO SQLite pool), and `migration.py` — AST-verified for zero imports from `plugin.video.otaku.rpdev`.
- **Safe Upgrade Startup & Deterministic Shutdown (`service.py`, `otaku_service/daemon.py`)**:
  - Runs self-contained pre-prune raw-XML settings migration (`30` `SERVICE_SETTING_IDS` + `24` `SUBTITLE_SETTING_IDS`) before orphaned-settings pruning.
  - Waits up to **30s** (`1s` abort-responsive ticks) with `_locate_otaku_plugin_path(require_registered=True)` until Kodi's `AddonManager` registers `plugin.video.otaku.rpdev`, preventing upgrade-time `Unknown addon id` exceptions.
  - Runs startup maintenance (`load_settings()`, `process_context()`, `SyncDatabase()`, proactive OAuth refresh, daily `Otaku-Mapping-DB` v2.8 `mappings.db` + `anime_metadata.db` ETag/SHA-256/`PRAGMA quick_check(1)`/`.bak` sync via `otaku_service.sync`, `domains.refresh_domains`, and `MultipageWorker`).
  - 15-minute standby-aware loop (`NF-16`), live settings mtime/size watchers bumping `otaku.service_settings_epoch` & `otaku.subtitle_settings_epoch`, and hardware-aware 32-bit ARM `MemoryWatermarkGuard` (`900 MB` RSS / `2600 MB` VmSize on `<= 2500 MB` RAM sticks, auto-scaling to `1152 MB` RSS / `3400 MB` VmSize on `> 2500 MB` RAM `3 GB+` hosts).
  - `<2s` deterministic shutdown teardown joining workers, running passive WAL checkpoints, closing the SQLite pool, and calling `control.release_kodi_proxies()` + releasing `svc_monitor` to eliminate lingering SWIG wrapper warnings.
- **Dedicated 3-Category Settings (`61` settings: `30` `SERVICE_SETTING_IDS` + `31` actions)**:
  - `Cache & Database`, `Maintenance`, and `Solvers, Network & Debug` — accessible via *Tools → Background Service & Maintenance Settings* or *Settings → General → Setup Wizard*.

---

## 4. `service.subtitles.otaku.rpdev` — Native Subtitle Companion (`v1.1.1`)

Bridges Kodi's built-in OSD **Subtitle settings → Download subtitle** (`Window 10153` / `DialogSubtitles.xml`) directly into `plugin.video.otaku.rpdev`'s 8-provider subtitle engine (`service.subtitles.otaku.rpdev/service.py`; `xbmc.subtitle.module`, no `default.py`):

- **3 Supported Actions**:
  - `action=search`: parses player/video metadata and queries all **8** enabled providers in parallel (isolated with `client.bypass_connectivity_gate()`, Season Pack demotion, and `S1E21+` multi-season search).
  - `action=manualsearch`: parses custom keyboard query (`searchstring`, optional `SxxEyy` or trailing standalone episode number) across enabled providers.
  - `action=download`: downloads, extracts archives (`zip`/`rar`/`7z`/`xz` with episode matching), validates/normalizes subtitles, stages them in `service.subtitles.otaku.rpdev`'s own profile `temp/` folder (`g_directoryCache` safe), and triggers `_nudge_hls_subtitle_render(delay_s=0.35)` (`showSubtitles(True)` + `-0.25s` micro-seek when `cur_t > 5.0`) so `inputstream.adaptive` HLS renders manually downloaded subtitles immediately.
- **Rich Kodi OSD ListItem Metadata** (`create_subtitle_listitem`):
  - Native Kodi `SYNC` badge (`sync='true'`) for hash/release/auto-identified matches, `CC` badge (`hearing_imp='true'`) for SDH subtitles, country flag icon (`thumb`), 0–5 star rating (`icon`), and `[AUTO • Reason]` / `[MANUAL]` labels in `label2`.
- **Dedicated 2-Category Settings (`29` settings: `24` `SUBTITLE_SETTING_IDS` + `5` actions)**:
  - Owns `Subtitle Service` (engine toggles, SDH stripping, chapter calibration, chardet, timeout, results limit, Set Kodi Default, Manual Search) and `Subtitle Providers` (all 8 provider toggles & credentials/API keys), synced automatically with `plugin.video.otaku.rpdev` via `control.py` 3-way routing and `otaku.subtitle_settings_epoch`.

---

## 5. `context.otaku.rpdev` — Global Context Menu Companion (`v1.0.50`)

Standalone `kodi.context.item` add-on (`context.otaku.rpdev/addon.xml`, `default.py`) exposing Otaku actions across in-addon lists **and** Kodi Home Screen widgets:

- **Widget & External Library Resolution** (`_resolve_widget_mal_id`, `_extract_watch_target`, `get_video_info`):
  - Resolves `mal_id`, `episode`, artwork, and metadata from InfoTag `UniqueIDs` (`mal_id`/`mal`), `ListItem` properties (`mal_id`, `otaku.mal_id`), or URL query parameters — enabling context actions on skin widgets outside `plugin://plugin.video.otaku.rpdev/` with safe no-op guarding on non-Otaku `videodb://` items.
- **18 Contextual Actions** (toggled via `Window(home)` properties synced by `control.process_context()`, including `context.otaku.seriesprofile`; release-group pinning & exclusion are consolidated inside *Series Playback Profile*):
  - **Discovery & Info (6)**: `findrecommendations`, `findrelations`, `getwatchorder`, `viewreviews`, `viewstatistics`, `inspectmappings`
  - **Watchlist & Progress (5)**: `watchlist`, `markedaswatched`, `markedasunwatched`, `markpreviouswatched`, `logout`
  - **Playback & Sources (4)**: `sourceselect`, `rescrape`, `seriesprofile`, `manualsubtitles`
  - **Artwork & Maintenance (3)**: `fanartselect`, `deletefromdatabase`, `clearcache`
- **Bundled Static Assets & Scripts**:
  - `info.db`: read-only (`?mode=ro`) SQLite database storing API client keys in table `info`.
  - Deduplicated artwork packs: **494** studio PNGs per style (`resources/images/studios/coloured/` and `white/`) + **21** genre PNGs (`resources/images/genres/`).
  - Maintenance scripts (`scripts/harvest_anime_studios.py`, `scripts/generate_missing_studios.py`).

---

## 6. Developer & LLM Brainstorming / Extension Seams

Quick reference for scoping new features or diagnosing existing subsystems:

- **Adding a Scraper**: Implement `Sources.get_sources(...)` under `plugin.video.otaku.rpdev/resources/lib/pages/`, register in `_TORRENT_MODULES` / `_HOSTER_MODULES` / `_EMBED_MODULES` (`pages/__init__.py`), add setting toggle in `resources/settings.xml`, and route candidate titles through `isolate_show_title` / `score_title_candidate`. Use `.find()` / `.find_all()` only (zero `soupsieve`).
- **Adding a Route or Tool**: Decorate with `@Route(...)` / `@multi_route(...)` in `resources/lib/routes/` (auto-imported via `Main.py`), and wrap any modal `WindowXMLDialog` in `try ... finally: dlg.close(); del dlg` followed by `control.exit_code()`.
- **Adding a Setting Across the Quad-Addon Split**: Place playback/catalog/provider/watchlist settings in `plugin.video.otaku.rpdev/resources/settings.xml`, daemon/cache/maintenance/solver settings in `service.otaku.rpdev/resources/settings.xml` (+ `otaku_service/migration.py:SERVICE_SETTING_SPECS`), and online subtitle engine/provider settings in `service.subtitles.otaku.rpdev/resources/settings.xml` (+ `otaku_service/migration.py:SUBTITLE_SETTING_SPECS`).
- **Adding a Context Menu Action**: Add `<item>` in `context.otaku.rpdev/addon.xml`, dispatch in `context.otaku.rpdev/default.py`, and register the visibility toggle in `plugin.video.otaku.rpdev/resources/settings.xml` + `control.process_context()`.
- **Extending Per-Series Overrides**: Add column in `SyncDatabase._ensure_column_migrations()` (`ui/database_sync.py`), bump `SCHEMA_VERSION`, update `set_series_override()` (`ui/database.py`), add `_FIELD_SPECS` entry in `windows/series_profile.py`, and include in `ui/settings_manager.py` backup/restore.
- **Adding a Skin Overlay Variant**: Place `playing_next_<skin>.xml` / `skip_intro_<skin>.xml` / `skip_outro_<skin>.xml` under `resources/skins/Default/1080i/` (`42` templates currently) and wire skin detection in `ui/player.py`.
- **Key Guardrails**: Keep `AGENTS.md` `< 22,000` bytes, enforce zero plugin imports in `otaku_service` leaf modules, maintain Kodi 20/21/22 dual compatibility (`InfoTagVideo`, non-null SWIG strings), keep `news.txt` dividers `<= 32` chars, and run `python3 scripts/verify_all.py --fail-below 65` (`1,303` pytest + `140` E2E tests, `157/157` files / `76.91%` live function coverage) before committing/releasing.
