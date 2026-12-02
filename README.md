# 📺 Otaku RPDev

[![Kodi version](https://img.shields.io/badge/Kodi-20%20(Nexus)%20%7C%2021%20(Omega)%20%7C%2022%20(Piers%20RC)-blue?style=for-the-badge&logo=kodi)](https://kodi.tv/)
[![Python versions](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-blue?style=for-the-badge&logo=python)](https://python.org/)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/GPL-3.0)
[![Test Suite](https://img.shields.io/badge/Tests-1518%2B%20Passing-brightgreen?style=for-the-badge&logo=checkmarx)](https://github.com/RPDevs-Builds/Otaku-RPDev/actions)
[![CDN Repository](https://img.shields.io/badge/CDN-kodi.repo.iamrp.dev-blueviolet?style=for-the-badge)](https://kodi.repo.iamrp.dev/)
[![Original Project](https://img.shields.io/badge/Forked%20From-Goldenfreddy0703%2FOtaku-orange?style=for-the-badge&logo=github)](https://github.com/Goldenfreddy0703/Otaku)

A hardened, high-performance, and resilient **quad-addon** distribution of **Otaku** for Kodi, maintained by **RPDevs**. Engineered for living-room streaming with a dedicated Settings-style **Diagnostics, Health & Maintenance Center** with real-time scraper analytics, Zero-Wait binge pre-caching, multi-Debrid mid-stream auto-failover, per-series playback override profiles, an 8-provider native anime subtitle engine with chapter-aligned timing calibration, offline dual-DB metadata (`Otaku-Mapping-DB v2.8`), hardware-scaled 32-bit ARM memory guards, Kodi 22 (Piers RC) readiness with universal backward compatibility (Kodi 20 & 21), and **1,518+ automated main tests + 140 E2E tests** across all 182 source modules (`100.0%` function coverage).

---

## 🙏 Credits & Acknowledgements

**Otaku RPDev** is built upon the exceptional work of the original **Otaku** project:

- **Original Project**: [Goldenfreddy0703/Otaku](https://github.com/Goldenfreddy0703/Otaku)
- **Original Lead Developer**: **Goldenfreddy0703** and the **Team Otaku** contributors.
- **Foundational Lineage**: Built upon years of community dedication from the creators and maintainers of Otaku, WatchNixtoons2, and antecedent anime streaming add-ons.

We extend our deepest gratitude to **Goldenfreddy0703** and all contributors to the upstream codebase. Their original architecture, scrapers, indexers, and community providers created the foundation that made this hardened distribution possible. All original licenses, copyrights, and contributor credits are preserved.

---

## 📖 The Origin Story: *"I Honestly Didn't Mean To Go This Far"*

I originally set out with a very modest, well-mannered plan: clone upstream [Goldenfreddy0703/Otaku](https://github.com/Goldenfreddy0703/Otaku) at **v5.3.4**, fix a couple of minor scraping bugs, clean up a couple of variable names, and submit a tidy pull request.

Then things took a turn.

One small patch led to fixing an unhandled exception. That led to noticing that video hoster streams required external dependencies, so I wrote a native in-process Python decryptor. That led to noticing memory leaks on Android TV boxes, so I hooked C-level `malloc_trim` and hardware-scaled 32-bit memory guards into the player and service lifecycle. That led to database lockups, so I gutted legacy Python pickle serialization in favor of SQLite WAL and atomic persistence. Then scraper thread storms were locking up the UI, so I introduced cooperative cancellation tokens, a 15-second DNS gate, and adaptive circuit breakers. Next came Kodi 22 (Piers RC) strict setting enforcement, requiring full schema declarations for all 522 settings across a decoupled quad-addon suite. Before I knew it, I had overhauled the routing engine, extracted dedicated background and subtitle services, integrated offline dual-DB anime metadata, built a 1,550+ test hermetic CI suite with dual headless Kodi 21/22 verification, and engineered 43 custom 1080i WindowXML skins.

At this point, submitting an upstream pull request would probably melt GitHub's diff engine.

So this is now my personal sovereign distribution of Otaku—maintained with obsessive attention to stability, packaged cleanly, and distributed directly from my personal repository at [`https://kodi.repo.iamrp.dev/`](https://kodi.repo.iamrp.dev/).

---

## 🚀 Kodi 22 (Piers RC) Ready & Universal Backwards Compatibility

Otaku RPDev is developed against the latest **Kodi 22 (Piers) Release Candidates** while maintaining 100% backwards compatibility with **Kodi 21 (Omega)** and **Kodi 20 (Nexus)**:

1. **Strict Setting Type Declaration (522 Settings Across 3 Manifests)**:
   - Kodi 22 throws fatal C++ `EXCEPTION: Invalid setting type` errors whenever an add-on reads or writes an undeclared setting.
   - All 522 settings (including internal `<level>4</level>` sync/etag keys) are declared with strict types across `plugin.video.otaku.rpdev` (431), `service.otaku.rpdev` (62), and `service.subtitles.otaku.rpdev` (29), verified by AST schema & consumer-outcome linters.
2. **Native Kodi 22 Integrations (`hasattr`-Guarded with Kodi 20/21 Fallbacks)**:
   - `InfoTagVideo` typed setters (`setOriginalLanguage`, `setTagLine`, `setSeasonPlot`, `setAvailableFanart`, `setHdrType` for DV/HDR10/HLG badges), `Player.GetChapters` demuxer chapter skipping & Scene Jump Picker (`NF-14`), AniChart `ControlVideoWindow` inline muted trailers (`NF-15`), Standby & CEC background throttling (`NF-16`), and Android TV deep links (`@Route('deeplink/*')`).
3. **Kodi 22 External Subtitle VFS & SWIG Lifecycle Hygiene**:
   - Byte-0 BOM stripping, `CDVDFactorySubtitle`-aligned cue validation, `xbmcvfs.rename()` atomic VFS cache registration (`g_directoryCache`), `inputstream.adaptive` HLS `-0.25s` render nudge, and explicit `SwigDirector_WindowXMLDialog` / SWIG proxy teardown (`control.release_kodi_proxies()`).
4. **Python 3.11–3.14 Clean Runtime**:
   - Zero PEP 594 removed stdlib imports, modern `ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)` TLS contexts, strict project warnings-as-errors in CI, and Skin Shortcuts modal dialog protection in `control.draw_items()`.

---

## ⏱️ Zero-Wait Binge Architecture

Otaku RPDev eliminates waiting between episodes on living-room streaming devices:

- **70% Background Pre-Scrape & Zero-Wait Handoff**: At 70% playback progress, a memory-aware background worker pre-scrapes the next **non-filler** playable episode (`_get_next_playable_episode()`) and silently pre-resolves the top candidate (`resolve_silent()`, pruning dead lead links). Episode transitions start immediately with zero scraping dialogs.
- **Kodi Autoplay-Next Filler Skip Parity**: Even when Kodi's built-in *"Play next video automatically"* (`videoplayer.autoplaynextitem`) pre-populates `PLAYLIST_VIDEO` with unfiltered directory items, `WatchlistPlayer._ensure_otaku_playlist()` trims trailing entries via `Playlist.Remove` JSON-RPC and rebuilds the queue with Series Playback Profile / global filler-skipping (`[CANON]`, `[MIXED]`, `[FILLER]`, `[RECAP]`) applied.
- **SmartPlay Continuity & Per-Series Precedence**: `SeriesProfileDialog` (`series_overrides`, 11 rows) overrides global audio, subtitle, provider, multi-select release-group pinning/exclusions, filler skip mode, chapter calibration/subtitle offset, OP/ED offsets, and scraper-only `episode_offset`—taking top precedence over global/SmartPlay defaults while falling back safely when an override yields 0 sources.
- **Mid-Stream Auto-Failover (`NF-11`) & Adaptive Latency Grace**: Detects startup errors, CURL-56 drops, premature EOF (`< 85%`), and 30s buffer stalls (`stagnant_cycles >= 6`), automatically reconnecting to the next healthy debrid/embed candidate with auto-resume.
- **Offline Dual-DB Metadata (`Otaku-Mapping-DB v2.8`)**: Nightly LZMA-compressed + SHA-256-verified sync of `mappings.db` (IDs, `tvdb_rules`, `filler_ranges`, `franchise_links`, `schedule_ids`) and `anime_metadata.db` (102k+ aliases, 20k+ synopses, native titles, trailers, FTS5 search) powers instant offline browse, year/season filtering, watch-order trees, and alias injection.

---

## 📥 Installation & Automatic Updates

To receive automatic over-the-air updates across all four add-ons, install via the official **RPDevs Kodi Repository**:

### Quick Setup via Kodi File Manager
1. Launch **Kodi**, navigate to **Settings (Gear Icon) → File Manager → Add source**.
2. Select `<None>` and enter the exact URL:
   ```
   https://kodi.repo.iamrp.dev/
   ```
3. Enter a name for the media source (e.g., `RPDev Repo`) and click **OK**.
4. Go back to Kodi Home, navigate to **Settings → Add-ons → Install from zip file**.
5. Select `RPDev Repo` and click **`repository.rpdevs-1.0.4.zip`**.
6. Once the repository add-on installs, navigate to:
   **Install from repository → RPDevs Add-on Repository → Video add-ons → Otaku RPDev → Install**.

Kodi will automatically install all four companion add-ons (`plugin.video.otaku.rpdev`, `service.otaku.rpdev`, `service.subtitles.otaku.rpdev`, and `context.otaku.rpdev`) and keep them updated through Kodi's standard add-on update cycle.

---

## 🧩 Quad-Addon Ecosystem (`v6.11.0`)

Otaku RPDev is structured as a strictly acyclic **quad-addon DAG** (enforced by AST lint):

- **`plugin.video.otaku.rpdev` (`v6.11.0`)**: Primary video add-on (`157` Python modules, `43` 1080i `WindowXML` templates, `10` settings categories / `431` settings) featuring the dedicated 6-category **Diagnostics, Health & Maintenance Center** (`diagnostics_hub.xml`), real-time scraper analytics (`p50`/`p90`, hit rates, hydrated circuit breakers, mirror cooldowns), cleaned 12-item Tools Menu, Zero-Wait binge playback, 17 scraper modules, 7 debrid/usenet providers (`NF-17`), `NF-11` mid-stream failover, `NF-14` scene markers, 11-row `SeriesProfileDialog`, multi-tracker watchlists, and offline `Otaku-Mapping-DB v2.8` browsing.
- **`service.otaku.rpdev` (`v1.3.4`)**: Companion `xbmc.service` background daemon + shared `xbmc.python.module` (`10` AST-enforced zero-plugin / zero-3rd-party `otaku_service` leaf modules: `metrics`, `safe_json`, `connectivity`, `circuit_breaker`, `sqlite_pool`, `migration`, `vfs`, `settings_proxy`, `http_client`, `sync` + `daemon`) owning `3` settings categories (`Cache & Database`, `Maintenance` [with `open_diagnostics_hub` shortcut], `Solvers, Network & Debug` — `62` settings), 15-minute OAuth/scrobble retry replay, mid-upgrade plugin import-race guard, daily dual-DB mapping sync, `NF-16` standby throttling, `C-37` hardware-scaled memory guards, and zero-leak `<2s` SWIG teardown.
- **`service.subtitles.otaku.rpdev` (`v1.1.2`)**: Native Kodi `xbmc.subtitle.module` service bridging Kodi VideoOSD to Otaku's **8-provider** anime subtitle engine (`OpenSubtitles`, `SubDL`, `SubSource`, `Podnadpisi`, `BSPlayer`, `Addic7ed`, `Jimaku`, `AnimeTosho`), owning `2` settings categories (`Subtitle Service`, `Subtitle Providers` — `29` settings), `offscreen=True` batched directory population, non-pack-first ranking, ASS-safe SDH tag stripping, 25fps PAL rescaling, chapter-aligned calibration + read-only `MyVideos*.db` `SubtitleDelay` persistence, and immediate HLS `-0.25s` micro-seek rendering.
- **`context.otaku.rpdev` (`v1.0.51`)**: Standalone widget-aware context menu add-on (`18` context actions via single `default.py` dispatcher) with Home widget `ActivateWindow(Videos,...,return)` navigation, widget `mal_id` resolution, non-Otaku `videodb://` safety, *Series Playback Profile*, *Inspect ID Mappings*, *Manual Subtitle Search*, read-only `info.db` API keys, and **494** deduplicated studio logos per style (`coloured` / `white`) + 21 genre icons.

---

## ⚡ Key Engineering Pillars Since Upstream `v5.3.4`

1. **Quad-Addon Separation & Shared Leaf Infrastructure (`v6.7.0 – v6.9.2`)**: Extracted the background daemon, shared zero-plugin-dependency leaf libraries (`otaku_service`), and 61 cache/maintenance/solver settings into `service.otaku.rpdev`, and split 29 online subtitle engine & provider settings into `service.subtitles.otaku.rpdev` with automatic pre-prune raw-XML migration, transparent 3-way `control.py` routing, unified v2 tri-profile backup/restore, AddonManager upgrade guards, and SWIG proxy cleanup.
2. **8-Provider Native Anime Subtitles & Timing Intelligence (`v6.2.15 – v6.9.3`)**: Built-in `Jimaku` (Japanese) and `AnimeTosho` (`.ass`/`.srt`/`.xz`) providers alongside 6 general providers, `client.bypass_connectivity_gate()` DNS isolation, `S1E21+` multi-season matching, non-pack-first ranking, automatic 23.976→25fps PAL rescaling (`> 1.03x` duration guard), chapter-aligned OP/ED timing calibration, read-only Kodi `MyVideos*.db` `SubtitleDelay` persistence, and immediate `inputstream.adaptive` HLS render nudge.
3. **Series Playback Profiles, Release-Group Pinning & Filler Auto-Skip (`v6.3.0 – v6.9.6`)**: Dedicated 11-row `series_profile.xml` (`SCHEMA_VERSION = '1.0.17'`) with multi-select Preferred & Excluded Release Groups (40 curated groups + global `Sort & Filter` tie-breaking), strict precedence over global/SmartPlay defaults with safe fallbacks, `[CANON]`/`[MIXED]`/`[FILLER]`/`[RECAP]` badges, unified `_load_merged_filler_map()` + `_get_next_playable_episode()` across playlist/pre-scrape/binge notifications, Kodi `autoplaynextitem` playlist replacement (`_ensure_otaku_playlist()`), and `_safe_seek_time()` EOF guards.
4. **Offline `Otaku-Mapping-DB v2.8` & Multi-Tier Metadata (`v6.3.3 – v6.4.3`)**: Correlated `mappings.db` + `anime_metadata.db` synced via nightly `.xz` + `manifest.json` SHA-256 verification, powering FTS5 offline search, Year/Season/Format browsing, `tvdb_rules` split-cour offsets, `franchise_links` watch order & finale Ep 1 sequel queueing (`smartplay.continue_sequel`), and 63k–102k+ scraper alias injection.
5. **Hardened Scrapers, Native Decryption & Multi-Debrid Resilience (`v5.4.1 – v6.9.2`)**: Pure-Python Megacloud/Rabbitstream decryption (zero external Node/wasm dependencies), parallel single-batch torrent scrapers with direct ↔ `translate.goog` failover (`Nyaa`, `AnimeTosho`, `AnimePahe` with 900s per-mirror cooldown + FlareSolverr CF 403 solving), `AdaptiveCircuitBreaker` + 15s `ConnectivityGate`, `LatencyGrace` adaptive timeouts, living-room Debrid Cloud VFS, `NF-17` cloud quota auto-pruning (`ensure_cloud_capacity()`), and opt-in Tier-3 lazy cache probing.
6. **Memory, SQLite Concurrency & Living-Room Stability (`v5.4.7 – v6.9.6`)**: Eliminated legacy filesystem `.lock` files and pickle serialization in favor of thread-local SQLite WAL pools, `libc.malloc_trim(0)`, low-RAM `PRAGMA mmap_size = 0` on both RW and RO pools, hardware-scaled 32-bit ARM `MemoryWatermarkGuard` (`900 MB` RSS / `2600 MB` VmSize on `<= 2 GB` sticks; `1152 MB` RSS / `3400 MB` VmSize on `> 2.5 GB` devices), 64 KB `Window(10000)` ceiling, and Skin Shortcuts modal protection.

---

## 📋 Release Summary

| Version | Highlights |
| :--- | :--- |
| **v6.11.0** | **Diagnostics, Health & Maintenance Center Modal, Real-Time Scraper Analytics & Tools Cleanup (`service v1.3.4`)**: Consolidated 17 diagnostic/cache/DB/watchlist/backup tools into a dedicated 6-category Settings-style modal (`diagnostics_hub.xml`, 43 skin XMLs) with live KPI tiles & in-place refresh; fixed unhydrated circuit breaker dashboards (`circuit_breaker.get_snapshot()`), separated live network `p50`/`p90` & hit rates from cache hits (`scraper_analytics_v2`), surfaced `domains.get_failed_mirrors()`, expanded DB stats/integrity to all 6 SQLite DBs, slimmed Tools Menu from 29 to 12 items, fixed dead `backup_settings`/`restore_settings` routes, and added `open_diagnostics_hub` shortcut to `service.otaku.rpdev` (522 settings). |
| **v6.10.1 – v6.10.3** | **ChangeLog/News 64 KB Fit, Deferred Version Stamping, SWIG Teardown, Mid-Upgrade Guard & Home Widget Context Fix (`service v1.3.1–v1.3.3`, `context v1.0.51`)**: Added `TextViewerXML._fit_window_property_text()` (`<= 60 KB`), deferred `changelog.version` stamping (ignoring `?content_type=video`/`?reload=...`), `is_addon_registered()` + `_import_plugin_modules()` 15s mid-upgrade retry, `SettingsRouter.cleanup()` + `gc.collect()` zero-leak teardown, AniList `None`-hygiene, timestamp-primary ONN log cursors, and Home widget `ActivateWindow(Videos,...,return)` navigation in `context.otaku.rpdev v1.0.51`. |
| **v6.10.0** | **Waves 1–3 Core Architecture Refactor (`service v1.3.0`, `subtitles v1.1.2`)**: Unified `BaseWindow` (`BACK_ACTION_IDS`, `update_list_in_place`, `run_modal`), extracted `listitem_builder.py` (`offscreen=True` + batched `addDirectoryItems`) & `kodi_video_db.py`, completed all 10 AST-enforced `otaku_service` zero-plugin/zero-3rd-party leaf modules (`vfs`, `settings_proxy`, `http_client`, `sync`), decomposed `control.py`, `player.py`, and `routes/tools.py` behind facades, and hardened `router.py` deduplication. |
| **v6.9.7** | **Comprehensive `v6.9.7` Documentation Sync & Quad-Addon Tooling Parity**: Realigned docs and `.agents/skills/*/SKILL.md` to quad-addon ground truth and added `service.otaku.rpdev` to `pyproject.toml` coverage sources and `scripts/audit_onn_logs.py`. |
| **v6.9.4 – v6.9.6** | **Series Profile Precedence, Kodi Autoplay-Next Filler Skip & EOF Seek Safety**: Enforced Series Playback Profile `preferred_group`/`preferred_provider` top precedence with safe fallbacks and subtitle override over English Dub (`v6.9.4`), shared `_load_merged_filler_map()` + `_get_next_playable_episode()` across playlist/pre-scrape/binge notifications, added `WatchlistPlayer._ensure_otaku_playlist()` to trim Kodi `videoplayer.autoplaynextitem` playlists via `Playlist.Remove` JSON-RPC (`v6.9.5`), and guarded intro/outro seeks with `_safe_seek_time()` against EOF `RuntimeError` (`v6.9.6`). |
| **v6.9.1 – v6.9.3** | **Subtitle Timing Sync, Production Log Hardening & HLS Render Nudge**: Added OP-at-0s chapter calibration, RO `MyVideos*.db` `SubtitleDelay` persistence (`update_series_sub_offset()`), and Skin Shortcuts modal protection (`v6.9.1`); shipped `service.otaku.rpdev v1.2.1` (`AddonManager` upgrade wait + `release_kodi_proxies()`), AnimePahe 900s mirror + `translate.goog` + FlareSolverr rotation, `MAX_AUTO_ATTEMPTS = 10`, 30s `buffer_stall` guard, 3 GB+ `MemoryWatermarkGuard` scaling (`1152 MB` RSS / `3400 MB` VmSize), and `service.subtitles.otaku.rpdev v1.1.1` immediate HLS `-0.25s` micro-seek nudge (`v6.9.2–v6.9.3`). |
| **v6.9.0** | **Subtitle Settings Split (`service.subtitles.otaku.rpdev v1.1.0` / `service.otaku.rpdev v1.2.0`)**: Moved 29 online subtitle engine & 8-provider settings into `service.subtitles.otaku.rpdev` (`SubtitleService`, `SubtitleProviders`) with dual-trigger pre-prune XML migration, transparent 3-way `control.py` routing, unified tri-profile backup/restore, and 47 reclaimed `#30000–#30999` string slots. |
| **v6.7.0 – v6.8.0** | **Quad-Addon Service Extraction (`service.otaku.rpdev v1.0.0 – v1.1.0`)**: Extracted `xbmc.service` background daemon and 61 cache/maintenance/solver settings (`v6.7.0`) plus zero-plugin-dependency `otaku_service` leaf infrastructure (`metrics`, `safe_json`, `connectivity`, `circuit_breaker`, `sqlite_pool`, AST-enforced) (`v6.8.0`). |
| **v6.6.0 – v6.6.4** | **Release-Group Pinning, Native Anime Subtitles & Kodi 22 Piers**: Added `SCHEMA_VERSION = '1.0.17'` multi-select release-group pinning & global `Sort & Filter` tie-breaking (`context.otaku.rpdev v1.0.50`), `Jimaku` & `AnimeTosho` native subtitle providers, `NF-15` AniChart inline trailers, `NF-16` standby/CEC throttling, DV/HDR10/HLG badges, Android TV `@Route('deeplink/*')`, subtitle DNS gate isolation (`bypass_connectivity_gate()`), `S1E21+` multi-season search, and Season Pack demotion (`MAX_PACK_ATTEMPTS = 3`). |
| **v6.5.0** | **`NF-17`, `C-37` Memory Guard & Pytest Modernization**: Added 32-bit ARM `MemoryWatermarkGuard`, 15s shared `ConnectivityGate`, conditional `LatencyGrace` embed window, `NF-17` Debrid Quota Guard & opt-in lazy probe, `SCHEMA_VERSION = '1.0.16'` chapter-aligned `sub_offset_ms`, staged `oxipng` release optimization, and `pytest`/Hypothesis/Freezegun/Benchmark suite. |
| **v6.4.0 – v6.4.11** | **`NF-11` Failover, `NF-12` Series Profile, `NF-14` Scene Markers & `Otaku-Mapping-DB v2.8`**: Shipped 4-reason mid-stream failover, dedicated `series_profile.xml`, `Player.GetChapters` + AniSkip/IntroDB scene jumping, dual-DB `anime_metadata.db` FTS5 sync, 25fps PAL subtitle rescaling (`1.03x` guard), `[CANON]` badges, HiAnime 24h binge cache, and Fanart.tv URL space sanitization. |
| **v6.3.0 – v6.3.9** | **Multi-Tracker Watchlists, `Otaku-Mapping-DB v2.1–v2.4`, Offline Year/Season & Context Polish**: Shipped `scrobble_retry_queue` (`NF-01`), widget-aware context actions (`NF-02`), Filler/Recap badges & binge skip (`NF-03`), `AdaptiveCircuitBreaker` (`NF-04`), SHA-256 `.xz` `mappings.db` sync (`NF-05`), `series_overrides` (`NF-06`), Subtitle Intelligence v2 (`NF-07`), `watchlist_drift_auditor` (`NF-08`), offline Year/Season browsing, finale Ep 1 sequel queueing, and 494 deduplicated studio logos/style. |
| **v6.0.0 – v6.2.19** | **Kodi 22 (Piers) Certification & Unified Verification Gate**: Direct ↔ `translate.goog` single-batch torrent scrapers, sequel alias parity, Kodi 22 external subtitle parser & VFS `g_directoryCache` contract, upstream PR `#496–#507` parity, and unified `scripts/verify_all.py` CI gate. |
| **v5.4.0 – v5.9.14** | **Foundational Overhaul**: In-process Megacloud/Rabbitstream decryption, SQLite WAL & pickle eradication, `malloc_trim`, living-room Debrid Cloud VFS, Zero-Wait whole-episode pre-caching, SmartPlay embed continuity, interactive `menu_order.xml` & `clear_cache.xml` dialogs, and offline Kodi mock test harness. |

---

## 🛠️ Development, Architecture & Testing

- **Documentation Hub**: [docs/README.md](docs/README.md)
- **Engineering Invariants (LLM & Dev Rules)**: [AGENTS.md](AGENTS.md)
- **Complete Feature Catalog (Quad-Addon)**: [docs/FEATURES.md](docs/FEATURES.md)
- **End-User Configuration Guide (10+3+2 Split)**: [docs/CONFIGURATION_GUIDE.md](docs/CONFIGURATION_GUIDE.md)
- **Architecture & Subsystems**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Data Models, SQLite Schemas & `Window(10000)` State**: [docs/DATA_MODELS_AND_STATE.md](docs/DATA_MODELS_AND_STATE.md)
- **Routes, Context Actions & 43 `WindowXML` Templates**: [docs/ROUTING_AND_UI_MAP.md](docs/ROUTING_AND_UI_MAP.md)
- **Scoring, Failover, Subtitle Sync & Filler Algorithms**: [docs/ALGORITHMS_AND_LOGIC.md](docs/ALGORITHMS_AND_LOGIC.md)
- **Scrapers, Embed Extractors, WAF & Debrid Playbook**: [docs/SCRAPERS_AND_EXTRACTORS.md](docs/SCRAPERS_AND_EXTRACTORS.md)
- **Cross-Addon IPC, Skins, TMDb Helper & External APIs**: [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md)
- **Testing Standards & Full Suite Inventory**: [docs/TESTING.md](docs/TESTING.md) & [docs/TESTS.md](docs/TESTS.md)
- **CI, Release & LLM Automation**: [docs/AUTOMATION.md](docs/AUTOMATION.md)
- **Roadmap & Delivered Milestones**: [docs/PLANS.md](docs/PLANS.md)
- **Live ONN Device Concerns & Audit Ledger**: [docs/CONCERNS.md](docs/CONCERNS.md)
- **Multi-Agent Teamwork Playbooks**: [docs/teamwork/README.md](docs/teamwork/README.md)
- **Evolution & Architecture Change Report**: [CHANGEREPORT.md](CHANGEREPORT.md)

Otaku RPDev includes a hermetic offline test suite (**1,412+ pytest main tests** + **140 opaque-box `e2e_v630` tests**, 172/172 source modules, **78.07%** live function coverage, strict project warnings-as-errors) with dual Kodi 21/22 simulation that executes in pure Python without requiring a live Kodi installation:

```bash
# Clone the repository
git clone https://github.com/RPDevs-Builds/Otaku-RPDev.git
cd Otaku-RPDev

# Run the unified multi-silo verification gate (ruff, compileall, 1,412+ tests, >=65% coverage)
python3 scripts/verify_all.py --fail-below 95
python3 scripts/e2e_v630_suite.py
```

### Packaging & Release
New releases are validated across all 4 add-ons, tagged, built via GitHub Actions (with staged `oxipng` asset optimization), and published to the CDN repository using `scripts/release_addon.py`:

```bash
python3 scripts/release_addon.py --bump patch --title "Short Banner Title" -m "- Bullet 1\n- Bullet 2"
```

---

## 📄 License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**. See the [LICENSE](LICENSE) file for details.

Otaku was originally created by **Goldenfreddy0703** and the Otaku development team ([Goldenfreddy0703/Otaku](https://github.com/Goldenfreddy0703/Otaku)); this sovereign hardened distribution is independently maintained by **RPDevs**.
