# -*- coding: utf-8 -*-
"""중간 보스 — 첫 현장 의뢰 (시아판 하루 대 모아판 하루, 1~8주)
퀴즈 10문항 → 현장 의뢰 세 건(한쪽에 함정, 함정 버전도 실제로 돌린 숫자) → 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정."""
import json
from build import esc, say, talk, hb2_svg, fxcode, page, ROOT, chimg, scimg
import weeklib as WL
import motion_data as MD
import code_wmid as CW

OUTS = json.loads((ROOT / "out" / "wmid.json").read_text(encoding="utf-8"))
PANEL = json.loads((ROOT / "out" / "wmid_panel.json").read_text(encoding="utf-8"))
CELL = {c[0]: c for c in CW.CELLS}
def fc(key): return fxcode(CELL[key], OUTS)
ANSWERS_FILE = "answers.html"
A, B, Cc = PANEL["a"], PANEL["b"], PANEL["c"]
mean = lambda a: sum(a) / len(a)

# ---------- 퀴즈 10문항: (주, 질문, 보기, 정답, 해설, 흔한 오해, 시아 답, 모아 답) ----------
QUIZ = [
 (1, "물고기 7종 분류기가 시험 물고기 48마리에서 정확도 0.40을 냈습니다. 가장 먼저 해야 할 말은?",
  ["좋은 성능이다", "가장 흔한 종(농어)만 답해도 0.354이므로 기준선을 겨우 넘었다", "7종이니 1/7 = 0.143보다 훨씬 높아 충분하다"], 1,
  "시험 물고기 48마리 중 농어가 17마리라, 아무것도 배우지 않고 '농어'만 답해도 0.354입니다. 숫자는 늘 기준선과 함께 읽습니다.", "종이 고르게 섞였다고 생각해 1/7과 비교하기 쉽습니다. 기준선은 '가장 흔한 답'입니다.", 1, 2),
 (2, "무게(g)와 길이(cm)를 함께 쓰는 K-최근접 이웃 앞에 꼭 필요한 것은?",
  ["측정값을 학습용 평균·표준편차로 표준화한다", "K를 크게 잡는다", "무게를 뺀다"], 0,
  "거리는 측정값의 차이를 그대로 더하므로, 단위가 큰 무게가 거리를 독차지합니다. 학습용 기준으로 표준화합니다(2주 6단계).", "K를 키우면 해결된다는 생각 — 이웃을 고르는 거리 자체가 기울어 있습니다.", 0, 0),
 (2, "도미가 파르키보다 3배 많다는 사전확률을 베이즈 결정규칙에 반영하면, 몸높이 비율 r의 결정경계는?",
  ["도미 쪽으로 밀려 도미 판정이 줄어든다", "파르키 쪽으로 밀려 도미 판정이 늘어난다", "그대로다"], 1,
  "흔한 종에 사전확률을 더 주면 그 종의 영역이 넓어집니다. 2주 실험에서 경계가 0.4515 → 0.4300으로 옮겨 갔습니다.", "사전확률은 경계와 무관하다고 생각하기 쉽습니다. 곡선에 곱해지므로 만나는 점이 바뀝니다.", 1, 1),
 (3, "무게를 길이·높이·너비로 맞힐 때, 로그를 취한 선형 회귀가 RMSE를 130.4g → 52.6g으로 줄인 가장 큰 까닭은?",
  ["로그를 취하면 데이터가 늘어나서", "무게가 크기의 거듭제곱에 비례해, 로그를 취하면 곱이 합(직선)이 되어서", "음수 예측을 0으로 바꿔서"], 1,
  "무게 ∝ 길이ᵃ · 높이ᵇ · 너비ᶜ의 양변에 로그를 취하면 log 무게가 log 측정값들의 일차식이 됩니다(3주).", "로그는 숫자를 작게 만들 뿐이라고 생각하기 쉽습니다. 관계의 모양(곱 → 합)을 바꿉니다.", 1, 1),
 (4, "K-평균에서 군집 수 K를 고르는 방법으로 알맞은 것은?",
  ["J(거리 제곱합)가 가장 작은 K를 고른다", "J가 꺾이는 팔꿈치나 실루엣 계수로 고른다", "언제나 K = 3으로 한다"], 1,
  "J는 K를 늘릴수록 늘 줄어들어(K = 데이터 수면 0) 그것만으로는 못 고릅니다. 4주 실험은 팔꿈치와 실루엣(0.676)으로 K = 3을 골랐습니다.", "J가 작을수록 좋은 군집이라는 생각 — K가 크면 당연히 작아집니다.", 1, 0),
 (5, "숫자 사진(10종류)을 선형 판별 분석(LDA)으로 줄일 때, 의미 있는 방향은 최대 몇 개?",
  ["10", "9", "64"], 1,
  "클래스 사이 산점행렬의 계수는 최대 (클래스 수 − 1)이라 10종류면 9개입니다(5주 4단계).", "원래 차원(64)만큼 얻을 수 있다고 생각하기 쉽습니다. 그것은 PCA입니다.", 1, 1),
 (6, "AdaBoost에서 가중 오류 ε = 0.5인 판단자의 발언권 α = ½ ln((1 − ε)/ε)는?",
  ["0", "0.5", "1"], 0,
  "½ ln(0.5 ÷ 0.5) = ½ ln 1 = 0. 동전 던지기 수준의 판단자는 발언권이 없습니다(6주 5단계).", "ε를 그대로 쓰거나 1 − ε를 쓰기 쉽습니다.", 0, 0),
 (6, "학습 데이터 정답의 15%가 잘못 적혀 있습니다. 상대적으로 더 위험한 방법은?",
  ["배깅", "부스팅", "둘 다 같다"], 1,
  "부스팅은 틀린 데이터에 무게를 몰아주므로 잘못 적힌 정답까지 따라갑니다. 6주 실험에서 부스팅 0.972 → 0.852, 배깅 0.944.", "부스팅이 늘 더 강하다는 생각 — 정답이 깨끗할 때의 이야기입니다.", 1, 0),
 (7, "농어 5마리·로치 5마리(엔트로피 1)인 마디를 질문으로 [농어 5, 로치 1] / [로치 4]로 나눴습니다. 왼쪽 엔트로피가 0.650일 때 정보 이득은?",
  ["0.610", "0.350", "0.390"], 0,
  "자식의 가중 평균 = (6/10) × 0.650 + (4/10) × 0 = 0.390, 정보 이득 = 1 − 0.390 = 0.610입니다(7주 3단계).", "가중 평균(0.390)을 정보 이득으로 착각하기 쉽습니다.", 0, 0),
 (8, "물고기 7종을 일대일(OvO) 방식의 이진 SVM으로 가르려면 SVM이 몇 개 필요한가?",
  ["7", "21", "42"], 1,
  "7종 중 두 종을 고르는 가짓수 C(7, 2) = 7 × 6 ÷ 2 = 21입니다(8주 6단계).", "짝을 두 번 세어(7 × 6 = 42) ÷ 2를 빠뜨리기 쉽습니다.", 2, 1),
]
SCORE = {"sia": {"퀴즈": 36, "의뢰 A": 6, "의뢰 B": 20, "의뢰 C": 20}, "moa": {"퀴즈": 28, "의뢰 A": 20, "의뢰 B": 6, "의뢰 C": 6}}
SIA_N = sum(1 for q in QUIZ if q[6] == q[3]); MOA_N = sum(1 for q in QUIZ if q[7] == q[3])

