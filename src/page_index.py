# -*- coding: utf-8 -*-
"""처음 화면 — 프롤로그, 식구, 판단 회로판, 4부 지도, 담판 전적, 15주 지도, 교재 장 대응, 잇는 질문, 보는 법."""
from build import esc, av, say, talk, icon, hb2_svg, page, chimg
import data_common as C
import items as IT
import duels as DU

META = dict(title="하루봇 3 · 판단 편 — 15주 머신러닝 기본서",
            desc="하루봇 2는 똑똑하지만 작은 컴퓨터에 안 들어가고 이유를 말하지 못한다. 작은 데이터로도 돌고 이유를 말하는 판단 회로를 15주 동안 하나씩 끼우며 배우는 머신러닝 기본서. 식과 코드를 한 줄씩 맞대고, 물고기 데이터로 직접 실행합니다.",
            foot="데이터: Fish Market(물고기 7종 159마리), scikit-learn 손글씨 숫자(8×8, 1,797장), 그 밖의 데이터는 각 주차 페이지에 밝힙니다. 모든 글·그림·예제·코드는 이 시리즈를 위해 새로 썼습니다.")

PROLOGUE = [
 ("x1", "think", "하루봇 2는 정말 똑똑해요. 그런데… 우리 선별대 옆 작은 컴퓨터에는 안 들어가요. 그리고 왜 이 물고기를 도미라고 했는지 물으면 <b>대답을 못 해요.</b>"),
 ("haru", "think", "하루봇 2의 동의 조건 넷째가 '사람이 기준'이었죠. 이유를 못 대면 제가 기준을 잡을 수가 없어요."),
 ("fly", "proud", "그럼 큰 두뇌 말고 <b>판단 회로</b>를 끼우자. 이웃에게 묻기, 선 긋기, 질문 나무… 작고, 이유를 말할 수 있는 것부터."),
 ("aba", "proud", "삐빅! 작은 것만으로는 부족해! 커널, 앙상블, 신경망까지 <b>정교하게</b> 끼워야 정확하지!"),
 ("fly", "doubt", "좋아. 그럼 매주 같은 문제에 둘이 하나씩 걸자. <b>담판</b>이야. 숫자로 이긴 쪽 말을 듣기."),
 ("dr", "spark", "흥미롭군. 베이즈, 최대우도, 최대 마진… 고전 이론을 하나씩 다시 세우는 셈이다. 판정은 내가 숫자로 하지."),
 ("haru", "smile", "이번엔 저도 패닉 대신 <b>판정관</b>이에요. 도구를 하나 끼울 때마다 제가 직접 확인하고 신뢰 게이지를 올릴게요."),
 ("sia", "spark", "그럼 저는 '시아판 하루봇 3'! 이번엔 계산 실수 안 할 거예요."),
 ("moa", "smile", "저는 '모아판 하루봇 3'요. 중간·기말 때 또 겨뤄요."),
 ("x2", "think", "금융 쪽도 이유를 말하는 모델이 필요해요. 대출을 거절하면 고객에게 설명해야 하거든요."),
 ("x3", "smile", "우리 고객센터도요. 그리고… 이번엔 셋째 하루가 생기는 거죠? 얼굴 있는 NPC가 셋이나…!"),
]

