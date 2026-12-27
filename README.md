# PrismOS

Experimental Android distribution for Samsung Galaxy A20 (SM-A205FN/DS). An original interface with adaptive optical glass, fluid motion and memory-aware application lifecycle.

**Status:** planning only. No ROM, device support, performance or release has been validated. Android 14 preferred; Android 13 fallback only after device audit.

## Start here

- [Master plan — 18 stages](MASTER_PLAN.md)
- [Agent instructions](AGENTS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Optical glass and renderer](docs/PRISM_GLASS.md)
- [Motion, memory and power](docs/PERFORMANCE.md)
- [Device and acceptance tests](docs/TEST_PLAN.md)
- [Graphify workflow](GRAPHIFY_WORKFLOW.md)
- [Design reference](references/README.md)
- [Configuration](configs/)

Core requirements: native refraction, Fresnel highlights, stable microtexture, RGB displacement <=5 physical display pixels, ordinary inactive buttons opaque (zero glass work), pressed buttons 100% quality or 30% under GPU pressure, large panels start at 50%; text/icons always native resolution. Android permissions, encryption, SELinux and thermal protections remain intact.

## Development

Start with stage 1 and record verified evidence before moving forward. Establish a reproducible Android baseline on a suitable Linux build host, prototype glass in an isolated native test app, and only then integrate into SystemUI and Launcher3. No automatic flashing, no device modifications without a separately approved, validated plan.

Existing LICENSE is unchanged; upstream projects and proprietary components retain their separate licenses. Do not publish private reference archives, device identifiers, secrets, proprietary Samsung blobs or signing keys.
