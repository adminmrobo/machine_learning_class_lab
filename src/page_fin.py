# -*- coding: utf-8 -*-
"""최종 보스 — 현장 투입 허가 시험 (시아판 하루 대 모아판 하루, 9~15주 중심·전체)
퀴즈 10문항 → 현장 의뢰 세 건(한쪽에 함정, 함정 버전도 실제로 돌린 숫자) → 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정."""
import json
from build import esc, say, talk, hb2_svg, fxcode, page, ROOT, chimg, scimg
import weeklib as WL
import motion_data as MD
import code_wfin as CW

OUTS = json.loads((ROOT / "out" / "wfin.json").read_text(encoding="utf-8"))
PANEL = json.loads((ROOT / "out" / "wfin_panel.json").read_text(encoding="utf-8"))
CELL = {c[0]: c for c in CW.CELLS}
def fc(key): return fxcode(CELL[key], OUTS)
ANSWERS_FILE = "answers_final.html"
A, B, Cc = PANEL["a"], PANEL["b"], PANEL["c"]

QUIZ = [
 (9, "퍼셉트론(뉴런 하나) 하나로 XOR(둘 중 하나만 1일 때 1)을 풀 수 없는 까닭은?",
  ["학습률이 너무 작아서", "네 점을 직선 하나로 두 부류로 가를 수 없어서", "입력이 두 개뿐이라서"], 1,
  "뉴런 하나의 경계는 직선 하나입니다. XOR의 네 점은 대각선끼리 같은 부류라 직선 하나로 가를 수 없고, 은닉 뉴런 둘(OR·NAND)을 합쳐야 풉니다(9주 3단계).", "더 오래 학습하면 된다는 생각 — 표현할 수 없는 경계는 아무리 배워도 안 됩니다.", 1, 1),
 (9, "입력 2개 → 은닉 뉴런 3개 → 출력 1개인 다층 퍼셉트론의 매개변수(무게 + 편향) 수는?",
  ["9", "13", "12"], 1,
  "무게 2 × 3 + 3 × 1 = 9개, 편향 3 + 1 = 4개, 합 13개입니다(9주 4단계).", "편향을 빼고 무게만 세기 쉽습니다.", 1, 0),
 (10, "E(k) = (k − 3)², k = 0에서 학습률 η = 0.25로 경사하강 한 걸음을 가면 k는?",
  ["0.75", "1.5", "3"], 1,
  "기울기 2(0 − 3) = −6, k ← 0 − 0.25 × (−6) = 1.5입니다(10주 1단계).", "기울기 방향으로 가거나(−1.5) η를 빼먹기 쉽습니다.", 1, 1),
 (10, "y = (3x + 1)²을 x = 1에서 미분한 값은?",
  ["8", "24", "16"], 1,
  "바깥 2u = 8(u = 4) × 안쪽 3 = 24. 연쇄 법칙은 기울기를 곱합니다(10주 2단계).", "바깥 기울기 8만 쓰고 안쪽 3을 곱하지 않기 쉽습니다.", 1, 1),
 (11, "시그모이드로 8층을 쌓았더니 앞쪽 층이 거의 배우지 않습니다. 가장 알맞은 처방은?",
  ["활성화를 ReLU로, 처음 무게를 He 방식으로", "층을 더 쌓는다", "학습률을 0으로 둔다"], 0,
  "시그모이드의 기울기는 최대 0.25라 층마다 곱해져 사라집니다. ReLU(양수 쪽 기울기 1)와 알맞은 초기화로 풉니다(11주 1·2단계).", "층을 더 쌓으면 더 강해진다는 생각 — 기울기가 더 빨리 사라집니다.", 0, 0),
 (11, "8 × 8 사진에 3 × 3 필터를 패딩 0, 보폭 1로 쓰면 출력 크기는?",
  ["8 × 8", "6 × 6", "5 × 5"], 1,
  "(8 + 0 − 3) ÷ 1 + 1 = 6입니다. 패딩 1이면 8로 크기가 유지됩니다(11주 5단계).", "패딩 없이도 크기가 그대로라고 생각하기 쉽습니다.", 1, 0),
 (12, "GRU에서 지난 상태 0.6, 후보 −0.4, 업데이트 문 z = 0.25이면 새 상태는?",
  ["0.35", "0.05", "−0.15"], 0,
  "0.75 × 0.6 + 0.25 × (−0.4) = 0.45 − 0.10 = 0.35. 두 값을 3 : 1로 섞습니다(12주 5단계).", "z와 1 − z를 거꾸로 곱하기 쉽습니다(−0.15).", 0, 0),
 (13, "8 × 8 정답 상자와, 가로로 2픽셀 옮긴 예측 상자의 IoU는?",
  ["0.75", "0.6", "0.5"], 1,
  "겹친 넓이 6 × 8 = 48, 합친 넓이 64 + 64 − 48 = 80 → 48 ÷ 80 = 0.6입니다(13주 1단계).", "겹친 넓이를 한 상자 넓이(64)로 나누기 쉽습니다(0.75).", 0, 1),
 (14, "대규모 언어 모델이 회사 정책 숫자를 지어내지 않게 하는 방법으로 알맞은 것은?",
  ["모델을 더 크게 만든다", "관련 문서를 찾아 그 근거로 답하게 한다(RAG)", "온도를 높인다"], 1,
  "언어 모델은 그럴듯한 다음 말을 낼 뿐 회사 정책을 확인하지 않습니다. 근거 문서를 찾아 함께 주고, 근거를 보여 사람이 확인합니다(14주 6단계).", "큰 모델은 다 안다는 생각 — 우리 회사의 최신 정책은 배운 적이 없습니다.", 1, 1),
 (15, "Q = 2, 보상 r = −1, 다음 자리 최대 Q = 5, α = 0.5, γ = 0.9일 때 Q-학습으로 고친 Q는?",
  ["2.75", "3.5", "1.5"], 0,
  "목표 = −1 + 0.9 × 5 = 3.5, 차이 1.5의 절반을 더해 2 + 0.75 = 2.75입니다(15주 3단계).", "목표값(3.5)을 그대로 새 Q로 쓰기 쉽습니다. α만큼만 옮깁니다.", 0, 1),
]
SCORE = {"sia": {"퀴즈": 36, "의뢰 A": 6, "의뢰 B": 6, "의뢰 C": 6}, "moa": {"퀴즈": 28, "의뢰 A": 20, "의뢰 B": 16, "의뢰 C": 20}}
SIA_N = sum(1 for q in QUIZ if q[6] == q[3]); MOA_N = sum(1 for q in QUIZ if q[7] == q[3])