BRIDGE = [
 ("1 → 2", "손으로 쓴 규칙은 새 물고기에서 깨진다. 데이터로 경계를 배우려면 확률로? 이웃에게?"),
 ("2 → 3", "종 이름 말고 무게 같은 값을 맞히려면? 그리고 그 선을 확률로 바꾸면?"),
 ("3 → 4", "정답(종 이름)이 없는 새 물고기가 들어오면?"),
 ("4 → 5", "측정값이 많아질수록 거리와 무리가 흐려진다. 무엇을 볼지 줄이려면?"),
 ("5 → 6", "한 모델의 판단이 데이터를 조금만 바꿔도 흔들린다. 여럿을 모으면?"),
 ("6 → 7", "모을 거라면 무엇을? 이유를 말하는 질문 나무를 숲으로."),
 ("7 → 8", "숲은 크고, 경계 근처가 불안하다. 두 무리 사이에 가장 넓은 길을 내면?"),
 ("8 → 중간", "중간 보스: 1~8주 도구로 첫 현장 의뢰를 처리할 수 있는가."),
 ("중간 → 9", "커널은 사람이 고른다. 경계 자체를 배우게 할 수는 없을까?"),
 ("9 → 10", "신경망은 가중치를 어떻게 고치나? 틀린 만큼 거꾸로."),
 ("10 → 11", "깊게 쌓으면 배움이 멈추고, 사진이 조금 움직이면 틀린다."),
 ("11 → 12", "사진이 아니라 순서가 있는 자료라면?"),
 ("12 → 13", "현장의 사진에서 무엇이 어디에 있는지까지 찾으려면?"),
 ("13 → 14", "사진 말고 고객의 글이라면? 근거를 찾아 답하려면?"),
 ("14 → 15", "정답도 데이터도 없이, 해 보며 배워야 하는 일이라면?"),
 ("15 → 기말", "최종 보스: 하루봇 3을 혼자 현장에 투입해도 되는가."),
]

BOOK = [("1장 머신러닝 소개", "1주"), ("2장 데이터 표현: 벡터와 행렬", "1주(30초 복습)"), ("3장 데이터 분포: 확률과 통계", "1주·2주(30초 복습)"),
        ("4장 지도학습: 분류", "2주"), ("5장 지도학습: 회귀", "3주"), ("6장 비지도학습: 군집화", "4주"), ("7장 데이터 표현: 특징추출", "5주"),
        ("8장 앙상블 학습", "6주"), ("9장 결정 트리와 랜덤 포레스트", "7주"), ("10장 SVM과 커널법", "8주"), ("11장 신경망", "9·10주"),
        ("12장 딥러닝", "11·12주"), ("13장 딥러닝 응용", "13·14주"), ("14장 강화학습", "15주")]

