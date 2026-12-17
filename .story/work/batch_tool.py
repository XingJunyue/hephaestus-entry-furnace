import json, pathlib, subprocess, sys
ROOT = pathlib.Path.home()/"workspace/novels/赫菲斯托斯-万物词条熔炉"
# data: list of dicts n,title,event,hook,payoff,scene,next
def outlines(data):
    for d in data:
        p = ROOT/f"大纲/细纲_第{d['n']:03d}章.md"
        p.write_text(f"""## 细纲（第 {d['n']} 章）

### 第 {d['n']} 章：{d['title']}
- 核心事件：{d['event']}
- 字数目标：2200 字
- 属于哪段剧情：第二卷第三段金网布网（第201-280章）
- 目标情绪：现场冲突→具体兑现→强钩
- 主角目标/关键选择：布网照修缮安防名义登记，只登记不发作，赢付代价
- 章首钩子：实物/现场动作开场，压缩过渡
- 爽点规划：{d['payoff']}
- 赢法自问：赢靠准备、登记规矩、装备与信息差，代价照付；对手有立场有算盘。赢法读者挑不挑得出毛病——挑得出就改赢法。

#### 这章怎么走
- 起因：现场实物冲突进场，对方诉求有其立场
- 发展：实测/对账/夜巡推进，人物动作呈现动机
- 转折：对方合理算盘或隐患显形，主角认代价
- 高潮：{d['payoff']}
- 结尾：{d['hook']}

#### 情节细化
| # | 情节点 | 作用 |
|---|---|---|
| 1 | 现场开场 | 进场立冲突 |
| 2 | 实测推进 | 推进 |
| 3 | 算盘显形 | 转折 |
| 4 | 具体兑现 | 高潮 |
| 5 | 登记落格钩下章 | 强钩 |

#### 结尾设定和钩子
- 结尾设定：{d['hook']}

#### 可选：需要时再写
- 字数范围：2000-2500 字
- 这章不能说破：金网用途、收网休妻暴打（281-320）、雅典娜公开站队、熔炉来历、完整权柄拆解；词条上限半神碎片
""", encoding="utf-8")
    print("outlines", data[0]['n'], data[-1]['n'])

def track(d):
    data = {"story_time":"婚后山上立足，金网布网","scene":d['scene'],
      "delta":{"result":d['event'],
      "character_changes":[{"name":"赫菲斯托斯","change":d['event']}],
      "foreshadow_changes":[],
      "timeline_events":[{"action":"upsert","id":f"E{d['n']:03d}","story_time":"金网布网","objective_fact":d['event'],"reader_knowledge":"读者看着证据链逐格成型，只登记不发作","reveal_status":"部分揭示","reveal_chapter":d['n'],"characters":["赫菲斯托斯"]}],
      "constraints":[],"next_chapter_commitments":[d['next']],
      "retired_context_items":[],"retired_characters":[]},
      "snapshots":{"赫菲斯托斯":{"identity":"锻造神，利姆诺斯工坊主，婚后居奥林匹斯分院","location":d['scene'],"goal":"金网布网照修缮安防名义登记，守自治产能条文","state":d['event'],
      "abilities_resources":["万物词条熔炉","青铜蟹与夜巡傀儡","排期表登记册证据册","山上与海底材料渠道"],
      "relationships":["阿佛洛狄忒名义夫妻各守条文","雅典娜只讲道理不站队","达蒙军团对账人","克洛伊爱神殿经手人"],
      "knowledge":["痕迹逐格登记","因果偏离记忆衰减"],"open_threads":["金网布网","熔炉来历","残念累积"]}}}
    jf = ROOT/f".story/work/ch{d['n']}.json"
    jf.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/tracking_commit.js"),"draft","--project",str(ROOT),"--chapter",str(d['n'])],capture_output=True)
    subprocess.run([sys.executable,str(ROOT/".story/work/commit_ch.py"),str(d['n']),str(jf)],cwd=ROOT,capture_output=True)
    r = subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/storyctl.js"),"chapter","commit","--project",str(ROOT),"--chapter",str(d['n']),"--input",str(ROOT/f".story/work/第{d['n']:03d}章/tracking.json")],capture_output=True,text=True)
    print(d['n'], r.stdout[:80].replace("\n"," "), r.stderr[:80])