TASKS = [
 dict(key="a", who="x1", title="의뢰 A — X1의 공장 카메라 숫자 판독기", trap="sia",
  ask="상자에 적힌 손글씨 숫자를 카메라로 읽는 판독기를 만들어 주세요. 컨베이어가 흔들려서 사진이 위아래·좌우로 한 픽셀쯤 어긋나서 찍혀요.",
  cells=("a_sia", "a_moa"), names=("시아판 하루", "모아판 하루"),
  q="두 답안 중 함정이 있는 쪽과 그 이유는?",
  opts=["모아판 — 깨끗한 시험 사진 정확도가 더 낮아서", "시아판 — 의뢰서가 말한 '흔들려 어긋난 사진'으로 시험하지 않았고, 그 조건에서 다층 신경망이 무너짐", "둘 다 정상"], ans=1,
  exp=f"시아판은 깨끗한 시험 사진에서 {A['sia_clean']:.3f}이지만, 1픽셀씩 어긋난 카메라 사진에서는 {A['sia_cam']:.3f}입니다. 모아판(합성곱 + 1픽셀 이동 증강)은 깨끗한 사진 {A['moa_clean']:.3f}, 카메라 사진 {A['moa_cam']:.3f}입니다.",
  whys=["깨끗한 사진 점수는 이 의뢰의 사용 조건이 아닙니다.", None, "시아판의 카메라 사진 결과를 보세요."],
  fix="시험 사진을 의뢰서 조건대로(±1픽셀 어긋남) 만들어 평가하고, 학습에 옮긴 사진을 더하거나(증강, 13주) 위치에 덜 민감한 합성곱 신경망(11주)을 씁니다. 보고서에는 '어떤 조건으로 시험했는지'를 함께 적습니다."),
 dict(key="b", who="x2", title="의뢰 B — X2의 내년 흑점 수 예측", trap="sia",
  ask="저희 위성 통신 서비스는 흑점이 많은 해에 장애가 늘어요. 해마다 연말에, 지금까지의 흑점 기록으로 내년 흑점 수를 예측해 주세요.",
  cells=("b_sia", "b_moa"), names=("시아판 하루", "모아판 하루"),
  q=f"시아판은 검증 RMSE {B['sia_val']}, 모아판은 {B['moa_val']}를 보고했습니다. 함정이 있는 쪽과 그 이유는?",
  opts=["모아판 — 검증 오차가 두 배나 커서", "시아판 — '앞뒤 5년 평균'에 맞힐 해와 그 뒤 해의 값이 들어 있어, 연말에 내년을 예측할 때는 구할 수 없는 특징을 썼고 해를 섞어 검증함", "둘 다 정상 — 둘 다 선형 회귀라서"], ans=1,
  exp=f"시아판의 {B['sia_val']}는 미래 값이 섞인 특징 덕분입니다. 실제로 구할 수 있는 값(지난 5년 평균)으로 1980년 이후 {B['nfut']}해를 예측하면 RMSE {B['sia_use']} — '작년 값 그대로'({B['naive']})보다 나쁩니다. 모아판은 지난 11년 값만 쓰고 시간 순서로 검증해 {B['moa_val']}를 보고했고, 실제로 써 보니 {B['moa_use']}였습니다.",
  whys=["정직한 검증의 큰 숫자가 부풀린 작은 숫자보다 낫습니다.", None, "같은 모델이라도 특징과 검증 방법이 다릅니다."],
  fix="특징은 '예측하는 순간 이미 아는 값'만 씁니다(지난 해들의 값, 지난 5년 평균). 시계열은 해를 섞지 말고 과거로 배우고 그 뒤 해로 검증합니다(12주). 보고서에는 '작년 값 그대로' 같은 기준선을 함께 적습니다."),
 dict(key="c", who="x3", title="의뢰 C — X3의 창고 운반 로봇", trap="sia",
  ask="창고 바닥을 오가는 운반 로봇의 경로를 배우게 해 주세요. 바닥이 미끄러워서 바퀴가 가끔(열 번에 한 번쯤) 엉뚱한 쪽으로 미끄러져요. 중간의 컨베이어 틈에 빠지면 사고예요.",
  cells=("c_sia", "c_moa"), names=("시아판 하루", "모아판 하루"),
  q="시아판은 '최단 경로, 사고 0%'를, 모아판은 '조금 돌아가지만 사고 3% 안팎'을 보고했습니다. 함정이 있는 쪽과 그 이유는?",
  opts=["모아판 — 길이 더 길어서", "시아판 — 미끄러짐이 없는 시뮬레이터에서 배우고 그대로 평가해, 의뢰서의 '미끄러운 바닥'에서 틈 옆 최단 길이 사고를 냄", "둘 다 정상 — 둘 다 Q-학습이라서"], ans=1,
  exp=f"시아판은 시뮬레이터에서 평균 보상 {Cc['sia_sim']}(사고 0)이지만, 미끄러짐 10%인 실제 창고에서 1,000번 운반하면 평균 {Cc['sia_real']}, 틈에 빠진 운반 {Cc['sia_fall']:.3f}입니다. 모아판은 미끄러짐을 넣은 시뮬레이터에서 배워 평균 {Cc['moa_real']}, 사고 {Cc['moa_fall']:.3f}입니다.",
  whys=["실제 조건에서는 조금 긴 길이 덜 잃습니다.", None, "같은 Q-학습이라도 배운 환경이 다릅니다."],
  fix="시뮬레이터에 의뢰서의 조건(미끄러짐 10%)을 넣어 배우고, 그 조건으로 평가합니다. 결과가 들쭉날쭉한 환경에서는 학습률 α를 작게 하고 더 오래 배웁니다(15주). 실제 투입 전에는 사람이 지켜보는 시험 운행을 합니다."),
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
{scimg(f"lv_fin_t{X}", T["title"] + " — 연구소 식구 그림")}<div class="mission"><h3>의뢰서</h3>{say(T["who"], "think", esc(T["ask"]))}</div>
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
 ("aba", "proud", f"삐빅! 평가단장 주판봇입니다! 의뢰 A는 시아판 {A['sia_clean']:.3f}, 모아판 {A['moa_clean']:.3f} — 시아판 승! 의뢰 B도 검증 오차 {B['sia_val']} 대 {B['moa_val']} — 시아판 압승! 의뢰 C는 최단 경로·사고 0%인 시아판 승!"),
 ("x1", "think", f"의뢰 A, 저희 카메라 사진으로 돌려 봤어요. 시아판은 {A['sia_cam']:.3f} — 열 상자 중 여섯을 잘못 읽어요. 모아판 {A['moa_cam']:.3f}이 합격입니다."),
 ("x2", "doubt", f"의뢰 B는 연말에 내년을 예측하려니 시아판 특징의 '내년·내후년 값'을 구할 수가 없었어요. 구할 수 있는 값으로 돌리니 {B['sia_use']}, 작년 값 그대로({B['naive']})보다 나빠요."),
 ("x3", "shock", f"의뢰 C, 실제 창고에서 시아판 로봇은 네 번에 한 번꼴({Cc['sia_fall']:.3f})로 틈에 빠졌어요. 모아판은 {Cc['moa_fall']:.3f}예요.")])}</div>