TASKS = [
 dict(key="a", who="x1", title="의뢰 A — X1의 물고기 7종 선별기", trap="sia",
  ask="저울과 줄자로 잰 무게·길이 셋·높이·너비, 숫자 여섯 개로 일곱 종을 가르는 선별기를 만들어 주세요. 가까운 물고기 다섯 마리를 보고 정하는 방식(5-NN)이면 됩니다.",
  cells=("a_sia", "a_moa"), names=("시아판 하루", "모아판 하루"),
  q="두 답안 중 함정이 있는 쪽과 그 이유는?",
  opts=["모아판 — 표준화 기준을 학습용으로만 구해서", "시아판 — 무게(6~1,550g)와 길이(cm)를 표준화하지 않아 거리가 무게만 봄", "둘 다 정상"], ans=1,
  exp=f"시아판은 시험 정확도 {A['sia']:.3f}로 기준선({PANEL['base']:.3f})을 조금 넘는 데 그쳤습니다. 같은 5-NN에 표준화만 더한 모아판은 {A['moa']:.3f}입니다.",
  whys=["학습용 기준으로 표준화하는 것이 맞습니다(2주).", None, "시아판의 측정값별 차이를 보세요."],
  fix="시아판의 <code>KNeighborsClassifier(5)</code>를 <code>make_pipeline(StandardScaler(), KNeighborsClassifier(5))</code>로 바꾸면 모아판과 같은 결과(시험 0.771)가 됩니다. 2주의 '거리 전에 표준화'를 놓친 계산 실수입니다."),
 dict(key="b", who="x2", title="의뢰 B — X2의 고객 설문 해지 예측", trap="moa",
  ask="고객 60명이 설문 500문항에 답했고, 그중 누가 해지했는지 알아요. 해지를 미리 맞힐 수 있을까요? 교차검증 결과를 보고서에 적어 주세요.",
  cells=("b_moa", "b_sia"), names=("모아판 하루", "시아판 하루"),
  q=f"모아판은 교차검증 {mean(B['moa_cv']):.3f}, 시아판은 {mean(B['sia_cv']):.3f}를 보고했습니다. 함정이 있는 쪽과 그 이유는?",
  opts=["시아판 — 정확도가 낮아서", "모아판 — 60명 전체로 문항을 먼저 고른 뒤 교차검증해, 검증 응답자의 정답이 이미 새어 들어감", "문제없음 — 둘 다 교차검증을 했으니까"], ans=1,
  exp=f"이 설문은 정답을 무작위로 만든 연습용 데이터라 맞힐 수 있는 것이 없습니다. 모아판의 {mean(B['moa_cv']):.3f}는 새 응답자 200명에서 {B['moa_new']:.3f}로 떨어졌습니다. 시아판은 겹마다 학습 겹으로만 문항을 골라 {mean(B['sia_cv']):.3f}, 새 응답자 {B['sia_new']:.3f} — 보고서에 '뚜렷한 신호 없음'이라고 정직하게 썼습니다.",
  whys=["낮은 숫자가 정직한 숫자입니다. 기준선(0.533)과 비교하세요.", None, "교차검증을 했어도, 검증 겹을 보고 무언가를 정했다면 오염됩니다(4·5주)."],
  fix="모아판의 문항 고르기와 학습을 <code>make_pipeline(SelectKBest(f_classif, k=10), LogisticRegression())</code> 하나로 묶어 <code>cross_val_score</code>에 넣습니다. 그러면 겹마다 학습 겹으로만 문항을 고릅니다. 보고서에는 기준선과 새 데이터 결과를 함께 적습니다."),
 dict(key="c", who="x3", title="의뢰 C — X3의 큰 물고기 무게 예측", trap="moa",
  ask="지금까지는 35cm 미만 물고기만 들어왔어요. 다음 달부터 큰 물고기도 들어오는데, 길이·높이·너비로 무게를 맞히는 계산기를 만들어 주세요.",
  cells=("c_moa", "c_sia"), names=("모아판 하루", "시아판 하루"),
  q="35cm 미만 시험에서는 둘 다 잘 맞혔습니다. 함정이 있는 쪽과 그 이유는?",
  opts=["시아판 — 로그 회귀는 낡은 방법이라서", "모아판 — 랜덤 포레스트가 학습 범위(최대 700g) 밖으로 예측하지 못하는데, 의뢰서의 '큰 물고기' 조건으로 시험하지 않음", "둘 다 정상 — 시험 RMSE가 작으니까"], ans=1,
  exp=f"모아판 숲은 35cm 미만 시험에서 {Cc['rf_t']:.1f}g이지만 큰 물고기 46마리에서 {Cc['rf_b']:.1f}g 빗나갑니다. 시아판 로그 회귀는 {Cc['lg_t']:.1f}g, 큰 물고기 {Cc['lg_b']:.1f}g입니다.",
  whys=["방법의 새로움보다 문제 조건에 맞는지가 중요합니다(3주 로그 회귀).", None, "시험 조건이 실제 사용 조건과 다르면 시험 점수는 의미가 없습니다(7주 6단계)."],
  fix="의뢰서가 '큰 물고기'를 예고했으므로 시험에 학습 범위 밖 데이터를 넣어야 합니다. 큰 물고기 자료가 아직 없다면 학습 범위를 넘어 이어지는 모형(로그 회귀, 부피 공식)을 쓰거나, 범위 밖 입력에는 경고를 붙입니다."),
]

