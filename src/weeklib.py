# -*- coding: utf-8 -*-
"""주차 페이지 공통 조각 (2주부터 씀). 1주(page_w01.py)와 같은 모양을 냅니다."""
import re
from build import esc, av, say, talk, icon, hb2_svg, fxcode, chimg, scimg
import data_common as C
import items as IT
import motion_data as MD

def level(L, fc, extra=None, week=None):
    n = L["n"]; band = " band" if n % 2 == 0 else ""; why = L["why"]
    P = [f'<section id="s{n}" class="level{band}"><div class="wrap stack">',
         f'<header class="lvh"><span class="lvn">{n}</span><div><h2>{esc(L["title"])}</h2><p class="tag">{esc(L["tag"])}</p></div></header>',
         f'<div class="dialog lvopen">{say("dr", "smile", esc(L["open"]))}</div>']
    if week:
        P.append(scimg(f"lv_w{week:02d}_s{n}", f"{week}주 {n}단계 {L['title']} — 연구소 식구 그림"))
    P.append(f'<p class="why1"><b>왜 이 방법인가</b> {why[0]}</p>')
    if L.get("words"):
        P.append(f'<div class="words"><p class="w-k">먼저 말로 쓴 식</p><p class="w-f">{L["words"]}</p></div>')
    if L.get("fx"):
        sub = f'<div class="fx sub">{L["fxsub"]}</div>' if L.get("fxsub") else ""
        P.append(f'<div class="fxbox"><p class="fx-k">같은 내용을 기호로 쓰면 — 기호는 오른쪽 조수 상자와 <a href="#plain">기호 사전</a>에서 하나씩 풉니다</p><div class="fx">{L["fx"]}</div>{sub}</div>')
    right = ""
    if L.get("ask"):
        pcs = "".join(f'<tr><td class="fxp">{a}</td><td>{esc(b)}</td></tr>' for a, b in L["pieces"])
        right = (f'<div class="ez-math"><h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>{say("haru", L.get("askmood", "shock"), esc(L["ask"]))}'
                 f'<p class="school">학교 수학으로 보면 — <b>{esc(L["school"])}</b></p><table class="tbl pcs"><tr><th>식 조각</th><th>읽는 법·뜻</th></tr>{pcs}</table>'
                 f'<p class="try-ref">숫자로 한 번 해 보기 — 위 「숫자로 한 번 해 보기」 상자와 과정 애니메이션을 보세요.</p></div>')
    more = (f'<div class="easy"><div class="ez-why"><h3>왜 이 방법을 쓰나</h3><p>{why[0]}</p><p>{why[1]}</p><p>{why[2]}</p><p class="ez">쉽게 말하면 — {why[3]}</p></div>{right}</div>'
            f'<div class="pair"><div><h3>일상으로 치면</h3><p>{esc(L["daily"])}</p></div><div><h3>현장에서는</h3><p>{esc(L["field"])}</p></div></div>'
            f'<p class="lim"><b>이 방법의 한계</b> {esc(L["limit"])}</p>')
    if L.get("tryit"):
        P.append(f'<div class="handcalc"><p class="try"><b>숫자로 한 번 해 보기</b> {L["tryit"]}</p>{MD.mini(week, n) if week else ""}{say("haru", "spark", esc(L["comment"]))}</div>')
    P.append(f'<div class="dialog lvtalk">{talk([(w, m, esc(t)) for w, m, t in L["talk"]])}</div>')
    if L.get("panel"):
        P.append(f'<div class="panel" data-exp="{L["panel"]}" aria-label="{n}단계 실험"><h3>실험 패널 — 직접 눌러 보기</h3></div>')
    ex = "".join(f"<li>{esc(x)}</li>" for x in L["explain"])
    P.append(f'<div class="explain"><h3>풀이</h3><ol>{ex}</ol></div>')
    P.append(f'<details class="more"><summary><span>📖 글로 자세히 읽기</span><small>왜 이 방법인가 · 조수가 묻는 수식 · 일상과 현장 · 한계</small></summary><div class="more-in">{more}</div></details>')
    if extra and L.get("extra") in extra:
        P.append(f'<details class="more"><summary><span>📌 더 알아보기</span><small>이 단계에 붙은 설명 상자</small></summary><div class="more-in">{extra[L["extra"]]}</div></details>')
    codes = L.get("codes", [])
    if codes:
        P.append(f'<details class="more code"><summary><span>💻 식 ↔ 코드 대응표 {len(codes)}개</span><small>노트북에서 실제로 돌린 코드와 출력 — 식 한 줄이 코드 몇 번째 줄인지</small></summary><div class="more-in">{"".join(fc(k) for k in codes)}</div></details>')
    q, opts, ans, exp, whys = L["check"]
    ob = "".join(f'<button type="button" class="opt"{" data-why=" + chr(34) + esc(w) + chr(34) if w else ""}>{esc(o)}</button>' for o, w in zip(opts, whys))
    P.append(f'<div class="quiz" data-ans="{ans}" data-ch="0"><h3>확인 질문 {n}</h3><p>{esc(q)}</p><div class="opts">{ob}</div><p class="qfb" hidden data-exp="{esc(exp)}"></p></div>')
    P.append("</div></section>")
    return "".join(P)