<h3>② 하루 기록표</h3><div class="scroll"><table class="tbl"><tr><th>항목</th><th>배점</th><th>시아판 하루</th><th>모아판 하루</th></tr>{rows}
<tr><th>합계</th><th>100</th><th>{ts}</th><th>{tm}</th></tr></table></div>
<p class="note">배점 기준(교수용 상세는 <a href="answers_final.html">정답·배점표</a>): 퀴즈는 문항당 4점. 의뢰는 '현장에서 쓸 수 있는 결과' 12점 + '과정과 근거' 8점. 시아판은 세 의뢰 모두 의뢰서의 사용 조건(흔들리는 카메라, 연말 예측, 미끄러운 바닥)을 시험에 넣지 않아 결과를 쓸 수 없어 근거 점수 6점만. 모아판 의뢰 B는 결과는 쓸 수 있으나 보고서에 기준선('작년 값 그대로')을 함께 적지 않아 근거 4점 감점.</p>
<h3>③ 초파리 검증</h3><div class="dialog">{talk([
 ("fly", "doubt", "주판봇 단장, 세 의뢰 모두 '깨끗한 조건의 숫자'로 판정했어. 의뢰서마다 사용 조건이 적혀 있었어 — 흔들리는 카메라, 연말에 쓰는 예측, 미끄러운 바닥."),
 ("fly", "spark", f"의뢰 B에서 검증 {B['sia_val']}는 미래가 새어 들어간 숫자야. 정직하게 잰 {B['moa_val']}가 실제로는 {B['moa_use']}로 더 잘 맞았어. 기록표 숫자는 노트북에서 직접 돌린 값과 모두 맞아."),
 ("aba", "sad", "삐… 삐빅. 단장 판정 정정합니다. 기록표대로 갑니다.")])}</div>
