"""Offline smoke checks using the compressed source bundle (no Streamlit needed)."""
import ast
import base64
import gzip
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
parts = sorted(ROOT.glob("app_source.part*.b64"))
assert len(parts) == 5, f"Expected 5 source parts, got {len(parts)}"
encoded = "".join(p.read_text(encoding="ascii").strip() for p in parts)
source = gzip.decompress(base64.b64decode(encoded, validate=True)).decode("utf-8")
tree = ast.parse(source)
nodes = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}

namespace = {
    "datetime": datetime,
    "timezone": timezone,
    "st": SimpleNamespace(session_state=SimpleNamespace()),
}
for name in ("risk_score", "risk_band", "load_demo_data"):
    exec(compile(ast.Module(body=[nodes[name]], type_ignores=[]), "app_source.py", "exec"), namespace)

risk_score = namespace["risk_score"]
risk_band = namespace["risk_band"]
assert risk_score(1, 1) == 1
assert risk_score(5, 5) == 25
assert risk_score(3, 4) == 12
assert [risk_band(x) for x in (4, 5, 9, 10, 16, 17, 25)] == [
    "Low", "Moderate", "Moderate", "High", "High", "Critical", "Critical"
]
namespace["load_demo_data"]()
state = namespace["st"].session_state
assert len(state.sources) == 3
assert "SWOT" in state.analyses and "PESTEL" in state.analyses
assert len(state.risk_register) == 7
bands = {}
for risk in state.risk_register:
    band = risk_band(risk_score(risk["Residual likelihood"], risk["Residual impact"]))
    bands[band] = bands.get(band, 0) + 1
assert bands == {"High": 4, "Critical": 1, "Moderate": 2}, bands
print("PASS: scoring, risk bands, demo sources, analyses and risk-register calibration.")
