import json,pathlib,re,subprocess,sys
ROOT=pathlib.Path('.')
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True); return r
for n in range(601,651):
    f=list((ROOT/'正文').glob(f'第{n}章_*.md'))[0]
    title=f.stem.split('_',1)[1]
    out=(ROOT/f'大纲/细纲_第{n}章.md').read_text(encoding='utf-8')
    m=re.search(r'核心事件：(.+)',out); core=m.group(1).strip() if m else title
    result=f"第{n}章《{title}》{core}"[:300]
    data={"story_time":"第三卷收卷与第四卷机械神国开局","scene":core[:80],
    "delta":{"result":result,"character_changes":[{"name":"赫菲斯托斯","change":core[:120]}],
    "foreshadow_changes":[],"timeline_events":[{"action":"upsert","id":f"E{n}","story_time":"第三卷收卷与第四卷机械神国开局","objective_fact":result,"reader_knowledge":"读者跟进双锁探查、守门、工业网定型与机械神国立项","reveal_status":"部分揭示","reveal_chapter":n,"characters":["赫菲斯托斯"]}],
    "constraints":[],"next_chapter_commitments":[f"接第{n+1}章推进守门、工业网与机械神国布局。"],
    "retired_context_items":[],"retired_characters":[]},
    "snapshots":{"赫菲斯托斯":{"identity":"锻造神，利姆诺斯工坊主，工业网定价规矩立者","location":core[:60],"goal":"推进神代工业，守定价规矩与工匠自治，锁链因果改道只探不硬救","state":core[:120],"abilities_resources":["万物词条熔炉","傀儡军团","六城工业网","污染压制法"],"relationships":["雅典娜并肩同行立场松动","忒提斯恩情账第一页","赫拉母子冷账"],"knowledge":["余烬与锁链敲击同律","旧战场双锁封存","前世记忆持续衰减"],"open_threads":["熔炉来历","普罗米修斯锁链","忒提斯铠甲","残念污染","提坦余烬"]}}}
    (ROOT/f'.story/work/ch{n}.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    run(['node',str(pathlib.Path.home()/'workspace/custom-skills/story-long-write/scripts/tracking_commit.js'),'draft','--project','.','--chapter',str(n)])
    r=run(['python3','.story/work/commit_ch.py',str(n),f'.story/work/ch{n}.json'])
    r=run(['node',str(pathlib.Path.home()/'workspace/custom-skills/story-long-write/scripts/storyctl.js'),'chapter','commit','--project','.','--chapter',str(n),'--input',f'.story/work/第{n:03d}章/tracking.json'])
    ok='tracking_committed":true' in r.stdout.replace(' ','') or 'tracking_committed": true' in r.stdout
    print(n,title,'OK' if ok else 'FAIL '+r.stdout[-300:]+r.stderr[-200:])
    if not ok: sys.exit(1)