def quiz_html():
    out = []
    for i, (wk, q, opts, ans, exp, myth, s, m) in enumerate(QUIZ):
        ob = "".join(f'<button type="button" class="opt" data-i="{j}">{esc(o)}</button>' for j, o in enumerate(opts))
        out.append(f'''<div class="xq" data-ans="{ans}" data-sia="{s}" data-moa="{m}"><h3>문항 {i + 1} <small class="tag">{wk}주</small></h3><p>{esc(q)}</p><div class="opts">{ob}</div>
<div class="xa" hidden><p class="xr"></p><p><b>해설</b> {esc(exp)}</p><p class="myth"><b>흔한 오해</b> {esc(myth)}</p><p class="xsm">시아판 하루: <b>{esc(opts[s])}</b> {"⭕" if s == ans else "❌"} · 모아판 하루: <b>{esc(opts[m])}</b> {"⭕" if m == ans else "❌"}</p></div></div>''')
    return "".join(out)

def task_html(T):
    a, b = T["cells"]; X = T["key"]
    ob = "".join(f'<button type="button" class="opt"{" data-why=" + chr(34) + esc(w) + chr(34) if w else ""}>{esc(o)}</button>' for o, w in zip(T["opts"], T["whys"]))
    return f'''<section id="task-{X}" class="level"><div class="wrap stack">
<header class="lvh"><span class="lvn">{X.upper()}</span><div><h2>{esc(T["title"])}</h2><p class="tag">실습 · 한쪽 답안에 함정 — 찾아서 고치기</p></div></header>
{scimg(f"lv_mid_t{X}", T["title"] + " — 연구소 식구 그림")}<div class="mission"><h3>의뢰서</h3>{say(T["who"], "think", esc(T["ask"]))}</div>
<h3>{esc(T["names"][0])}의 답안</h3>{fc(a)}<h3>{esc(T["names"][1])}의 답안</h3>{fc(b)}
<div class="panel" data-exp="{X}" aria-label="의뢰 {X.upper()} 결과 비교"><h3>두 답안을 실제로 돌린 결과</h3></div>
<div class="quiz" data-ans="{T["ans"]}" data-ch="0"><h3>함정 찾기</h3><p>{esc(T["q"])}</p><div class="opts">{ob}</div><p class="qfb" hidden data-exp="{esc(T["exp"])}"></p></div>
<details class="explain"><summary><b>고치는 법 보기</b> — Colab에서 직접 고쳐 돌려 보세요</summary><p>{T["fix"]}</p></details>
</div></section>'''

