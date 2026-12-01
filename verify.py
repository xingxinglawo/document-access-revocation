import json
from pathlib import Path
from main import evaluate

sample=json.loads(Path(__file__).with_name("样例数据.json").read_text(encoding="utf-8"))

result=evaluate(sample)
assert [row["allowed"] for row in result]==[True,False,False,False,False,False]
assert result[0]["grant"]=="R1"
assert [row["reason"] for row in result]==["explicit_grant","no_matching_grant","no_matching_grant","group_mismatch","inactive_or_unknown","unknown_action"]
updated={**sample,"cases":[{**sample["cases"][2],"date":"2026-11-29"}]}
assert evaluate(updated)[0]["grant"]=="R3"
print("PASS: explicit permission, revoke, expiry boundary, foreign group, inactive and unknown action")
