"""Rebuild data.json from an ArtifactData export of the "programs" collection.

Usage: python3 -I scripts/export_to_data.py EXPORT_DIR/programs [EXPORT_DIR/runs] [EXPORT_DIR/tasks]
Publishes every field the page shows, including notes, picks and statuses.
(Edward chose to publish his own notes; publicNote is used only when a program has no note.)
"""
import glob, json, os, sys

def load(folder):
    out = []
    for f in sorted(glob.glob(os.path.join(folder, "*.json"))):
        j = json.load(open(f))
        d = j.get("data", j)
        d["id"] = j.get("id", os.path.basename(f)[:-5])
        out.append(d)
    return out

progs = [{"id": d["id"], "name": d.get("name", ""), "org": d.get("org", ""), "url": d.get("url", ""),
          "cost": d.get("cost", ""), "cat": d.get("cat", ""), "status": d.get("status", ""), "pick": bool(d.get("pick")),
          "note": d.get("note") or d.get("publicNote", ""), "checked": d.get("checked", ""),
          "dates": d.get("dates", []), "ledger": d.get("ledger", [])} for d in load(sys.argv[1])]
runs = load(sys.argv[2]) if len(sys.argv) > 2 and os.path.isdir(sys.argv[2]) else []
tasks = load(sys.argv[3]) if len(sys.argv) > 3 and os.path.isdir(sys.argv[3]) else []
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump({"programs": progs, "runs": runs, "tasks": tasks}, open(os.path.join(root, "data.json"), "w"), indent=1, ensure_ascii=False)
print(len(progs), "programs,", len(runs), "runs,", len(tasks), "tasks")