def grade_html():
    rows = "".join(f'<tr><td>{k}</td><td>{40 if k == "퀴즈" else 20}</td><td>{SCORE["sia"][k]}</td><td>{SCORE["moa"][k]}</td></tr>' for k in SCORE["sia"])
    ts, tm = sum(SCORE["sia"].values()), sum(SCORE["moa"].values())
    return f'''<section id="grade" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px"><h2>채점 — 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정</h2>
<h3>① 평가단 (단장 주판봇)</h3><div class="dialog">{talk([
 ("aba", "proud", f"삐빅! 평가단장 주판봇입니다! 의뢰 B는 모아판 {mean(B['moa_cv']):.3f}, 시아판 {mean(B['sia_cv']):.3f} — 모아판 압승! 의뢰 C도 둘 다 시험 오차가 작으니 둘 다 만점! 의뢰 A만 모아판 승!"),
 ("x1", "think", f"의뢰 A, 저희 공장에선 시아판은 못 써요. 시험 {A['sia']:.3f}면 직원이 다시 다 봐야 해요. 모아판 {A['moa']:.3f}이 합격입니다."),
 ("x2", "doubt", f"의뢰 B는 다음 달 새 응답자로 확인해 봤어요. 모아판 0.783이 {B['moa_new']:.3f}가 됐어요. 그 보고서를 믿고 해지 방지 예산을 썼다면 큰일 날 뻔했어요."),
 ("x3", "shock", f"의뢰 C는 큰 물고기가 들어오자 차이가 났어요. 모아판은 {Cc['rf_b']:.0f}g씩 빗나가요. 900g짜리를 600g으로 팔 뻔했어요.")])}</div>
<h3>② 하루 기록표</h3><div class="scroll"><table class="tbl"><tr><th>항목</th><th>배점</th><th>시아판 하루</th><th>모아판 하루</th></tr>{rows}
<tr><th>합계</th><th>100</th><th>{ts}</th><th>{tm}</th></tr></table></div>
<p class="note">배점 기준(교수용 상세는 <a href="answers.html">정답·배점표</a>): 퀴즈는 문항당 4점. 의뢰는 '현장에서 쓸 수 있는 결과' 12점 + '과정과 근거' 8점. 의뢰 A 시아판은 기준선은 넘었으나 현장 사용 불가(근거 6점만), 의뢰 B 모아판은 결과가 오염되어 쓸 수 없고 근거도 잘못(검증 순서) — 6점, 의뢰 C 모아판은 쉬운 조건 성적만 보고한 부분 점수 6점.</p>
<h3>③ 초파리 검증</h3><div class="dialog">{talk([
 ("fly", "doubt", f"주판봇 단장, 의뢰 B '모아판 압승'은 거꾸로야. 정답이 무작위인 설문에서 0.783이 나왔다면 그게 바로 경보야. 시아판 {mean(B['sia_cv']):.3f}이 정직한 숫자고, 새 응답자에서 둘 다 {B['sia_new']:.3f}이야."),
 ("fly", "spark", "의뢰 C '둘 다 만점'도 틀렸어. 의뢰서가 '다음 달부터 큰 물고기'라고 시험 조건을 줬는데 모아판은 그 조건으로 재지 않았어. 하루 기록표 숫자는 노트북에서 직접 돌린 값과 모두 맞아."),
 ("aba", "sad", "삐… 삐빅. 단장 판정 정정합니다. 기록표대로 갑니다.")])}</div>
<h3>④ 박사 판정</h3><div class="dialog">{talk([
 ("dr", "proud", f"중간 보스전 결과 — 시아판 하루 {ts}점, 모아판 하루 {tm}점. 시아판의 승리다."),
 ("dr", "think", "시아판은 원리를 정확히 알아 의뢰 B·C의 검증이 탄탄했지만, 의뢰 A에서 표준화를 빠뜨리는 계산 실수를 했다. 모아판은 손이 빠르고 의뢰 A는 완벽했지만, '무엇으로 검증하나'를 건너뛰어 새어 든 정답과 범위 밖 입력을 놓쳤다."),
 ("sia", "spark", "이겼다! 그런데 의뢰 A는… 2주를 다시 볼게요."),
 ("moa", "sad", "숫자는 제가 더 높았는데 졌어요. 기말에서는 검증부터 설계할 거예요!")])}</div></div></section>'''

