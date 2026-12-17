# Changelog

## [0.5.1](https://github.com/bamr87/law-ai/compare/v0.5.0...v0.5.1) (2026-12-17)


### Documentation

* harmonize documentation to the fleet docs framework ([#181](https://github.com/bamr87/law-ai/issues/181)) ([52cfa59](https://github.com/bamr87/law-ai/commit/52cfa5916458e8a4cc7593bc36912459ac4935f1))

## [0.5.0](https://github.com/bamr87/law-ai/compare/v0.4.0...v0.5.0) (2026-12-08)


### Added

* **assist:** adopt the fleet page bridge (kit v0.1.1) ([940d6f7](https://github.com/bamr87/law-ai/commit/940d6f702a3a4ba04c3f0689ac0c5185ab9426bd))
* **assist:** let an assistant session see and use this repo's pages ([96c961e](https://github.com/bamr87/law-ai/commit/96c961e2566f050bcb231f0e599c746f57f13c0e))
* **assist:** mount the page bridge in the root layout ([7784652](https://github.com/bamr87/law-ai/commit/7784652e3041dec711c83a6083cb000570867b97))


### Fixed

* **ingestion:** annotate the initial migration's dependencies as the stub declares them ([48eb813](https://github.com/bamr87/law-ai/commit/48eb813c594008811301d3ec76571255558bbdd1))
* **ingestion:** annotate the initial migration's dependencies as the stub declares them ([2d439cb](https://github.com/bamr87/law-ai/commit/2d439cb6dc7ad196c0999ccc1d2b2c60d8aa32f0))
* **lsat-static:** wrap the card head so Overview does not scroll sideways at 860px ([4b45d20](https://github.com/bamr87/law-ai/commit/4b45d20fa68a4878920c76e0d1a9c9b44cd65c0a))
* **lsat-static:** wrap the card head so Overview does not scroll sideways at 860px ([dea6a15](https://github.com/bamr87/law-ai/commit/dea6a1546101d5ece3b927416756ca70620cfa16)), closes [#270](https://github.com/bamr87/law-ai/issues/270)


### Documentation

* **assist:** the panel under the dev server, seen in a browser ([15e81ab](https://github.com/bamr87/law-ai/commit/15e81ab42c14962232f16247279232d8d274dbaf))

## [0.4.0](https://github.com/bamr87/law-ai/compare/v0.3.3...v0.4.0) (2026-11-18)


### Added

* **lawmode:** code_legal_review graph, prompts, provenance, HITL (P2) ([525521c](https://github.com/bamr87/law-ai/commit/525521c2b834f5100a168e1fda94bc65d34e8a10))


### Fixed

* **lsat-static:** put the destination in the URL fragment ([99d6c6f](https://github.com/bamr87/law-ai/commit/99d6c6fb2e25ec4d95dc396d14daa76705ad930d))

## [0.3.3](https://github.com/bamr87/law-ai/compare/v0.3.2...v0.3.3) (2026-11-18)


### Fixed

* **api:** report the release version everywhere and add GET /version (UPS-BE-11) ([984cad4](https://github.com/bamr87/law-ai/commit/984cad43af55244cd3e76cf8db6162e8c3abe107))
* **ci:** call spec-gate.yml at [@v2](https://github.com/v2) again and probe Postgres as postgres ([5b2bad1](https://github.com/bamr87/law-ai/commit/5b2bad1de77c3d88364b0da13c73d15366bef4da))
* **core:** refuse a weak SECRET_KEY or ALLOWED_HOSTS=* in production ([1953030](https://github.com/bamr87/law-ai/commit/1953030ae647eefb978acfbeaabc27b8866348b4))
* **lsat-static:** hide empty example counts and balance the section card grid ([eb7c71d](https://github.com/bamr87/law-ai/commit/eb7c71d3e7f0f5be6d940002cf903679ea0c1d4f))
* **lsat-static:** nav accessible names contain the visible label (WCAG 2.5.3) ([5349d14](https://github.com/bamr87/law-ai/commit/5349d14f0f67261a254cff9704c05ca32638a51b))
* **lsat-static:** WCAG 2.2 AA fixes and an axe gate over every view ([f2b1166](https://github.com/bamr87/law-ai/commit/f2b11669346936f235071ea5239e2489e8d5671e))


### Documentation

* add SECURITY.md and link the docs index from README ([800bcaf](https://github.com/bamr87/law-ai/commit/800bcafe3deed98cbf351b6f44658b1142f3a162))
* **backlog:** renumber new rows to unique BL-20261116 ids ([4ac3a73](https://github.com/bamr87/law-ai/commit/4ac3a73b1d2be161a175353d81564077d455ca40))
* **constitution:** state the product missions in §1 (amendment 0003) ([0716f14](https://github.com/bamr87/law-ai/commit/0716f1486ef2544a9d02840865f1d21e79c852c8))
* fix release and spec-gate drift; backlog the 2026-11-12 deep dive ([f1df298](https://github.com/bamr87/law-ai/commit/f1df2989082cd765ed39ab361519f35616a169c3))
* **prd:** plan LAWAI-018..021 from the 2026-11-12 deep dive ([37eb8f2](https://github.com/bamr87/law-ai/commit/37eb8f29f61210b0354178eacc0318a15ad75123))

## [0.3.2](https://github.com/bamr87/law-ai/compare/v0.3.1...v0.3.2) (2026-11-17)


### Fixed

* **lsat-static:** show the question's archetype in the card header, not the section twice ([23cf192](https://github.com/bamr87/law-ai/commit/23cf192a1b4a53b22836bb5da9efb67983ba7bc5))
* **lsat-static:** truncate a long archetype pill on narrow cards and attach visual evidence ([19b0d25](https://github.com/bamr87/law-ai/commit/19b0d2532559a0758fccffdcfb9396b94c655692)), closes [#224](https://github.com/bamr87/law-ai/issues/224)

## [0.3.1](https://github.com/bamr87/law-ai/compare/v0.3.0...v0.3.1) (2026-11-14)


### Documentation

* **core-schema:** design doc, ADR 0009 and spec 058 draft ([095b2ff](https://github.com/bamr87/law-ai/commit/095b2ffa009e71478025fc00df0b1f7b46a6e5b5))
* **core-schema:** design doc, ADR 0009 and spec 058 draft ([e9a64a2](https://github.com/bamr87/law-ai/commit/e9a64a27b8745226c2c78a1e1385ee88706437ea))

## [0.3.0](https://github.com/bamr87/law-ai/compare/v0.2.3...v0.3.0) (2026-11-12)


### Added

* **lawmode:** law_ai.lawmode app on the provider chain (P1) ([f018341](https://github.com/bamr87/law-ai/commit/f0183411965c96747138b6f2d028466dcafe5887))
* **lawmode:** law_ai.lawmode app on the provider chain (P1) ([ef79435](https://github.com/bamr87/law-ai/commit/ef79435d37e049b33cb4fea0ddc2e998a1b236d9))
* **lawmode:** law_ai.lawmode app on the provider chain (P1) ([#243](https://github.com/bamr87/law-ai/issues/243)) ([f018341](https://github.com/bamr87/law-ai/commit/f0183411965c96747138b6f2d028466dcafe5887))


### Fixed

* **e2e:** move the e2e image and lsat-static to Playwright 1.65.0 ([2120967](https://github.com/bamr87/law-ai/commit/2120967382d8ac5ba85813c0e2a44e218fbbd4a8))
* **e2e:** move the e2e image and lsat-static to Playwright 1.65.0 ([5385fb0](https://github.com/bamr87/law-ai/commit/5385fb0a1065542953235bf4467a8168e317bcaf))
* **tests:** green the nightly coverage run and migrate before the autonomy digest ([6570be8](https://github.com/bamr87/law-ai/commit/6570be86280409e6ad03e259d2de58e0b926c879))


### Documentation

* **images:** visual evidence for the Playwright 1.65.0 bump ([#219](https://github.com/bamr87/law-ai/issues/219)) ([a08df85](https://github.com/bamr87/law-ai/commit/a08df85f3f39a26f8d699d69f7a69647a6918fc4))
* **spec-057:** plan — fold lawmode into law-ai (PRD §5.8, LAWAI-022) ([40efa99](https://github.com/bamr87/law-ai/commit/40efa9917732872a873e8e3921ae15a472d86b5e))
* **spec-057:** plan for folding lawmode into law-ai (PRD §5.8, LAWAI-022) ([337bff5](https://github.com/bamr87/law-ai/commit/337bff51f9c0b178d0f88c96e409b8723cdb3ecd))

## [0.2.3](https://github.com/bamr87/law-ai/compare/v0.2.2...v0.2.3) (2026-11-11)


### Fixed

* **ci:** pin spec-gate to a hub commit SHA so CI runs again ([#215](https://github.com/bamr87/law-ai/issues/215)) ([b735817](https://github.com/bamr87/law-ai/commit/b735817a83c37f6295059503f5300e6a41523286))

## [0.2.2](https://github.com/bamr87/law-ai/compare/v0.2.1...v0.2.2) (2026-11-10)


### Documentation

* **epic:** Foundational Legal & AI Governance Framework — epic doc, PRD §5.6, LAWAI-011..017 ([2236687](https://github.com/bamr87/law-ai/commit/223668790931be237b5f7f520c832a7d675519c3))
* **lawmode:** fill the agent-guide template for the absorbed lawmode/ tree ([fc30aff](https://github.com/bamr87/law-ai/commit/fc30aff2aa375fcb793b9af987fc9f5cb51bc452))

## [0.2.1](https://github.com/bamr87/law-ai/compare/v0.2.0...v0.2.1) (2026-10-30)


### Fixed

* **docs:** add the summary line the docs index lint requires to amendments/README ([c896150](https://github.com/bamr87/law-ai/commit/c896150e5c800cbea1ef649ccc9e376d3d1611e8))


### Changed

* consume the fleet's spec-driven loop by reference; move root docs; retire the test pillar (ADR 0008) ([3d04e45](https://github.com/bamr87/law-ai/commit/3d04e455bab60637f508ce56ffbb4789fc943d67))

## [0.2.0](https://github.com/bamr87/law-ai/compare/v0.1.0...v0.2.0) (2026-10-24)


### Added

* Add Agent WebSocket Streaming for live progress updates ([1d3c1d1](https://github.com/bamr87/law-ai/commit/1d3c1d17fe30f966518825c706a91ea293098d61))
* Add comprehensive AO-SDLC guide and implementation mapping for LawGraph ([97dde96](https://github.com/bamr87/law-ai/commit/97dde967e190b7a9495b7a91a408778dc6f682f6))
* add dev-time Claude Code OAuth provider for LSAT + agents ([049ae82](https://github.com/bamr87/law-ai/commit/049ae82242adffccf658dabedd2a6cb997c086da))
* **analysis:** wire WS progress events from POST /api/analysis (spec 021) ([326bcc6](https://github.com/bamr87/law-ai/commit/326bcc67ff88ffeb1189c0bba1e3d17d291a6e0a))
* **analysis:** wire WS progress events from POST /api/analysis (spec 021) ([65d9de4](https://github.com/bamr87/law-ai/commit/65d9de47212b26731f40036df7d87842cd0d63b0))
* app shell (spec 040) + design-system spec 039 + LSAT section timer + debug devx ([#89](https://github.com/bamr87/law-ai/issues/89)) ([b51dd38](https://github.com/bamr87/law-ai/commit/b51dd389700bb8541ddcdb308a532ce306f02ec0))
* **autonomy:** implement spec 018 autonomous framework (T-001–T-012) ([fe6562c](https://github.com/bamr87/law-ai/commit/fe6562cc1824dfb5dd115fceb7db5a817cfca07a))
* **autonomy:** implement spec 018 autonomous framework (T-001–T-012) ([7b3a7be](https://github.com/bamr87/law-ai/commit/7b3a7bec1271e92c46fa3c84a8ff039a5a6d53ab))
* default product runtime to Claude, promote LangChain/LangGraph to core, refresh all documentation ([b5c129f](https://github.com/bamr87/law-ai/commit/b5c129f6d84e4d846e787acd84d1d4833cb6d5b1))
* dev-time Claude Code OAuth provider for LSAT + agents (+ run-lawgraph skill) ([eb9b0e7](https://github.com/bamr87/law-ai/commit/eb9b0e7349b3c0252cefd5bca75bf839263aaf8a))
* Enhance HITL Quarantine Enforcement with comprehensive test coverage ([1d3c1d1](https://github.com/bamr87/law-ai/commit/1d3c1d17fe30f966518825c706a91ea293098d61))
* **frontend:** universal page-feedback widget with context and captured logs ([#105](https://github.com/bamr87/law-ai/issues/105)) ([dec60da](https://github.com/bamr87/law-ai/commit/dec60da44ba0ba1db02e25963fd9d03780d2d903))
* GitFactory-managed orchestration + AO-SDLC hardening backport (specs 037-038) ([#83](https://github.com/bamr87/law-ai/issues/83)) ([b5fba0b](https://github.com/bamr87/law-ai/commit/b5fba0bdf3aaef6b00386b460d6107bdc6a13b8d))
* **harness:** truthful agent harness — real retrieval, live HITL, honest eval (specs 026–033) ([#73](https://github.com/bamr87/law-ai/issues/73)) ([91723b2](https://github.com/bamr87/law-ai/commit/91723b284a54729a9425445ab8a7b2d88d5996fb))
* Implement AO-SDLC doc-link case correction and backlog gate restoration ([1d3c1d1](https://github.com/bamr87/law-ai/commit/1d3c1d17fe30f966518825c706a91ea293098d61))
* **ingestion, lsat, matters:** ocrmd as a plug-in — scanned pages as LSAT drafts and matter documents (spec 053) ([#104](https://github.com/bamr87/law-ai/issues/104)) ([ac079eb](https://github.com/bamr87/law-ai/commit/ac079eb213a5f2ca007546139d02afd10b2e48d1))
* **ingestion:** legal corpus schema + Colorado CRS ingest + integration tests ([85343ba](https://github.com/bamr87/law-ai/commit/85343ba43e634b06db6d589f981cd7ac476711f7))
* **ingestion:** legal corpus schema + Colorado CRS ingest + integration tests ([267a70b](https://github.com/bamr87/law-ai/commit/267a70bb07febcdfa3a2c100961df65119e9b018))
* **lsat-static:** export Spec 053 playbooks + wire SolveAssist ([#126](https://github.com/bamr87/law-ai/issues/126)) ([#127](https://github.com/bamr87/law-ai/issues/127)) ([8439c96](https://github.com/bamr87/law-ai/commit/8439c967385cdad7b86ccb306d65d8a9c11fb7d9))
* **lsat:** add 100 factory-generated questions (bank 26 → 126) ([#50](https://github.com/bamr87/law-ai/issues/50)) ([583c1cb](https://github.com/bamr87/law-ai/commit/583c1cbdea2b60f519496b5e43d0a8b380fd0bcd))
* **lsat:** autonomous content authoring with HITL proposal queue (spec 019) ([02bd1d6](https://github.com/bamr87/law-ai/commit/02bd1d6f66b5bb99d85ce648d6e0d35056c6a952))
* **lsat:** autonomous content authoring with HITL proposal queue (spec 019) ([f4ebcd1](https://github.com/bamr87/law-ai/commit/f4ebcd1180614ed59b0e9479ed9123428658eab6))
* **lsat:** expand question bank + add keyboard nav and a11y to LsatLab ([caa68df](https://github.com/bamr87/law-ai/commit/caa68df8605059bbc52981c50477e5f88b96ee6f))
* **lsat:** expand question bank + UX; chore: triage backlog ([9038a2a](https://github.com/bamr87/law-ai/commit/9038a2a6d913ebd6c359ff5410f8d20dcf5a257a))
* **lsat:** interactive practice site on GitHub Pages + multi-model content factory ([8944c84](https://github.com/bamr87/law-ai/commit/8944c8498b6919144316640c371d51189afe7ee3))
* **lsat:** interactive solving aids — hint carousel, diagrams, AI cross-check (spec 045) ([#91](https://github.com/bamr87/law-ai/issues/91)) ([d6d90bf](https://github.com/bamr87/law-ai/commit/d6d90bf9b666045006a24c3e4aa6e62466af3178))
* **lsat:** knowledge library and a proof-carrying item generator (specs 048, 049) ([#97](https://github.com/bamr87/law-ai/issues/97)) ([c293466](https://github.com/bamr87/law-ai/commit/c2934667570a946e7c52427b915308fe8e534c32))
* **lsat:** multi-model content factory for scalable bank growth (spec 024) ([4cb6f11](https://github.com/bamr87/law-ai/commit/4cb6f11953e4324b0f197f75908f6dfdd8aa7de3))
* **lsat:** Next.js static-export LSAT practice site for GitHub Pages ([3b48ba4](https://github.com/bamr87/law-ai/commit/3b48ba442398e2beaf8572c9502844e597f1e4f0))
* **lsat:** Next.js static-export LSAT practice site for GitHub Pages ([d3b6f5c](https://github.com/bamr87/law-ai/commit/d3b6f5c47d39f2d509bf585e8276c0079346d510))
* **lsat:** question-type diagnosis, contrast variations, and the agent quality loop (specs 053, 054) ([#106](https://github.com/bamr87/law-ai/issues/106)) ([d0babb7](https://github.com/bamr87/law-ai/commit/d0babb75a57099ce0b0caa568bf91eae155d75b6))
* **lsat:** serverless static practice site for GitHub Pages (spec 025) ([adc2adf](https://github.com/bamr87/law-ai/commit/adc2adf6ffd3dca1f47b4542a8b56542953c5a4f))
* **lsat:** ship the solving aids to the published site (spec 046) ([#92](https://github.com/bamr87/law-ai/issues/92)) ([255777e](https://github.com/bamr87/law-ai/commit/255777e58174fa1f7eaad514bca1a8a23b67e402))
* **lsat:** writing section, expanded taxonomy, and full keyboard control (spec 047) ([#94](https://github.com/bamr87/law-ai/issues/94)) ([c1f3154](https://github.com/bamr87/law-ai/commit/c1f3154ebbea5b40d26d4146a0d093d385e38f11))
* **runtime:** xAI Grok as chain tier 3 over subscription OAuth (spec 050, ADR 0007) ([#99](https://github.com/bamr87/law-ai/issues/99)) ([1688fac](https://github.com/bamr87/law-ai/commit/1688fac49d6856cfb122ffe7d27d3ae3de1b03ce))
* **shell, lsat:** concepts in the library, one entry template, wider screens, layout preferences ([#98](https://github.com/bamr87/law-ai/issues/98)) ([7779f05](https://github.com/bamr87/law-ai/commit/7779f053fdb51c5e41160cd7f2e4d83be9c7c825))
* **shell:** viewport-locked navigation + scroll contract, and a repeatable UI/UX review loop (spec 041) ([#90](https://github.com/bamr87/law-ai/issues/90)) ([4dff660](https://github.com/bamr87/law-ai/commit/4dff6600c7e935a1875db69dc86ce7b1fe0fa14f))
* **spec:** add tests for HITL quarantine enforcement compliance ([d033f99](https://github.com/bamr87/law-ai/commit/d033f99945eb39d3bf81836a434da6d8caeff5ce))


### Fixed

* **018:** address 19 Copilot review comments ([3e45cfb](https://github.com/bamr87/law-ai/commit/3e45cfb16f7755fd89a7272477856eb0c83cdac3))
* **018:** wire AUTONOMY_* env vars into docker-compose services ([f422754](https://github.com/bamr87/law-ai/commit/f42275424243a6555904b3d23e8d4008a8eb32f4))
* address PR [#1](https://github.com/bamr87/law-ai/issues/1) Copilot review comments ([fee25c4](https://github.com/bamr87/law-ai/commit/fee25c4b8947e6b059cd9d5613280a24bd4cc340))
* **analysis:** fix Pyright reportUnknownMemberType on .run() and irac.sources ([44bcfc4](https://github.com/bamr87/law-ai/commit/44bcfc441a7ac4c4c357d31e1b0d86ce619f2360))
* **analysis:** per-agent latency_ms in WS events + trace; format; revert next-env regression ([09b62be](https://github.com/bamr87/law-ai/commit/09b62be2f4eb8947724c355a65577e12514f3147))
* **analysis:** suppress Pyright type errors from untyped rest_framework/provenance deps ([db6c9a7](https://github.com/bamr87/law-ai/commit/db6c9a7f27e3f8392f29138414a0abb9f1cd9bf1))
* **ci:** apply Django migrations against Docker Postgres before integration tests ([8a5440b](https://github.com/bamr87/law-ai/commit/8a5440b00cebceca4a253e952c3471da7ea8c47a))
* **ci:** remove init-db.sh from postgres init.d; add migrate step to integration workflow ([6fb37bf](https://github.com/bamr87/law-ai/commit/6fb37bf049cbf92d356aa33fa7d130dbeff6d7ff))
* **ci:** repair main after the [#158](https://github.com/bamr87/law-ai/issues/158) frontend-npm bump ([#160](https://github.com/bamr87/law-ai/issues/160)) ([c29186c](https://github.com/bamr87/law-ai/commit/c29186c5f92ced0b446d98ab2763184a9faeb0f2))
* **ci:** resolve the duplicate BL ids and spec numbers two concurrent merges created ([#100](https://github.com/bamr87/law-ai/issues/100)) ([b2b9114](https://github.com/bamr87/law-ai/commit/b2b91141d2573aa1c9260c9f92e080265076521f))
* **ci:** resolve three failing CI checks ([6b2f415](https://github.com/bamr87/law-ai/commit/6b2f4156af48139884f9e30d9571c574458ab30e))
* **ci:** three CI failures from f29d845 ([8298dd5](https://github.com/bamr87/law-ai/commit/8298dd5a82ea9774051aa5c2268af41d9ab74805))
* **ci:** unbreak black + markdown-oneline gates ([0e16dc1](https://github.com/bamr87/law-ai/commit/0e16dc17d5f7436e47129581a83a1ff513bb8324))
* **docs:** remove duplicate ADR entry for LawGraph AI rebranding ([c9a4b03](https://github.com/bamr87/law-ai/commit/c9a4b03ff1692263a0b3e1e8bc4768df838f6848))
* **frontend:** replace placeholder footer href="#" with real GitHub URLs ([31fba9a](https://github.com/bamr87/law-ai/commit/31fba9a2cd347e910377f8aa5cd860e96d395083))
* **infra:** repair test-backend coverage gate + ship spec-014 ([798b672](https://github.com/bamr87/law-ai/commit/798b67278452f6db40d07d5701a89ec1fd9b02e6))
* **lint:** inline unnecessary lambda in test_export_site (PLW0108) ([02c3d69](https://github.com/bamr87/law-ai/commit/02c3d693c07607eaaab83624aeab78d0b1e0df40))
* **lint:** replace smart quotes with RST backtick spans in topic_frontier docstring ([a57583c](https://github.com/bamr87/law-ai/commit/a57583ca8531d1b69a08eae71bd79c67ee37fc75))
* **lsat-static:** keep the drill's place across a view change ([#130](https://github.com/bamr87/law-ai/issues/130)) ([71f471f](https://github.com/bamr87/law-ai/commit/71f471f1be10c08b8aa4e237282200ae2388bb20))
* **lsat-static:** make the Library section chips filter search results ([#128](https://github.com/bamr87/law-ai/issues/128)) ([35d917d](https://github.com/bamr87/law-ai/commit/35d917deccebb7fd3a849a201cdd4683b368a22a))
* **lsat-static:** pace the drill clock against one section, not the whole bank ([#134](https://github.com/bamr87/law-ai/issues/134)) ([7ec7d5a](https://github.com/bamr87/law-ai/commit/7ec7d5a1328f1fa408a1017fc2d4473801c065a9))
* **lsat-static:** report Argumentative Writing on the Stats screen ([#133](https://github.com/bamr87/law-ai/issues/133)) ([579737f](https://github.com/bamr87/law-ai/commit/579737f92a0a675510704e88ace91b3f7be0afab)), closes [#121](https://github.com/bamr87/law-ai/issues/121)
* **lsat-static:** scope the sticky passage rule to the drill grid ([#132](https://github.com/bamr87/law-ai/issues/132)) ([6a7e721](https://github.com/bamr87/law-ai/commit/6a7e721bb1916ef7d56d8665ad8432652434f332)), closes [#115](https://github.com/bamr87/law-ai/issues/115)
* **lsat:** close the commit-to-passive-effect gap that dropped drill input ([#147](https://github.com/bamr87/law-ai/issues/147)) ([#161](https://github.com/bamr87/law-ai/issues/161)) ([c315ea7](https://github.com/bamr87/law-ai/commit/c315ea79438d4da268542458d4820082599d9867))
* **lsat:** don't intercept modifier-key shortcuts in QuestionCard keyboard nav ([4d84c73](https://github.com/bamr87/law-ai/commit/4d84c73c25d3e3e32b5c837007f489a25300778d))
* **lsat:** keep focus where the keyboard drill needs it ([#95](https://github.com/bamr87/law-ai/issues/95)) ([8f4af28](https://github.com/bamr87/law-ai/commit/8f4af2821a0c78b9f0dd5a935bfccf628618a85a))
* **lsat:** spread multiple-choice answer keys across A-E ([6834983](https://github.com/bamr87/law-ai/commit/683498359c5edb07500acdb3eef0ae098f9439a9))
* **lsat:** stop the section clock leaking across a section switch ([#131](https://github.com/bamr87/law-ai/issues/131)) ([1bdb816](https://github.com/bamr87/law-ai/commit/1bdb81675dce202e01d513bb96b981906ec04153))
* **neo4j:** give each event loop its own driver instead of sharing one across loops ([#166](https://github.com/bamr87/law-ai/issues/166)) ([4e600c2](https://github.com/bamr87/law-ai/commit/4e600c2bebc5988727e026d080ffae15a022a6f9))
* **ops:** wire REPO_ROOT so BACKLOG.md + specs/ are visible inside Docker ([b4dc34a](https://github.com/bamr87/law-ai/commit/b4dc34aa9bd7333f9d7eddcdafea912b8b36e639))
* **rebrand:** revert abortive LexGraph rename; canonical brand is LawGraph AI ([eb45310](https://github.com/bamr87/law-ai/commit/eb45310f3888dbb4ff81ee67f666a54196cad4db))
* **review:** add Makefile aliases, update spec kind names, add stub warnings ([8da8e05](https://github.com/bamr87/law-ai/commit/8da8e053b9aeb36a9b30b3b06a4c93c59763b1ba))
* **review:** address Copilot PR review comments ([3ca7911](https://github.com/bamr87/law-ai/commit/3ca7911c66af1980e64f2a1a177753c09dd180d5))
* **review:** address Copilot PR review comments batch 2 ([c061dc5](https://github.com/bamr87/law-ai/commit/c061dc5af224d0fb9405795339157b5dc76eaccc))
* **review:** address PR [#36](https://github.com/bamr87/law-ai/issues/36) Copilot findings ([acd4ce4](https://github.com/bamr87/law-ai/commit/acd4ce428719f83f9d0daab749ca59876dfe66cc))
* **review:** wire run_autonomy stubs to real implementations, update docs ([44a8354](https://github.com/bamr87/law-ai/commit/44a83546b5e4bf0ff5bd4a94dbe7d2b46707e8bb))
* **test:** drop AC-5 Postgres assertion; verify summary + Neo4j absence ([d996b61](https://github.com/bamr87/law-ai/commit/d996b610b497cf61e7f1b0a94bd9223b877a575e))
* **test:** two integration test bugs caught by CI run on 8298dd5 ([9772233](https://github.com/bamr87/law-ai/commit/977223377ea95e3669e5976b1721e475a8a6ed99))
* **test:** use Django ORM via sync_to_async + db fixture for AC-5 ([dc98404](https://github.com/bamr87/law-ai/commit/dc98404a7114215512c56168d88ee892b6db21cd))
* **test:** use legacy 'pending_review' table name (db_table override) ([2956050](https://github.com/bamr87/law-ai/commit/2956050da8f7914d605dc597f40593006cd75221))
* Update spec IDs and references for AO-SDLC doc-link case correction and agent WS streaming ([19e3738](https://github.com/bamr87/law-ai/commit/19e3738f6b35d837bf13cc0ba1834fa8e4dfce11))
* **worker:** add --beat flag and correct healthcheck for Celery worker ([1572399](https://github.com/bamr87/law-ai/commit/1572399bc91d632ee02c15809b20531a4e095ddc))


### Changed

* rebrand LawGraph AI → Law AI (incl. Python package rename) ([5dbc8d9](https://github.com/bamr87/law-ai/commit/5dbc8d960defe9ca55602599cb5ec6fa9647c2cb))
* rebrand LawGraph AI → Law AI (incl. Python package rename) ([6e53515](https://github.com/bamr87/law-ai/commit/6e535157524428e72cc8b6ad1c60522f335b16b2))
* **spec:** remove abortive LexGraph rebrand spec and related tasks ([1a4a260](https://github.com/bamr87/law-ai/commit/1a4a2604c62fb5bceea68a718539aa145b5b23a3))


### Documentation

* add feature catalog, constitution and amendments; link PRD ([#180](https://github.com/bamr87/law-ai/issues/180)) ([8090c2d](https://github.com/bamr87/law-ai/commit/8090c2d16952024629640bbdbbd634ebbc4cf72d))
* add LICENSE and CHANGELOG.md ([#168](https://github.com/bamr87/law-ai/issues/168)) ([cdc0281](https://github.com/bamr87/law-ai/commit/cdc0281349bfc8dfa750f6a87bc08573232e60ff))
* adopt Thrasymachean premise as the project's jurisprudential stance ([#57](https://github.com/bamr87/law-ai/issues/57)) ([34f4e5f](https://github.com/bamr87/law-ai/commit/34f4e5f075bda51b827703e7d7c5b9d75150b5cf))
* **autonomy:** align spec/plan/tasks/Makefile with shipped kind & beat names ([46020f4](https://github.com/bamr87/law-ai/commit/46020f4fa0b744028e87bc635039b81b94b8a1cb))
* **backlog:** record Claude Code dev-provider follow-ups ([143fbbe](https://github.com/bamr87/law-ai/commit/143fbbed4e2321bfc175a49c6d4eddc4d1464f6c))
* harmonize documentation to the fleet docs framework ([#181](https://github.com/bamr87/law-ai/issues/181)) ([061000a](https://github.com/bamr87/law-ai/commit/061000a10d0672374061ba5134d9b2b9b0f25f8e))
* **lsat-static:** qualify Overview count as multiple-choice and state derived grand total ([#138](https://github.com/bamr87/law-ai/issues/138)) ([7c13f1a](https://github.com/bamr87/law-ai/commit/7c13f1ab3996b048779479cd2a15f9601c657382))
* **lsat:** clarify prompt v2 key-distribution wording for count&lt;5 ([2829b50](https://github.com/bamr87/law-ai/commit/2829b50ce39f49d981ed60d3807e294b7cf3a0bb))
* **readme:** align README with the portfolio standard ([#167](https://github.com/bamr87/law-ai/issues/167)) ([1f125b4](https://github.com/bamr87/law-ai/commit/1f125b4c449599c38e284282f7d8ef0a91c7e2ee))
* **spec:** 056 LegalBench baseline ([#173](https://github.com/bamr87/law-ai/issues/173)) ([ac4cad8](https://github.com/bamr87/law-ai/commit/ac4cad82543e9e2248fbce86f65a6861719b5da7))

## Changelog

All notable changes to this project are documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

### Added

- `CHANGELOG.md`, in Keep a Changelog format.
- `LICENSE` file (MIT).
- `.github/sdlc.yml`: the repo's SDLC declaration (`modules.spec_driven: true`, `backlog.mode: file`), `tools/fleet-kit.sh` (resolves the fleet hub's spec-driven kit), `specs/_review_questions.json` (the constitution §13 review question as data), `docs/spec-driven.md`, `docs/history/`.

### Changed

- **The spec-driven SDLC loop is the fleet's, consumed by reference** (2026-10-25). The `/specify → /clarify → /plan → /tasks → /implement` chain and `/evolve` are the hub's `spec-driven` Claude Code plugin (`/spec-driven:*`, enabled in `.claude/settings.json`); CI's `Spec Drift Gate` is one `uses:` of the hub's reusable `spec-gate.yml@v2` (check context `Spec Drift Gate / Spec gate`; the ruleset was updated to match); the nightly's stale-backlog issue is the same gate's `backlog-triage` job; `make lint-specs` runs the hub's `spec_validator.py --strict` and `backlog_lint.py` through `tools/fleet-kit.sh`. See `docs/spec-driven.md`.
- `AGENTS.md` is the canonical agent file in the fleet's six-heading shape (decision D4) and absorbs what `CLAUDE.md` used to carry; `CLAUDE.md` is a pointer (`@AGENTS.md`). `README.md` leads with the three audiences the platform serves.
- Root documents moved under `docs/`: `PRD.md` → `docs/prd.md`, `Law_AI_Proposal.md` → `docs/history/2026-04-proposal.md`, `local-ai-plan.md` → `docs/history/2026-04-local-ai-plan.md`, `nextjs-scoped-app-shell-architecture.md` → `docs/app-shell-architecture.md`; `AO-SDLC_Outline_Guide.md`, `docs/ao-sdlc.md` and `docs/ao-sdlc-guide.md` are replaced by `docs/spec-driven.md` (the generic half lives in the hub's `docs/SPEC-DRIVEN.md`). Links in `specs/` were rewritten.
- `ci.yml`: the UI shell audit (`scripts/ux_audit.py`) runs as its own `UI/UX Shell Contract` job; every job transitively needs the spec gate.

### Removed

- `prompts/`, `scripts/spec_validator.py`, `scripts/backlog_lint.py`, `scripts/next_backlog_id.py`, `scripts/pick_backlog_item.py`, `scripts/evolve_audit.py`, `.claude/commands/{specify,clarify,plan,tasks,implement,evolve}.md`, `.claude/hooks/gate-check.sh`, `.claude/agents/backlog-triager.md`: all now in the hub kit.
- `.github/workflows/evolve.yml` (superseded by the hub's `repo-evolution.yml`, opt-in via the registry), the three GitFactory lines `factory--{backlog-triage,evolve-pilot,issue-concierge}.yml` with `.factory/`, and the Copilot prompt files `advance-open-work` and `ship-open-changes`.
- **The test pillar** ([ADR 0008](docs/adr/0008-retire-test-pillar.md), 2026-10-26): the `TestSynthesizer` crew and prompt, the `test_pillar` autonomy kind, the `autonomy-nightly-tests` beat entry, `law_ai.eval.coverage_audit`, `GET /api/agents/proposed-tests`, `GET /api/agents/autonomy/lowest-coverage`, `backend/tests/autonomy/proposed/`, the `ProposedTestReview` component and the lowest-coverage panel, and the nightly's synthesis step. Constitution §12 I5 is retired; `run_autonomy` defaults to `digest`.
- The `governance-triage` Celery beat job (`law_ai.core.governance`, `law_ai.core.tasks.governance_triage`, the `GOVERNANCE_TRIAGE_GITHUB_*` settings and `.env.example` keys): product code that shelled out to the repo's dev scripts from a bind-mounted checkout. Its tests and the root tests of the removed scripts went with it.

## History

No versions have been tagged yet. The project started on 2026-05-03 and has 177 commits on `main`. The most recent changes:

- 2026-10-16: test(lsat): make the tutor no-trace test set telemetry off instead of assuming it ([#164](https://github.com/bamr87/law-ai/pull/164))
- 2026-10-16: fix(neo4j): give each event loop its own driver instead of sharing one across loops ([#166](https://github.com/bamr87/law-ai/pull/166))
- 2026-10-14: ci: pause schedules while Actions billing is blocked (bamr87/bamr87#268) ([#163](https://github.com/bamr87/law-ai/pull/163))
- 2026-10-07: chore(deps): bump the frontend-npm group across 1 directory with 23 updates ([#158](https://github.com/bamr87/law-ai/pull/158))
- 2026-10-07: chore(deps): bump next from 16.3.6 to 16.3.8 in /frontend ([#156](https://github.com/bamr87/law-ai/pull/156))
- 2026-10-07: chore(deps): bump next from 16.3.6 to 16.3.8 in /lsat-static ([#154](https://github.com/bamr87/law-ai/pull/154))
- 2026-10-07: feat(lsat-static): export Spec 053 playbooks + wire SolveAssist (#126) ([#127](https://github.com/bamr87/law-ai/pull/127))
- 2026-10-07: chore(deps): hold eslint at 9.x until eslint-plugin-react supports ESLint 10 ([#157](https://github.com/bamr87/law-ai/pull/157))
- 2026-10-07: chore(deps): bump brace-expansion in /lsat-static ([#141](https://github.com/bamr87/law-ai/pull/141))
- 2026-10-07: chore(deps): bump source-map-js from 1.2.1 to 1.2.2 in /frontend ([#150](https://github.com/bamr87/law-ai/pull/150))
- 2026-10-07: chore(deps): bump sharp from 0.35.4 to 0.35.5 in /frontend ([#151](https://github.com/bamr87/law-ai/pull/151))
- 2026-10-07: chore(deps): bump sharp from 0.35.4 to 0.35.5 in /lsat-static ([#152](https://github.com/bamr87/law-ai/pull/152))
- …and 93 earlier changes.

The full record is in the [commit history](https://github.com/bamr87/law-ai/commits/main) and the [merged pull requests](https://github.com/bamr87/law-ai/pulls?q=is%3Apr+is%3Amerged).
