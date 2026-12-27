"""Validate planning configuration invariants; no Android implementation is tested."""
import json
import pathlib
import re
root = pathlib.Path(__file__).resolve().parents[1]
cfg = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (root/"configs").glob("*.json")}
assert set(cfg) == {"device", "glass", "memory", "motion", "power", "render"}
assert all(v["schemaVersion"] == 1 for v in cfg.values())
g = cfg["glass"]
r = g["render"]
assert g["optics"]["maxPairwiseRgbSeparationPhysicalPx"] == 5
assert r["idleButtonLinearScale"] == 0
assert r["pressedButtonLinearScale"] == 1
assert r["overloadPressedLinearScale"] == 0.3
assert r["defaultPanelLinearScale"] == 0.5
assert r["textScale"] == r["iconScale"] == 1
assert r["secureBackdropExcluded"] and not g["backend"]["webView"]
assert cfg["device"]["preferAndroid"] == 14 and cfg["device"]["fallbackAndroid"] == 13
assert not cfg["device"]["automaticFlash"]
assert cfg["device"]["selinuxEnforcingRequired"] and cfg["power"]["respectThermalProtection"]
assert cfg["memory"]["protectSecureSnapshots"] and cfg["memory"]["experimentOnly"]
stages = re.findall(r"^## Stage (\d{2})", (root/"MASTER_PLAN.md").read_text(encoding="utf-8"), flags=re.M)
assert stages == [f"{x:02d}" for x in range(1,19)]
print("PrismOS planning specification checks passed (not runtime tests)")
