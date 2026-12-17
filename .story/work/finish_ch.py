import json,pathlib,subprocess,sys
n=int(sys.argv[1]); title=sys.argv[2]; result=sys.argv[3]; nxt=sys.argv[4]
data={"story_time":"登岛一月余","scene":"利姆诺斯工坊",
"delta":{"result":result,"character_changes":[{"name":"赫菲斯托斯","change":result[:40]}],
"foreshadow_changes":[],
"timeline_events":[{"action":"upsert","id":f"E{n:03d}","story_time":"登岛一月余","objective_fact":result[:60],"reader_knowledge":"读者跟进工坊局面","reveal_status":"部分揭示","reveal_chapter":n,"characters":["赫菲斯托斯"]}],
"constraints":[],"next_chapter_commitments":[nxt],"retired_context_items":[],"retired_characters":[]},
"snapshots":{"赫菲斯托斯":{"identity":"锻造神，九岁，利姆诺斯工坊主","location":"利姆诺斯工坊","goal":"扩产立足，逼退试探","state":result[:50],
"abilities_resources":["万物词条熔炉","两只青铜蟹","海底材料渠道"],"relationships":["学徒分组"],"knowledge":["山上盯梢"],"open_threads":["神使再访","熔炉来历","残念累积"]}}}
pathlib.Path(f".story/work/ch{n}.json").write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/tracking_commit.js"),"draft","--project",".","--chapter",str(n)],capture_output=True)
subprocess.run(["python3",".story/work/commit_ch.py",str(n),f".story/work/ch{n}.json"],check=True)
r=subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/storyctl.js"),"chapter","commit","--project",".","--chapter",str(n),"--input",f".story/work/第{n:03d}章/tracking.json"],capture_output=True,text=True)
print(r.stdout[:300],r.stderr[:200])
