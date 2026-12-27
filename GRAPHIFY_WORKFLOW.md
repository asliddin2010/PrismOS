# Graphify workflow

Status checked 2026-12-27: the connected workspace lists asliddin2010/PrismOS with index failed (graph_empty / no supported source files). It contained only LICENSE when checked. Graphify itself is connected; PrismOS is not queryable yet. No successful indexing claimed.

## Setup and scope

1. In Graphify open the connected GitHub workspace and select PrismOS. Check setup status and repository queryability; if missing refresh repository visibility/permissions via the normal integration UI. Once source exists, select supported source directories and retry indexing. The owner performs any integration authorization.
2. The free plan may index README only among documentation; use local docs directly. Split large AOSP source by actual repository and subtree: SystemUI, Launcher3/Quickstep, framework services, graphics, memory/power and device tree/kernel as available. Do not upload whole Android plus generated output, private archives or vendor blobs. Follow plugin-supported languages and scope.
3. Query repository for dependencies of a particular symbol and test relationships. Record repository, graph commitSha, checkout HEAD, scope and partial coverage. If hashes differ, inspect changed source locally; do not trust graph for unindexed files or branch-only changes.
4. Update indexes after source commits (or request refresh in the integration UI if available). Recheck setup/repo status; never claim a graph for a branch or commit that Graphify has not promoted.

## Required cycle for each stage
Graphify status -> query symbols/callers/dependencies/tests -> inspect exact source -> plan affected paths and acceptance tests -> Codex changes -> build/test/profile -> review diff -> commit -> refresh graph and record commit coverage.

Example questions (adapt to actual symbols):
- Which SystemUI components create quick settings and notification surfaces?
- Which launcher/recents transitions call the window animation controller?
- Where does ActivityManager mark cached processes eligible for freezer and LMKD?
- Which render paths sample the backdrop and respect secure windows?
- Which tests cover the changed symbols and what callers are affected?

Graphify cannot prove hardware behavior, performance, runtime timing or complete coverage; use build tests, profiling and physical device checks. When inaccessible use git grep, source inspection, call-site discovery and test search; record Graphify unavailable, not completed.