HERO = f'''<header class="hero boss" id="hero"><div class="wrap two"><div>
<p class="kicker">하루봇 3 · 판단 편 · 중간 보스</p>
<h1>중간 보스 — 첫 현장 의뢰<br><small>시아판 하루 대 모아판 하루 · 1~8주</small></h1>
<p class="lead">판단 회로판 1부·2부, 도구 여덟 개가 모두 찼습니다. 인턴 시아와 모아는 각자 조립한 하루의 판단 회로로 <b>첫 현장 의뢰</b>를 받습니다. ① 퀴즈 10문항, ② X1·X2·X3의 현장 의뢰 세 건(한쪽 답안에는 함정이 있고, <b>함정 버전도 실제로 돌린 숫자</b>입니다), ③ 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정 순서로 채점합니다. 여러분도 함께 풀어 보세요.</p>
<p class="note">시험 범위: 1주 머신러닝과 기준선·교차검증 · 2주 베이즈와 K-NN · 3주 선형·로지스틱 회귀 · 4주 군집화 · 5주 PCA·LDA · 6주 앙상블 · 7주 결정 트리와 랜덤 포레스트 · 8주 SVM과 커널</p></div>
<div class="center">{hb2_svg("live", "shock", "big", "하루봇 3: 판단 회로판 1부·2부 도구 여덟 개가 장착된 모습")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 도구 <b class="hb-cnt">0</b>/15 · 하루 신뢰 <span class="panicbar"><i style="width:0%"></i></span><b class="hb-panic">0%</b></p></div></div>{chimg("ch_mid", "중간 보스 — 연구소 식구 그림")}</header>'''

STORY = [("aba", "proud", "삐빅! 판단 회로판 2부 완성 기념, 첫 현장 의뢰를 받습니다! 평가단장은 저, 주판봇!"),
         ("sia", "spark", "시아판 하루 선배, 원리는 제가 다 넣어 드렸어요. 계산만 안 틀리면 돼요!"),
         ("moa", "smile", "모아판 하루 선배는 손이 빨라요. 의뢰 세 건, 금방 끝낼 거예요!"),
         ("haru", "shock", "신뢰 게이지 53%… 저를 본뜬 판단 회로 둘이 의뢰를 받는다니, 누가 이겨도 이상한 기분이에요."),
         ("dr", "think", "결과 숫자만 보지 않는다. 의뢰서가 무엇을 요구했는지, 그 숫자를 무엇으로 검증했는지까지 본다.")]

