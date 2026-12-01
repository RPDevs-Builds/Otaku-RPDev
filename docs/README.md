# Otaku-RPDev Documentation & Agentic Knowledge Hub

Central index of user guides, architecture specifications, schema/route/algorithm references, testing standards, automation specs, and project skills across the **quad-addon** suite (`plugin.video.otaku.rpdev v6.9.7`, `service.otaku.rpdev v1.2.1`, `service.subtitles.otaku.rpdev v1.1.1`, and `context.otaku.rpdev v1.0.50`).

---

## 1. Quick Task-to-Document Lookup (For Developers & LLM Agents)

| When You Are Working On... | Read This First |
|---|---|
| **Engineering rules, Kodi 21/22 C++ invariants, or release policy** | [AGENTS.md](../AGENTS.md) |
| **Feature capabilities across all 4 add-ons or brainstorming** | [FEATURES.md](FEATURES.md) |
| **Cross-addon IPC (`Window(10000)`), settings split, skin widgets, TMDb Helper, Trakt, or external APIs** | [INTEGRATIONS.md](INTEGRATIONS.md) |
| **SQLite schemas (`malSync.db`, `cache.db`, `search.db`, `mappings.db`, `anime_metadata.db`, `info.db`, RO `MyVideos*.db`), properties, or `source` dicts** | [DATA_MODELS_AND_STATE.md](DATA_MODELS_AND_STATE.md) |
| **Adding/debugging `@Route` URLs, `context.otaku.rpdev` 18 actions, `service.subtitles.otaku.rpdev`, or 42 `1080i` `WindowXML` dialogs** | [ROUTING_AND_UI_MAP.md](ROUTING_AND_UI_MAP.md) |
| **Title scoring, 4-tier `sortSources` (Series Profile precedence & release groups), Zero-Wait failover, subtitle timing math, or `[CANON]`/`[FILLER]` skip logic** | [ALGORITHMS_AND_LOGIC.md](ALGORITHMS_AND_LOGIC.md) |
| **Torrent/hoster/embed scrapers (`pages/*.py`), extractors, FlareSolverr/WAF, `ConnectivityGate`, or 7 debrid/usenet providers** | [SCRAPERS_AND_EXTRACTORS.md](SCRAPERS_AND_EXTRACTORS.md) |
| **Writing/expanding unit, integration, lint, or E2E tests and checking coverage gaps** | [TESTS.md](TESTS.md) & [TESTING.md](TESTING.md) |
| **Auditing live ONN `10.13.0.16` production logs or checking open/resolved concerns** | [CONCERNS.md](CONCERNS.md) |
| **Auditing `WindowXML` controllers, `1080i` `<defaultcontrol>` focus, `ListItem`/`InfoTagVideo`/`setArt`, or RO `MyVideos*.db` access** | [KODI_SWIG_AND_UI_STANDARDS.md](KODI_SWIG_AND_UI_STANDARDS.md) |
| **Checking quad-addon transitive imports, `addon.xml` `<requires>` DAG, `sys.path` reach-backs, or direct outbound HTTP call sites** | [TRANSITIVE_IMPORT_MATRIX.md](TRANSITIVE_IMPORT_MATRIX.md) |
| **Looking up every symbol in `ui/control.py`, `ui/client.py`, `ui/player.py`, `routes/tools.py`, or `@Route` discovery mechanics** | [CORE_MODULE_SYMBOLS_AND_ROUTING.md](CORE_MODULE_SYMBOLS_AND_ROUTING.md) |
| **Checking `patch()`/`monkeypatch` targets, mutable globals, `WatchlistPlayer`/`WindowXML` `self.*` test contracts, or `conftest` teardown** | [MOCK_PATCH_AND_STATE_CONTRACTS.md](MOCK_PATCH_AND_STATE_CONTRACTS.md) |
| **Tracking `audit_function_coverage.py` discovery, live quad-addon coverage baseline (`76.91%`), wrapper denominator math, or `test_suite_quality.py`** | [FUNCTION_COVERAGE_CONTINUITY_MATRIX.md](FUNCTION_COVERAGE_CONTINUITY_MATRIX.md) |
| **Mapping subsystems to 6-silo QA commands, AST/doc linter file couplings, 32-bit ARM memory guards, or `--fail-below 65` parity** | [REGRESSION_VERIFICATION_MATRIX.md](REGRESSION_VERIFICATION_MATRIX.md) |

---

## 2. Complete Documentation Catalog

