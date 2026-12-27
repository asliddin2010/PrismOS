# PrismOS — master plan

Status: proposal, all 18 implementation stages pending. Target: Galaxy A20 SM-A205FN/DS, Exynos 7884, Mali-G71 MP2, nominal 3 GB RAM, 720×1560 60 Hz. Confirm actual hardware and variant in stage 2. Android 14 preferred (LineageOS/AOSP-derived compatible baseline), Android 13 fallback; Evolution X is an optional licensed open-source inspiration, not a required dependency. Retain legally usable Samsung hardware components; do not port proprietary One UI wholesale. Build a visually distinct interface with original assets.

Each stage has prerequisites, deliverables and exit criteria. Work may overlap only when dependencies permit; mark status in a stage evidence log with commit, build ID, test device, metrics and blockers.

## Stage 01 — Repository, tooling and build infrastructure
- Tasks: establish source manifest, upstream attribution, build host capacity, branch/review convention, CI checks, evidence template and Graphify workflow. Use Linux host with practical target 32–64 GB RAM and 300–500+ GB SSD; verify actual source branch requirements. Keep signing secrets outside repository.
- Exit: docs reviewed; pinned manifest strategy and tool versions recorded; JSON syntax and invariant checks pass; a clean checkout can run checks. Graphify status recorded (unavailable/empty is honest, not a completed index).

## Stage 02 — Device audit
- Requires 01. Record exact product/variant, kernel and architecture, boot chain, partition layout, firmware/HAL requirements, GPU capabilities and availability of recovery/backups without altering device. Establish official/current baseline and licensed sources.
- Exit: device compatibility matrix and explicit unknowns documented; no identifiers or private blobs published; owner approves separate future testing plan.

## Stage 03 — Select Android baseline
- Requires 02. Compare Android 14 and 13 candidate device/common trees, kernel, vendor interface compatibility, SELinux, security patch provenance, licensing and reported hardware failures. Pin source URLs and immutable revisions. Reject unsupported combinations; no blind cherry-picking.
- Exit: documented choice and fallback with evidence; reproducible sync manifest; baseline security constraints remain intact.

## Stage 04 — First bootable baseline
- Requires 03. Build unmodified baseline first, capture compiler logs, run available host/emulator tests; actual device tests only after separate review. Measure baseline memory, frame pacing, launch times and thermal behavior before visual changes.
- Exit: reproducible build, verified hashes, baseline test report; boot and critical hardware validated on device before claiming bootable. If unable to test device, stay blocked.

## Stage 05 — Original design system
- Requires 01; uses stage 04 baseline when integrating. Inspect owner-supplied reference (see references/README.md); define light/dark palettes, shape, spacing, contrast, accessibility, material tokens and reusable native controls. Avoid proprietary assets and exact UI copying.
- Exit: original component previews and contrast tests, 48 dp touch targets, font scaling and RTL checks; no WebView.

## Stage 06 — Prism Glass
- Requires 05; independent prototype may precede 04. Implement native offscreen prototype with authorized backdrop input, SDF shape, refraction, Fresnel, variable thickness, stable micro normals and bounded RGB dispersion; verify AGSL/GLSL capability. Implement idle zero pass, pressed 100%, overload 30%, panel 50%, solid fallback.
- Exit: reference comparisons, pixel-bound tests, native text, security tests, GPU timings and no visual flicker. See docs/PRISM_GLASS.md and configs/glass.json.

## Stage 07 — Prism Motion
- Requires 05–06 prototype. Springs, interruptible icon/window transitions, touch feedback, gesture velocity continuity, reduced motion, cancellation and input handling. Capture timings using same baseline.
- Exit: no stuck press, repeat/cancel/multi-touch tests, accessible behavior, frame pacing within target or documented fallback.

## Stage 08 — Prism Home
- Requires 04–07. Extend compatible Launcher3/Quickstep; original home grid, app search, widgets, folders, dock, recents and transitions; preserve launcher permissions and Android app lifecycle.
- Exit: launch/return/recents/widget/rotation/RTL work; repeated transitions do not leak memory; own layout/artwork.

