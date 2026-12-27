# Acceptance and evidence

This is a proposed test matrix, not completed tests. All results start NOT RUN. Attach build commit/manifest, build type, device variant (no serial/IMEI), test workload, tool version, baseline and new results, raw sanitized traces and status PASS/FAIL/BLOCKED. Record at least 3 repetitions per performance workload and p50/p95; compare same brightness, thermal/network conditions and test data.

| ID | Test | Gate |
|---|---|---|
| D01 | Exact device / boot / restart / sleep | verified exact variant, 10 successful cold/warm boots, no bootloop |
| D02 | Telephony and data | calls, SMS, SIM and mobile data work in approved safe test setting |
| D03 | Hardware | Wi-Fi, Bluetooth audio, GPS, camera photo/video, microphone/speaker, display/touch, fingerprint, charging/USB, sensors, deep sleep |
| G01 | Optical checkerboard | genuine distortion of backdrop, native foreground, smooth edges, correct clipping |
| G02 | Dispersion | <=5 physical px max pairwise channel distance across qualities, no foreground RGB fringe |
| G03 | Idle and interaction | ordinary idle button no glass pass; pressed 1.0 with budget; pressed .3 under overload; release/cancel disables |
| G04 | Stress and quality | many controls, dynamic backdrop, rotation; no oscillation, flicker, allocation spikes or leaks |
| G05 | Frame timing | target 60 Hz, p95 <=16.67 ms core scenario, glass incremental GPU target <=3 ms, extra glass memory goal <=64 MiB; record misses, do not fabricate |
| M01 | App switching | retain state where supported, correct live restore, fewer avoidable reloads vs baseline |
| M02 | Memory stress | foreground remains responsive; compare PSS, swap, faults, LMKD, boot and launch time; important services unaffected |
| P01 | Thermal/power | preserve thermal policy, no unexplained sustained regression or deep sleep failure |
| S01 | Security/privacy | SELinux enforcing, permission checks, encryption, Keyguard, secure layers and snapshots protected, parental controls preserved |
| U01 | UI/accessibility | light/dark, font scale, contrast, RTL, screen reader, reduced motion/transparency, min 48dp targets |
| U02 | Native functional UI | real controls, recents, widgets, notification and settings persistence; no mocked successes |
| R01 | Release integrity | reproducible manifest, hashes, license/policy audit, verified recovery plan, approval before installation |

Tools when supported: Perfetto FrameTimeline, dumpsys gfxinfo/meminfo, SurfaceFlinger metrics, GPU profiler and thermal diagnostics. Unavailable instrumentation must be marked blocked; use supported alternatives without claiming the same measurement. Avoid collecting personal app data. Use emulator/host for early tests and actual device only after explicit device-test authorization.

Critical security, boot, connectivity, data loss and hardware failures block beta/release. Performance targets are goals to measure; any exception requires owner review and documented impact, never silent relaxation. Use evidence per 18-stage plan; no release based solely on generated source.
