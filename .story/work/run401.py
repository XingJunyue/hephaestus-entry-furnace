import json, pathlib, subprocess, sys
sys.path.insert(0, '.story/work')
from gen401 import CH, chapter_text, visible
ROOT = pathlib.Path('.')
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[-600:], r.stderr[-300:])
    return r
start, end = int(sys.argv[1]), int(sys.argv[2])
for n in range(start, end+1):
    title, place, obj, conflict, payoff, cost, hook = CH[n-401]
    outline = f"""## 细纲（第 {n} 章）

### 第 {n} 章：{title}
- 核心事件：{conflict}；{payoff}
- 字数目标：2200 字（2000-2500可见字）
- 属于哪段剧情：第三卷第二段城邦扩散
- 目标情绪：现场冲突→盘算应对→验货/对账落地→章末强钩
- 主角目标/关键选择：靠准备、账本与规矩赢，代价摆明
- 章首钩子：{place}，{obj}
- 爽点规划：{payoff}
- 赢法自问：赢法靠数据、登记与准备，对手有立场有算盘，读者挑得出毛病吗？挑得出就改。

#### 这章怎么走
- 场景轮换至{place}，人物盘算与口语对话推进。冲突：{conflict}。爽点：{payoff}。代价：{cost}。钩：{hook}。

#### 结尾设定和钩子
- 结尾设定：强钩接下一章
- 这章不能说破：熔炉来历、完整主神权柄拆解、与宙斯决战；词条不跳档，完整低阶天赋为上限；雅典娜只并肩同行不落点，赫拉非扁平反派；余烬只埋不爆；无「不是……是……」句式，无否定排比
"""
    (ROOT/f"大纲/细纲_第{n:03d}章.md").write_text(outline, encoding='utf-8')
    text = chapter_text(n, CH[n-401])
    (ROOT/f"正文/第{n:03d}章_{title}.md").write_text(text, encoding='utf-8')
    print(n, title, visible(text))
    r = run(['node', str(pathlib.Path.home()/'workspace/custom-skills/story-long-write/scripts/storyctl.js'),
             'chapter','check','--project','.','--chapter',str(n),'--fix-punctuation','--plain'])
    data = {
      "story_time": "第三卷神代工业城邦扩散", "scene": place,
      "delta": {"result": f"第{n}章《{title}》{payoff}",
        "character_changes": [{"name":"赫菲斯托斯","change":payoff}],
        "foreshadow_changes": [],
        "timeline_events": [{"action":"upsert","id":f"E{n:03d}","story_time":"第三卷神代工业城邦扩散",
          "objective_fact": f"第{n}章《{title}》{payoff}","reader_knowledge":"读者跟进工业网与锁链账局面",
          "reveal_status":"部分揭示","reveal_chapter":n,"characters":["赫菲斯托斯"]}],
        "constraints": [], "next_chapter_commitments": [hook],
        "retired_context_items": [], "retired_characters": []},
      "snapshots": {"赫菲斯托斯": {"identity":"锻造神，利姆诺斯工坊主，工业网定价规矩立者","location":place,
        "goal":"推进神代工业，守定价规矩与工匠自治，锁链因果改道只探不硬救","state":payoff,
        "abilities_resources":["万物词条熔炉","青铜蟹傀儡","工业网五册","压制法成册"],
        "relationships":["雅典娜并肩同行立场松动","忒提斯恩情账第一页","赫拉母子冷账"],
        "knowledge":["敲击声与鹰食时辰同源","余烬证据链指向旧战场","前世记忆持续衰减"],
        "open_threads":["熔炉来历","普罗米修斯锁链","忒提斯铠甲","残念污染"]}}}
    (ROOT/f".story/work/ch{n}.json").write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    run(['node', str(pathlib.Path.home()/'workspace/custom-skills/story-long-write/scripts/tracking_commit.js'),
         'draft','--project','.','--chapter',str(n)])
    run(['python3','.story/work/commit_ch.py',str(n),f'.story/work/ch{n}.json'])
    r = run(['node', str(pathlib.Path.home()/'workspace/custom-skills/story-long-write/scripts/storyctl.js'),
             'chapter','commit','--project','.','--chapter',str(n),'--input',f'.story/work/第{n:03d}章/tracking.json'])
    if 'tracking_committed":true' not in r.stdout.replace(' ',''):
        print('COMMIT FAIL', n); sys.exit(1)