W = dict(week="중간", file="midterm_boss.html", nb="notebooks/midterm_exam.ipynb", zone="중간 보스", mood="shock", item_name="중간 보스(도구 없음)",
 h1="중간 보스 — 첫 현장 의뢰", h1sub="시아판 하루 대 모아판 하루 — 퀴즈, 현장 의뢰, 채점",
 three=["1~8주에 배운 판단 도구를 퀴즈 10문항과 현장 의뢰 세 건으로 점검합니다.",
        "현장에서는 결과 숫자 하나보다 '그 숫자를 무엇으로 검증했나'가 중요합니다. 높은 숫자가 함정일 수도 있습니다.",
        "표준화 누락, 교차검증 밖에서 특징을 고르는 정답 누출, 실제 입력 범위를 무시한 시험 — 현장에서 가장 흔한 세 가지 함정을 직접 찾아 고칩니다."],
 yearline="1~8주: 1959 새뮤얼의 머신러닝 → 1951 K-NN → 1805·1958 최소제곱·로지스틱 → 1957 K-평균 → 1901·1936 PCA·LDA → 1996·1997 배깅·AdaBoost → 1984·2001 CART·랜덤 포레스트 → 1995 SVM",
 story=STORY,
 levels=[
  dict(n=1, title="퀴즈 10문항", tag="이론 · 1~8주", open="먼저 혼자 풀어 보세요. 다 풀면 답안지를 열어 해설과 흔한 오해, 시아판·모아판의 답을 봅니다.",
       words="문항마다 고르기 → <b>답안지 열기</b> → 해설 · 흔한 오해 · 두 하루의 답", fx="", why=("", "", "1~8주의 핵심 개념을 한 문항씩 확인합니다.", "모의고사를 먼저 풀고 해설을 보는 순서입니다."),
       tryit=f"시아판 {SIA_N}문항, 모아판 {MOA_N}문항을 맞혔습니다.", field="현장 면접의 기술 질문도 이런 개념 확인으로 시작합니다.",
       talk=[("dr", "think", "먼저 혼자 풀어라. 답안지는 그다음이다."), ("fly", "doubt", "시아는 계산, 모아는 원리 문항을 조심해.")], panel="", codes=[],
       explain=["문항 10(일대일 SVM 수)은 시아판이 ÷ 2를 빠뜨려 틀렸습니다.", "문항 1·5·8(기준선, K 고르기, 잡음과 부스팅)은 모아판이 틀렸습니다."],
       limit="퀴즈는 개념 확인용이라 실제로 만드는 능력은 의뢰에서 봅니다.", check=("문항 10의 정답은?", ["7", "21", "42"], 1, "C(7, 2) = 21", [None, None, None])),
  dict(n=2, title="의뢰 A — X1의 물고기 7종 선별기", tag="실습 · 1·2주", open=TASKS[0]["ask"], words="같은 5-NN 두 답안 → 실제로 돌린 정확도 비교 → 함정 찾기 → 고치기",
       fx="x̃ = (x − μ학습용) / σ학습용", why=("", "", "표준화 누락이 거리를 망가뜨리는 장면을 실제 숫자로 봅니다.", "단위가 다른 재료를 저울 하나로 재는 실수입니다."),
       tryit=f"시아판 시험 {A['sia']:.3f}, 모아판 {A['moa']:.3f}.", field="현장 데이터는 단위가 제각각이라 표준화 누락이 가장 흔한 실수입니다.",
       talk=[("x1", "think", "숫자 여섯 개로 일곱 종을 가르는 선별기가 필요해요.")], panel="a", codes=["a_sia", "a_moa"],
       explain=[TASKS[0]["exp"]], limit="같은 학습·시험 나누기로 한 번 돌린 결과입니다.", check=(TASKS[0]["q"], TASKS[0]["opts"], 1, TASKS[0]["exp"], TASKS[0]["whys"])),
  dict(n=3, title="의뢰 B — X2의 고객 설문 해지 예측", tag="실습 · 1·4·5주", open=TASKS[1]["ask"], words="같은 로지스틱 두 답안 → 교차검증과 새 응답자 결과 비교 → 검증 순서의 함정 찾기",
       fx="(특징 고르기 + 학습)을 겹 안에서", why=("", "", "검증 데이터가 조금이라도 새어 들면 교차검증 점수가 부풀려지는 것을 봅니다.", "시험 문제를 미리 보고 공부한 뒤 받은 점수입니다."),
       tryit=f"모아판 교차검증 {mean(B['moa_cv']):.3f} → 새 응답자 {B['moa_new']:.3f}, 시아판 {mean(B['sia_cv']):.3f} → {B['sia_new']:.3f}.", field="특징이 데이터보다 훨씬 많은 문제(설문, 유전자, 로그)에서 가장 흔한 실수입니다.",
       talk=[("x2", "doubt", "교차검증 결과를 보고서에 적어 주세요.")], panel="b", codes=["b_moa", "b_sia"],
       explain=[TASKS[1]["exp"]], limit="정답이 무작위인 연습용 데이터로 함정을 드러냈습니다.", check=(TASKS[1]["q"], TASKS[1]["opts"], 1, TASKS[1]["exp"], TASKS[1]["whys"])),
  dict(n=4, title="의뢰 C — X3의 큰 물고기 무게 예측", tag="실습 · 3·7주", open=TASKS[2]["ask"], words="숲과 로그 회귀 두 답안 → 학습 범위 밖 물고기로 시험 → 함정 찾기",
       fx="나무의 예측 = 잎의 평균 → 범위 밖에서 평평", why=("", "", "실제 입력 조건으로 시험해야 현장 성적을 안다는 것을 봅니다.", "작은 수박만 본 사람에게 거대한 수박 무게를 묻는 것과 같습니다."),
       tryit=f"큰 물고기 46마리에서 모아판 {Cc['rf_b']:.1f}g, 시아판 {Cc['lg_b']:.1f}g.", field="시험 데이터는 실제 사용 조건과 같게 만들어야 합니다.",
       talk=[("x3", "shock", "다음 달부터 큰 물고기가 들어와요.")], panel="c", codes=["c_moa", "c_sia"],
       explain=[TASKS[2]["exp"]], limit="길이 35cm를 기준으로 나눈 한 번의 실험입니다.", check=(TASKS[2]["q"], TASKS[2]["opts"], 1, TASKS[2]["exp"], TASKS[2]["whys"])),
  dict(n=5, title="채점과 판정", tag="평가단 → 하루 기록표 → 초파리 검증 → 박사 판정", open="평가단 의견, 기록표, 검증, 판정 순서로 점수를 정합니다.",
       words="결과 12점 + 과정·근거 8점(의뢰당), 퀴즈 문항당 4점", fx="", why=("", "", "숫자를 근거로 채점하고, 성급한 판정은 검증으로 바로잡습니다.", "심판이 판정하고 비디오 판독으로 확인하는 순서입니다."),
       tryit=f"시아판 {sum(SCORE['sia'].values())}점, 모아판 {sum(SCORE['moa'].values())}점.", field="현장 평가도 결과와 과정을 함께 봅니다.",
       talk=[("aba", "proud", "모아판 압승!"), ("fly", "doubt", "새 데이터부터 맞춰 봐.")], panel="", codes=[],
       explain=["주판봇의 '의뢰 B 모아판 압승'과 '의뢰 C 둘 다 만점'은 초파리 검증에서 정정되었습니다."], limit="배점은 이 수업을 위해 정한 기준입니다.", check=("의뢰 B에서 모아판이 감점된 까닭은?", ["정확도가 낮아서", "교차검증 밖에서 특징을 골라 점수가 부풀려져서", "모델이 작아서"], 1, "검증 순서가 잘못되어 결과를 믿을 수 없습니다.", [None, None, None])),
 ],
 mission=dict(ask="세 의뢰서 모두", intro="결과 + 검증 방법"), ai=dict(claim="의뢰 B는 모아판의 교차검증 정확도가 0.783으로 시아판 0.600보다 높으므로 모아판이 더 좋은 모델입니다.", a="정답이 무작위인 데이터에서 0.783은 정답 누출의 경보입니다. 새 응답자에서 둘 다 0.535입니다."),
 like=dict(same="시험은 배운 것을 처음 보는 문제에 써 보는 일입니다.", diff="사람의 시험은 한 번이지만, 모델은 같은 데이터로 여러 번 재 볼 수 있어 검증 데이터를 건드리지 않는 규칙이 더 중요합니다."),
 quiz=dict(q="의뢰 C에서 모아판의 함정은?", opts=[("학습 범위 밖 입력으로 시험하지 않음", None), ("모델이 너무 작음", None), ("표준화 누락", None)], ans=0),
 next_q="사람이 그리던 경계를 기계가 스스로 배우게 할 수는 없을까? (9주 신경망과 다층 퍼셉트론)",
)