def hero(W):
    it = IT.week_item(W["week"])
    return f'''<header class="hero" id="hero"><div class="wrap two"><div>
<p class="kicker">{esc(C.META["series"])} · {W["week"]}주 · {esc(W["zone"])}</p>
<h1>{esc(W["h1"])}<br><small>{esc(W["h1sub"])}</small></h1>
<p class="lead">{W["lead"]}</p>
<p class="yearline"><b>이번 주 연표</b> {esc(W["yearline"])}</p>
<p class="note">이번 주에 다루는 것: {esc(W["covers"])}</p></div>
<div class="center">{hb2_svg(it, W.get("mood", "think"), "big", "하루봇 3: 하루의 얼굴이 나오는 모니터와 가슴의 판단 회로판. 이번 주 도구가 들어갈 자리가 깜빡입니다")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 도구 <b class="hb-cnt">0</b>/15 · 하루 신뢰 <span class="panicbar"><i style="width:0%"></i></span><b class="hb-panic">0%</b></p></div></div>{chimg(f"ch_w{W['week']:02d}", W["h1"] + " — 연구소 식구 그림")}</header>'''

def quick(W):
    return f'''<section id="quick"><div class="wrap"><div class="quick"><h3>빠른 길 · 전체 길</h3>
<ol><li><b>빠른 길</b> — {W["quick"]}</li>
<li><b>전체 길</b> — 1~{len(W["levels"])}단계를 차례로 읽고, 노트북 <a href="{W["nb"]}">{W["nb"].split("/")[-1]}</a>를 Colab에서 실행</li>
<li><b>강의하시는 분</b> — <a href="lecture_kit.html?w={W["week"]}">강의 슬라이드 지침서</a>에서 강의 시간을 고르면 이번 주를 슬라이드로 옮기는 지침서를 받을 수 있습니다</li></ol></div></div></section>'''

def plain(W):
    return f'''<section id="plain" class="band"><div class="wrap">
<h2>처음 오신 분께 — 이번 주를 3줄로</h2>
<ol class="three"><li><b>무엇을</b> {W["three"][0]}</li><li><b>왜 중요한가</b> {W["three"][1]}</li><li><b>업무에서는</b> {W["three"][2]}</li></ol>
<p class="nocode">코드와 수식을 몰라도 됩니다. 단계마다 '말로 쓴 식'을 먼저 보여 주고, 기호는 조수가 대신 물어봅니다. 코드는 식 옆에 한 줄씩 짝지어 두었으니, 궁금할 때만 보세요.</p>
<details class="abbr"><summary>영어 약어 풀이</summary><dl>{"".join(f"<dt>{a}</dt><dd>{esc(b)} — {esc(c)}</dd>" for a, b, c in W["abbr"])}</dl></details>
<details class="abbr syms"><summary>기호 사전 — 이번 주에 나오는 기호 {len(W["syms"])}개</summary><table class="tbl symt"><tr><th>기호</th><th>읽는 법</th><th>뜻</th><th>처음 나오는 곳</th></tr>
{"".join(f'<tr><td class="fxp">{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td><a href="#s{d}">{d}단계</a></td></tr>' for a, b, c, d in W["syms"])}</table></details></div></section>'''

def story(W):
    return f'''<section id="story" class="band"><div class="wrap"><h2>{esc(W["story_title"])}</h2><div class="dialog">{talk(W["story"])}</div>
<p class="note">{W.get("story_note", "")}</p></div></section>'''

