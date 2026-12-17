"""Offline ATT&CK-labeled telemetry simulator; never executes scenario actions."""
import argparse,hashlib,json,re
from datetime import datetime,timedelta
from pathlib import Path
TECHNIQUES={"T1078":"Valid Accounts","T1087":"Account Discovery","T1059":"Command and Scripting Interpreter","T1110":"Brute Force"}
ALLOWED_EVENTS={"T1078":"auth_success","T1087":"directory_query_marker","T1059":"process_marker","T1110":"auth_failure_marker"}
ALLOWED_DETAIL={"account_class","source_zone","query_class","process_class","attempt_count"}
def generate(scenario):
    start=datetime.fromisoformat(scenario["start"])
    if start.tzinfo is None:raise ValueError("Timezone required")
    if not scenario["steps"]:raise ValueError("Empty scenario")
    seen=set();last=-1;events=[]
    for step in scenario["steps"]:
        if set(step)!={"id","offset_seconds","technique","host","event","details"}:raise ValueError("Unexpected step schema")
        if step["id"] in seen:raise ValueError("Duplicate ID")
        seen.add(step["id"])
        offset=step["offset_seconds"]
        if not isinstance(offset,int) or not 0<=offset<=86400 or offset<last:raise ValueError("Invalid offset")
        last=offset
        tech=step["technique"]
        if tech not in TECHNIQUES or ALLOWED_EVENTS[tech]!=step["event"]:raise ValueError("Unsupported technique/event pairing")
        if not re.fullmatch(r"[A-Za-z0-9-]+\.lab\.test",step["host"]):raise ValueError("Expected fictional lab host")
        details=step["details"]
        if not isinstance(details,dict) or not set(details)<=ALLOWED_DETAIL:raise ValueError("Unexpected event details")
        if any(not isinstance(v,(str,int)) for v in details.values()):raise ValueError("Scalar marker fields only")
        events.append({"exercise":scenario["exercise"],"step":step["id"],"timestamp":(start+timedelta(seconds=offset)).isoformat(),
                       "technique":tech,"host":step["host"],"event":step["event"],"details":details,"synthetic":True})
    return events
def write_evidence(scenario,out):
    events=generate(scenario);out.mkdir(parents=True,exist_ok=True)
    data="".join(json.dumps(e,sort_keys=True)+"\n" for e in events).encode()
    (out/"timeline.jsonl").write_bytes(data)
    manifest={"exercise":scenario["exercise"],"event_count":len(events),"timeline_sha256":hashlib.sha256(data).hexdigest(),
              "mode":"synthetic telemetry only","techniques":sorted({e["technique"] for e in events})}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    lines=["# Exercise evidence","","Synthetic telemetry. No adversary actions were executed.","",
           "| Step | ATT&CK label | Fictional asset | Observation |","|---|---|---|---|"]
    for e in events:
        lines.append(f"| {e['step']} | {e['technique']} — {TECHNIQUES[e['technique']]} | {e['host']} | {e['event']} |")
    lines += ["","## Evidence integrity",f"Timeline SHA-256: `{manifest['timeline_sha256']}`","",
              "## Detection objectives","Correlate the markers with equivalent telemetry in an authorized defensive lab. Verify coverage, alert routing and false-positive controls before claiming detection."]
    (out/"exercise-report.md").write_text("\n".join(lines)+"\n")
    return manifest
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("scenario",type=Path);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    print(json.dumps(write_evidence(json.loads(a.scenario.read_text()),a.out),indent=2))
if __name__=="__main__":main()