<h3>④ 박사 판정</h3><div class="dialog">{talk([
 ("dr", "proud", f"최종 보스전 결과 — 모아판 하루 {tm}점, 시아판 하루 {ts}점. 모아판의 승리다. 중간 보스와 승자가 바뀌었다."),
 ("dr", "think", "시아판은 이론 퀴즈를 거의 다 맞혔지만, 세 의뢰 모두 '실험실 조건'에서만 재고 보고했다. 모아판은 중간에서 배운 대로 의뢰서의 사용 조건부터 검증을 설계했다 — 계산 실수 몇 개보다 그 습관이 현장에서 더 중요하다."),
 ("moa", "spark", "이겼다! 중간 때 진 이유를 기말 내내 붙들고 있었어요. '무엇으로 검증하나'부터!"),
 ("sia", "sad", "숫자는 다 맞게 계산했는데… 시험 조건을 의뢰서에서 읽었어야 했어요.")])}</div></div></section>'''

HERO = f'''<header class="hero boss" id="hero"><div class="wrap two"><div>
<p class="kicker">하루봇 3 · 판단 편 · 최종 보스</p>
<h1>최종 보스 — 현장 투입 허가 시험<br><small>시아판 하루 대 모아판 하루 · 9~15주 중심, 전체</small></h1>
<p class="lead">판단 회로판 열다섯 자리가 모두 찼습니다. 이제 하루봇 3을 <b>혼자 현장에 투입해도 되는지</b> 마지막으로 시험합니다. ① 퀴즈 10문항, ② X1·X2·X3의 현장 의뢰 세 건(한쪽 답안에는 함정이 있고, <b>함정 버전도 실제로 돌린 숫자</b>입니다), ③ 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정. 중간 보스에서는 시아판이 이겼습니다.</p>
<p class="note">시험 범위: 9주 신경망 · 10주 역전파 · 11주 딥러닝과 CNN · 12주 RNN·LSTM·GRU · 13주 컴퓨터 비전 · 14주 자연어 처리와 LLM · 15주 강화학습, 그리고 1~8주의 검증 습관(기준선·교차검증·시험 조건)</p></div>
<div class="center">{hb2_svg("live", "spark", "big", "하루봇 3: 판단 회로판 열다섯 자리가 모두 찬 모습")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 도구 <b class="hb-cnt">0</b>/15 · 하루 신뢰 <span class="panicbar"><i style="width:0%"></i></span><b class="hb-panic">0%</b></p></div></div>{chimg("ch_fin", "최종 보스 — 연구소 식구 그림")}</header>'''

STORY = [("aba", "proud", "삐빅! 판단 회로판 완성 기념, 현장 투입 허가 시험! 평가단장은 이번에도 저, 주판봇!"),
         ("moa", "spark", "중간 때는 졌지만, 이번엔 의뢰서부터 읽을 거예요. '어디서, 어떻게 쓰이나'!"),
         ("sia", "smile", "시아판 하루 선배는 이론이 완벽해요. 9주부터 15주까지 식은 다 들어 있어요!"),
         ("haru", "spark", "신뢰 게이지 100%… 그런데 현장에 혼자 나가도 되는지는 오늘 결정된대요."),
         ("dr", "think", "도구가 다 있다고 현장에 나가는 것이 아니다. 의뢰서의 조건에서 그 도구가 작동하는지를 본다.")]

W = dict(week="기말", file="final_boss.html", nb="notebooks/final_exam.ipynb", zone="최종 보스", mood="spark", item_name="최종 보스(도구 없음)",
 h1="최종 보스 — 현장 투입 허가 시험", h1sub="시아판 하루 대 모아판 하루 — 퀴즈, 현장 의뢰, 채점",
 three=["9~15주에 배운 판단 도구를 퀴즈 10문항과 현장 의뢰 세 건으로 점검합니다.",
        "실험실에서 높은 점수가 현장에서도 그대로일 거라는 가정이 가장 흔한 함정입니다. 의뢰서의 사용 조건으로 시험해야 합니다.",
        "흔들리는 카메라(시험 조건), 미래가 섞인 특징(시계열 누출), 시뮬레이터와 다른 실제 환경 — 세 가지 함정을 직접 찾아 고칩니다."],
 yearline="9~15주: 1958 퍼셉트론 → 1986 역전파 → 1998·2012 CNN → 1997 LSTM → 2015 FCN·2016 YOLO → 2017 트랜스포머·2020 RAG → 1989 Q-학습·2015 DQN",
 story=STORY,
 levels=[
  dict(n=1, title="퀴즈 10문항", tag="이론 · 9~15주", open="먼저 혼자 풀어 보세요. 다 풀면 답안지를 열어 해설과 흔한 오해, 시아판·모아판의 답을 봅니다.",
       words="문항마다 고르기 → <b>답안지 열기</b> → 해설 · 흔한 오해 · 두 하루의 답", fx="", why=("", "", "9~15주의 핵심 계산과 개념을 한 문항씩 확인합니다.", "모의고사를 먼저 풀고 해설을 보는 순서입니다."),
       tryit=f"시아판 {SIA_N}문항, 모아판 {MOA_N}문항을 맞혔습니다.", field="현장 면접의 기술 질문도 이런 개념 확인으로 시작합니다.",
       talk=[("dr", "think", "먼저 혼자 풀어라."), ("fly", "doubt", "모아는 계산, 시아는 상자 넓이를 조심해.")], panel="", codes=[],
       explain=["시아판은 문항 8(IoU)에서 겹친 넓이를 한 상자 넓이로 나눠 틀렸습니다.", "모아판은 문항 2(편향 빠뜨림), 6(패딩), 10(α 빠뜨림)에서 계산을 틀렸습니다."],
       limit="퀴즈는 개념 확인용이라 실제로 만드는 능력은 의뢰에서 봅니다.", check=("문항 8의 정답은?", ["0.75", "0.6", "0.5"], 1, "48 ÷ 80 = 0.6", [None, None, None])),
  dict(n=2, title="의뢰 A — X1의 공장 카메라 숫자 판독기", tag="실습 · 9·11·13주", open=TASKS[0]["ask"], words="깨끗한 사진과 흔들린 사진으로 두 답안 비교 → 함정 찾기 → 고치기",
       fx="시험 조건 = 사용 조건", why=("", "", "실험실 시험 점수와 현장 점수가 다른 장면을 봅니다.", "정지 사진으로만 연습한 사진사가 달리는 차를 찍는 것과 같습니다."),
       tryit=f"카메라 사진: 시아판 {A['sia_cam']:.3f}, 모아판 {A['moa_cam']:.3f}.", field="공장 카메라·스캐너는 늘 조금씩 어긋나게 찍습니다.",
       talk=[("x1", "think", "흔들리는 카메라로 읽어야 해요.")], panel="a", codes=["a_sia", "a_moa"],
       explain=[TASKS[0]["exp"]], limit="1픽셀 이동만 넣은 단순한 흔들림입니다.", check=(TASKS[0]["q"], TASKS[0]["opts"], 1, TASKS[0]["exp"], TASKS[0]["whys"])),
  dict(n=3, title="의뢰 B — X2의 내년 흑점 수 예측", tag="실습 · 12주", open=TASKS[1]["ask"], words="같은 선형 회귀 두 답안 → 특징과 검증 순서 비교 → 실제로 써 본 1980년 이후 결과",
       fx="특징 = 예측하는 순간 아는 값만", why=("", "", "검증 숫자가 좋아도 실제로 쓸 수 없는 특징이면 소용없다는 것을 봅니다.", "시험 문제의 답이 문제지에 인쇄된 모의고사입니다."),
       tryit=f"실제로 써 보면 시아판 {B['sia_use']}, 모아판 {B['moa_use']}, 작년 값 그대로 {B['naive']}.", field="매출·수요 예측에서 '그달 전체 평균' 같은 특징이 미래를 몰래 담는 일이 흔합니다.",
       talk=[("x2", "doubt", "연말에 내년을 예측해야 해요.")], panel="b", codes=["b_sia", "b_moa"],
       explain=[TASKS[1]["exp"]], limit="1980~2006년 27해의 한 번 실험입니다.", check=(TASKS[1]["q"], TASKS[1]["opts"], 1, TASKS[1]["exp"], TASKS[1]["whys"])),
  dict(n=4, title="의뢰 C — X3의 창고 운반 로봇", tag="실습 · 15주", open=TASKS[2]["ask"], words="같은 Q-학습 두 답안 → 미끄러운 실제 창고에서 1,000번 운반 → 함정 찾기",
       fx="배우는 환경 = 쓰는 환경", why=("", "", "시뮬레이터와 실제가 다르면 배운 정책이 위험해지는 장면을 봅니다.", "마른 길에서만 연습한 운전자가 빙판길에 나가는 것과 같습니다."),
       tryit=f"실제 창고에서 틈에 빠진 운반 비율: 시아판 {Cc['sia_fall']:.3f}, 모아판 {Cc['moa_fall']:.3f}.", field="로봇은 시뮬레이터에서 배워 현장으로 옮기는 경우가 많아, 두 환경의 차이가 가장 큰 위험입니다.",
       talk=[("x3", "shock", "바닥이 미끄러워요.")], panel="c", codes=["c_sia", "c_moa"],
       explain=[TASKS[2]["exp"]], limit="미끄러짐을 '10% 무작위 방향'으로 단순하게 흉내 냈습니다.", check=(TASKS[2]["q"], TASKS[2]["opts"], 1, TASKS[2]["exp"], TASKS[2]["whys"])),
  dict(n=5, title="채점과 판정", tag="평가단 → 하루 기록표 → 초파리 검증 → 박사 판정", open="평가단 의견, 기록표, 검증, 판정 순서로 점수를 정합니다.",
       words="결과 12점 + 과정·근거 8점(의뢰당), 퀴즈 문항당 4점", fx="", why=("", "", "숫자를 근거로 채점하고, 성급한 판정은 검증으로 바로잡습니다.", "심판이 판정하고 비디오 판독으로 확인하는 순서입니다."),
       tryit=f"모아판 {sum(SCORE['moa'].values())}점, 시아판 {sum(SCORE['sia'].values())}점.", field="현장 평가도 결과와 과정을 함께 봅니다.",
       talk=[("aba", "proud", "시아판 압승!"), ("fly", "doubt", "의뢰서의 사용 조건부터 맞춰 봐.")], panel="", codes=[],
       explain=["주판봇의 '세 의뢰 모두 시아판 승'은 초파리 검증에서 정정되었습니다."], limit="배점은 이 수업을 위해 정한 기준입니다.", check=("시아판이 세 의뢰에서 공통으로 놓친 것은?", ["모델 크기", "의뢰서의 사용 조건으로 시험하기", "학습률"], 1, "흔들리는 카메라, 연말 예측, 미끄러운 바닥 — 모두 의뢰서에 적힌 조건이었습니다.", [None, None, None])),
 ],
 mission=dict(ask="세 의뢰서 모두", intro="사용 조건 + 검증 방법"), ai=dict(claim="의뢰 B는 시아판의 검증 RMSE가 9.8로 모아판 21.3의 절반이므로 시아판이 더 좋은 예측기입니다.", a="시아판의 특징에는 맞힐 해와 그 뒤 해의 값이 들어 있어 검증 숫자가 부풀려졌습니다. 실제로 연말에 쓸 수 있는 값으로 예측하면 49.0으로, 정직하게 검증한 모아판(실제 15.4)보다 세 배 넘게 빗나갑니다."),
 like=dict(same="시험은 배운 것을 처음 보는 문제에 써 보는 일입니다.", diff="모델은 실험실과 현장의 차이를 스스로 알아채지 못합니다. 시험 조건을 현장에 맞추는 일은 사람이 해야 합니다."),
 quiz=dict(q="의뢰 C에서 시아판의 함정은?", opts=[("미끄러짐 없는 시뮬레이터에서 배우고 그대로 평가함", None), ("학습률이 너무 큼", None), ("상태가 너무 많음", None)], ans=0),
 next_q="",
)

META = dict(week="기말", title="최종 보스 — 현장 투입 허가 시험 · 하루봇 3 판단 편",
            desc="머신러닝 기본서 기말고사. 시아판 하루와 모아판 하루가 9~15주 퀴즈 10문항과 X1·X2·X3의 현장 의뢰 세 건(흔들리는 카메라, 미래가 섞인 시계열 특징, 시뮬레이터와 다른 미끄러운 바닥)을 풀고, 평가단·하루 기록표·초파리 검증·박사 판정을 받습니다.",
            foot="데이터: scikit-learn 손글씨 숫자(8×8), 연간 흑점 수(1700~2008, statsmodels), 이 시리즈를 위해 만든 4 × 12 격자 창고. 숫자는 모두 노트북에서 실제로 실행한 값이며, 배점 기준은 이 수업을 위해 정한 것입니다.")

DEMO = {"a": "깨끗한 사진·카메라 사진 정확도와, 시아판이 틀리고 모아판이 맞힌 카메라 사진", "b": "1980년 이후 실제 흑점 수와 두 답안의 예측", "c": "두 답안이 배운 길과 실제 창고 1,000번 운반 결과"}
WEIGHT = {1: 1.2, 2: 1.0, 3: 1.0, 4: 1.0, 5: 0.8}

def lecture_data(): return WL.lecture_data(W, CW.CELLS, DEMO, WEIGHT)

def body():
    quiz = f'''<section id="exam-quiz" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:18px"><h2>① 퀴즈 10문항 — 먼저 풀고, 답안지를 연다</h2>
<p class="note">문항마다 답을 고르면 표시만 해 둡니다. 다 고른 뒤 아래 <b>답안지 열기</b>를 누르면 정답·해설·흔한 오해와 시아판·모아판 하루의 답이 나옵니다.</p>
{quiz_html()}<div class="btns"><button type="button" class="btn" id="xq-open" data-who="시아판 하루 {SIA_N} / 10 · 모아판 하루 {MOA_N} / 10">답안지 열기</button><span id="xq-score" class="note" aria-live="polite"></span></div></div></section>'''
    tasks = '<section id="exam-tasks"><div class="wrap"><h2>② 현장 의뢰 세 건 — 함정 찾고 고치기</h2><p class="note">두 답안 모두 노트북에서 실제로 돌렸습니다. 결과 숫자와 코드를 보고 함정이 있는 쪽을 찾으세요. 노트북 <a href="notebooks/final_exam.ipynb">final_exam.ipynb</a>를 Colab에서 열어 직접 고쳐 돌려 볼 수 있습니다.</p></div></section>' + "".join(task_html(T) for T in TASKS)
    outro = f'''<section id="outro"><div class="wrap"><h2>아웃트로 — 현장 투입 허가</h2><div class="dialog">{talk([
 ("dr", "proud", "판정을 마치며 — 하루봇 3의 현장 투입을 허가한다. 조건은 하나. 의뢰서의 사용 조건으로 시험한 결과를 늘 함께 보고할 것."),
 ("haru", "spark", "신뢰 게이지 100%! 도구 열다섯 개보다, 그 도구를 '어디서 어떻게 쓸지' 묻는 습관이 저를 현장에 내보내 줬어요."),
 ("x1", "spark", "규칙을 손으로 쓰던 1주가 엊그제 같은데… 이제 정답이 없는 로봇 일까지 맡길 수 있게 됐네요."),
 ("x2", "think", "숫자 하나보다 '그 숫자를 무엇으로 쟀는지'를 먼저 물을게요. 기준선도요."),
 ("x3", "smile", "다음 의뢰는 진짜 현장에서 만나요."),
 ("fly", "doubt", "<b>마지막 질문.</b> 정답도 보상도 없는 일을 만났을 때 — 우리는 무엇부터 정해야 할까? 그 답은 여러분의 첫 현장에서.")])}
<p class="next"><a href="index.html">처음 화면으로 — 판단 회로판 다시 보기</a> · <a href="w15_reinforcement_q.html">← 15주</a> · <a href="answers_final.html">교수용 정답·배점표</a></p></div></section>'''
    refs = WL.refs(dict(refs=["이 시험의 문항과 의뢰는 9~15주 페이지의 실험을 바탕으로 새로 만들었습니다.",
        "Kaufman, S., Rosset, S., Perlich, C., &amp; Stitelman, O. (2012). Leakage in data mining: Formulation, detection, and avoidance. ACM TKDD, 6(4), 1–21. (미래 정보 누출)",
        "Hyndman, R. J., &amp; Athanasopoulos, G. (2021). Forecasting: Principles and Practice (3rd ed.), 5.10 Time series cross-validation. OTexts. https://otexts.com/fpp3/",
        "Tobin, J., et al. (2017). Domain randomization for transferring deep neural networks from simulation to the real world. IROS, 23–30. (시뮬레이터와 실제의 차이)",
        "Hendrycks, D., &amp; Dietterich, T. (2019). Benchmarking neural network robustness to common corruptions and perturbations. ICLR. (흔들림·잡음에 대한 강건성)"]))
    return HERO + MD.section("기말") + WL.story(dict(story_title="시험 전날", story=STORY, story_note="최종 보스전에는 판단 도구가 없습니다. 대신 열다섯 도구가 현장 조건에서 제대로 작동하는지 점검합니다.")) + WL.cast() + quiz + tasks + grade_html() + outro + refs

def build():
    js = (ROOT / "engine_fin.js").read_text(encoding="utf-8").replace("/*COMMON*/", (ROOT / "engine_common.js").read_text(encoding="utf-8"))
    nav = [("#exam-quiz", "퀴즈"), ("#exam-tasks", "의뢰"), ("#grade", "채점"), ("answers_final.html", "정답·배점")]
    return page(META, body(), js, ("WFIN", dict(PANEL)), nav)

def build_answers():
    rows = "".join(f'<tr><td>{i + 1}</td><td>{wk}주</td><td>{esc(opts[a])}</td><td>{esc(exp)}</td><td>{"⭕" if s == a else "❌"}</td><td>{"⭕" if m == a else "❌"}</td></tr>'
                   for i, (wk, q, opts, a, exp, myth, s, m) in enumerate(QUIZ))
    trs = "".join(f'<tr><td>{esc(T["title"])}</td><td>{esc(T["opts"][T["ans"]])}</td><td>{esc(T["exp"])}</td><td>{T["fix"]}</td></tr>' for T in TASKS)
    body = f'''<header class="hero"><div class="wrap"><p class="kicker">하루봇 3 · 판단 편 · 교수용</p><h1>최종 보스 — 정답·배점표</h1>
<p class="lead">수업에서 학생에게 시험 페이지를 먼저 풀게 한 뒤 쓰는 정답과 배점입니다. 배점은 바꿔 쓰셔도 됩니다.</p></div></header>
<section><div class="wrap"><h2>퀴즈 10문항 (문항당 4점, 40점)</h2><div class="scroll"><table class="tbl"><tr><th>#</th><th>범위</th><th>정답</th><th>해설</th><th>시아판</th><th>모아판</th></tr>{rows}</table></div></div></section>
<section class="band"><div class="wrap"><h2>현장 의뢰 세 건 (의뢰당 20점 = 결과 12 + 과정·근거 8)</h2><div class="scroll"><table class="tbl"><tr><th>의뢰</th><th>함정</th><th>실행 숫자</th><th>고치는 법</th></tr>{trs}</table></div>
<ul><li><b>결과 12점</b>: 의뢰서의 사용 조건(흔들리는 카메라, 연말에 쓰는 예측, 미끄러운 바닥)에서 쓸 수 있는 성적.</li>
<li><b>과정·근거 8점</b>: 시험 조건이 사용 조건과 같은지, 특징이 예측 시점에 구할 수 있는 값인지, 기준선과 함께 보고했는지.</li>
<li>부분 점수 예: 의뢰서의 사용 조건으로 시험하지 않아 결과를 쓸 수 없음(A·B·C 시아판) 6점, 결과는 쓸 수 있으나 기준선을 보고하지 않음(B 모아판) 16점.</li></ul></div></section>
<section><div class="wrap"><h2>합계</h2><table class="tbl"><tr><th></th><th>퀴즈</th><th>A</th><th>B</th><th>C</th><th>합계</th></tr>
<tr><td>시아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["sia"].values())}<td><b>{sum(SCORE["sia"].values())}</b></td></tr>
<tr><td>모아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["moa"].values())}<td><b>{sum(SCORE["moa"].values())}</b></td></tr></table>
<p class="note">중간 보스(시아판 82 : 모아판 60)와 승자가 바뀌도록 설계했습니다 — 이론 점수와 현장 습관의 차이를 보여 주기 위해서입니다. <a href="final_boss.html">← 시험 페이지로</a></p></div></section>'''
    meta = dict(week="기말", title="최종 보스 정답·배점표 · 하루봇 3 판단 편", desc="교수용 기말고사 정답과 배점 기준.", foot="배점 기준은 이 수업을 위해 정한 것입니다.")
    return page(meta, body, "", None, [("final_boss.html", "시험 페이지"), ("index.html", "처음 화면")])
