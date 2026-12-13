"""Offline smoke checks for the compressed source, scoring and generic demo."""
import ast
import base64
import gzip
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parts = sorted(ROOT.glob("app_source.part*.b64"))
assert len(parts) == 6, f"Expected 6 source bundle parts, found {len(parts)}"
encoded = "".join(part.read_text(encoding="ascii").strip() for part in parts)
source = gzip.decompress(base64.b64decode(encoded, validate=True)).decode("utf-8")
APP = ROOT / "app.py"
TREE = ast.parse(source)
NODES = {node.name: node for node in TREE.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}

class SessionState(dict):
    __getattr__ = dict.__getitem__
    __setattr__ = dict.__setitem__

state = SessionState()
class StreamlitStub:
    session_state = state

namespace = {"datetime": datetime, "timezone": timezone, "st": StreamlitStub()}
for name in ("risk_score", "risk_band", "load_demo_data", "organisation_profile_context"):
    exec(compile(ast.Module(body=[NODES[name]], type_ignores=[]), str(APP), "exec"), namespace)

risk_score = namespace["risk_score"]
risk_band = namespace["risk_band"]
assert risk_score(1, 1) == 1
assert risk_score(5, 5) == 25
assert risk_score(3, 4) == 12
assert [risk_band(x) for x in (4, 5, 9, 10, 16, 17, 25)] == [
    "Low", "Moderate", "Moderate", "High", "High", "Critical", "Critical"
]

namespace["load_demo_data"]()
assert state.org_name == "Northstar Services Group"
assert state.org_type == "Private company"
assert len(state.sources) == 3
assert "SWOT" in state.analyses and "PESTEL" in state.analyses
assert len(state.risk_register) == 7
assert all(source["type"] == "Illustrative demo record" for source in state.sources)
assert "Organisation type: Private company" in namespace["organisation_profile_context"]()
assert "Industry / sector: Business and professional services (illustrative)" in namespace["organisation_profile_context"]()

bands = {}
for risk in state.risk_register:
    band = risk_band(risk_score(risk["Residual likelihood"], risk["Residual impact"]))
    bands[band] = bands.get(band, 0) + 1
assert bands == {"High": 3, "Critical": 2, "Moderate": 2}, bands

assert "Anthr" + "opic" not in source
assert "Recommended source types for any organisation" in source
print("PASS: source bundle, scoring, generic organisation profile, demo data and app wording.")