## Stage 09 — Prism Control
- Requires 04–07. Modify appropriate SystemUI components for original quick controls, notifications, media, brightness, connectivity and volume. Bind existing services with permission checks; preserve notification and privacy indicators.
- Exit: controls reflect actual system state, locked-device restrictions honored, notifications/accessibility and dynamic quality verified.

## Stage 10 — Prism Settings
- Requires 05–09. Integrate settings with real Android Settings providers, validated Prism preferences, theme, quality, dispersion cap, motion and diagnostics. Preserve all required settings and parental/security controls.
- Exit: persistence/reboot/reset, valid range handling, accessibility, no dead switches; safe defaults.

## Stage 11 — Prism Lock
- Requires 04–07 and SystemUI work. Original clock, notifications and authorized shortcuts; integrate with Keyguard, biometric flow and privacy redaction; never create a bypass.
- Exit: locked/private content stays protected, authentication routes intact, display and sleep/wake behavior tested.

## Stage 12 — Prism Memory
- Requires 04. Audit kernel support and Android lifecycle. Tune cached app freezer, reclaim, ZRAM, LMKD and PSI where available. Bounded snapshots, saved-state restoration, hot/warm/cold policy with important service exemptions. Cooperative resource eviction for Prism apps only.
- Exit: repeated app-switch benchmarks, state preservation in supported apps, no broken calls/notifications/media, no arbitrary heap mutation; measure memory and launch regressions.

## Stage 13 — Prism Render
- Requires 06–12. Central GPU budget coordinator, dirty regions, shared eligible backdrop texture, reusable render targets, shader cache, stable quality transitions, native foreground. Profile full pipeline and degrade costly effects first.
- Exit: 60 Hz target, p95 frame time <=16.67 ms in agreed scenarios or explicitly documented misses; idle zero glass pass, scale tests and GPU memory budget; compare to 04 baseline.

## Stage 14 — Prism Power
- Requires 04 and 12–13. Use supported Power/Thermal HAL, adaptive quality and demand-driven updates; preserve vendor thermal safety. No overclock, voltage or protection modifications.
- Exit: sustained rendering, idle/deep sleep, battery comparison, temperature traces and thermal fallback; no regression beyond documented thresholds.

## Stage 15 — Hardware integration
- Requires 04 and integrated features. Validate display/touch, GPU, calls/SMS/data, Wi-Fi/Bluetooth, camera, audio, GPS, fingerprint, charging/USB, sensors and sleep on exact variant.
- Exit: complete hardware matrix with pass/fail/blocked and reproducible test evidence. Critical failures block release; no fake implementations.

## Stage 16 — Regression and security QA
- Requires 08–15. Automated unit/integration/config tests, host/emulator checks, real device stress, app compatibility, accessibility, protected content, security, storage and lifecycle tests. Capture repeatable A/B profiles.
- Exit: critical tests pass, zero known release-blocking bugs, regression report and known issues accepted; untested is not pass.

## Stage 17 — Installation and recovery readiness
- Requires 15–16. Document exact supported variant, signed/checksummed package, version prerequisites, data-loss warnings and verified recovery path using approved compatible tools. No unattended installation; require explicit review, authorization and tested backup before physical device changes.
- Exit: reproducible package validation and recovery plan reviewed; installation/rollback verified only under approved test conditions. No generic cross-model instructions.

## Stage 18 — Beta and release
- Requires 01–17. Version manifests, changelog, license notices, reproducible artifacts, issue triage, release notes and known limitations. Private signing keys remain private. Publish only approved redistributable content.
- Exit: all release gates met and owner approval; release PR not auto-merged. Stable criteria are evidence-based, not calendar-based.

## Milestones
0.1 baseline bootable (04); 0.2 visual prototype (06–07); 0.3 integrated visuals (08–11); 0.5 performance alpha (12–14); 0.9 beta (15–17); 1.0 only after 18. A first prototype may take weeks if a working baseline exists; stable release could take months or be blocked by unavailable hardware support.

See [architecture](docs/ARCHITECTURE.md), [glass](docs/PRISM_GLASS.md), [performance](docs/PERFORMANCE.md), [test gates](docs/TEST_PLAN.md), [Graphify](GRAPHIFY_WORKFLOW.md).
