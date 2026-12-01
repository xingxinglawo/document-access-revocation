"""Implement a deny-by-default decision function for a self-authored document model."""
from datetime import date

ACTIONS={"reader":{"view"},"editor":{"view","edit"}}
ACTIVITIES={"view","edit"}

def evaluate(data):
    people=data["people"]
    records=data["documents"]
    transfers=data["grants"]
    result=[]
    for check in data["cases"]:
        person=people.get(check["person"])
        doc=records.get(check["document"])
        action=check["action"]
        day=date.fromisoformat(check["date"])
        matched=None
        reason="no_matching_grant"
        if not person or not doc or not person["active"]:
            reason="inactive_or_unknown"
        elif person["group"]!=doc["group"]:
            reason="group_mismatch"
        elif action not in ACTIVITIES:
            reason="unknown_action"
        else:
            for grant in transfers:
                if grant["person"]!=check["person"] or grant["document"]!=check["document"]:
                    continue
                valid=day<date.fromisoformat(grant["expires"]) and not grant["revoked"]
                if valid and action in ACTIONS.get(grant["role"],set()):
                    matched=grant["id"]
                    reason="explicit_grant"
                    break
        result.append({"id":check["id"],"allowed":matched is not None,"reason":reason,"grant":matched})
    return result

if __name__=="__main__":
    import argparse
    import json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample",nargs="?",type=Path,default=Path(__file__).with_name("样例数据.json"))
    data=json.loads(parser.parse_args().sample.read_text(encoding="utf-8"))
    print(json.dumps(evaluate(data),ensure_ascii=False,indent=2))