def cast():
    li = "".join(f'<li>{av(k, "smile")}<div><b>{esc(C.CAST[k][0])}</b><span>{esc(C.CAST[k][1])}</span></div></li>' for k in C.CAST_ORDER)
    return f'<section id="cast"><div class="wrap"><h2>등장인물</h2><ul class="cast">{li}</ul></div></section>'

def mapsec(W):
    steps = "".join(f'<a href="#s{L["n"]}" class="mapi"><span class="lvn" style="width:30px;height:30px;font-size:.9rem">{L["n"]}</span><span>{esc(L["title"])}</span></a>' for L in W["levels"])
    return f'''<section id="map" class="band"><div class="wrap"><h2>이번 주 지도 — {len(W["levels"])}단계</h2><div class="mapcol"><div class="mapl">{steps}</div></div>
<p class="note">{W["chain"]}</p></div></section>'''

def duel(W):
    """담판 — 초파리(단순) 대 주판봇(복잡). 숫자는 노트북 실행값, 기준선 줄은 늘 함께."""
    D = W.get("duel")
    if not D: return ""
    head = "".join(f"<th>{h}</th>" for h in D["head"])
    rows = "".join(f'<tr class="{r[0]}">{"".join(f"<td>{c}</td>" for c in r[1:])}</tr>' for r in D["rows"])
    win = {"fly": "초파리 연구원 승", "aba": "주판봇 승", "draw": "무승부"}[D["win"]]
    return f'''<section id="duel" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:20px">
<h2>이번 주 담판 — {esc(D["title"])}</h2>
<div class="duel"><div class="dside fly">{say("fly", "think", esc(D["fly"]))}</div><div class="dvs">VS</div><div class="dside aba">{say("aba", "proud", esc(D["aba"]))}</div></div>
<div class="scroll"><table class="tbl duelt"><tr>{head}</tr>{rows}</table></div>
<p class="note">{D["note"]}</p>
<div class="verdict-box"><p class="dwin {D["win"]}">판정 · {win}</p>{say("dr", "think", esc(D["judge"]))}</div></div></section>'''

def mission(W):
    M = W["mission"]
    rows = "".join(f"<tr>{''.join(f'<td>{c}</td>' for c in r)}</tr>" for r in M["rows"])
    head = "".join(f"<th>{h}</th>" for h in M["head"])
    return f'''<section id="mission"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px">
<h2>출근 미션 — {esc(M["title"])}</h2>
<div class="mission"><h3>의뢰서 · {esc(C.CAST[M["who"]][0])}</h3>{say(M["who"], "think", esc(M["ask"]))}
<p>{M["intro"]}</p><div class="scroll"><table class="tbl"><tr>{head}</tr>{rows}</table></div>
{talk(M["talk"])}</div></div></section>'''

def aichk(W):
    A = W["ai"]
    return f'''<section id="ai" class="band"><div class="wrap"><div class="aichk"><h3>AI 판단 코너 — 이 보고서, 그대로 믿어도 될까?</h3>
<p class="ai-say"><span class="ai-tag">AI</span> "{esc(A["claim"])}"</p><p class="ai-q"><b>확인 질문</b> {esc(A["q"])}</p>
<details><summary>확인 결과 보기</summary><p>{A["a"]}</p></details></div></div></section>'''

def like(W):
    L = W["like"]
    return f'''<section id="like"><div class="wrap"><h2>닮은 점 · 다른 점 — {esc(L["title"])}</h2>
<div class="like"><div class="same"><h4>닮은 점</h4><p>{esc(L["same"])}</p></div><div class="diff"><h4>다른 점</h4><p>{esc(L["diff"])}</p></div></div>
<div class="dialog" style="margin-top:18px">{talk(L["talk"])}</div></div></section>'''