def build():
    cast = "".join(f'<li>{av(k, "smile")}<div><b>{esc(C.CAST[k][0])}</b><span>{esc(C.CAST[k][1])}</span></div></li>' for k in C.CAST_ORDER)
    cards = []
    for wk, fn, title, line, item, part, live in C.WEEKS:
        boss = item is None
        spr = icon(item, "sm") if item else "⚔"
        lab = f"{wk}주" if isinstance(wk, int) else wk
        head = f'<span class="wn">{spr} {lab} · {"시험" if boss else part}</span>'
        body = f'{head}<b>{esc(title)}</b><small>{esc(line)}</small>' + ("" if live else "<small>준비 중</small>")
        cls = "wk" + (" boss" if boss else "") + ("" if live else " soon")
        cards.append(f'<a class="{cls}" href="{fn}">{body}</a>' if live else f'<div class="{cls}">{body}</div>')
    parts = []
    for key, name, q, wks in C.PARTS:
        tools = "".join(f'<li>{icon(n, "sm")} {IT.ITEMS[n][0]}주 {esc(IT.ITEMS[n][1])}</li>' for n in IT.ITEMS if IT.ITEMS[n][4] == key)
        parts.append(f'<div class="mapcol"><h3>{key} · {esc(name)} ({wks})</h3><p>{esc(q)}</p><ul class="bridge" style="list-style:none;padding:0">{tools}</ul></div>')
    book = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in BOOK)
    body = f'''<header class="hero" id="hero"><div class="wrap two"><div>
<p class="kicker">머신러닝 기본서 · 15주 + 시험 2편 · 하루봇 시리즈 3편</p>
<h1>하루봇 3 · 판단 편<br><small>작은 데이터로도 돌고, 이유를 말하는 판단 회로 만들기</small></h1>
<p class="lead">손으로 쓴 규칙에서 시작해 확률·이웃·선·무리·렌즈·위원회·질문 나무·넓은 길, 그리고 신경망·사진·글·시도까지. 주마다 판단 도구를 하나씩 끼우며 머신러닝을 처음부터 배웁니다. 매주 초파리(단순)와 주판봇(복잡)이 같은 문제로 <b>담판</b>을 벌이고, 판정은 실제 실행한 숫자로 합니다.</p>
<p class="note">모든 단계에 <b>식 ↔ 코드 대응표</b>가 있습니다. 식을 NumPy로 그대로 옮긴 코드와, scikit-learn으로 같은 값을 확인하는 코드를 실제로 돌린 결과와 함께 둡니다.</p>
<p><a class="btn" href="w01_what_is_ml.html">1주부터 시작 ▶</a> <a class="btn ghost" href="#weeks">15주 지도</a> <a class="btn ghost" href="data/fish_market_full.csv">물고기 데이터 받기</a></p></div>
<div class="center" id="brain">{hb2_svg("live", "think", "big")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 도구 <b class="hb-cnt">0</b>/15 · 하루 신뢰 <span class="panicbar"><i style="width:0%"></i></span><b class="hb-panic">0%</b></p>
<p class="cap">하루의 얼굴이 나오는 모니터와 가슴의 <b>판단 회로판</b>. 위에서부터 1부·2부·3부(4자리씩), 4부(3자리). 주마다 퀴즈를 맞히면 도구가 끼워지고, 하루의 신뢰 게이지가 오릅니다. 장착 상태는 이 브라우저에 저장됩니다.</p>
<button type="button" class="btn ghost hb-reset">도구 모두 빼고 처음부터</button></div></div>{chimg("cover", "하루봇 3 · 판단 편 표지 — 연구소 식구 그림")}</header>
<section id="motion" class="motionsec"><div class="wrap"><div class="mcardboard"></div></div></section>
<section id="plain" class="band"><div class="wrap"><h2>처음 오신 분께 — 이 책을 3줄로</h2>
<ol class="three"><li><b>무엇을</b> 머신러닝의 기본 방법(베이즈·K-최근접 이웃 → 회귀·로지스틱 → 군집화 → 차원 축소 → 앙상블·트리·숲 → SVM·커널 → 신경망·딥러닝 → 비전·자연어 → 강화학습)을 15주에 걸쳐 원리·수식·코드로 익힙니다.</li>
<li><b>왜 이 순서인가</b> 1부는 <b>판단의 재료</b>(나누고·맞히고·묶기), 2부는 <b>더 잘 보고 함께 판단</b>, 3부는 <b>경계를 배우는 신경망</b>, 4부는 <b>현장의 사진·글·행동</b>입니다. 앞 주의 한계가 다음 주의 질문이 됩니다.</li>
<li><b>업무에서는</b> 매주 X1의 어시장 선별 공장(그리고 X2 금융·보안, X3 서비스·미디어)에 '출근 미션'이 있습니다. 어떤 판단 도구를 쓸지 정확도만이 아니라 기준선·데이터 양·속도·설명 가능성으로 고릅니다.</li></ol>
<p class="nocode">코드와 수식을 몰라도 시작할 수 있습니다. 단계마다 '말로 쓴 식'이 먼저 나오고, 어려운 기호는 조수 하루가 대신 물어봅니다. 숫자는 실험 패널에서 직접 움직여 봅니다.</p></div></section>
<section id="prologue"><div class="wrap"><h2>프롤로그 — 하루봇 2가 동의를 받은 다음 주</h2><div class="dialog">{talk(PROLOGUE)}</div>
<p class="note">앞 편: <a href="https://adminmrobo.github.io/agentic_ai_crash_guide/">하루봇 1 · AI 에이전트 공식 속성 가이드</a> · <a href="{C.DL}">하루봇 2 · 두뇌 편(딥러닝 기본서)</a>. 이 책만 읽어도 됩니다.</p></div></section>
<section id="cast" class="band"><div class="wrap"><h2>등장인물</h2><ul class="cast">{cast}</ul></div></section>
<section id="bigpic"><div class="wrap"><h2>큰 그림 — 4부</h2><div class="mapw" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">{"".join(parts)}</div>
<p class="note">8주 뒤 중간 보스(첫 현장 의뢰)와 15주 뒤 최종 보스(현장 투입 허가 시험)에서는 시아판 하루봇 3과 모아판 하루봇 3이 겨룹니다. 퀴즈를 먼저 풀고, 두 사람의 실습 코드에서 함정을 찾아 고치고, 평가단(X1~X3, 단장 주판봇)의 채점을 숫자로 확인합니다.</p></div></section>
<section id="season" class="band"><div class="wrap"><h2>담판 시즌 전적 — 초파리(단순) 대 주판봇(복잡)</h2>{DU.season_html()}
<p class="note">매주 같은 문제에 두 방법을 걸고, 학습에 쓰지 않은 데이터에서 잰 숫자로만 판정합니다. 기준선(아무것도 배우지 않고 답하기)도 늘 함께 적습니다.</p></div></section>
<section id="weeks"><div class="wrap"><h2>15주 + 시험 2편 지도</h2><div class="weekcards">{"".join(cards)}</div></div></section>
<section id="book" class="band"><div class="wrap"><h2>교재 장 ↔ 주차</h2><p class="note">장으로 나뉜 머신러닝 교과서와 함께 보는 분을 위한 대응표입니다(장 제목만 맞췄고, 이 책의 글·예제는 모두 새로 썼습니다).</p>
<div class="scroll"><table class="tbl"><tr><th>교재 장</th><th>이 책</th></tr>{book}</table></div></div></section>
<section id="bridge"><div class="wrap"><h2>앞에서 막힌 것 → 다음 질문</h2><ol class="bridge">{"".join(f"<li><b>{a}</b> {esc(b)}</li>" for a, b in BRIDGE)}</ol></div></section>
<section id="how" class="band"><div class="wrap"><h2>보는 법</h2><ol class="three">
<li><b>빠른 길과 전체 길</b> 주차 페이지 맨 위에 핵심만 따라가는 빠른 길과, 모든 단계와 노트북 실습까지 하는 전체 길을 안내합니다.</li>
<li><b>강의하시는 분께</b> 상단의 <a href="lecture_kit.html">강의 슬라이드 지침서</a>에서 주차와 강의 시간을 고르면, 그 시간에 맞춘 슬라이드 제작 지침서(마크다운)를 만들어 드립니다.</li>
<li><b>식 ↔ 코드</b> 파란 상자가 식과 코드의 짝입니다. 표의 '줄' 번호와 코드 왼쪽 번호를 맞춰 보세요. 아래 회색 상자는 실제 실행 결과입니다.</li>
<li><b>Colab에서 실행</b> 주차마다 <code>notebooks/</code> 폴더의 노트북을 Colab에 올리면, 데이터를 GitHub에서 바로 읽어 같은 숫자가 나옵니다.</li>
<li><b>숫자 읽는 법</b> 정확도는 늘 기준선과 함께, 그리고 학습에 쓰지 않은 시험용 데이터에서 봅니다.</li>
<li><b>하루봇 2와 함께</b> 9~14주는 하루봇 2(딥러닝 기본서)와 주제가 겹칩니다. 이 책은 머신러닝의 눈으로 새 실험을 하고, 더 깊은 곳은 「더 깊이 보기」로 하루봇 2의 해당 주에 연결합니다.</li></ol></div></section>'''
    nav = [("#prologue", "프롤로그"), ("#weeks", "15주 지도")] + [(f, (f"{w}주" if isinstance(w, int) else w)) for w, f, *_r in C.WEEKS if _r[-1]]
    return page(META, body, "", None, nav)