### Core Architecture & Deep-Dive Engineering References
| Document | Audience | Purpose |
|---|---|---|
| [AGENTS.md](../AGENTS.md) | LLM Agents & Devs | Authoritative engineering invariants (mechanically kept `< 19.5 KB` soft / `< 22 KB` hard cap for untruncated loading). |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Developers & LLMs | Quad-addon system architecture (`v6.9.7`), `otaku_service` shared leaf modules, scraping/playback/subtitle pipelines, and SQLite split (`SCHEMA_VERSION = '1.0.17'`). |
| [DATA_MODELS_AND_STATE.md](DATA_MODELS_AND_STATE.md) | Developers & LLMs | Exact SQLite schemas (`malSync.db` + `v_watchlist_items`, `cache.db` + `debrid_cache`, 8-table `search.db`, RO `mappings.db`, `anime_metadata.db`, `info.db`, `MyVideos*.db`), `Window(10000)` property contracts, and dict/JSON schemas. |
| [ROUTING_AND_UI_MAP.md](ROUTING_AND_UI_MAP.md) | Developers & LLMs | Complete `@Route` / `@multi_route` endpoint registry (including `deeplink/*`, `open_service_settings`, `open_subtitle_service_settings`), `context.otaku.rpdev` 18-action table, `service.subtitles.otaku.rpdev` entrypoints, and all 42 `1080i` `WindowXML` templates with Control IDs. |
| [ALGORITHMS_AND_LOGIC.md](ALGORITHMS_AND_LOGIC.md) | Developers & LLMs | Mathematical scoring formulas (`score_title_candidate`, Tier 0–3 relevance gate, Series Profile precedence & release-group tie-breaks), Zero-Wait & 4-reason failover (`<85%` EOF, 30s stall, `_safe_seek_time`), subtitle scoring + `23.976/fps` PAL & chapter-aligned sync math, and `[CANON]`/`[MIXED]`/`[FILLER]`/`[RECAP]` skip + `_ensure_otaku_playlist()` replacement. |
| [SCRAPERS_AND_EXTRACTORS.md](SCRAPERS_AND_EXTRACTORS.md) | Developers & LLMs | Per-provider scraper playbook (17 `pages/*.py` modules, AnimePahe `900s` mirror + `translate.goog` + FlareSolverr), 16 `embed_extractor.py` hosts, `ConnectivityGate` / `AdaptiveCircuitBreaker`, and 7 debrid/usenet providers (`NF-17` quota guard + lazy probe). |
| [KODI_SWIG_AND_UI_STANDARDS.md](KODI_SWIG_AND_UI_STANDARDS.md) | Developers & LLMs | AST-verified audit of all 20 `windows/*.py` controllers (24 classes), all 42 `1080i/*.xml` `<defaultcontrol>` focus targets, `ListItem(offscreen)` & directory batching, `InfoTagVideo`/`setArt`/`clean_art_dict`/HDR boundaries, and direct RO `MyVideos*.db` access. |
| [TRANSITIVE_IMPORT_MATRIX.md](TRANSITIVE_IMPORT_MATRIX.md) | Developers & LLMs | Transitive import closures across all 4 add-ons (`otaku_service` 6 leaf modules vs. daemon/sync), `addon.xml` `<requires>` DAG & `CPythonInvoker` vs. `pytest` deltas, all 8 `sys.path` reach-backs, and direct outbound HTTP call-site inventory. |
| [CORE_MODULE_SYMBOLS_AND_ROUTING.md](CORE_MODULE_SYMBOLS_AND_ROUTING.md) | Developers & LLMs | Measured complexity baseline across 37 core modules, 100%-complete AST symbol inventories for `ui/control.py`, `ui/client.py`, `ui/player.py`, and `routes/tools.py`, plus `default.py -> Main.py -> ui/router.py` `@Route` registry mechanics. |

### Features, Integrations & User Guides
| Document | Audience | Purpose |
|---|---|---|
| [README.md](../README.md) | Everyone | Project overview, CDN installation (`repository.rpdevs-1.0.4.zip`), quad-addon showcase, release highlights (`v5.4.0–v6.9.7`), and quickstart. |
| [FEATURES.md](FEATURES.md) | Everyone & LLMs | Complete feature catalog across `plugin.video.otaku.rpdev`, `service.otaku.rpdev`, `service.subtitles.otaku.rpdev`, and `context.otaku.rpdev` with routes, UI, and extension seams. |
| [INTEGRATIONS.md](INTEGRATIONS.md) | Developers & LLMs | Quad-addon IPC & 3-way settings epoch contracts, Kodi skin/widget refresh & Skin Shortcuts modal protection, TMDb Helper & Trakt bridges, `Otaku-Mapping-DB v2.8` dual-DB sync, and external API contracts. |
| [CONFIGURATION_GUIDE.md](CONFIGURATION_GUIDE.md) | End Users | Hardware presets (incl. 3 GB+ auto-scaled memory watermarks), all 15 settings categories across 3 add-ons (`10 + 3 + 2` / `521` settings), tuning danger zones, and troubleshooting. |
| [CHANGEREPORT.md](../CHANGEREPORT.md) | Maintainers & Reviewers | Historical `v5.3.4 → v6.0.0` architectural evolution report plus `v6.0.0 → v6.9.7` quad-addon, subtitle, and hardening addenda. |

