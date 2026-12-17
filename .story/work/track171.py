import json,pathlib,subprocess,sys
root=pathlib.Path.home()/"workspace/novels/赫菲斯托斯-万物词条熔炉"
items={176:("空白格第二例编号入册克洛伊补旁注自保","第177章产能三成再谈判"),177:("产能三成再谈判照工时账顶回加急照价","第178章赫拉程序施压"),178:("赫拉完美继承人程序施压照册顶回","第179章雅典娜条文评估"),179:("雅典娜条文评估只讲道理缺口照改","第180章扩产节点与证据合册"),180:("扩产节点兑现证据册合册盘点新线头浮现","第181章新订单与新痕迹")}
for n in [int(x) for x in sys.argv[1:]]:
    result,nxt=items[n]
    data={"story_time":"婚后山上立足","scene":"奥林匹斯","delta":{"result":result,"character_changes":[{"name":"赫菲斯托斯","change":result}],"foreshadow_changes":[],"timeline_events":[{"action":"upsert","id":f"E{n}","story_time":"第二卷金网","objective_fact":result,"reader_knowledge":"读者跟进婚姻账与山上立足局面","reveal_status":"部分揭示","reveal_chapter":n,"characters":["赫菲斯托斯"]}],"constraints":[],"next_chapter_commitments":[nxt],"retired_context_items":[],"retired_characters":[]},"snapshots":{"赫菲斯托斯":{"identity":"锻造神，利姆诺斯工坊主，婚后居奥林匹斯分院","location":"奥林匹斯","goal":"守自治产能条文，婚姻账照账本走，山上立足","state":result,"abilities_resources":["万物词条熔炉","青铜蟹","排期表与登记册","旧坊扩产","半神权柄碎片封存","双人签到与警铃编号","证据副本异地封存"],"relationships":["阿佛洛狄忒名义夫妻对等登记","阿瑞斯军需对账","雅典娜只讲道理","达蒙军团对账人"],"knowledge":["产能三成封顶","通传留痕","熔炉来历未明"],"open_threads":["金网证据链","熔炉来历","残念累积","买图纸仆从影子"]}}}
    (root/f".story/work/ch{n}.json").write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
    subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/tracking_commit.js"),"draft","--project",".","--chapter",str(n)],cwd=root,capture_output=True)
    subprocess.run(["python3",".story/work/commit_ch.py",str(n),f".story/work/ch{n}.json"],cwd=root,check=True)
    r=subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/storyctl.js"),"chapter","commit","--project",".","--chapter",str(n),"--input",f".story/work/第{n:03d}章/tracking.json"],cwd=root,capture_output=True,text=True)
    print(n,r.stdout[:200],r.stderr[:200])
