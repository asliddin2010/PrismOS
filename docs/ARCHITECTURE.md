# Architecture

PrismOS is an Android-derived distribution, not a replacement kernel or web application. Own original visual language; preserve Android system APIs and hardware compatibility.

| Module | Ownership and integration | Contracts |
|---|---|---|
| Prism Glass | Native reusable renderer + shape/material components; AGSL or GLSL after capability probe | authorized backdrop, shape, physical scale, optical config -> glass layer |
| Prism Render | shared budget/quality coordinator, render target pool, backdrop caching | frame measurements, visible regions, thermal and accessibility state -> scale/effect mask |
| Prism Motion | existing Android animation infrastructure / spring-based transitions | input state, velocity, accessibility -> transform and alpha |
| Prism Memory | compatible framework services / existing LMKD/freezer/ZRAM | memory pressure and process importance -> supported reclaim/freezer policy |
| Prism Power | supported power and thermal services | thermal state, power mode -> constrained render budgets |
| Prism Home | Launcher3 / Quickstep integration | launch, widgets, home, folders, recents via Android APIs |
| Prism Control | SystemUI | real connectivity, media, notification and display service state |
| Prism Lock | SystemUI Keyguard | protected authentication, notification privacy and permitted actions |
| Prism Settings | Android Settings integration | validated preferences, reset, access control, diagnostic status |

Prism Home/Control/Lock/Settings consume style tokens + Motion + Glass; Glass obtains quality from Render. Render consumes performance and thermal hints from Power. Memory operates independently of visuals except explicit, cooperative resource eviction in Prism-owned apps. Use existing service interfaces instead of global privileged custom service unless a demonstrated requirement justifies it. Avoid circular dependencies; keep rendering code out of process-management logic.

## Repository strategy
This repository holds documentation, pinned manifest/patches and Prism-owned modules, rather than duplicating entire AOSP. After source audit, add manifests/, prism/{glass,motion,render,memory,power}, packages/{home,control,lock,settings}, device-specific overlays where supported, tests/ and scripts/. Actual Android.bp integration and upstream paths are determined by selected branch. Preserve upstream license headers; local proprietary files excluded from git.

Device -> kernel/vendor/HAL -> Android framework and compositor -> original Prism modules and UI. Backdrop access must be lawful within Android surface/privacy boundaries: AGSL RenderEffect can sample its input, not arbitrary other windows; live cross-window backdrop requires a trusted compositor path and secure layer exclusion. Prototype in-app first; use solid fallback if permitted backdrop cannot be obtained. Do not continuously capture screen using screenshots.