META = dict(week="중간", title="중간 보스 — 첫 현장 의뢰 · 하루봇 3 판단 편",
            desc="머신러닝 기본서 중간고사. 시아판 하루와 모아판 하루가 1~8주 퀴즈 10문항과 X1·X2·X3의 현장 의뢰 세 건(표준화 누락, 교차검증 밖 특징 고르기, 학습 범위 밖 입력)을 풀고, 평가단·하루 기록표·초파리 검증·박사 판정으로 채점합니다. 함정 버전도 실제로 돌린 숫자입니다.",
            foot="데이터: Fish Market(물고기 7종 159마리, 무게 0g 1마리 제외). 의뢰 B의 설문은 정답이 무작위인 연습용 데이터입니다. 숫자는 모두 노트북에서 실제로 실행한 값이며, 배점 기준은 이 수업을 위해 정한 것입니다.")

DEMO = {"a": "시아판·모아판 정확도와 측정값별 차이 막대", "b": "모아판·시아판 교차검증 겹별 정확도와 새 응답자 결과", "c": "큰 물고기 실제 무게와 숲·로그 회귀 예측 산점도"}
WEIGHT = {1: 1.2, 2: 1.0, 3: 1.0, 4: 1.0, 5: 0.8}

def lecture_data(): return WL.lecture_data(W, CW.CELLS, DEMO, WEIGHT)

def body():
    quiz = f'''<section id="exam-quiz" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:18px"><h2>① 퀴즈 10문항 — 먼저 풀고, 답안지를 연다</h2>
<p class="note">문항마다 답을 고르면 표시만 해 둡니다. 다 고른 뒤 아래 <b>답안지 열기</b>를 누르면 정답·해설·흔한 오해와 시아판·모아판 하루의 답이 나옵니다.</p>
{quiz_html()}<div class="btns"><button type="button" class="btn" id="xq-open" data-who="시아판 하루 {SIA_N} / 10 · 모아판 하루 {MOA_N} / 10">답안지 열기</button><span id="xq-score" class="note" aria-live="polite"></span></div></div></section>'''
    tasks = '<section id="exam-tasks"><div class="wrap"><h2>② 현장 의뢰 세 건 — 함정 찾고 고치기</h2><p class="note">두 답안 모두 노트북에서 실제로 돌렸습니다. 결과 숫자와 코드를 보고 함정이 있는 쪽을 찾으세요. 노트북 <a href="notebooks/midterm_exam.ipynb">midterm_exam.ipynb</a>를 Colab에서 열어 직접 고쳐 돌려 볼 수 있습니다.</p></div></section>' + "".join(task_html(T) for T in TASKS)
    outro = f'''<section id="outro"><div class="wrap"><h2>아웃트로</h2><div class="dialog">{talk([
 ("haru", "smile", "신뢰 게이지는 53% 그대로지만… 두 판단 회로 모두 제 부족한 점을 하나씩 보여 줬어요. 계산 실수, 그리고 검증 건너뛰기."),
 ("x1", "spark", "감동이에요. 얼굴 있는 동료가 의뢰를 풀다니… 저희 같은 실루엣은 시험도 못 봐요."),
 ("dr", "think", "1부·2부는 여기까지다. 지금까지는 사람이 특징을 고르고 경계의 모양을 정했다. 3부부터는 경계의 모양까지 기계가 스스로 배운다."),
 ("fly", "doubt", "<b>다음 주 질문.</b> 2차 특징을 손으로 만들지 않아도, 기계가 필요한 특징을 스스로 만들 수는 없을까?")])}
<p class="next">다음 · <a href="w09_neural_network_mlp.html">9주 「사람이 그리던 경계를 배우게 한다 — 신경망과 다층 퍼셉트론」 ▶</a> · <a href="w08_svm_kernel.html">← 8주</a> · <a href="answers.html">교수용 정답·배점표</a> · <a href="index.html">처음 화면</a></p></div></section>'''
    refs = WL.refs(dict(refs=["이 시험의 문항과 의뢰는 1~8주 페이지의 실험을 바탕으로 새로 만들었습니다.",
        "Ambroise, C., &amp; McLachlan, G. J. (2002). Selection bias in gene extraction on the basis of microarray gene-expression data. PNAS, 99(10), 6562–6566. (교차검증 밖 특징 고르기의 함정)",
        "Kaufman, S., Rosset, S., Perlich, C., &amp; Stitelman, O. (2012). Leakage in data mining: Formulation, detection, and avoidance. ACM TKDD, 6(4), 1–21."]))
    return HERO + MD.section("중간") + WL.story(dict(story_title="의뢰 전날", story=STORY, story_note="중간 보스전에는 판단 도구가 없습니다. 대신 1부·2부 도구 여덟 개가 제대로 작동하는지 점검합니다.")) + WL.cast() + quiz + tasks + grade_html() + outro + refs