### Testing, QA, Telemetry & Roadmap
| Document | Audience | Purpose |
|---|---|---|
| [TESTING.md](TESTING.md) | Developers & LLMs | 6-silo testing architecture (`pytest` default runner), dual Kodi 21/22 mock harness, anti-placeholder quality standards, and 521-setting behavioral testing guide. |
| [TESTS.md](TESTS.md) | Everyone & LLMs | Complete test suite inventory (`1,376` `test_*` AST defs / `1,303` pytest + `140` E2E), quad-addon breakdown (`157/157` files), live function coverage snapshot (`76.91%`), and P1–P3 expansion roadmap. |
| [AUTOMATION.md](AUTOMATION.md) | DevOps & LLMs | Unified `scripts/verify_all.py --fail-below 65 --json` gate, 4-ZIP CI/Release parity + staged `oxipng`, AST/quality/doc drift linters, and LLM agent workflow integration. |
| [MOCK_PATCH_AND_STATE_CONTRACTS.md](MOCK_PATCH_AND_STATE_CONTRACTS.md) | Developers & LLMs | Exhaustive AST inventory of 2,201 `tests/` mock/patch/state mutations (Categories A/B/C), `WatchlistPlayer`/`WindowXML` `self.*` state contracts, import-binding traps, and `release_kodi_proxies()`/`conftest.py`/`KodiProfile` teardown lifecycles. |
| [FUNCTION_COVERAGE_CONTINUITY_MATRIX.md](FUNCTION_COVERAGE_CONTINUITY_MATRIX.md) | Developers & LLMs | `audit_function_coverage.py` discovery & AST accounting spec, live quad-addon/per-directory/lowest-37 coverage baseline (`76.91%`), wrapper vs. re-export denominator math, and `test_suite_quality.py` + strict warning hygiene rules. |
| [REGRESSION_VERIFICATION_MATRIX.md](REGRESSION_VERIFICATION_MATRIX.md) | Developers & LLMs | 9-subsystem × 6-silo verification matrix, complete file-path/allowlist/regex coupling inventory for all 37 AST & doc linters, `reuselanguageinvoker`/32-bit ARM memory/daemon shutdown checklist, and repository size & `--fail-below 65` parity rules. |
| [CONCERNS.md](CONCERNS.md) | Maintainers & LLMs | Incremental live ONN 4K Pro (`10.13.0.16`, Kodi 22) device log review cursor (`309114`), open watch items (`C-37` 3 GB+ scaling), and `R-01`–`R-67` resolved ledger. |
| [PLANS.md](PLANS.md) | Maintainers & LLMs | Architecture roadmap & release milestone ledger (`v6.3.0` → `v6.9.7` delivered milestones + open strategic backlog). |
| [teamwork/README.md](teamwork/README.md) | Multi-Agent `/teamwork` | Quad-addon swarm operating manual, role charters, [SPRINT_BOARD.md](teamwork/SPRINT_BOARD.md), [REVIEW_PROCESS.md](teamwork/REVIEW_PROCESS.md), [TESTING_PROCESS.md](teamwork/TESTING_PROCESS.md), and [v6.3.0 Sprint Archive](teamwork/sprints/v6.3.0/SPRINT_CHARTER.md). |

---

## 3. Project-Local Agent Skills (`.agents/skills/`)
- [otaku-testing-and-qa](../.agents/skills/otaku-testing-and-qa/SKILL.md): Authoring, refactoring, and triaging high-signal offline tests across all 6 silos (`pytest` markers), anti-placeholder guardrails, strict Kodi 22 UI/521-setting verification, negative-path quotas, and `scripts/verify_all.py --json` LLM triage.
- [otaku-onn-log-review](../.agents/skills/otaku-onn-log-review/SKILL.md): Strictly read-only ONN log auditing (`scripts/audit_onn_logs.py --concerns docs/CONCERNS.md`), `C-06`/`C-11`/`C-14`/`C-34`–`C-38` taxonomy, two-stage graduation (`FIXED_VERIFIED_LOCAL_E2E` -> `PRODUCTION_CONFIRMED`), and local headless 4-addon Kodi 21/22 verification.
- [otaku-release-and-verification](../.agents/skills/otaku-release-and-verification/SKILL.md): Quad-addon lockstep pre-flight verification (`--fail-below 65`, `e2e_v630_suite.py`), 4-ZIP dry-run audit + staged `oxipng`, and automated tag-to-CDN publishing via `scripts/release_addon.py`.
- [otaku-teamwork-and-audit](../.agents/skills/otaku-teamwork-and-audit/SKILL.md): End-to-end `/plan` -> `/teamwork` (with in-session quota fallback) -> Adversarial Claim-to-Code Closure -> `/learn` self-improvement cycle across all 4 add-ons.
