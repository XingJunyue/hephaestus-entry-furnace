import json, pathlib, re, subprocess, sys, glob
ROOT=pathlib.Path('.')
summaries={
251:"节点加密二期实测顶回工时质疑，见证轮换到期",252:"见证轮换交接，克洛伊双签自保成通例",253:"阿佛洛狄忒亲临私产对册，体面条款添项落印",254:"亲卫夜行新规落册，铃号全程留痕",255:"三方时辰咬合，证据第十八格，夜宴窗口初现",
256:"宙斯恩宠席位照账还价，产能封顶照墙",257:"赫拉冷账照程序结清，完美继承人定价再压",258:"雅典娜查图指出见证缺口，付代价补齐",259:"阿瑞斯校场立战力，傀儡拦阻数据落册",260:"证据第十九格，夜宴见证窗口标上网图",
261:"退路文书终版三方封存，双向对等落明",262:"私产逐件点验，克洛伊双签留痕",263:"阿佛洛狄忒摊开算盘，照自己的账走",264:"安防四路联动演练，误报认赔改阈值",265:"见证人五席跨方锁定，三方就位",
266:"内廷突击查账顶回，重复报销划掉",267:"亲卫探外廊被双签拦下，达蒙约束留痕",268:"经手人变动顶回，克洛伊留任经手链不断",269:"赫尔墨斯传话，照婚姻条文回复落印",270:"证据第二十格成串，夜宴名单落定",
271:"束缚造物承重校准，内册留十级余量",272:"半神碎片只测不拆，残念轻触休整付代价",273:"军团大单交付验货，达蒙签字利润落账",274:"阿瑞斯亲试改型甲与傀儡，代差数据落册",275:"证据副本异地封存，网骨终检",
276:"庆典前夜照常巡线，见证暗中就位",277:"夜宴往来逐项留痕，照登记不发作",278:"熄灯时辰三方对齐，见证轮值落位",279:"阿瑞斯离营记录双签缺口显形",280:"两人走近外廊，门锁轻响细线绷紧",
281:"金网落下只困不伤，阿瑞斯挣网验承重",282:"三方见证到场，现场照程序封存",283:"日照与报数对时，证据链第一轮闭合",284:"阿佛洛狄忒体面陈述，退路文书呈上",285:"众神宙斯到场，公开对质开场",
286:"婚姻条文逐项念读对印",287:"登记册二十格对账，克洛伊认经手",288:"宙斯压体面私了被照账顶回",289:"雅典娜公开只讲道理，见证有效落定",290:"阿瑞斯挣网爆发，第一轮压制兑现",
291:"亲卫冲场傀儡只拦不伤，达蒙约束",292:"军团三册对账，阿瑞斯算盘显形",293:"赫拉冷话搅局照条文挡回",294:"私产保全当众落印，体面离场铺垫",295:"休妻文书呈上，印悬未落宙斯叫停",
296:"宙斯叫停明日结账，三方原样封存",297:"证据金网文书三重封存防翻案",298:"阿瑞斯约战登记，傀儡武装校准",299:"各神殿站位显形，定价权露头",300:"当众结账启封，阿瑞斯拔剑第二层网启动"}
def title(n):
    f=glob.glob(f'正文/第{n}章_*.md')[0]; return pathlib.Path(f).stem.split('_',1)[1]