def build():
    js = (ROOT / "engine_mid.js").read_text(encoding="utf-8").replace("/*COMMON*/", (ROOT / "engine_common.js").read_text(encoding="utf-8"))
    nav = [("#exam-quiz", "퀴즈"), ("#exam-tasks", "의뢰"), ("#grade", "채점"), ("answers.html", "정답·배점")]
    return page(META, body(), js, ("WMID", dict(PANEL)), nav)

def build_answers():
    rows = "".join(f'<tr><td>{i + 1}</td><td>{wk}주</td><td>{esc(opts[a])}</td><td>{esc(exp)}</td><td>{"⭕" if s == a else "❌"}</td><td>{"⭕" if m == a else "❌"}</td></tr>'
                   for i, (wk, q, opts, a, exp, myth, s, m) in enumerate(QUIZ))
    trs = "".join(f'<tr><td>{esc(T["title"])}</td><td>{esc(T["opts"][T["ans"]])}</td><td>{esc(T["exp"])}</td><td>{T["fix"]}</td></tr>' for T in TASKS)
    body = f'''<header class="hero"><div class="wrap"><p class="kicker">하루봇 3 · 판단 편 · 교수용</p><h1>중간 보스 — 정답·배점표</h1>
<p class="lead">수업에서 학생에게 시험 페이지를 먼저 풀게 한 뒤 쓰는 정답과 배점입니다. 배점은 바꿔 쓰셔도 됩니다.</p></div></header>
<section><div class="wrap"><h2>퀴즈 10문항 (문항당 4점, 40점)</h2><div class="scroll"><table class="tbl"><tr><th>#</th><th>범위</th><th>정답</th><th>해설</th><th>시아판</th><th>모아판</th></tr>{rows}</table></div></div></section>
<section class="band"><div class="wrap"><h2>현장 의뢰 세 건 (의뢰당 20점 = 결과 12 + 과정·근거 8)</h2><div class="scroll"><table class="tbl"><tr><th>의뢰</th><th>함정</th><th>실행 숫자</th><th>고치는 법</th></tr>{trs}</table></div>
<ul><li><b>결과 12점</b>: 기준선을 넘고 의뢰서의 사용 조건(공장 판정, 새 응답자, 큰 물고기)에서 쓸 수 있는 성적.</li>
<li><b>과정·근거 8점</b>: 표준화 기준, 검증 데이터를 건드리지 않은 순서, 시험 조건이 실제 사용 조건과 같은지 보고서에 적었는가.</li>
<li>부분 점수 예: 결과가 기준선만 겨우 넘음(A 시아판) 6점, 오염된 검증으로 부풀린 결과(B 모아판) 6점, 쉬운 조건 성적만 보고(C 모아판) 6점.</li></ul></div></section>
<section><div class="wrap"><h2>합계</h2><table class="tbl"><tr><th></th><th>퀴즈</th><th>A</th><th>B</th><th>C</th><th>합계</th></tr>
<tr><td>시아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["sia"].values())}<td><b>{sum(SCORE["sia"].values())}</b></td></tr>
<tr><td>모아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["moa"].values())}<td><b>{sum(SCORE["moa"].values())}</b></td></tr></table>
<p class="note">기말(최종 보스)은 승자가 바뀌도록 설계합니다. <a href="midterm_boss.html">← 시험 페이지로</a></p></div></section>'''
    meta = dict(week="중간", title="중간 보스 정답·배점표 · 하루봇 3 판단 편", desc="교수용 중간고사 정답과 배점 기준.", foot="배점 기준은 이 수업을 위해 정한 것입니다.")
    return page(meta, body, "", None, [("midterm_boss.html", "시험 페이지"), ("index.html", "처음 화면")])
