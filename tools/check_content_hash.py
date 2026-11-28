"""Offline hash experiment on a temporary dataset copy; course sets stay unchanged."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import run_eval

original = ROOT / "sets" / "l03.jsonl"
before = hashlib.sha256(original.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as folder:
    copied = Path(folder) / "sets"
    shutil.copytree(ROOT / "sets", copied)
    run_eval.SETS_DIR = copied
    path = copied / "l03.jsonl"
    raw = path.read_bytes()
    def content_hash():
        return run_eval.load_cases(["l03"], "daily", set())[1]
    baseline = content_hash()
    added_case = next(iter(run_eval._raw_cases("l03").values())).copy()
    added_case["id"] = "HASH-TEMP-ONLY"
    text = raw.decode("utf-8").rstrip() + "\n" + json.dumps(added_case, ensure_ascii=False) + "\n"
    path.write_bytes(text.encode("utf-8"))
    added = content_hash()
    path.write_bytes(text.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8"))
    crlf = content_hash()
    path.write_bytes(raw)
    restored = content_hash()
assert baseline != added and added == crlf and baseline == restored
assert hashlib.sha256(original.read_bytes()).hexdigest() == before
result = {"baseline": baseline, "added_case": added, "crlf": crlf,
          "restored": restored, "source_sha256": before, "source_unchanged": True,
          "method": "temporary copy; original course dataset never modified"}
(ROOT / "reports" / "step2-hash-check.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