def track(n):
    ev=summaries[n]; phase="金网布网深化" if n<=280 else "金网收网对质"
    data={"story_time":f"婚后山上立足，{phase}","scene":"奥林匹斯分院与工坊",
    "delta":{"result":ev,"character_changes":[{"name":"赫菲斯托斯","change":ev}],"foreshadow_changes":[],
    "timeline_events":[{"action":"upsert","id":f"E{n:03d}","story_time":phase,"objective_fact":ev,"reader_knowledge":"读者跟进金网局推进","reveal_status":"部分揭示","reveal_chapter":n,"characters":["赫菲斯托斯"]}],
    "constraints":[],"next_chapter_commitments":[f"第{n+1}章接续" if n<300 else "第301章休妻落印与暴打阿瑞斯收官段"],
    "retired_context_items":[],"retired_characters":[]},
    "snapshots":{"赫菲斯托斯":{"identity":"锻造神，利姆诺斯工坊主，婚后居奥林匹斯分院","location":"奥林匹斯分院与工坊","goal":"金网结清婚姻账，守自治产能条文","state":ev,
    "abilities_resources":["万物词条熔炉","青铜蟹与夜巡傀儡","排期表登记册证据册","金网造物"],
    "relationships":["阿佛洛狄忒名义夫妻","雅典娜只讲道理","达蒙军团对账人","克洛伊爱神殿经手人"],
    "knowledge":["证据二十格成串","因果偏离记忆衰减"],"open_threads":["金网收网结账","熔炉来历","残念累积"]}}}
    jf=ROOT/f".story/work/ch{n}.json"; jf.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/tracking_commit.js"),"draft","--project",".","--chapter",str(n)],capture_output=True)
    subprocess.run([sys.executable,".story/work/commit_ch.py",str(n),str(jf)],check=True,capture_output=True)
    r=subprocess.run(["node",str(pathlib.Path.home()/"workspace/custom-skills/story-long-write/scripts/storyctl.js"),"chapter","commit","--project",".","--chapter",str(n),"--input",f".story/work/第{n:03d}章/tracking.json"],capture_output=True,text=True)
    ok='"status":"ready"' in r.stdout or 'ready' in r.stdout
    print(n,title(n),'commit-ok' if ok else r.stdout[:200]+r.stderr[:200])
batch_lines={
255:"- 第251-255章：节点加密实测、见证轮换双签通例、阿佛洛狄忒私产对册、亲卫夜行新规、证据第十八格夜宴窗口初现",
260:"- 第256-260章：宙斯恩宠照账还价、赫拉冷账结清、雅典娜查图补缺口、阿瑞斯校场立战力、证据第十九格",
265:"- 第261-265章：退路文书终版三方封存、私产点验、阿佛洛狄忒照自己的账走、安防联动演练、见证名单锁定",
270:"- 第266-270章：内廷查账顶回、亲卫探路留痕、经手链保全、赫尔墨斯传话照条文回复、证据第二十格",
275:"- 第271-275章：束缚造物校准留余量、半神碎片只测不拆、军团大单交付、阿瑞斯亲试代差、证据副本异地封存",
280:"- 第276-280章：庆典前夜见证就位、夜宴往来留痕、熄灯时辰对齐、离营双签缺口、两人入网门锁轻响",
285:"- 第281-285章：金网落下只困不伤、三方见证封存、对时闭环、阿佛洛狄忒体面陈述、众神到场对质开场",
290:"- 第286-290章：条文逐项对印、登记册二十格对账、宙斯私了顶回、雅典娜公开只讲道理、阿瑞斯挣网第一轮压制",
295:"- 第291-295章：亲卫冲场只拦不伤、军团三册对账、赫拉冷话挡回、私产保全落印、休妻文书呈上宙斯叫停",
300:"- 第296-300章：宙斯叫停明日结账、三重封存防翻案、阿瑞斯约战校准、各神殿站位显形、当众结账引爆第二层网启动钩301"}
for end in range(255,301,5):
    for n in range(end-4,end+1): track(n)
    p=pathlib.Path('README.md'); t=p.read_text(encoding='utf-8')
    t=re.sub(r'正文已写到第 \d+ 章《[^》]+》',f'正文已写到第 {end} 章《{title(end)}》',t)
    if batch_lines[end] not in t:
        # insert after previous batch line or append near status lines
        t=t.rstrip('\n')+'\n'+batch_lines[end]+'\n'
    p.write_text(t,encoding='utf-8')
    r=subprocess.run([sys.executable,str(pathlib.Path.home()/"workspace/tools/novel-github-sync/sync.py"),".","XingJunyue/hephaestus-entry-furnace",f"第{end-4}至{end}章正文"],capture_output=True,text=True)
    print('SYNC',end-4,end,r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[:300])
