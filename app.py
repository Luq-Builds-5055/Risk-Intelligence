"""Bootstrap loader for the compressed, readable application source bundle."""
from __future__ import annotations

import base64
import gzip
from pathlib import Path

BASE = Path(__file__).resolve().parent
parts = sorted(BASE.glob("app_source.part*.b64"))
if len(parts) != 5:
    raise RuntimeError(f"Expected 5 application source parts; found {len(parts)}.")

encoded = "".join(part.read_text(encoding="ascii").strip() for part in parts)
try:
    source = gzip.decompress(base64.b64decode(encoded, validate=True)).decode("utf-8")
except Exception as exc:
    raise RuntimeError("The application source bundle is incomplete or corrupted.") from exc

exec(compile(source, str(BASE / "app_source.py"), "exec"), globals())