def quiz(W):
    Q = W["quiz"]; n = IT.week_item(W["week"]); it = IT.ITEMS[n]
    ob = "".join(f'<button type="button" class="opt"{" data-why=" + chr(34) + esc(w) + chr(34) if w else ""}>{esc(o)}</button>' for o, w in Q["opts"])
    zone = it[4]
    return f'''<section id="quiz" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px"><h2>확인 퀴즈 — 맞히면 판단 도구 장착</h2>
<div class="quiz" data-ans="{Q["ans"]}" data-ch="{n}"><h3>{W["week"]}주 퀴즈</h3><p>{esc(Q["q"])}</p><div class="opts">{ob}</div><p class="qfb" hidden data-exp="{esc(Q["exp"])}"></p></div>
<div class="itemcard" data-item="{n}"><div class="ic-spr">{icon(n, "big")}</div><div class="ic-txt"><p class="ic-k">{W["week"]}주 판단 도구 · {zone}</p><p class="ic-n">{esc(it[1])}</p>
<p class="ic-e">끼우면 <b>{esc(it[2])}</b> 도구가 판단 회로판에 들어갑니다. 퀴즈를 맞히면 자동으로 끼워져요.</p></div><button type="button" class="btn equip" data-item="{n}">장착하기 ▶</button></div></div></section>'''

def summary(W):
    rows = "".join(f'<tr><td>{a}</td><td class="fxs">{b}</td><td>{esc(c)}</td></tr>' for a, b, c in W["summary"])
    return f'<section id="summary"><div class="wrap"><h2>정리 — 이번 주의 식</h2><div class="scroll"><table class="tbl sum"><tr><th>단계</th><th>식</th><th>한 줄</th></tr>{rows}</table></div></div></section>'

def outro(W):
    return f'''<section id="outro" class="band"><div class="wrap"><h2>아웃트로</h2><div class="dialog">{talk(W["outro"])}</div>
<p class="next">{W["next_html"]}</p></div></section>'''

def refs(W):
    li = "".join(f"<li>{r}</li>" for r in W["refs"])
    return f'<section id="refs"><div class="wrap"><h2>참고 문헌 · 더 읽기</h2><ol class="refs">{li}</ol></div></section>'

def body(W, fc, extra=None):
    return (hero(W) + MD.section(W["week"]) + quick(W) + plain(W) + story(W) + cast() + mapsec(W)
            + "".join(level(L, fc, extra, W["week"]) for L in W["levels"])
            + duel(W) + mission(W) + aichk(W) + like(W) + quiz(W) + summary(W) + outro(W) + refs(W))

# ---------- 지침서 데이터 ----------
def _t(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(s)).replace("&lt;", "<").replace("&gt;", ">")).strip()
def lecture_data(W, cells, demo, weight):
    CELL = {c[0]: c for c in cells}
    steps = []
    for L in W["levels"]:
        q, opts, ans, exp, _ = L["check"]
        steps.append(dict(n=L["n"], title=L["title"], tag=L["tag"], open=_t(L["open"]), words=_t(L.get("words", "")),
                          fx=_t(L.get("fx", "")) + ((" / " + _t(L["fxsub"])) if L.get("fxsub") else ""),
                          why=_t(L["why"][2]), analogy=_t(L["why"][3]), tryit=_t(L.get("tryit", "")), field=_t(L["field"]),
                          talk=[[C.CAST[w][0], _t(t)] for w, m, t in L["talk"]], demo=demo.get(L.get("panel"), ""),
                          codes=[CELL[k][1] for k in L.get("codes", [])], maps=[[f, m] for k in L.get("codes", []) for f, _, m in CELL[k][3]],
                          explain=[_t(x) for x in L["explain"]], limit=_t(L["limit"]), check=dict(q=q, opts=opts, ans=ans, exp=exp),
                          w=weight.get(L["n"], 1.0), anchor=f"s{L['n']}"))
    Q = W["quiz"]; M = W["mission"]
    return dict(week=W["week"], file=W["file"], notebook=W["nb"], zone=W["zone"], title=W["h1"] + " — " + W["h1sub"].split(" — ")[0],
                item=(IT.ITEMS[IT.week_item(W["week"])][1] if IT.week_item(W["week"]) else W.get("item_name", "시험")), three=[_t(x) for x in W["three"]],
                story=" ".join(_t(t) for _, _, t in W["story"][:4]), timeline=W["yearline"],
                cells=[[c[1], len(c[3])] for c in cells], mission=_t(M["ask"]) + " / " + _t(M["intro"]),
                ai=_t(W["ai"]["claim"]) + " → " + _t(W["ai"]["a"]), like=[W["like"]["same"], W["like"]["diff"]],
                quiz=dict(q=Q["q"], opts=[o for o, _ in Q["opts"]], ans=Q["ans"]), next=_t(W["next_q"]), steps=steps)
