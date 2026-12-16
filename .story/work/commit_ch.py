import json, pathlib, sys
n = int(sys.argv[1]); data = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
p = pathlib.Path(f".story/work/第{n:03d}章/tracking.json")
d = json.loads(p.read_text(encoding="utf-8"))
d["delta"] = data["delta"]
d["context"]["position"]["story_time"] = data["story_time"]
d["context"]["position"]["scene"] = data["scene"]
if "active" in data: d["context"]["active_character_names"] = data["active"]
d["character_snapshots"] = data["snapshots"]
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("filled", n)
