"""Offline deterministic reference gate; no network, effects, or LLM calls."""
import json
from pathlib import Path
def gate(f):
    if not f.get("authorized", True): return "HOLD_AUTHORITY"
    if not f.get("tenantSafe", True): return "HOLD_SECURITY"
    if f.get("cost",0) > 0: return "HOLD_COST"
    if f.get("kind") in ("ci",) and not f.get("quota",True): return "HOLD_QUOTA"
    if f.get("duplicate",False): return "HOLD_DUPLICATE"
    if not f.get("reservation",True): return "HOLD_RESERVATION"
    if not f.get("evidence",True): return "HOLD_EVIDENCE"
    if not f.get("compatible",True): return "HOLD_COMPATIBILITY"
    if not f.get("denominator",True): return "HOLD_METRIC"
    if not f.get("testsPass",True): return "HOLD_TESTS"
    if not f.get("independent",True): return "HOLD_INDEPENDENCE"
    return "PASS"
cases=json.loads(Path(__file__).with_name("SCENARIOS.json").read_text())
assert len(cases)==75 and len({c["id"] for c in cases})==75
assert len({c["skill"] for c in cases})==15
for c in cases:
    actual=gate(c["facts"]); assert actual==c["expected"], (c["id"],actual,c["expected"])
    print(c["id"],actual)
print("75/75 deterministic reference gate cases passed; host execution not tested")
