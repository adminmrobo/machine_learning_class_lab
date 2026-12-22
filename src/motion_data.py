# -*- coding: utf-8 -*-
"""주차별 애니메이션 대시보드 장면 (motion.js가 그림).
숫자가 들어간 장면은 out/wNN.json·out/wNN_panel.json(노트북에서 실제로 돌린 값)이나 data/*.csv에서 빌드 때 계산합니다.
식으로 원리만 보여 주는 장면(등고선, 분포 그림 등)은 캡션에 '예시'라고 밝힙니다."""
import csv, json, math, random
import numpy as np
from build import ROOT, REPO

def P(w):
    name = f"w{w:02d}" if isinstance(w, int) else {"중간": "wmid", "기말": "wfin"}.get(w, f"w{w}")
    try: return json.loads((ROOT / "out" / f"{name}_panel.json").read_text(encoding="utf-8"))
    except FileNotFoundError: return {}
def r(v, d=3): return round(float(v), d)
def down(a, n=60):
    a = list(a)
    g = lambda x: float(f"{float(x):.4g}")
    if len(a) <= n: return [g(x) for x in a]
    return [g(a[int(round(i * (len(a) - 1) / (n - 1)))]) for i in range(n)]
SP = {"Bream": "도미", "Roach": "로치", "Whitefish": "화이트피시", "Parkki": "파르키", "Perch": "농어", "Pike": "강꼬치", "Smelt": "빙어"}

def fish():
    with open(REPO / "data" / "fish_market_full.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def digit8(k=0):
    from sklearn.datasets import load_digits
    d = load_digits(); return d.images[k] / 16.0, d.images

def kicker(): return "하루봇 3 · 판단 편 · 한눈에 보기"


# ---------------------------------------------------------------- 처음 화면 카드판
import data_common as _C
CARD_ICON = {1: "neuron", 2: "scatter", 3: "descent", 4: "scatter", 5: "tensor", 6: "optim", 7: "mlp", 8: "scatter", "중간": "boss",
             9: "neuron", 10: "mlp", 11: "conv", 12: "rnn", 13: "resnet", 14: "attn", 15: "gpt", "기말": "boss"}
def cards():
    cs = []
    for w, f, t, s, it, part, pub in _C.WEEKS:
        h, _, sub = t.partition(" — ")
        cs.append(dict(w=w, h=h, s=sub or s, icon=CARD_ICON.get(w, "neuron"), href=f if pub else "", boss=it is None))
    return dict(kicker="하루봇 3 · 판단 편 · 15주 한 장 요약", title="15주, 판단 도구 열다섯 개", sub="카드에 마우스를 올리거나 누르면 그 주로 갑니다", cards=cs)

WEEKS = {}
# ---------------------------------------------------------------- 1주
def O(w):
    try: return json.loads((ROOT / "out" / f"w{w:02d}.json").read_text(encoding="utf-8"))
    except FileNotFoundError: return {}

def w01():
    D = P(1)
    acc = D.get("acc", [0, 0, 0]); cur = D.get("curve", [])
    return dict(title="1주 — 규칙 대신 데이터로 판단한다", kicker=kicker(), scenes=[
     dict(t="nest", name="인공지능 ⊃ 머신러닝 ⊃ 딥러닝", lv=1, dur=8,
          rings=[["인공지능", "사람처럼 판단하는 기계 전체"], ["머신러닝", "규칙을 데이터에서 배움"], ["딥러닝", "깊은 신경망으로 배움"]],
          cap=[[0, "가장 바깥이 <b>인공지능</b>입니다. 손으로 쓴 규칙(IF … THEN …)도 인공지능입니다."], [.3, "그 안의 <b>머신러닝</b>은 규칙을 사람이 쓰지 않고 <b>데이터에서 배웁니다</b>. 이 책의 주제입니다."], [.55, "가장 안쪽 <b>딥러닝</b>은 깊은 신경망을 쓰는 머신러닝입니다(하루봇 2의 주제, 이 책 11~14주)."]]),
     dict(t="flow", name="머신러닝의 처리 과정 — 학습 단계와 추론 단계", lv=1, dur=9,
          blocks=[["학습 데이터", "물고기 111마리", .45, 1, "cyan"], ["특징 추출", "길이·높이·너비", .45, 1, "teal"], ["학습", "종마다 평균", .5, 2, "orange"], ["모델", "판단 규칙", .5, 1, "yellow"], ["추론", "새 물고기 48마리", .45, 1, "violet"], ["평가", "시험 정확도", .45, 1, "green"]],
          cap=[[0, "<b>학습 단계</b>: 정답이 붙은 데이터에서 특징을 뽑아 판단 규칙(모델)을 만듭니다."], [.5, "<b>추론 단계</b>: 처음 보는 물고기에 같은 규칙을 적용하고, 맞혔는지 시험 데이터로 잽니다."]]),
     dict(t="bars", name="손 규칙 대 데이터로 배운 규칙 — 시험용 48마리", lv=1, dur=8, max=1, dec=3,
          rows=[["기준선(농어만)", acc[0], "dim"], ["X1의 손 규칙", acc[1], "orange"], ["배운 규칙(평균)", acc[2], "teal"]], ref=[acc[0], "기준선"],
          cap=[[0, f"아무것도 배우지 않고 '농어'만 외쳐도 <b>{acc[0]:.3f}</b>입니다. 이것이 기준선입니다."], [.4, f"X1이 몇 년 동안 보고 쓴 손 규칙은 <b>{acc[1]:.3f}</b>, 데이터로 1초 만에 배운 가장 단순한 규칙(종마다 평균)은 <b>{acc[2]:.3f}</b>."], [.75, "이번엔 사람이 이겼습니다. 그런데 새 종이 들어오거나 카메라가 바뀌면? 손 규칙은 사람이 다시 써야 하고, 배운 규칙은 다시 배우면 됩니다."]]),
     dict(t="pair", name="물고기 한 마리 = 벡터 하나", lv=2, dur=8, tt="측정한 물고기 (첫 마리, 도미)", bt="열벡터 x (n = 3)",
          top=[["길이 25.4cm", "몸길이"], ["높이 11.52cm", "등~배"], ["너비 4.02cm", "옆 두께"]],
          bot=[["x₁ = 25.4", "첫째 성분"], ["x₂ = 11.52", "둘째 성분"], ["x₃ = 4.02", "셋째 성분"]],
          cap=[[0, "측정값을 순서대로 세워 적으면 <b>벡터</b>가 됩니다."], [.5, "159마리를 열로 나란히 붙이면 3 × 159 <b>행렬</b> X. 거리·내적·평균이 모두 이 표기로 계산됩니다."]]),
     dict(t="means", name="표본마다 다른 평균 — 표본이 클수록 덜 흔들린다", lv=3, dur=10, groups=D.get("means", {}), pop=D.get("pop", 0), lo=18, hi=40, unit="cm",
          cap=[[0, "159마리를 모집단으로 보고, 표본을 200번씩 뽑아 길이 평균을 찍었습니다(노트북 실행값)."], [.3, "5마리씩 뽑으면 평균이 크게 흔들립니다."], [.6, "50마리씩이면 모집단 평균(노란 선) 근처에 모입니다. 데이터가 적으면 배운 규칙도 이만큼 흔들립니다."]]),
     dict(t="proj", name="특징추출 — 방향 w로 사영해 숫자 하나로", lv=4, dur=11, pts=D.get("pts", []), sep=D.get("sep", [0]), step=3, cls=["농어", "도미"],
          xl="길이(표준화)", yl="높이(표준화)",
          cap=[[0, "도미(주황)와 농어(파랑)를 길이·높이 평면에 놓고, 노란 방향 w 위로 그림자를 내립니다: y = wᵀx."], [.35, "방향을 0°에서 180°까지 돌리면 오른쪽 히스토그램의 겹침이 바뀝니다."], [.75, "분리도가 가장 큰 방향(약 120°)은 '길이에 비해 높이가 얼마나 큰가'입니다 — 몸높이 비율이라는 특징을 데이터가 찾아낸 셈입니다."]]),
     dict(t="kfold", name="5겹 교차검증 — 묶음이 돌아가며 검증을 맡는다", lv=5, dur=9, scores=D.get("cv", []),
          cap=[[0, "학습 데이터를 다섯 묶음으로 나눕니다. 네 묶음으로 배우고, 남은 한 묶음으로 잽니다."], [.5, "다섯 번 돌리면 점수 다섯 개 — 평균과 흔들림을 함께 볼 수 있습니다(노트북 실행값)."]]),
     dict(t="lines", name="복잡도와 과적합 — 다항식 차수에 따른 무게 오차", lv=6, dur=10, log=True, xl="다항식 차수 1 → 6", yl="오차(RMSE, g, 로그 눈금)",
          xt=[[i, str(c[0])] for i, c in enumerate(cur)], series=[["학습 오차", "cyan", [c[2] for c in cur]], ["시험 오차", "orange", [c[3] for c in cur]]],
          ref=[D.get("fly", [0, 0])[1], "초파리 k·L·H·W"],
          cap=[[0, "차수를 올릴수록 학습 오차(파랑)는 계속 줄어듭니다."], [.45, "시험 오차(주황)는 3차까지 줄다가, 5·6차에서 폭발합니다 — <b>과적합</b>."], [.8, "학습 데이터만 보고는 알 수 없습니다. 처음 보는 데이터(또는 교차검증)로 재야 합니다."]]),
    ])

WEEKS[1] = w01

# ---------------------------------------------------------------- 2주
SPK = ["도미", "파르키", "농어", "강꼬치", "로치", "빙어", "화이트피시"]   # sorted 영문 순서: Bream Parkki Perch Pike Roach Smelt Whitefish
def w02():
    D = P(2); A = D.get("acc", {})
    par = D.get("par", {"Bream": [0, 1], "Parkki": [0, 1]}); pr = D.get("prior", {"Bream": .5})
    rte = [[v, 0 if c == "Bream" else 1] for v, c in D.get("rte", [])]
    leg = [SPK[["Bream", "Parkki", "Perch", "Pike", "Roach", "Smelt", "Whitefish"].index(c)] for c in D.get("sp", [])]
    kn = D.get("knn", []); by = D.get("bay", []); cases = ["① 단위 공분산 σ²I", "② 공통 공분산 Σ", "③ 일반 공분산 Σᵢ"]
    cvk = D.get("cvk", {})
    base = dict(pts=D.get("pts", []), xr=D.get("xr", [-2, 3]), yr=D.get("yr", [-2, 2.6]), leg=leg, xl="길이(표준화)", yl="높이(표준화)")
    return dict(title="2주 — 확률로 나눌까, 이웃에게 물을까", kicker=kicker(), scenes=[
     dict(t="bayes1d", name="베이즈 결정규칙 — 사전확률이 경계를 옮긴다", lv=1, dur=11, lo=.39, hi=.52, a=par["Bream"], b=par["Parkki"],
          priors=[pr.get("Bream", .5), 1 - pr.get("Bream", .5)], an="도미 p(r|C)", bn="파르키 p(r|C)", pts=rte, xl="몸높이 비율 r = 높이 ÷ 길이",
          cap=[[0, "몸높이 비율 r 하나로 도미(주황)와 파르키(파랑)를 가릅니다. 곡선은 종마다 r의 분포(가우시안, 학습 데이터로 추정)."], [.3, "사전확률을 같다고(0.5) 보면, 두 곡선이 만나는 곳이 결정경계입니다."], [.5, f"실제로는 도미가 3배 많습니다(사전확률 {pr.get('Bream', .5):.2f}). 곡선에 사전확률을 곱하면 경계가 파르키 쪽으로 밀립니다."], [.8, "아래 점은 시험용 14마리, 빨간 테두리는 틀린 것. 사전확률을 반영하니 시험 정확도가 0.643 → 0.714."]]),
     dict(t="map", name="가우시안 베이즈 — 공분산 가정이 경계 모양을 정한다", lv=3, dur=12, **base,
          frames=[dict(t=cases[i], g=f["g"], kv=[["시험 정확도(측정값 2개)", f"{f['acc']:.3f}", "yellow"]]) for i, f in enumerate(by)],
          cap=[[0, "① 모든 종이 같은 동그란 분포라고 가정 — 평균까지 거리로 판정, 경계는 직선(1주의 평균 규칙과 같은 꼴)."], [.34, "② 모든 종이 같은 타원이라고 가정 — 경계는 여전히 직선이지만 방향이 기울어집니다."], [.67, "③ 종마다 다른 타원 — 경계가 곡선이 됩니다. 정교하지만 종마다 공분산을 따로 추정해야 해 데이터가 많이 필요합니다."]]),
     dict(t="map", name="최근접 이웃 — 가장 가까운 한 마리를 따라 한다", lv=4, dur=8, **base,
          frames=[dict(t="K = 1", g=kn[0]["g"], kv=[["시험 정확도(측정값 2개)", f"{kn[0]['acc']:.3f}", "yellow"]])] if kn else [],
          cap=[[0, "1-NN은 학습 데이터 111마리를 모두 기억하고, 새 물고기는 가장 가까운 한 마리의 종을 따릅니다."], [.5, "경계가 들쭉날쭉합니다. 한 마리의 잡음이 그 주변 영역 전체를 바꿉니다 — 학습 정확도는 1.0이지만 처음 보는 물고기에는 흔들립니다."]]),
     dict(t="map", name="K-최근접 이웃 — K를 키우면 경계가 매끈해진다", lv=5, dur=12, **base,
          frames=[dict(t=f"K = {f['k']}", g=f["g"], kv=[["시험 정확도(측정값 2개)", f"{f['acc']:.3f}", "yellow"]]) for f in kn],
          cap=[[0, "K = 1: 섬처럼 작은 영역이 많습니다."], [.34, "K = 5: 이웃 다섯 마리의 다수결 — 경계가 매끈해지고 외딴 점 하나에 덜 흔들립니다."], [.67, "K = 15: 너무 뭉개져 적은 종(화이트피시 4마리)은 영역을 잃습니다. K는 교차검증으로 고릅니다."]]),
     dict(t="lines", name="K에 따른 5겹 교차검증 정확도", lv=5, dur=8, xl="K", yl="교차검증 정확도", dec=2,
          xt=[[i, k] for i, k in enumerate(cvk)], series=[["5겹 교차검증", "teal", list(cvk.values())]], mark=[list(cvk).index(str(D.get("best_k", 5))) if cvk else 0, f"고른 K = {D.get('best_k', 5)}"],
          cap=[[0, "측정값 3개(표준화)로 K를 바꿔 가며 학습 데이터 안에서 5겹 교차검증을 했습니다."], [.55, "K = 3, 5에서 가장 좋고(0.784), K = 21이면 0.577까지 떨어집니다."]]),
     dict(t="bars", name="담판 — K-NN 대 일반 공분산 베이즈 (시험용 48마리)", lv=6, dur=8, max=1, dec=3,
          rows=[["기준선(농어만)", A.get("base", 0), "dim"], ["① 단위 공분산", A.get("case1", 0), "cyan"], [f"초파리 K-NN (K={D.get('best_k', 5)})", A.get("knn", 0), "red"], ["주판봇 ③ 일반 공분산", A.get("qda", 0), "green"], ["(참고) ② 공통 공분산", A.get("lda", 0), "yellow"]],
          ref=[A.get("base", 0), "기준선"],
          cap=[[0, "같은 시험용 48마리, 측정값 3개."], [.5, f"주판봇의 일반 공분산 베이즈 {A.get('qda', 0):.3f}가 K-NN {A.get('knn', 0):.3f}을 이겼습니다. 그런데 가장 좋은 것은 그 사이의 공통 공분산 {A.get('lda', 0):.3f}."]]),
    ])

WEEKS[2] = w02

# ---------------------------------------------------------------- 3주
def w03():
    D = P(3)
    x7, y7 = D.get("x7", [0, 1]), D.get("y7", [0, 1]); I = D.get("interp", [0]); Ln = D.get("line", [0, 0])
    pv = lambda c, x: float(np.polyval(c, x))
    xs = [6 + 0.5 * i for i in range(73)]
    tr = D.get("pts", []); fit = D.get("fit", [0, 0]); lg = D.get("lg", {})
    sig = lambda u: 1 / (1 + math.exp(-u))
    us = [-4 + 0.1 * i for i in range(81)]
    m, b = D.get("m", 1), D.get("b", 0)
    rr = D.get("rr", [])
    return dict(title="3주 — 선을 그어 값을 맞히고, 확률로 바꾼다", kicker=kicker(), scenes=[
     dict(t="xy", name="보간 대 회귀 — 농어 7마리", lv=1, dur=10, pts=[[a, c] for a, c in zip(x7, y7)], xr=[5, 46], yr=[-200, 1200], xl="길이(cm)", yl="무게(g)",
          fits=[["6차 보간(모든 점을 지남)", "red", [[x, pv(I, x)] for x in xs]], ["1차 회귀(오차가 가장 작은 직선)", "yellow", [[x, pv(Ln, x)] for x in xs]]],
          cap=[[0, "길이 순서로 고른 농어 7마리입니다."], [.4, "빨강: 7점을 모두 지나는 6차 곡선(보간). 점 사이에서 출렁이고, 40cm를 넘으면 곤두박질칩니다(45cm에서 −9,193g)."], [.7, "노랑: 모든 점을 지나지는 않지만 전체 경향을 나타내는 직선(회귀). 새 물고기에는 이쪽이 안전합니다."]]),
     dict(t="resid", name="최소제곱 — 잔차 제곱의 합을 가장 작게", lv=2, dur=10, pts=[[a, c] for a, c in zip(x7, y7)], xr=[5, 43], yr=[-200, 1100], line=[D.get("w1", 0), D.get("w0", 0)], xl="길이(cm)", yl="무게(g)",
          cap=[[0, "직선을 움직여 가며 점까지의 세로 거리(잔차)를 잽니다."], [.45, "잔차를 제곱해 모두 더한 E가 가장 작은 직선이 최소제곱 직선입니다."], [.75, f"w₁ = {D.get('w1', 0):.2f} g/cm, w₀ = {D.get('w0', 0):.1f} g. 잔차가 양 끝은 +, 가운데는 − — 직선이 무게의 휘어진 모양을 못 따라간다는 신호입니다."]]),
     dict(t="xy", name="예측과 평가 — 7종 전체, 길이 하나", lv=3, dur=9, pts=[[a, c] for a, c, _ in tr], xr=[5, 66], yr=[-400, 1800], xl="길이(cm)", yl="무게(g)",
          fits=[["학습 데이터 직선 ŷ = " + f"{fit[0]:.1f}x {fit[1]:+.0f}", "yellow", [[x, fit[0] * x + fit[1]] for x in [5, 66]]]],
          cap=[[0, "학습 데이터 110마리로 직선을 긋습니다."], [.5, f"시험 RMSE {D.get('line_rmse', 0)}g, R² {D.get('r2', 0)}. 작은 물고기 {D.get('neg', 0)}마리는 무게가 음수로 예측됩니다 — 직선의 한계."]]),
     dict(t="bars", name="다변량 회귀와 로그 변환 — 시험 RMSE(g)", lv=4, dur=9, dec=1, unit=" g",
          rows=[["기준선(평균 무게)", D.get("base", 0), "dim"], ["길이 하나 직선", D.get("line_rmse", 0), "cyan"], ["측정값 3개 직선", D.get("rm3", 0), "teal"], ["측정값 5개 직선", D.get("rm5", 0), "green"], ["로그 측정값 3개", D.get("fly", 0), "orange"]],
          cap=[[0, "같은 시험용 48마리, 무게 RMSE(작을수록 좋음)."], [.5, "측정값을 3개 → 5개로 늘려도 130 → 129g. 길이 세 개는 거의 같은 정보입니다(상관 0.99 이상)."], [.75, f"대신 로그를 씌워 '곱셈 관계'를 직선으로 펴면 {D.get('fly', 0)}g. 측정값 수보다 관계의 모양이 중요합니다."]]),
     dict(t="lines", name="로지스틱 함수 — m은 가파름, b는 위치", lv=5, dur=9, xl="x (−4 → 4)", yl="φ(mx + b)", dec=1, lo=0, hi=1,
          xt=[[0, "−4"], [40, "0"], [80, "4"]],
          series=[["m=1, b=0", "cyan", [sig(u) for u in us]], ["m=2, b=1", "orange", [sig(2 * u + 1) for u in us]], ["m=1, b=1", "teal", [sig(u + 1) for u in us]], ["m=5, b=0", "yellow", [sig(5 * u) for u in us]]],
          cap=[[0, "로지스틱 함수 φ(u) = 1/(1 + e⁻ᵘ)는 어떤 수든 0~1로 바꿉니다. u = mx + b(직선)를 넣으면 확률이 됩니다."], [.5, "m이 크면 가파르게(노랑), b가 크면 왼쪽으로 밀립니다(초록·주황). 확률 0.5인 곳 x = −b/m이 결정경계입니다."]]),
     dict(t="xy", name="최대우도로 맞춘 로지스틱 — 로치(1) 대 농어(0)", lv=6, dur=9, pts=[[a, c] for a, c in rr], xr=[.22, .35], yr=[-.1, 1.1], xl="몸높이 비율 r", yl="P(로치 | r)",
          fits=[[f"φ({m:.1f}·r {b:+.1f})", "yellow", [[x / 1000, sig(m * x / 1000 + b)] for x in range(220, 351, 2)]]],
          cap=[[0, "점: 학습 데이터 52마리(위 = 로치, 아래 = 농어)."], [.5, f"로그 우도가 가장 커지는 m, b를 경사 상승으로 찾았습니다: m = {m:.1f}, b = {b:.1f}, 경계 r = {D.get('bd', 0):.3f}."], [.8, f"그런데 시험 정확도 {lg.get('r', {}).get('te', 0):.3f}은 기준선(농어만) {D.get('basecls', 0):.3f}보다 낮습니다. 측정값 3개를 쓰면 {lg.get('length2_cm+height_cm+width_cm', {}).get('te', 0):.3f}."]]),
    ])

WEEKS[3] = w03

# ---------------------------------------------------------------- 4주
def w04():
    D = P(4); Z = D.get("Z", []); st = D.get("steps", [])
    sp = D.get("sp", []); spi = D.get("spi", []); SPN = {"Bream": "도미", "Parkki": "파르키", "Perch": "농어", "Pike": "강꼬치", "Roach": "로치", "Smelt": "빙어", "Whitefish": "화이트피시"}
    Jk = D.get("J", {}); sil = D.get("sil", {}); Lk = D.get("links", {}); du = D.get("duel", {}); seg = D.get("seg", {})
    xr = [-2.1, 2.3]; yr = [-2.6, 3.4]
    true_steps = [dict(m=[], lab=spi, J=0)]
    return dict(title="4주 — 정답 없이 비슷한 것끼리 묶는다", kicker=kicker(), scenes=[
     dict(t="map", name="정답을 가리면 — 몸 모양만으로 보이는 무리", lv=1, dur=9, pts=[[a, b, c] for (a, b), c in zip(Z, spi)], xr=xr, yr=yr, xl="몸높이 비율(표준화)", yl="몸너비 비율(표준화)",
          leg=[SPN[x] for x in sp], frames=[dict(t="색 = 정답 종(군집화에는 안 씀)", kv=[["물고기", "159마리"], ["특징", "2개(몸 모양)"]])],
          cap=[[0, "몸높이 비율과 몸너비 비율로 159마리를 찍었습니다. 색은 정답 종이지만, 군집화에는 이 색을 쓰지 않습니다."], [.5, "색을 지우고 봐도 위(통통), 가운데(보통), 아래 왼쪽(날씬) 세 무리가 보입니다. 이걸 컴퓨터가 스스로 찾게 합니다."]]),
     dict(t="kmsteps", name="K-평균 — 묶고, 평균으로 옮기고, 다시 묶는다", lv=2, dur=13, Z=Z, steps=st, xr=xr, yr=yr, blank=True, xl="몸높이 비율(표준화)", yl="몸너비 비율(표준화)", note="K = 3, 시작: 데이터 3개",
          cap=[[0, "① 데이터 세 개를 골라 대표 벡터(★)로 삼습니다."], [.2, "② 모든 물고기를 가장 가까운 ★의 군집으로 묶습니다(색)."], [.45, "③ ★를 그 군집의 평균으로 옮깁니다. 그러면 다시 묶어야 할 물고기가 생깁니다."], [.75, f"④ 더는 바뀌지 않을 때 멈춥니다. 목적함수 J가 반복마다 줄었습니다({st[0]['J'] if st else 0} → {st[-1]['J'] if st else 0})."]]),
     dict(t="bars", name="시작점 열 번 — 마지막 J(K = 4)", lv=3, dur=8, dec=2, max=62,
          rows=[[f"시작 {i}", r[0], "orange" if r[0] > 30 else "teal", f"정답 일치 {r[2]}"] for i, r in enumerate(D.get("init", []))],
          cap=[[0, "같은 데이터, 같은 K = 4인데 시작점만 바꿨습니다."], [.5, "열 번 중 네 번은 J ≈ 39에서 멈췄습니다(지역 최솟값). 여러 번 시작해 J가 가장 작은 것을 고릅니다."], [.8, "그런데 J가 가장 작은 결과가 정답과 가장 잘 맞지는 않았습니다 — 군집화가 줄이는 것은 J이지 '정답과의 차이'가 아닙니다."]]),
     dict(t="lines", name="K는 몇 개? — J와 실루엣", lv=4, dur=9, xl="K = 1 → 8", yl="J (목적함수)", dec=0,
          xt=[[i, k] for i, k in enumerate(Jk)], series=[["J", "cyan", list(Jk.values())]], mark=[2, "K = 3 (팔꿈치)"],
          cap=[[0, "K를 늘리면 J는 늘 줄어듭니다(K = 159면 0). J만 보면 무조건 큰 K가 이깁니다."], [.5, f"줄어드는 기울기가 꺾이는 '팔꿈치'가 K = 3이고, 실루엣도 K = 3에서 가장 큽니다({sil.get('3', 0)})."]]),
     dict(t="lines", name="계층적 군집화 — 합칠 때마다의 거리(Ward)", lv=5, dur=9, xl="마지막 12번의 합치기 → 하나로", yl="합치기 거리", dec=1,
          xt=[[i, f"{13 - i}→{12 - i}"] for i in range(0, 12, 2)], series=[["Ward 합치기 거리", "orange", D.get("ward_last", [])]], mark=[10, "이 합치기 전에 자르면 K = 3"],
          cap=[[0, "물고기 한 마리씩 159개 군집에서 시작해, 가장 가까운 두 군집을 계속 합칩니다."], [.5, "마지막 몇 번의 합치기 거리가 2.7 → 5.9 → 12.9 → 19.5로 크게 뜁니다. 멀리 떨어진 무리를 억지로 합치는 순간입니다."], [.8, f"그 직전, 세 군집이 남았을 때 자르면 됩니다(덴드로그램이 고른 K = {D.get('kstar', 3)})."]]),
     dict(t="bars", name="연결 방식에 따라 — 정답 일치(K = 3)", lv=6, dur=8, max=1, dec=3,
          rows=[["K-평균", du.get("km", 0), "red"], ["Ward 계층", Lk.get("ward", {}).get("ari", 0), "orange"], ["최단 연결", Lk.get("single", {}).get("ari", 0), "green"], ["최장 연결", Lk.get("complete", {}).get("ari", 0), "cyan"], ["평균 연결", Lk.get("average", {}).get("ari", 0), "teal"], ["중심 연결", Lk.get("centroid", {}).get("ari", 0), "violet"]],
          cap=[[0, "같은 특징, 같은 K = 3. 정답(종)은 끝에서 맞춰 보기만 했습니다(조정 랜드 지수)."], [.5, f"최단 연결은 가까운 점을 줄줄이 이어 군집 크기가 {du.get('sgs', [])}처럼 한쪽으로 쏠립니다. K-평균과 Ward는 크기가 고른 둥근 군집을 만듭니다."]]),
     dict(t="seg", name="응용 — 그림의 색을 네 개로 묶으면 영역이 나뉜다", lv=6, dur=9, H=seg.get("H", 2) // 2, W=seg.get("W", 2) // 2, img="".join("%02x%02x%02x" % tuple(seg["img"][i * seg["W"] + j]) for i in range(0, seg.get("H", 0), 2) for j in range(0, seg.get("W", 0), 2)) if seg else "000000", lab="".join(str(seg["lab"][i * seg["W"] + j]) for i in range(0, seg.get("H", 0), 2) for j in range(0, seg.get("W", 0), 2)) if seg else "0", m=seg.get("m", [[0, 0, 0]]), _raw=["img", "lab"],
          cap=[[0, "잡음이 섞인 72 × 48 그림(하늘·좌판·물고기 셋, 이 시리즈에서 만든 그림)의 픽셀 3,456개를 (R, G, B) 점으로 봅니다(그림은 한 픽셀 걸러 보여 줌)."], [.4, "K-평균으로 색 네 개로 묶으면 하늘·좌판·주황 물고기·흰 물고기 영역이 저절로 나뉩니다(시작점 열 번 중 J 최소)."]]),
    ])

WEEKS[4] = w04

# ---------------------------------------------------------------- 5주
DCOL = ["#2dd4bf", "#fb923c", "#38bdf8", "#fde047", "#a78bfa", "#f472b6", "#4ade80", "#f87171", "#e2e8f0", "#c084fc"]
def w05():
    D = P(5); A = D.get("acc", {}); mp = D.get("maps", {}); rt = D.get("ratio", [0] * 64)
    leg = [f"숫자 {i}" for i in range(10)]
    base = dict(xr=[-.05, 1.05], yr=[-.05, 1.05], leg=leg, cols=DCOL, xl="첫째 축", yl="둘째 축")
    fr = lambda k, t: dict(t=t, kv=[["2차원 5-NN 시험", f"{A.get(k, 0):.3f}", "yellow"]])
    return dict(title="5주 — 무엇을 볼지 줄인다", kicker=kicker(), scenes=[
     dict(t="lines", name="차원의 저주 — 차원이 커지면 '가까움'이 사라진다", lv=1, dur=9, log=True, xl="차원 2 · 10 · 100 · 1000", yl="(가장 먼 − 가장 가까운) ÷ 가장 가까운", xt=[[0, "2"], [1, "10"], [2, "100"], [3, "1000"]],
          series=[["무작위 점 500개", "orange", [66.13, 2.316, .363, .108]]],
          cap=[[0, "무작위 점 500개에서 한 점과 나머지의 거리를 잽니다. 2차원에서는 가장 먼 점이 가장 가까운 점보다 66배 멉니다."], [.5, "1000차원에서는 0.108 — 가장 가까운 점과 가장 먼 점이 거의 같은 거리입니다. 거리로 판단하는 방법(K-NN·군집화)이 흐려집니다(노트북 실행값)."]]),
     dict(t="bars", name="쓸모없는 측정값을 덧붙이면 — 물고기 5-NN", lv=1, dur=8, max=1, dec=3, rows=[["측정값 3개", .771, "teal"], ["+ 잡음 5개", .667, "cyan"], ["+ 잡음 20개", .583, "orange"], ["+ 잡음 50개", .312, "red"]],
          cap=[[0, "길이·높이·너비 3개로 5-NN은 0.771."], [.5, "정보 없는 측정값을 덧붙일수록 거리가 흐려져 0.312까지 떨어집니다. 측정값은 많을수록 좋은 게 아닙니다."]]),
     dict(t="map", name="64차원 숫자 사진을 2차원으로 — 무작위 방향", lv=2, dur=8, pts=mp.get("rand", []), **base, frames=[fr("rand", "무작위 사영 y = Wᵀx")],
          cap=[[0, "8×8 숫자 사진은 픽셀 64개 = 64차원 점입니다. 시험 사진 180장을 무작위 방향 두 개에 사영했습니다."], [.5, f"숫자들이 뒤섞여 2차원 5-NN이 {A.get('rand', 0):.3f}. 어느 방향으로 사영하느냐가 전부입니다."]]),
     dict(t="digits", name="주성분으로 다시 그리기 — m개면 얼마나 남나", lv=3, dur=11, x0=D.get("x0", [0] * 64), y0=D.get("y0", 0), rec=D.get("rec", {}), ks=[1, 2, 5, 10, 21, 40, 64], ratio=rt,
          cap=[[0, "시험 사진 한 장을 주성분 1개, 2개, 5개, … 64개로 복원합니다(평균 사진 + 주성분 방향의 성분)."], [.4, f"주성분 21개면 정보의 90%({rt[20] * 100 if len(rt) > 20 else 0:.1f}%) — 64개 중 1/3로 숫자를 알아볼 수 있습니다."], [.8, "64개를 모두 쓰면 오차 0. 픽셀 64개 대신 숫자 21개로 사진을 적을 수 있다는 뜻입니다."]]),
     dict(t="lines", name="누적 설명 비율 — 큰 고윳값부터", lv=3, dur=8, xl="주성분 수 m = 1 → 64", yl="누적 설명 비율", dec=1, lo=0, hi=1, xt=[[0, "1"], [20, "21"], [63, "64"]],
          series=[["누적 설명 비율", "teal", rt]], mark=[20, "m = 21 → 90%"], ref=[.9, "90%"],
          cap=[[0, "공분산의 고윳값을 큰 것부터 더해 전체 합으로 나눕니다."], [.5, "처음 몇 개가 정보의 대부분을 가집니다. 남길 정보량(예: 90%)으로 m을 고릅니다."]]),
     dict(t="map", name="PCA 대 LDA — 정답을 쓰면 무엇이 달라지나", lv=4, dur=12, pts=mp.get("pca", []), **base,
          frames=[fr("pca", "PCA: 가장 넓게 퍼지는 방향 2개")],
          cap=[[0, "PCA는 정답을 쓰지 않고 '가장 넓게 퍼지는 방향'을 고릅니다. 설명 비율 28.3%."], [.5, f"0·4·6처럼 잘 갈리는 숫자도 있지만 1·7·9·8은 섞입니다 — 2차원 5-NN {A.get('pca', 0):.3f}."]]),
     dict(t="map", name="LDA — 숫자끼리는 멀게, 같은 숫자는 가깝게", lv=4, dur=10, pts=mp.get("lda", []), **base,
          frames=[fr("lda", "LDA: S_W⁻¹S_B 고유벡터 2개")],
          cap=[[0, "LDA는 정답을 써서 '클래스 사이 퍼짐 ÷ 클래스 안 퍼짐'이 가장 큰 방향을 고릅니다."], [.5, f"같은 2차원인데 5-NN {A.get('lda', 0):.3f}. 방향을 9개(클래스 수 − 1)까지 쓰면 {A.get('lda9', 0):.3f}."]]),
     dict(t="bars", name="작은 표본 문제 — 숫자마다 3장씩 30장으로 LDA", lv=5, dur=8, max=1, dec=3,
          rows=[["S_W 계수(rank) / 64", 20 / 64, "red", "20 / 64 — 역행렬 없음"], ["PCA(15) → LDA", .741, "teal"], ["축소(규제) LDA", .743, "orange"]],
          cap=[[0, "학습 사진 30장으로 64차원 산점행렬을 만들면 계수가 20뿐 — 역행렬이 없어 LDA를 그대로 못 씁니다."], [.5, "PCA로 먼저 15차원으로 줄이거나, 대각선을 키워(축소) 안정시키면 시험 0.74 안팎."]]),
     dict(t="map", name="거리 기반 — t-SNE", lv=6, dur=9, pts=mp.get("tsne", []), **base, frames=[fr("tsne", "t-SNE: 가까운 이웃 관계를 지키는 지도")],
          cap=[[0, "t-SNE는 '가까운 쌍'의 관계를 2차원에서도 지키게 점을 배치합니다. 변환 함수가 아니라 점의 좌표 자체를 최적화합니다."], [.5, f"숫자 10개가 섬처럼 갈립니다(5-NN {A.get('tsne', 0):.3f}). 다만 새 사진을 넣는 함수가 없어, 학습·시험을 함께 넣고 지도를 그렸습니다."]]),
     dict(t="map", name="거리 기반 — Isomap", lv=6, dur=8, pts=mp.get("iso", []), **base, frames=[fr("iso", "Isomap: 이웃 그래프의 측지 거리")],
          cap=[[0, "Isomap은 가까운 이웃끼리 이은 그래프에서 '면을 따라 잰 거리'를 지킵니다."], [.5, f"5-NN {A.get('iso', 0):.3f}. 학습 데이터로 만든 지도에 새 사진을 넣을 수 있습니다(근사)."]]),
     dict(t="bars", name="2차원으로 줄였을 때 — 숫자 5-NN 시험 정확도", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", A.get("base", 0), "dim"], ["무작위 사영", A.get("rand", 0), "cyan"], ["초파리 PCA", A.get("pca", 0), "red"], ["고전 MDS", A.get("mds", 0), "teal"], ["주판봇 LDA", A.get("lda", 0), "green"], ["Isomap", A.get("iso", 0), "violet"], ["t-SNE", A.get("tsne", 0), "orange"], ["64차원 그대로", A.get("full", 0), "yellow"]],
          cap=[[0, "모두 2차원, 같은 5-NN, 같은 시험 사진 540장."], [.5, "정답을 쓴 LDA가 PCA를 이기고, 비선형 거리 기반(Isomap·t-SNE)이 더 높습니다. 다만 t-SNE는 새 데이터에 쓸 함수가 없습니다."]]),
    ])

WEEKS[5] = w05

def w06():
    D = P(6); V = D.get("vote", {}); B = D.get("bag", {}); b2 = D.get("b2", {}); A = D.get("ada", {})
    pts = [[q[0], q[1], 0 if l > 0 else 1] for q, l in zip(D.get("pts", []), D.get("lab", []))]
    def grid(g): return [g[r * 24:(r + 1) * 24] for r in range(24)][::-1]
    frames = [dict(t=f"그루터기 {k}개까지", g=grid(b2[k]["g"]), ws=b2[k]["w"], kv=[["학습 · 시험 정확도", f"{b2[k]['tr']:.3f} · {b2[k]['te']:.3f}", "yellow"]]) for k in ["1", "2", "3", "5", "10", "30"] if k in b2]
    ks = ["1", "2", "5", "10", "25", "50", "100"]
    te = D.get("te", [0] * 200); tr = D.get("tr", [0] * 200); bd = D.get("bound", [0] * 200)
    return dict(title="6주 — 여럿이 모이면 더 잘 판단할까", kicker=kicker(), scenes=[
     dict(t="bars", name="정확도 0.6인 판단자를 모아 다수결하면", lv=1, dur=9, max=1, dec=3,
          rows=[["1명", .6, "dim"], ["5명", .683, "cyan"], ["11명", .753, "teal"], ["21명", .826, "green"], ["51명", .926, "yellow"]],
          cap=[[0, "각자 60%만 맞히는 판단자라도, 서로 독립이면 과반이 맞힐 확률은 이항분포로 계산됩니다."], [.5, "21명이면 0.826, 51명이면 0.926. 단, 각자가 0.5보다 나아야 합니다 — 0.45짜리 21명은 0.321로 오히려 나빠집니다."]]),
     dict(t="bars", name="서로 닮으면 — 같은 실수를 같이 한다", lv=1, dur=8, max=1, dec=3,
          rows=[["ρ = 0 (독립)", .827, "green"], ["ρ = 0.3", .682, "teal"], ["ρ = 0.6", .603, "orange"], ["ρ = 1 (모두 같음)", .602, "red"]],
          cap=[[0, "정확도 0.6인 21명이 확률 ρ로 '같은 단서'를 따라 하게 했습니다(모의실험 2만 번)."], [.5, "닮을수록 다수결의 이득이 사라집니다. 앙상블의 핵심은 '서로 다른' 판단자를 모으는 것입니다."]]),
     dict(t="lines", name="배깅 — 붓스트랩으로 판단자를 늘리면", lv=2, dur=10, xl="판단자 수 1 · 2 · 5 · 10 · 25 · 50 · 100", yl="숫자 10개 시험 정확도", dec=3, lo=.75, hi=1,
          xt=[[i, k] for i, k in enumerate(ks)], series=[["배깅 다수결", "teal", [B.get(k, 0) for k in ks]]], ref=[D.get("bag1", 0), f"판단자 하나 {D.get('bag1', 0):.3f}"],
          cap=[[0, "학습 사진 1,257장에서 복원 추출로 같은 크기의 표본을 만들고(서로 다른 사진은 약 63%), 그때마다 끝까지 질문하는 규칙을 하나씩 배웁니다."], [.5, f"판단자 하나는 0.857. 다수결로 모으니 10개 {B.get('10', 0):.3f}, 50개 {B.get('50', 0):.3f}. 흔들리는 판단자의 흔들림(분산)이 평균으로 줄어듭니다."]]),
     dict(t="bars", name="보팅 — 서로 다른 판단자 셋", lv=3, dur=10, max=1, dec=3,
          rows=[[n, v, c] for n, v, c in zip(V.get("names", []), V.get("m", []), ["cyan", "teal", "violet"])] + [["다수결(하드)", V.get("hard", 0), "orange"], ["확률 평균(소프트)", V.get("soft", 0), "green"], ["가중 소프트", V.get("wsoft", 0), "yellow"]],
          cap=[[0, "2·3·5주에 배운 서로 다른 방법 셋. 혼자서는 0.82~0.87."], [.5, f"셋 모두 틀리는 사진은 {V.get('allw', 0) * 100:.1f}%뿐. 투표하니 하드 {V.get('hard', 0):.3f}, 소프트 {V.get('soft', 0):.3f}, 가중 {V.get('wsoft', 0):.3f} — 누구 혼자보다 낫습니다."]]),
     dict(t="map", name="부스팅 — 틀린 사진에 무게가 쌓인다(3 대 8, 2차원)", lv=4, dur=14, pts=pts, xr=[-.05, 1.05], yr=[-.05, 1.05], cols=["#ea580c", "#0891b2"], leg=["숫자 3", "숫자 8"], xl="PCA 첫째 축", yl="PCA 둘째 축", frames=frames,
          cap=[[0, "질문 하나짜리 규칙(그루터기)을 하나씩 더합니다. 점의 크기 = 다음 판단자가 볼 무게."], [.35, "앞 판단자가 틀린 사진은 무게가 커지고, 다음 그루터기는 그 사진을 맞히는 쪽으로 선을 긋습니다."], [.7, "선이 쌓이며 경계가 계단 모양으로 정교해집니다. 무게는 경계 근처의 어려운 사진에 몰립니다."]]),
     dict(t="lines", name="AdaBoost — 학습 오류와 그 한계, 시험 정확도", lv=5, dur=11, xl="그루터기 수 1 → 200", yl="비율", dec=3, lo=0, hi=1, xt=[[0, "1"], [19, "20"], [49, "50"], [199, "200"]],
          series=[["학습 오류", "orange", tr], ["한계 Π2√(ε(1−ε))", "red", bd], ["시험 정확도", "teal", te]],
          cap=[[0, "픽셀 64개 그대로, 3과 8을 가리는 그루터기를 200개까지 더합니다. 첫 판단자는 ε = 0.129, α = 0.957."], [.5, f"학습 오류는 한계 아래에서 빠르게 0이 되고, 시험 정확도는 하나 {A.get('1', 0):.3f} → 50개 {A.get('50', 0):.3f} → 200개 {A.get('200', 0):.3f}."]]),
     dict(t="bars", name="배깅은 분산을, 부스팅은 편향을 줄인다", lv=6, dur=10, max=1, dec=3,
          rows=[["그루터기 하나", .88, "dim"], ["그루터기 50개 배깅", .889, "red"], ["그루터기 50개 부스팅", A.get("50", 0), "green"], ["깊은 규칙 하나", .963, "dim"], ["깊은 규칙 50개 배깅", .963, "cyan"]],
          cap=[[0, "단순한 그루터기를 배깅해도 0.880 → 0.889. 모두 비슷하게 단순해서(편향) 평균해도 그대로입니다."], [.5, "부스팅은 실수를 따라가며 단순함을 보완해 0.972. 반대로 흔들리는 판단자(10개 숫자에서 0.857 → 0.930)에는 배깅이 맞습니다."]]),
     dict(t="bars", name="정답이 잘못 적혀 있으면 — 부스팅의 약점", lv=6, dur=9, max=1, dec=3,
          rows=[["부스팅(깨끗한 정답)", A.get("50", 0), "green"], ["부스팅(정답 15% 오염)", .852, "red"], ["배깅(정답 15% 오염)", .944, "teal"]],
          cap=[[0, "학습 사진 15%의 정답을 일부러 뒤집었습니다."], [.5, "부스팅은 '틀린 사진'에 무게를 몰아주므로 잘못 적힌 사진에 무게의 41%를 쏟아 0.852로 떨어집니다. 배깅은 0.944로 버팁니다."]]),
     dict(t="bars", name="담판 — 같은 그루터기 50개, 모으는 방식만 다르게", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", .509, "dim"], ["그루터기 하나", .88, "cyan"], ["초파리 배깅", .889, "red"], ["주판봇 부스팅", A.get("50", 0), "green"]],
          cap=[[0, "3과 8의 시험 사진 108장. 같은 그루터기 50개를 독립 다수결(배깅)과 실수 따라가기(부스팅)로 모았습니다."], [.5, "부스팅 승. 단, 정답이 깨끗할 때의 이야기입니다."]]),
    ])

WEEKS[6] = w06

def w07():
    D = P(7); M = D.get("maps", {}); dep = D.get("depth", {}); cls = D.get("cls", [])
    names = [SP.get(c, c) for c in cls]
    Fk = {"length2_cm": "길이", "height_cm": "높이", "width_cm": "너비", "r": "높이 비율", "wr": "너비 비율"}
    FF = [Fk.get(x, x) for x in D.get("F", [])]
    def grid(g): return [g[r * 40:(r + 1) * 40] for r in range(40)]
    base = dict(pts=D.get("pa", []), xr=[-.02, 1.02], yr=[-.02, 1.02], leg=names, xl="높이 비율(표준화)", yl="너비 비율(표준화)")
    fr = lambda k, t: dict(t=t, g=grid(M[k]["g"]), kv=[["학습 · 시험", f"{M[k]['tr']:.3f} · {M[k]['te']:.3f}", "yellow"]] + ([["잎", str(M[k]["leaves"]), None]] if M[k]["leaves"] else []))
    # 시험 물고기 첫 마리의 길
    N = D.get("nodes", []); x0 = (D.get("Xb") or [[0] * 5])[0]; path = [0]
    while N and N[path[-1]]["l"] >= 0:
        nd = N[path[-1]]; path.append(nd["l"] if x0[nd["f"]] <= nd["th"] else nd["r"])
    xs = D.get("xs", []); st = D.get("steps", {})
    imp = D.get("imp", {})
    return dict(title="7주 — 질문을 이어 판단한다", kicker=kicker(), scenes=[
     dict(t="tree", name="질문 세 번으로 물고기 종 가리기", lv=1, dur=13, nodes=N, F=FF, names=names, path=path, note=f"시험 물고기 첫 마리(높이 비율 {x0[3]:.3f}, 높이 {x0[1]:.1f}cm) → {names[max(range(len(N[path[-1]]['v'])), key=lambda i: N[path[-1]]['v'][i])] if N else ''}",
          cap=[[0, "뿌리 마디에서 첫 질문 '높이 비율 ≤ 0.380?'. 답에 따라 왼쪽(예)·오른쪽(아니오)으로 내려가 다음 질문을 받습니다."], [.35, "질문을 최대 세 번 하면 잎(최종 판정)이 6개 생깁니다. 학습 0.855, 시험 0.792."], [.65, "시험 물고기 한 마리가 질문을 따라 내려갑니다. 높이 비율이 크고 몸이 높으니 도미 — 사람이 그대로 읽을 수 있는 판단입니다."]]),
     dict(t="bars", name="불순도 — 얼마나 섞였나", lv=2, dur=10, max=1.6, dec=3,
          rows=[["[10, 0] 엔트로피", 0, "teal"], ["[8, 2] 엔트로피", .722, "cyan"], ["[5, 5] 엔트로피", 1.0, "orange"], ["[4, 3, 3] 엔트로피", 1.571, "red"], ["[8, 2] 지니", .32, "violet"], ["[5, 5] 지니", .5, "violet"]],
          cap=[[0, "한 종뿐인 무리는 불순도 0. 고르게 섞일수록 커집니다."], [.5, "엔트로피는 두 종 반반이면 1, 세 종이면 더 커집니다. 지니는 '아무 둘을 뽑았을 때 종이 다를 확률'입니다."]]),
     dict(t="bars", name="첫 질문 후보 — 특징마다 가장 좋은 정보 이득", lv=3, dur=9, max=1, dec=3,
          rows=[["높이 비율 ≤ 0.380", .87, "yellow"], ["너비 비율 ≤ 0.132", .661, "teal"], ["높이 ≤ 11.504", .6, "cyan"], ["길이 ≤ 25.200", .487, "violet"], ["너비 ≤ 3.906", .44, "dim"]],
          cap=[[0, "뿌리의 엔트로피 2.486. 특징마다 모든 기준값을 시험해, 나눈 뒤 엔트로피가 가장 많이 줄어드는(정보 이득) 질문을 찾습니다."], [.5, "높이 비율이 0.870으로 가장 크므로 첫 질문이 됩니다. scikit-learn도 같은 질문을 고릅니다."]]),
     dict(t="map", name="깊이를 늘리면 — 경계가 계단처럼 잘게", lv=4, dur=14, **base,
          frames=[fr(k, t) for k, t in [("1", "최대 깊이 1"), ("2", "최대 깊이 2"), ("3", "최대 깊이 3"), ("4", "최대 깊이 4"), ("6", "최대 깊이 6"), ("0", "끝까지(제한 없음)")] if k in M],
          cap=[[0, "특징 두 개(높이 비율·너비 비율)만으로 나무를 키웁니다. 질문 하나는 축에 평행한 선 하나입니다."], [.4, "깊어질수록 영역이 잘게 쪼개져 학습 물고기를 모두 맞힙니다."], [.75, "끝까지 자란 나무는 물고기 한두 마리를 위한 작은 영역까지 만듭니다 — 학습 물고기를 외운 것입니다."]]),
     dict(t="lines", name="깊이에 따른 학습·시험 정확도(특징 5개)", lv=4, dur=9, xl="최대 깊이 1 → 8", yl="정확도", dec=3, lo=.5, hi=1, xt=[[i, str(i + 1)] for i in range(8)],
          series=[["학습", "orange", [dep.get(str(d), [0, 0])[0] for d in range(1, 9)]], ["시험", "teal", [dep.get(str(d), [0, 0])[1] for d in range(1, 9)]], ["교차검증(학습 안)", "yellow", [D.get("cvs", {}).get(str(d), 0) for d in range(1, 9)]]],
          mark=[D.get("d_best", 4) - 1, f"깊이 {D.get('d_best', 4)}"],
          cap=[[0, "학습 정확도는 깊이와 함께 1.0까지 오르지만, 시험은 깊이 4에서 0.833으로 멈춥니다."], [.5, "학습 데이터 안의 5겹 교차검증도 깊이 4(0.845)를 고릅니다. 더 깊은 가지는 쳐냅니다(가지치기)."]]),
     dict(t="map", name="나무 한 그루 대 숲(300그루)", lv=5, dur=11, **base,
          frames=[fr(k, t) for k, t in [("0", "끝까지 자란 나무 한 그루"), ("rf", "랜덤 포레스트 300그루")] if k in M],
          cap=[[0, "끝까지 자란 나무 한 그루는 경계가 들쭉날쭉합니다."], [.5, "붓스트랩과 무작위 질문 후보로 키운 300그루의 다수결은 경계가 부드러워집니다(특징 2개라 정확도 차이는 작습니다)."]]),
     dict(t="bars", name="특징 중요도 — 숲이 어떤 측정값을 많이 썼나", lv=5, dur=8, max=.5, dec=3,
          rows=[[Fk.get(k, k), v, c] for (k, v), c in zip(sorted(imp.items(), key=lambda x: -x[1]), ["yellow", "teal", "cyan", "violet", "dim"])],
          cap=[[0, "질문마다 줄어든 불순도를 특징별로 더해 평균했습니다."], [.5, "높이 비율이 0.38로 가장 많이 쓰였습니다 — 1주에 초파리가 손으로 고른 바로 그 측정값입니다."]]),
     dict(t="lines", name="회귀 나무 — 계단으로 무게를 맞힌다", lv=6, dur=11, xl="길이(cm) → 70", yl="예측 무게(g)", dec=0, lo=0, hi=2600, xt=[[0, f"{xs[0]:.0f}" if xs else ""], [len(xs) - 1, "70"]],
          series=[["깊이 1", "dim", st.get("1", [])], ["깊이 3", "cyan", st.get("3", [])], ["깊이 5", "teal", st.get("5", [])], ["랜덤 포레스트", "yellow", D.get("rfline", [])], ["부피 공식 k·L·H·W", "red", [min(v, 2600) for v in D.get("kline", [])]]],
          cap=[[0, "길이에 맞춘 표준 체형 물고기의 예측 무게입니다. 회귀 나무는 잎마다 평균 무게 하나 — 계단 모양입니다."], [.5, "학습한 가장 큰 물고기를 넘어서면 나무와 숲은 평평해집니다. 길이 60cm에서 숲 1,555g, 부피 공식 2,511g. 나무는 본 적 없는 크기를 넘어서 예측하지 못합니다."]]),
     dict(t="bars", name="담판 — 가지친 나무 하나 대 숲 300그루", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", .354, "dim"], ["초파리 가지친 나무(깊이 4)", .833, "red"], ["주판봇 랜덤 포레스트", .833, "green"], ["(참고) 교차검증 나무", .827, "cyan"], ["(참고) 교차검증 숲", .843, "teal"]],
          cap=[[0, "같은 시험 물고기 48마리에서 둘 다 0.833 — 40마리를 맞혔습니다."], [.5, "5겹 × 10번 교차검증으로는 숲이 0.016 앞서지만, 흔들림(± 0.04~0.05)보다 작은 차이입니다. 무승부. 한쪽은 질문 8줄, 다른 쪽은 나무 300그루."]]),
    ])

WEEKS[7] = w07

def w08():
    D = P(8); B = D.get("bp", {}); S = D.get("soft", {}); G = D.get("grade", {})
    def ln(seg, c, w=2.4, d=None): return (seg + [c, w, d]) if seg else None
    def road(L, c):
        return [x for x in [ln(L.get("m"), c, 2.8), ln(L.get("p"), c, 1.4, "6 5"), ln(L.get("n"), c, 1.4, "6 5")] if x]
    pts = B.get("pts", []); spts = D.get("pr", [])
    def rings(P, idx, c="yellow"): return [[P[i][0], P[i][1], .028, c] for i in idx if i < len(P)]
    bf = [dict(t=f"{k}의 길", lines=road(B["lines"][k], c), rings=rings(pts, B.get("sv", [])) if k == "SVM" else [],
               kv=[["길의 반폭", f"{B['lines'][k]['d']:.3f}", "yellow"]]) for k, c in [("퍼셉트론", "red"), ("로지스틱(3주)", "cyan"), ("SVM", "yellow")] if k in B.get("lines", {})]
    sf = [dict(t=f"C = {k.replace('.0', '') if k.endswith('.0') else k}", lines=road(S[k], "yellow"), rings=rings(spts, S[k]["sv"], "pink"), kv=[["길의 폭 · 서포트 벡터", f"{S[k]['width']:.2f} · {len(S[k]['sv'])}", "yellow"], ["틀린 물고기", str(S[k]["err"]), None]])
          for k in ["0.01", "0.1", "1", "10", "10000.0"] if k in S]
    gcols = ["#38bdf8", "#fb923c"]
    def grid(g): return [g[r * 40:(r + 1) * 40] for r in range(40)]
    gb = dict(pts=D.get("gpts", []), xr=[-.02, 1.02], yr=[-.02, 1.02], cols=gcols, leg=["횟감 아님", "횟감(200~700g)"], xl="길이(표준화)", yl="높이(표준화)")
    gf = lambda k, t: dict(t=t, g=grid(G[k]["g"]), kv=[["학습 · 시험", f"{G[k]['tr']:.3f} · {G[k]['te']:.3f}", "yellow"], ["서포트 벡터", str(G[k]["sv"]), None]])
    return dict(title="8주 — 가장 넓은 길을 낸다", kicker=kicker(), scenes=[
     dict(t="map", name="둘을 가르는 선은 많다 — 어느 길이 가장 넓은가", lv=1, dur=13, pts=pts, xr=[-.02, 1.02], yr=[-.02, 1.02], leg=["도미", "강꼬치"], xl="높이 비율(표준화)", yl="너비 비율(표준화)", frames=bf,
          cap=[[0, "도미와 강꼬치를 높이 비율·너비 비율로 놓으면 사이가 비어 있습니다. 둘을 가르는 직선은 무수히 많습니다."], [.35, "퍼셉트론의 선은 한쪽 물고기에 바짝 붙어 있고(0.358), 3주 로지스틱의 선은 조금 낫습니다(0.872)."], [.7, "SVM은 양쪽 가장 가까운 물고기까지의 거리(길의 반폭)가 가장 큰 선 — 0.942. 길 가장자리에 닿은 물고기(노란 원) 2마리가 서포트 벡터입니다."]]),
     dict(t="bars", name="가장 가까운 물고기까지의 거리", lv=2, dur=8, max=1, dec=3, rows=[["퍼셉트론", .358, "red"], ["로지스틱(3주)", .872, "cyan"], ["SVM", .942, "yellow"]],
          cap=[[0, "세 선 모두 학습 물고기를 100% 가릅니다. 차이는 '얼마나 여유 있게' 가르느냐."], [.5, "SVM은 ½‖w‖²를 가장 작게 하는 최적화 문제를 풀어 이 여유를 최대로 합니다. 길의 폭 2/‖w‖ = 1.884."]]),
     dict(t="map", name="소프트 마진 — C가 길의 폭을 정한다", lv=3, dur=15, pts=spts, xr=[-.02, 1.02], yr=[-.02, 1.02], leg=["도미", "파르키"], xl="길이(표준화)", yl="높이(표준화)", frames=sf,
          cap=[[0, "도미와 파르키는 길이·높이로 놓으면 아슬아슬하게 붙어 있습니다. 길 안으로 들어온 물고기를 얼마나 봐줄지를 C로 정합니다."], [.35, "C가 작으면(0.01) 길을 넓게 내고 많이 봐줍니다 — 서포트 벡터 22마리, 틀린 물고기 11마리."], [.7, "C가 크면 거의 봐주지 않아 길이 좁아집니다(C = 10000: 폭 0.083, 틀린 물고기 0)."]]),
     dict(t="map", name="직선으로 안 되는 문제 — 횟감 등급(200~700g)", lv=4, dur=12, **gb, frames=[gf(k, t) for k, t in [("lin", "직선 SVM(길이·높이)"), ("quad", "2차 특징 5개 + 직선 SVM")] if k in G],
          cap=[[0, "작지도 크지도 않은 200~700g만 횟감 등급입니다. 등급 물고기가 가운데 띠에 놓여, 직선 하나로는 가를 수 없습니다(시험 0.750)."], [.5, "길이², 높이², 길이 × 높이를 더해 5차원으로 옮기면 그 공간의 평면 하나가 원래 공간에서는 곡선 두 줄이 됩니다 — 시험 0.938."]]),
     dict(t="map", name="커널을 바꾸면 — 다항식과 RBF의 γ", lv=5, dur=16, **gb, frames=[gf(k, t) for k, t in [("다항식 2차", "다항식 커널 2차"), ("RBF γ = 0.1", "RBF γ = 0.1"), ("RBF γ = 1", "RBF γ = 1"), ("RBF γ = 10", "RBF γ = 10"), ("RBF γ = 100", "RBF γ = 100"), ("RBF γ = 1000", "RBF γ = 1000")] if k in G],
          cap=[[0, "특징을 손으로 옮기지 않고 커널 K(x, z)만 바꿔 끼웁니다. 다항식 2차 커널은 손으로 만든 2차 특징과 같은 일을 합니다."], [.35, "RBF는 '가까울수록 1'인 커널. γ가 작으면 경계가 부드럽고, 클수록 물고기 하나하나에 가까이 붙습니다."], [.75, "γ = 1000이면 물고기마다 작은 섬을 만들어 학습 0.991, 시험 0.688 — 거의 모든 물고기(108마리)가 서포트 벡터입니다."]]),
     dict(t="bars", name="커널별 시험 정확도(횟감 등급)", lv=5, dur=9, max=1, dec=3,
          rows=[["기준선", D.get("base", 0), "dim"], ["직선", .75, "red"], ["2차 특징 + 직선", .938, "teal"], ["다항식 2차", .938, "cyan"], ["RBF γ = 1", .917, "violet"], ["RBF γ = 100", .958, "orange"], ["RBF γ = 1000", .688, "red"]],
          cap=[[0, "시험 물고기 48마리. 직선은 0.750, 곡선 경계는 0.92~0.96."], [.5, "γ = 100(0.958)이 가장 높지만 이 값은 시험 데이터를 보고 고른 것이 됩니다. 교차검증으로 고르면 γ = 1."]]),
     dict(t="bars", name="여러 종 가르기 — 일대다 대 일대일", lv=6, dur=8, max=1, dec=3, rows=[["일대다(OvR, SVM 7개)", .792, "cyan"], ["일대일(OvO, SVM 21개)", .812, "teal"]],
          cap=[[0, "SVM은 원래 두 무리를 가릅니다. 7종이면 '이 종 대 나머지' 7번(일대다), 또는 두 종씩 21번(일대일)."], [.5, "물고기 7종(측정값 5개)에서 일대다 0.792, 일대일 0.812."]]),
     dict(t="bars", name="담판 — 손으로 옮긴 특징 대 RBF 커널", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", D.get("base", 0), "dim"], ["(참고) 직선 SVM", .75, "dim"], ["초파리: 2차 특징 + 직선", D.get("fly", 0), "red"], ["주판봇: RBF 커널", D.get("aba", 0), "green"]],
          cap=[[0, "둘 다 C(와 γ)를 학습 데이터 안의 5겹 교차검증으로 골랐습니다. 교차검증 점수는 둘 다 0.936."], [.5, f"시험 물고기 48마리에서 초파리 {D.get('fly', 0):.3f}, 주판봇 {D.get('aba', 0):.3f} — 한 마리 차이로 초파리 승."]]),
    ])

WEEKS[8] = w08

def wmid():
    D = P("중간"); A = D.get("a", {}); B = D.get("b", {}); Cc = D.get("c", {})
    mean = lambda a: sum(a) / len(a) if a else 0
    return dict(title="중간 보스 — 첫 현장 의뢰", kicker=kicker(), scenes=[
     dict(t="bars", name="의뢰 A — 물고기 7종 5-NN", lv=2, dur=9, max=1, dec=3,
          rows=[["기준선(가장 흔한 종)", D.get("base", 0), "dim"], ["시아판(측정값 그대로)", A.get("sia", 0), "red"], ["모아판(표준화)", A.get("moa", 0), "green"]],
          cap=[[0, "같은 5-NN, 같은 시험 물고기 48마리. 시아판은 무게(g)·길이(cm)를 그대로 거리에 넣었습니다."], [.5, "시험 물고기 첫 마리와 학습 물고기의 차이는 무게가 평균 335, 너비는 1.7 — 거리를 무게가 독차지합니다. 표준화만 더한 모아판은 0.771."]]),
     dict(t="bars", name="의뢰 B — 설문 500문항, 응답자 60명", lv=3, dur=10, max=1, dec=3,
          rows=[["모아판 교차검증(문항을 먼저 고름)", mean(B.get("moa_cv", [])), "red"], ["모아판 새 응답자 200명", B.get("moa_new", 0), "red"], ["시아판 교차검증(겹 안에서 고름)", mean(B.get("sia_cv", [])), "teal"], ["시아판 새 응답자 200명", B.get("sia_new", 0), "teal"]],
          cap=[[0, "이 설문은 해지 여부와 아무 관련이 없도록 만든 연습용 데이터입니다(정답이 무작위). 맞힐 수 있는 것이 없어야 정상입니다."], [.5, "모아판은 60명 전체로 문항을 먼저 고른 뒤 교차검증해 0.783을 보고했습니다. 새 응답자에서는 0.535 — 동전 던지기 수준입니다."]]),
     dict(t="bars", name="의뢰 C — 큰 물고기 무게 RMSE(g)", lv=4, dur=10, max=450, dec=1,
          rows=[["모아판 숲 · 35cm 미만 시험", Cc.get("rf_t", 0), "cyan"], ["모아판 숲 · 큰 물고기", Cc.get("rf_b", 0), "red"], ["시아판 로그 회귀 · 35cm 미만", Cc.get("lg_t", 0), "teal"], ["시아판 로그 회귀 · 큰 물고기", Cc.get("lg_b", 0), "green"]],
          cap=[[0, "지금까지 35cm 미만 물고기만 들어왔고, 다음 달부터 큰 물고기가 들어옵니다."], [.5, "숲은 학습한 최대 무게 700g 위로 예측하지 못해 큰 물고기에서 406g 빗나갑니다. 로그 회귀는 크기와 무게의 관계를 식으로 이어 111g."]]),
     dict(t="bars", name="하루 기록표 — 합계", lv=5, dur=8, max=100, dec=0, rows=[["시아판 하루", 82, "teal"], ["모아판 하루", 60, "orange"]],
          cap=[[0, "퀴즈 40점 + 의뢰 세 건 60점(의뢰당 결과 12 + 과정·근거 8)."], [.5, "시아판 82점, 모아판 60점. 시아판은 표준화를 빠뜨렸고, 모아판은 검증 순서와 실제 사용 조건을 놓쳤습니다."]]),
    ])

WEEKS["중간"] = wmid

def w09():
    import math
    D = P(9); BP = D.get("bp", {}); H = D.get("hid", {}); AP = D.get("ap", {})
    def grid(g): return [g[r * 40:(r + 1) * 40] for r in range(40)]
    eb = BP.get("errs", []); eg = D.get("errs_g", [])[:len(eb)]
    pf = [dict(t=f"{k}번째 에포크 뒤", lines=[(BP["snap"][k] + ["yellow", 2.8])] if BP.get("snap", {}).get(k) else [], kv=[["이번 에포크의 틀린 물고기", str(eb[int(k) - 1]) if int(k) - 1 < len(eb) else "0", "yellow"]]) for k in ["1", "5", "20", str(len(eb))] if k in BP.get("snap", {})]
    gcols = ["#38bdf8", "#fb923c"]
    gb = dict(pts=D.get("gpts", []), xr=[-.02, 1.02], yr=[-.02, 1.02], cols=gcols, leg=["횟감 아님", "횟감(200~700g)"], xl="길이(표준화)", yl="높이(표준화)")
    hf = [dict(t=f"은닉 뉴런 {k}개", g=grid(H[k]["g"]), lines=[(L + ["yellow", 2, "6 4"]) for L in H[k]["lines"] if L], kv=[["학습 · 시험", f"{H[k]['tr']:.3f} · {H[k]['te']:.3f}", "yellow"]]) for k in ["1", "2", "3", "8"] if k in H]
    zz = [-3 + i * .1 for i in range(61)]
    xg = D.get("xor", "0" * 1600)
    xorpts = [[(x + .3) / 1.6, (y + .3) / 1.6, c] for (x, y), c in zip([(0, 0), (0, 1), (1, 0), (1, 1)], [0, 1, 1, 0])]
    def xl(c):
        k = (c + .6) / 1.6
        return [0, k, k, 0] if k <= 1 else [k - 1, 1, 1, k - 1]
    ax = AP.get("x", []); stp = max(1, len(ax) // 60)
    return dict(title="9주 — 사람이 그리던 경계를 배우게 한다", kicker=kicker(), scenes=[
     dict(t="lines", name="퍼셉트론 학습 — 틀린 수가 0이 되면 멈춘다", lv=2, dur=10, xl=f"에포크 1 → {len(eb)}", yl="그 에포크에 틀린 물고기 수", dec=0, lo=0, hi=22, xt=[[0, "1"], [len(eb) - 1, str(len(eb))]],
          series=[["도미 대 파르키(직선으로 갈림)", "teal", eb], ["횟감 등급(직선으로 안 갈림)", "red", eg]],
          cap=[[0, "틀린 물고기가 나올 때마다 w ← w + η(t − y)x로 고칩니다."], [.5, f"도미·파르키는 {len(eb)}번째 에포크에서 0이 되어 멈춥니다(수렴 정리). 횟감 등급은 18~21마리 사이를 영원히 오갑니다 — 직선 하나로는 갈리지 않기 때문입니다."]]),
     dict(t="map", name="퍼셉트론의 선이 움직인다", lv=2, dur=11, pts=BP.get("pts", []), xr=[-.02, 1.02], yr=[-.02, 1.02], leg=["도미", "파르키"], xl="길이(표준화)", yl="높이(표준화)", frames=pf,
          cap=[[0, "처음에는 무게가 0이라 선이 없습니다. 틀린 물고기를 만날 때마다 선이 그 물고기 쪽으로 기울어집니다."], [.5, "마지막 선은 두 종을 모두 가르지만 한쪽에 바짝 붙어 있습니다 — 8주에 본 '퍼셉트론의 좁은 길'입니다."]]),
     dict(t="map", name="XOR — 직선 둘을 엮으면 된다", lv=3, dur=11, pts=xorpts, xr=[0, 1], yr=[0, 1], leg=["0", "1"], xl="x₁", yl="x₂",
          frames=[dict(t="뉴런 하나: 실패", kv=[["100에포크 뒤 틀린 수", "4 / 4", "red"]]), dict(t="은닉 OR · NAND + 출력 AND", g=[xg[r * 40:(r + 1) * 40] for r in range(40)], lines=[xl(.5) + ["yellow", 2.4, "6 4"], xl(1.5) + ["yellow", 2.4, "6 4"]], kv=[["틀린 수", "0 / 4", "yellow"]])],
          cap=[[0, "(0,1)·(1,0)은 1, (0,0)·(1,1)은 0. 대각선으로 엇갈려 어떤 직선 하나로도 못 가릅니다."], [.5, "은닉 뉴런 둘(OR, NAND)이 직선 둘을 긋고, 출력 뉴런(AND)이 '두 직선 사이'만 1로 엮습니다. 층을 쌓는 이유입니다."]]),
     dict(t="lines", name="활성화 함수 — 계단에서 매끄러운 곡선으로", lv=4, dur=9, xl="가중합 z = −3 → 3", yl="출력", dec=1, lo=-1.1, hi=3.1, xt=[[0, "−3"], [30, "0"], [60, "3"]],
          series=[["계단", "dim", [1 if z > 0 else 0 for z in zz]], ["시그모이드", "teal", [1 / (1 + math.exp(-z)) for z in zz]], ["tanh", "orange", [math.tanh(z) for z in zz]], ["ReLU", "violet", [max(0, z) for z in zz]]],
          cap=[[0, "퍼셉트론의 계단은 0에서 갑자기 바뀌어 '얼마나 고치면 되는지'를 알려 주지 못합니다."], [.5, "시그모이드·tanh·ReLU는 매끄럽거나 꺾인 곡선이라 미분할 수 있고, 겹쳐 쓰면 휘어진 경계를 만듭니다. 10주에 이 기울기로 학습합니다."]]),
     dict(t="map", name="은닉 뉴런을 늘리면 — 직선이 하나씩 늘어난다", lv=5, dur=15, **gb, frames=hf,
          cap=[[0, "은닉 뉴런 1개 = 직선 1개 = 퍼셉트론과 같은 경계(시험 0.771). 점선은 은닉 뉴런 각각의 경계선입니다."], [.35, "은닉 뉴런 2개면 직선 둘이 횟감 띠의 아래·위를 감쌉니다(시험 0.958). 8주에 초파리가 손으로 만든 2차 특징을 기계가 스스로 찾았습니다."], [.7, "8개로 늘리면 학습 0.982지만 시험 0.875 — 경계가 학습 물고기에 맞춰 구불구불해졌습니다."]]),
     dict(t="bars", name="같은 은닉 2개, 시작값만 바꾸면", lv=5, dur=8, max=1, dec=3, rows=[[f"시작값 {i}", v, "teal" if v > .9 else "red"] for i, v in enumerate(D.get("seeds", []))],
          cap=[[0, "구조는 같고 처음 무게(시작값)만 다르게 했습니다."], [.5, "다섯 번 중 셋은 띠를 찾았고(0.958), 둘은 직선 하나에 머물렀습니다(0.854·0.771). 손실 면에 골짜기가 여럿이기 때문입니다 — 10·11주의 숙제."]]),
     dict(t="lines", name="보편 근사 — 은닉 뉴런을 늘리면 어떤 곡선이든", lv=6, dur=10, xl="x = −3 → 3 (원리 확인용 곡선)", yl="f(x)", dec=1, lo=-2, hi=2, xt=[[0, "−3"], [len(ax[::stp]) - 1, "3"]],
          series=[["목표 곡선", "dim", AP.get("t", [])[::stp]], ["은닉 1개", "red", AP.get("1", [])[::stp]], ["은닉 3개", "cyan", AP.get("3", [])[::stp]], ["은닉 10개", "yellow", AP.get("10", [])[::stp]]],
          cap=[[0, "굽이치는 곡선(실제 데이터가 아닌 원리 확인용)을 은닉층 하나짜리 신경망으로 따라 그립니다."], [.5, "은닉 1개는 S자 하나뿐(RMSE 0.525), 3개면 거의 겹치고(0.024), 10개면 구별이 안 됩니다(0.004). 휘어진 조각을 충분히 겹치면 어떤 연속 곡선이든 흉내 냅니다."]]),
     dict(t="bars", name="담판 — 손으로 만든 특징 대 스스로 배운 은닉층", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", D.get("base", 0), "dim"], ["(참고) 퍼셉트론(직선)", .771, "dim"], ["초파리: 2차 특징 + SVM", D.get("fly", 0), "red"], ["주판봇: 다층 퍼셉트론", D.get("aba", 0), "green"]],
          cap=[[0, "둘 다 설정을 학습 데이터 안의 5겹 교차검증으로 골랐습니다. 주판봇은 은닉 2개를 골랐습니다."], [.5, f"시험 물고기 48마리에서 초파리 {D.get('fly', 0):.3f}, 주판봇 {D.get('aba', 0):.3f} — 한 마리 차이로 주판봇 승. 8주와 같은 문제에서 판정이 뒤집혔습니다."]]),
    ])

WEEKS[9] = w09

def w10():
    D = P(10); G = D.get("gd", {}); R = D.get("rate", {}); Bt = D.get("batch", {}); O = D.get("over", {})
    cl = lambda a: [max(-.2, min(.8, v)) for v in a]
    col = lambda h, i: [r[i] for r in h]
    oh = O.get("h", [])
    wr = [[w, f"정답 {t} → {p_}", "orange"] for w, t, p_ in D.get("wrong", [])[:12]]
    wi = [[w, f"은닉 {j + 1}", None] for j, w in enumerate(D.get("wimg", []))]
    return dict(title="10주 — 틀린 만큼 거꾸로 고친다", kicker=kicker(), scenes=[
     dict(t="lines", name="경사하강법 — 학습률에 따라 k가 다르게 움직인다", lv=1, dur=11, xl="걸음 0 → 30", yl="k", dec=2, lo=-.2, hi=.8, xt=[[0, "0"], [30, "30"]],
          series=[["η = 0.01 (너무 작음)", "cyan", cl(G.get("0.01", []))], ["η = 0.1", "green", cl(G.get("0.1", []))], ["η = 0.25 (너무 큼)", "red", cl(G.get("0.25", []))]], ref=[D.get("k_exact", 0), f"식으로 푼 k = {D.get('k_exact', 0):.4f}"],
          cap=[[0, "무게 ≈ k × 길이·높이·너비. 손실의 기울기 dE/dk를 구해 그 반대쪽으로 η만큼씩 k를 옮깁니다."], [.5, "η = 0.1은 다섯 걸음 만에 식으로 푼 답(0.2532)에 닿습니다. 0.01은 30걸음에도 0.236, 0.25는 좌우로 튀며 −12까지 발산합니다."]]),
     dict(t="bars", name="역전파 기울기 대 수치 미분", lv=3, dur=8, max=1, dec=1,
          rows=[["W¹ · 역전파 = 수치", 1, "teal", "+0.00045424"], ["b¹ · 역전파 = 수치", 1, "teal", "−0.09688388"], ["W² · 역전파 = 수치", 1, "teal", "−0.14158771"], ["b² · 역전파 = 수치", 1, "teal", "+0.09684147"]],
          cap=[[0, "역전파로 구한 기울기가 맞는지, 무게를 아주 조금(±0.000001) 바꿔 손실 변화로 잰 기울기와 비교합니다."], [.5, f"네 군데 모두 소수 여덟째 자리까지 같습니다. 가장 큰 상대 차이 {D.get('rel', 0):.1e}."]]),
     dict(t="lines", name="학습률 — 검증 손실(로그 눈금)", lv=4, dur=10, log=True, xl="에포크 1 → 30", yl="검증 손실", xt=[[0, "1"], [29, "30"]],
          series=[[f"η = {k}", c, col(R.get(k, []), 1)] for k, c in [("0.01", "cyan"), ("0.1", "teal"), ("0.5", "green"), ("2.0", "red")]],
          cap=[[0, "숫자 사진 64 → 30 → 10 신경망을 학습률만 바꿔 30에포크 학습했습니다."], [.5, "0.01은 손실 0.888에서 느리게 내려가고, 0.5가 가장 낮습니다(0.082). 2.0은 첫 에포크부터 튀어 10 이상에 머뭅니다 — 발산."]]),
     dict(t="lines", name="미니배치 크기 — 검증 손실(로그 눈금)", lv=4, dur=9, log=True, xl="에포크 1 → 30", yl="검증 손실", xt=[[0, "1"], [29, "30"]],
          series=[[f"{k}장씩", c, col(Bt.get(k, {}).get("h", []), 1)] for k, c in [("1", "orange"), ("32", "teal"), ("1005", "violet")]],
          cap=[[0, "한 걸음에 쓰는 사진 수만 바꿨습니다. 1장씩이면 에포크마다 1,005걸음, 전체(1,005장)면 1걸음."], [.5, "같은 30에포크에서 전체 배치는 걸음이 30번뿐이라 0.565에 머물고, 32장씩(960걸음)과 1장씩(30,150걸음)은 0.08 근처까지 내려갑니다."]]),
     dict(t="imgs", name="틀린 숫자 사진 — 정답 → 판정", lv=5, dur=10, items=wr, cols=6, cs=8,
          cap=[[0, f"시험 540장 중 틀린 {round((1 - D.get('acc', 0)) * 540)}장의 일부입니다. 시험 정확도 {D.get('acc', 0):.3f}."], [.5, "8을 1로, 5를 9로 읽은 것처럼, 사람이 봐도 획이 흐린 사진이 많습니다."]]),
     dict(t="imgs", name="은닉 뉴런이 본 것 — 첫 층 무게(주황 +, 파랑 −)", lv=5, dur=9, items=wi, cols=4, cs=10,
          cap=[[0, "은닉 뉴런 하나의 무게 64개를 8 × 8로 다시 늘어놓으면, 그 뉴런이 '좋아하는' 픽셀(주황)과 '싫어하는' 픽셀(파랑)이 보입니다."], [.5, "사람이 정하지 않았는데도 뉴런마다 반응하는 픽셀 무리가 서로 다릅니다. 8 × 8로는 거칠지만, 이 무리들이 숫자를 가르는 데 쓰인 특징입니다."]]),
     dict(t="lines", name="외우기 시작하면 — 학습 손실과 검증 손실", lv=6, dur=11, log=True, xl="에포크 1 → 200 (학습 사진 150장, 은닉 100개)", yl="손실", xt=[[0, "1"], [O.get("best", 30) - 1, str(O.get("best", 30))], [199, "200"]],
          series=[["학습 손실", "orange", col(oh, 0)], ["검증 손실", "teal", col(oh, 1)]], mark=[O.get("best", 30) - 1, "검증 최저"],
          cap=[[0, "학습 사진을 150장으로 줄이고 은닉 뉴런을 100개로 키워 오래 학습했습니다."], [.5, f"학습 손실은 0.0016까지 계속 줄지만, 검증 손실은 {O.get('best', 30)}에포크(0.230)에서 가장 낮고 다시 올라갑니다. 거기서 멈추면 시험 {O.get('te_es', 0):.3f}, 끝까지 가면 {O.get('te_full', 0):.3f}."]]),
     dict(t="bars", name="담판 — 은닉층 없음 대 은닉층 30개", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", D.get("base", 0), "dim"], ["초파리: 소프트맥스(매개변수 650)", D.get("soft", 0), "red"], ["주판봇: 64 → 30 → 10(2,260)", D.get("acc", 0), "green"]],
          cap=[[0, "같은 학습 1,005장, 같은 학습률·미니배치·40에포크. 은닉층이 있느냐만 다릅니다."], [.5, f"시험 540장에서 초파리 {D.get('soft', 0):.3f}, 주판봇 {D.get('acc', 0):.3f} — 세 장 차이로 주판봇 승. 8 × 8 숫자는 은닉층 없이도 꽤 갈립니다."]]),
    ])

WEEKS[10] = w10

def w11():
    D = P(11); Dp = D.get("deep", {}); IN = D.get("init", {}); DR = D.get("drop", {}); OP = D.get("opt", {}); SH = D.get("sh", {})
    def nrm(a):
        m = max(abs(v) for v in a) or 1
        return [round(v / m, 2) for v in a]
    hx2f = lambda h: [round(int(c, 17) / 16, 2) for c in h]
    dc = [["teal", "시그모이드"], ["orange", "tanh"], ["green", "ReLU + He"], ["violet", "시그모이드 + 배치 정규화"]]
    pool = D.get("pool", [0] * 16)
    pool8 = [pool[(i // 16) * 4 + (i % 8) // 2] for i in range(64)]
    conv_items = [[D.get("img", "0" * 64), f"원래 사진(숫자 {D.get('y0', 0)})", None], [nrm(D.get("fv", [0] * 64)), "세로 경계 필터", "yellow"], [nrm(D.get("fh", [0] * 64)), "가로 경계 필터", "yellow"], [nrm(pool8), "세로 + 2×2 풀링", "cyan"]]
    fm = [[v, f"필터 {j + 1}", None] for j, v in enumerate(D.get("fmap", []))]
    return dict(title="11주 — 깊게 쌓으면 생기는 문제와 해법", kicker=kicker(), scenes=[
     dict(t="lines", name="층별 기울기 크기 — 앞 층으로 갈수록", lv=1, dur=10, log=True, xl="1층(입력 쪽) → 9층(출력 쪽)", yl="무게 기울기의 크기", xt=[[i, str(i + 1)] for i in range(9)],
          series=[["시그모이드 + N(0, 1)", "red", D.get("g_sig", [])], ["ReLU + He", "teal", D.get("g_relu", [])]],
          cap=[[0, "은닉층 8개 신경망에서 10주의 역전파로 층마다 기울기 크기를 쟀습니다."], [.5, "시그모이드는 출력 쪽(9층) 2.32에서 입력 쪽(1층) 0.19로 열두 배 작아집니다. 층마다 σ′ ≤ 0.25를 곱하기 때문입니다. ReLU + He는 층마다 비슷합니다."]]),
     dict(t="lines", name="은닉층 8개 — 활성화 함수에 따라 학습이 된다·안 된다", lv=1, dur=11, xl="에포크 1 → 30", yl="검증 정확도", dec=2, lo=0, hi=1, xt=[[0, "1"], [29, "30"]],
          series=[[n, c, Dp.get(n, {}).get("va", [])] for c, n in dc],
          cap=[[0, "같은 은닉층 8개, 같은 SGD(η = 0.1)로 활성화 함수만 바꿨습니다."], [.5, "시그모이드는 30에포크 내내 0.099 — 열 개 중 아무거나 찍는 수준에서 움직이지 않습니다. tanh 0.968, ReLU + He 0.976, 시그모이드에 배치 정규화를 더하면 0.968."]]),
     dict(t="lines", name="초기화 — 층을 지나며 신호의 크기", lv=2, dur=10, log=True, xl="1층 → 8층(너비 256)", yl="층 출력의 표준편차", xt=[[i, str(i + 1)] for i in range(8)],
          series=[[k, c, [max(v, 1e-4) for v in IN.get(k, [])]] for k, c in zip(IN.keys(), ["red", "orange", "cyan", "green"])],
          cap=[[0, "무작위 입력을 은닉층 8개에 통과시키며 층 출력의 퍼짐(표준편차)을 쟀습니다."], [.5, "무게가 너무 작으면 신호가 0으로 사라지고(8층 0.0000), 너무 크면 tanh가 −1·1에 붙어 포화됩니다(0.97). Xavier·He는 층을 지나도 신호가 살아 있습니다."]]),
     dict(t="lines", name="드롭아웃 — 검증 손실(학습 사진 300장, 큰 신경망)", lv=3, dur=11, xl="에포크 1 → 200", yl="검증 손실", dec=2, lo=0, hi=.4, xt=[[0, "1"], [99, "200"]],
          series=[[f"드롭아웃 {k}", c, DR.get(k, {}).get("vl", [])[::2]] for k, c in [("0.0", "red"), ("0.3", "orange"), ("0.5", "green")]],
          cap=[[0, "학습 사진을 300장으로 줄이고 256 × 2 은닉층으로 200에포크 학습했습니다."], [.5, "드롭아웃이 없으면 32에포크(0.111) 뒤 검증 손실이 다시 오릅니다. 뉴런 절반을 무작위로 끄면(0.5) 최저 0.081, 끝까지 0.091 — 시험 0.952 → 0.967."]]),
     dict(t="lines", name="최적화기 — SGD · 모멘텀 · Adam", lv=4, dur=9, xl="에포크 1 → 30", yl="검증 손실", dec=2, lo=0, hi=2.4, xt=[[0, "1"], [29, "30"]],
          series=[[k, c, OP.get(k, [])] for k, c in zip(OP.keys(), ["red", "cyan", "green"])],
          cap=[[0, "같은 4층 ReLU 신경망을 세 가지 최적화기로 학습했습니다."], [.5, "SGD(η = 0.01)는 10에포크에 1.477로 느리고, 관성을 더한 모멘텀은 0.183, 무게마다 걸음을 조절하는 Adam은 0.199. 30에포크에는 모멘텀 0.128, Adam 0.100."]]),
     dict(t="imgs", name="합성곱 — 필터를 밀며 곱해 더하면", lv=5, dur=10, items=conv_items, cols=4, cs=12,
          cap=[[0, "3 × 3 필터를 8 × 8 사진 위로 한 픽셀씩 밀며 겹친 곳끼리 곱해 더합니다(패딩 1 → 출력도 8 × 8)."], [.5, "세로 경계 필터는 세로 획의 양쪽에서, 가로 경계 필터는 가로 획에서 크게 반응합니다(주황 +, 파랑 −). 2 × 2 최대 풀링은 크기를 반으로 줄입니다."]]),
     dict(t="imgs", name="CNN 첫 층이 스스로 배운 필터 16장의 반응", lv=6, dur=10, items=fm, cols=8, cs=6,
          cap=[[0, "학습한 CNN의 첫 합성곱 층에 시험 사진 한 장을 넣고 필터 16장의 출력(특징 지도)을 늘어놓았습니다."], [.5, "필터마다 반응하는 자리가 다릅니다. 사람이 세로·가로 필터를 정해 주지 않아도, 판정에 쓸모 있는 필터를 역전파로 배웠습니다."]]),
     dict(t="bars", name="사진을 옮기면 — 다층 신경망 대 CNN", lv=6, dur=10, max=1, dec=3,
          rows=sum([[[f"{int(k):+d}픽셀 · 다층", SH.get(k, [0, 0])[0], "red"], [f"{int(k):+d}픽셀 · CNN", SH.get(k, [0, 0])[1], "teal"]] for k in ["-1", "0", "1"]], []),
          cap=[[0, "시험 사진을 좌우로 1픽셀 옮겨 다시 판정했습니다(학습은 옮기지 않은 사진으로)."], [.5, "옮기지 않으면 0.970 대 0.978로 비슷하지만, 1픽셀만 옮겨도 다층 신경망은 0.46~0.48, CNN은 0.61~0.73. 필터와 풀링이 작은 이동을 흡수합니다."]]),
     dict(t="bars", name="담판 — 펴서 보기 대 2차원 그대로 보기", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선", D.get("base", 0), "dim"], ["초파리: 다층 신경망", SH.get("0", [0, 0])[0], "red"], ["주판봇: CNN", SH.get("0", [0, 0])[1], "green"], ["(참고) ±1픽셀 평균 · 다층", (SH.get("-1", [0, 0])[0] + SH.get("1", [0, 0])[0]) / 2, "dim"], ["(참고) ±1픽셀 평균 · CNN", (SH.get("-1", [0, 0])[1] + SH.get("1", [0, 0])[1]) / 2, "cyan"]],
          cap=[[0, f"같은 학습 1,005장, Adam, 40에포크. 매개변수는 다층 {D.get('pm', 0):,}개, CNN {D.get('pc', 0):,}개."], [.5, "시험 540장에서 0.970 대 0.978 — 주판봇 승. 옮긴 사진에서는 차이가 훨씬 커집니다."]]),
    ])

WEEKS[11] = w11

def w12():
    D = P(12); S = D.get("s", []); AR = D.get("ar", {}); HS = D.get("hs", []); BP = D.get("bptt", {}); M = D.get("mem", {}); FC = D.get("fc", {}); RM = D.get("rm", {})
    yrs = D.get("years", []); nte = D.get("n_te", 60)
    avg = lambda a: sum(a) / len(a) if a else 0
    return dict(title="12주 — 순서를 기억하며 판단한다", kicker=kicker(), scenes=[
     dict(t="lines", name="태양 흑점 수 309년 — 약 11년마다 오르내린다", lv=1, dur=10, xl=f"{yrs[0] if yrs else ''}년 → {yrs[-1] if yrs else ''}년", yl="흑점 수", dec=0, lo=0, hi=200,
          xt=[[0, "1700"], [(len(S) - nte) // 2, "1949"], [(len(S) - 1) // 2, "2008"]], series=[["흑점 수", "yellow", S[::2]]], mark=[(len(S) - nte) // 2, "시험 시작"],
          cap=[[0, "1700~2008년 해마다의 태양 흑점 수입니다. 순서가 바뀌면 의미가 사라지는 데이터 — 시계열입니다."], [.5, "약 11년 주기로 오르내리고, 봉우리 높이는 매번 다릅니다. 마지막 60년(1949~2008)을 시험용으로 남겼습니다."]]),
     dict(t="bars", name="지난 p년의 가중합(자기회귀) — 시험 RMSE", lv=1, dur=9, max=60, dec=2,
          rows=[["기준선: 학습 평균", D.get("base_mean", 0), "dim"], ["기준선: 작년 값", D.get("base_last", 0), "dim"]] + [[f"AR({k})", AR.get(k, 0), "teal" if k != "11" else "yellow"] for k in ["1", "2", "3", "5", "11", "22"]],
          cap=[[0, "3주의 선형 회귀로 '지난 p년 → 다음 해'를 맞혔습니다. 작년 값만 그대로 써도 RMSE 32.90."], [.5, "p = 11(한 주기)에서 19.34로 가장 좋습니다. 다만 p를 사람이 정해야 하고, 그보다 먼 과거는 볼 수 없습니다."]]),
     dict(t="lines", name="순환 신경망의 은닉 상태 — 11년을 읽으며 바뀐다", lv=2, dur=9, xl="시점 t = 1 → 11", yl="은닉 상태 값", dec=2, lo=-1, hi=1, xt=[[i, str(i + 1)] for i in range(11)],
          series=[[f"은닉 {j + 1}", c, [h[j] for h in HS]] for j, c in enumerate(["teal", "orange", "cyan", "violet"])],
          cap=[[0, "같은 무게 Wₓ·Wₕ로 한 해씩 읽습니다. 새 은닉 상태 = tanh(올해 입력 + 지난 은닉 상태)."], [.5, "은닉 상태는 지금까지 읽은 것의 요약(기억)입니다. 매개변수는 24개 — 몇 년을 읽든 같습니다(무작위 무게로 보인 원리)."]]),
     dict(t="lines", name="시간을 거슬러 갈수록 — 기울기 크기(로그 눈금)", lv=3, dur=10, log=True, xl="거슬러 간 시점 수 1 → 39", yl="‖∂h_T / ∂h_t‖", xt=[[0, "1"], [19, "20"], [38, "39"]],
          series=[[f"Wₕ 크기 {k}", c, BP.get(k, [])] for k, c in [("0.8", "red"), ("1.0", "orange"), ("3.0", "cyan")]],
          cap=[[0, "오늘의 오차가 과거 시점의 은닉 상태에 미치는 영향을, 시점을 거슬러 가며 쟀습니다(무작위 순환 신경망, 원리 확인용)."], [.5, "Wₕ가 작으면 39걸음 앞에는 10⁻¹² — 먼 과거는 배울 수 없습니다(기울기 소실). 크면 줄지 않거나 터질 수 있습니다(폭발). 11주의 '깊이'가 여기서는 '시간'입니다."]]),
     dict(t="bars", name="첫 값을 T걸음 뒤에 맞히기 — 시작값 세 번 평균", lv=4, dur=11, max=1, dec=3,
          rows=[[f"T = {T} · {k}", avg(M.get(f"{T}-{k}", [])), c] for T in ["10", "40"] for k, c in [("RNN", "red"), ("LSTM", "green"), ("GRU", "cyan")]],
          cap=[[0, "첫 값의 부호만 기억하고 나머지는 잡음인 수열에서, T걸음 뒤에 첫 값의 부호를 맞힙니다(원리 확인용 과제)."], [.5, "10걸음이면 셋 다 1.0. 40걸음이면 LSTM은 시작값 셋 모두 1.0, RNN은 셋 중 하나만 성공, GRU는 30에포크 안에 셋 다 실패했습니다."]]),
     dict(t="bars", name="매개변수 수(은닉 16, 입력 1)", lv=5, dur=8, max=1200, dec=0,
          rows=[[k, D.get("counts", {}).get(k, 0), c] for k, c in [("RNN", "red"), ("GRU", "cyan"), ("LSTM", "green")]],
          cap=[[0, "문 하나마다 무게 한 벌이 필요합니다."], [.5, "RNN 288개, 문이 둘인 GRU 912개, 문이 셋 + 후보인 LSTM 1,152개(RNN의 네 배)."]]),
     dict(t="lines", name="시험 60년(1949~2008) — 실제와 예측", lv=6, dur=11, xl="1949년 → 2008년", yl="흑점 수", dec=0, lo=0, hi=200, xt=[[0, "1949"], [nte - 1, "2008"]],
          series=[["실제", "dim", D.get("yt", [])], ["AR(11)", "red", FC.get("AR", [])], ["LSTM", "green", FC.get("LSTM", [])], ["GRU", "cyan", FC.get("GRU", [])]],
          cap=[[0, "같은 '지난 11년' 창으로 다음 해를 맞혔습니다."], [.5, f"RMSE: AR(11) {RM.get('AR', 0):.2f}, GRU {RM.get('GRU', 0):.2f}, LSTM {RM.get('LSTM', 0):.2f}, RNN {RM.get('RNN', 0):.2f}. 세 신경망과 가중합 한 번이 거의 같습니다. 가장 큰 1957년 봉우리(190.2)는 AR 185.8, GRU 168.2, LSTM 160.5로 예측했습니다."]]),
     dict(t="bars", name="담판 — 가중합 한 번 대 기억 상자", lv=6, dur=9, max=60, dec=2,
          rows=[["기준선: 학습 평균", D.get("base_mean", 0), "dim"], ["기준선: 작년 값", D.get("base_last", 0), "dim"], ["초파리: AR(11)", RM.get("AR", 0), "red"], ["주판봇: LSTM", RM.get("LSTM", 0), "green"]],
          cap=[[0, "RMSE는 작을수록 좋습니다. 매개변수는 AR(11) 12개, LSTM 1,169개."], [.5, f"{RM.get('AR', 0):.2f} 대 {RM.get('LSTM', 0):.2f} — 초파리 승. 데이터가 300개 남짓이고 패턴이 한 주기 안에 있으면, 가중합 한 번이 기억 상자만큼 합니다."]]),
    ])

WEEKS[12] = w12

def w13():
    D = P(13); EX = D.get("ex", []); TL = D.get("tl", {}); IO = D.get("ious", [0] * 11)
    gt = lambda e: [[b[0], b[1], b[2], None, "gt"] for b in e["gt"]]
    items_gt = [dict(img=e["img"], boxes=gt(e), t=f"정답 상자 {len(e['gt'])}개") for e in EX[:3]]
    e0 = EX[0] if EX else dict(img="0" * 576, gt=[], sl=[], gr=[], seg="a" * 576)
    raw = [[b[0], b[1], b[2], b[3], "raw"] for b in D.get("raw0", [])]
    items_nms = [dict(img=e0["img"], boxes=raw, t=f"점수 0.5 이상 후보 {len(raw)}개"), dict(img=e0["img"], boxes=gt(e0) + [[b[0], b[1], b[2], b[3], "pr"] for b in e0["sl"]], t="NMS 뒤")]
    items_sl = [dict(img=e["img"], boxes=gt(e) + [[b[0], b[1], b[2], b[3], "pr"] for b in e["sl"]], t="슬라이딩 윈도우") for e in EX[3:6]]
    items_gr = [dict(img=e["img"], boxes=gt(e) + [[b[0], b[1], b[2], b[3], "pr"] for b in e["gr"]], t="격자 탐지기") for e in EX[3:6]]
    items_seg = [x for e in EX[:2] for x in (dict(img=e["img"], boxes=[], t="장면"), dict(img=e["img"], seg=e["seg"], boxes=[], t="픽셀 분할(색 = 숫자)"))]
    return dict(title="13주 — 사진에서 무엇을 어디에서 찾는다", kicker=kicker(), scenes=[
     dict(t="det", name="분류에서 탐지로 — 숫자 여러 개가 든 장면", lv=1, dur=9, items=items_gt, cs=7,
          cap=[[0, "24 × 24 장면에 손글씨 숫자를 1~3개 놓았습니다(시험 장면은 시험용 숫자 사진으로만 만듦). 점선이 정답 상자와 숫자입니다."], [.5, "분류는 '무엇', 탐지는 '무엇이 어디에'까지 답합니다. 맞힌 상자인지는 정답 상자와 겹친 비율(IoU ≥ 0.5)로 봅니다."]]),
     dict(t="det", name="슬라이딩 윈도우 — 289번 묻고 NMS로 하나만", lv=2, dur=11, items=items_nms, cs=7,
          cap=[[0, "8 × 8 창을 한 픽셀씩 옮기며 숫자·배경 분류기(11주 CNN + 배경)에 289번 묻습니다. 주황 선이 점수 0.5 이상인 후보입니다."], [.5, "한 숫자 둘레에 후보가 여럿 생깁니다. 점수 높은 것부터 남기고 많이 겹치는(IoU ≥ 0.3) 것은 버리면(NMS) 숫자마다 하나가 남습니다."]]),
     dict(t="bars", name="탐지 성적 — 정밀도 · 재현율 · AP", lv=3, dur=9, max=1, dec=3,
          rows=[["슬라이딩 윈도우 정밀도", D.get("p_s", 0), "cyan"], ["슬라이딩 윈도우 재현율", D.get("r_s", 0), "cyan"], ["슬라이딩 윈도우 AP", D.get("ap_s", 0), "red"], ["격자 탐지기 정밀도", D.get("p_g", 0), "teal"], ["격자 탐지기 재현율", D.get("r_g", 0), "teal"], ["격자 탐지기 AP", D.get("ap_g", 0), "green"]],
          cap=[[0, f"시험 장면 300개, 숫자 {D.get('npos', 0)}개. 정밀도 = 찾았다고 한 것 중 맞은 비율, 재현율 = 실제 숫자 중 찾은 비율."], [.5, "AP는 점수 기준을 바꿔 가며 얻은 정밀도·재현율 곡선을 하나의 숫자로 요약합니다. 슬라이딩 윈도우 0.794, 격자 탐지기 0.903."]]),
     dict(t="det", name="격자 탐지기 — 구역마다 '있나·무엇·어디'를 한 번에", lv=4, dur=10, items=items_gr, cs=7, grid=True,
          cap=[[0, "장면을 3 × 3 격자로 나누고, 신경망이 한 번에 구역마다 '숫자가 있을 확률, 어떤 숫자, 중심이 어디'를 냅니다(YOLO의 생각)."], [.5, "289번 묻는 대신 한 번. 상자 위치도 함께 배워 겹침이 정확해졌습니다."]]),
     dict(t="det", name="같은 장면의 슬라이딩 윈도우", lv=4, dur=8, items=items_sl, cs=7,
          cap=[[0, "같은 시험 장면에 슬라이딩 윈도우 + NMS를 썼습니다."], [.5, "숫자가 서로 붙어 있으면 창이 두 숫자에 걸쳐 엉뚱한 상자를 만들기도 합니다."]]),
     dict(t="det", name="분할 — 픽셀마다 무엇인지", lv=5, dur=9, items=items_seg, cs=5,
          cap=[[0, "상자 대신 픽셀 하나하나에 '배경인지, 어떤 숫자인지'를 붙입니다. 풀링 없이 크기를 유지하는 완전 합성곱 신경망을 썼습니다."], [.5, f"픽셀 정확도 {D.get('pixacc', 0):.3f}이지만 배경이 {D.get('bgfrac', 0) * 100:.1f}%라 의미가 적습니다. 숫자별 IoU 평균은 {sum(IO[:10]) / 10:.3f}."]]),
     dict(t="bars", name="숫자별 분할 IoU", lv=5, dur=8, max=1, dec=2, rows=[[f"숫자 {c}", IO[c], "teal" if IO[c] >= .7 else "orange"] for c in range(10)],
          cap=[[0, "숫자마다 '예측 픽셀과 정답 픽셀이 겹친 넓이 ÷ 합친 넓이'입니다."], [.5, "0·4·6은 0.77 이상, 8·9·5·2는 0.6 안팎 — 획이 비슷한 숫자끼리 픽셀이 섞였습니다."]]),
     dict(t="bars", name="전이학습 — 숫자 5~9를 열 장씩만으로", lv=6, dur=9, max=1, dec=3,
          rows=[["처음부터", TL.get("scratch", 0), "red"], ["0~4의 필터를 빌림(전이학습)", TL.get("tl", 0), "green"], ["전이학습 + 좌우 1픽셀 증강", TL.get("tla", 0), "cyan"]],
          cap=[[0, f"숫자 0~4로 배운 합성곱 필터를 얼려 두고, 5~9는 숫자마다 10장(50장)으로 새 출력층만 배웠습니다(시험 {TL.get('n', 0)}장)."], [.5, "처음부터 0.933, 전이학습 0.955. 이번에는 좌우 1픽셀 증강을 더해도 0.952로 이득이 없었습니다."]]),
     dict(t="bars", name="담판 — 289번 묻기 대 한 번에 보기", lv=6, dur=9, max=1, dec=3,
          rows=[["기준선(아홉 자리에 가장 흔한 숫자)", D.get("ap_b", 0), "dim"], ["초파리: 슬라이딩 윈도우 + NMS", D.get("ap_s", 0), "red"], ["주판봇: 격자 탐지기", D.get("ap_g", 0), "green"]],
          cap=[[0, "AP(IoU ≥ 0.5), 시험 장면 300개. 슬라이딩 윈도우는 장면마다 신경망을 289번, 격자 탐지기는 1번 돌립니다."], [.5, "0.794 대 0.903 — 주판봇 승. 분류기를 모든 곳에 묻는 것보다 탐지 자체를 배우는 쪽이 빠르고 정확했습니다."]]),
    ])

WEEKS[13] = w13
def _merge_labels(EM, r=.06):
    """거의 같은 자리의 단어는 이름표를 하나로 합친다(글자 겹침 방지)."""
    out, used = [], set()
    for i, e in enumerate(EM):
        grp = [j for j, f in enumerate(EM) if j not in used and abs(f[1] - e[1]) < r and abs(f[2] - e[2]) < r] if i not in used else []
        used.update(grp)
        out.append([e[1], e[2], e[3], 0, "·".join(EM[j][0] for j in grp) if grp else ""])
    return out

def w14():
    D = P(14); NM = D.get("names", ["환불", "배송", "고장", "계정"]); B = D.get("bow", []); PP = D.get("pp", {}); H = D.get("hit", {}); CV = D.get("curve", {})
    b1 = B[1] if len(B) > 1 else dict(s="", w=[])
    EM = D.get("emb", []); xs = [e[1] for e in EM] or [0]; ys = [e[2] for e in EM] or [0]
    pad = lambda lo, hi: [lo - .15 * (hi - lo + 1e-9), hi + .15 * (hi - lo + 1e-9)]
    att0 = D.get("att", {}).get("어제 주문한 택배 아직 안 왔어요", [[1]])
    big = D.get("big", {}); steps = []; a = "어제"
    for _ in range(5):
        c = big.get(a, [["</s>", 1]])[:5]
        if not c or c[0][0] == "</s>": break
        steps.append([" " + c[0][0], [[" " + w if w != "</s>" else "↵", pr] for w, pr in c], [max(0, 1 - sum(pr for _, pr in c))]]); a = c[0][0]
    R_tf, R_np = D.get("R_tf", [0, 0, 0]), D.get("R_np", [0, 0, 0])
    c3 = CV.get("300", [[0, 0, 0], [0, 0, 0]])
    return dict(title="14주 — 글을 숫자로 바꿔 판단한다", kicker=kicker(), scenes=[
     dict(t="bars", name="TF-IDF — 문장 안의 단어마다 무게", lv=1, dur=9, max=.8, dec=3, lw=150,
          rows=[[w[0], w[3], "teal"] for w in sorted(b1["w"], key=lambda z: -z[3])],
          cap=[[0, f"'{b1['s']}' — 단어 주머니는 단어마다 몇 번 나왔는지 셉니다(순서는 버림)."], [.5, "여러 문장에 흔한 '확인'·'부탁드립니다'는 0.376으로 낮게, 드문 '잊어버렸어요'·'비밀번호'는 0.542·0.487로 높게 — TF-IDF의 무게입니다."]]),
     dict(t="bars", name="단어 주머니로 문의 분류 — 보통 문장과 '말고' 문장", lv=1, dur=10, max=1, dec=3,
          rows=[["기준선: 가장 흔한 문의", D.get("base", 0), "dim"], ["단어 개수 + 로지스틱", D.get("acc_c", 0), "teal"], ["TF-IDF + 로지스틱", D.get("acc_t", 0), "teal"],
                ["TF-IDF — 보통 문장", D.get("acc_t_n", 0), "green"], ["TF-IDF — '말고' 문장", D.get("acc_t_m", 0), "red"]],
          cap=[[0, f"연습용 고객 문의 학습 {D.get('ntr', 0):,}문장, 시험 {D.get('nte', 0):,}문장(이 시리즈를 위해 규칙으로 만든 문장). 4종류: 환불·배송·고장·계정."], [.5, f"보통 문장은 {D.get('acc_t_n', 0):.3f}이지만 '배송 말고 환불 문의드려요' 같은 '말고' 문장은 {D.get('acc_t_m', 0):.3f} — 반쯤 찍기. 순서를 버렸기 때문입니다."]]),
     dict(t="map", name="단어 임베딩 — 함께 나오는 단어가 뜻을 정한다", lv=2, dur=10, xr=pad(min(xs), max(xs)), yr=pad(min(ys), max(ys)), xl="", yl="", w=400,
          leg=NM + ["공통"], cols=["#0f766e", "#ea580c", "#0891b2", "#7c3aed", "#64748b"], pts=_merge_labels(EM),
          frames=[dict(t="두 단어의 유사도", kv=[["원-핫: 환불 · 반품", f"{D.get('oh', 0):.2f}"], ["임베딩: 환불 · 반품", f"{D.get('e_hb', 0):.2f}", "green"], ["임베딩: 환불 · 택배", f"{D.get('e_ht', 0):.2f}"]])],
          cap=[[0, "단어마다 '앞뒤 두 단어 안에 무엇이 함께 나왔나'를 세어 표를 만들고, 그 표를 숫자 16개로 줄였습니다(5주의 차원 축소). 그림은 그 16개를 평면에 펼친 것입니다."], [.5, f"같은 자리에 오는 '환불·반품·취소'는 가까이 모입니다. 원-핫으로는 0이던 '환불·반품' 유사도가 {D.get('e_hb', 0):.2f}가 됩니다."]]),
     dict(t="attn", name="어텐션 — 단어마다 문장의 어디를 볼까", lv=3, dur=11, toks="어제 주문한 택배 아직 안 왔어요".split(), W=att0, map=True, mapt="softmax(QKᵀ/√d)",
          cap=[[0, "단어(질문)마다 모든 단어(열쇠)와 점수를 내고, 소프트맥스로 비율을 만듭니다. 여기서는 학습 전 단어 임베딩을 그대로 Q와 K로 썼습니다."], [.5, "학습 전에는 각 단어가 주로 자기 자신을 봅니다. 학습하면 '무엇을 볼지'를 정하는 무게(Q·K·V를 만드는 행렬)를 배웁니다."]]),
     dict(t="attn", name="학습된 어텐션 — '말고' 다음 자리를 본다", lv=4, dur=10, toks=D.get("probe", "배송 말고 환불 문의드려요").split(), W=D.get("al", [[1]]), map=True, mapt="학습된 어텐션(두 머리 평균)",
          cap=[[0, "트랜스포머 분류기를 학습한 뒤 '배송 말고 환불 문의드려요'의 어텐션을 꺼냈습니다."], [.5, "모든 단어가 '말고' 다음 자리(환불)와 마지막 단어를 더 봅니다. '환불 말고 배송'으로 바꾸면 이번에는 '배송' 자리를 봅니다."]]),
     dict(t="bars", name="트랜스포머 — 위치 정보가 있을 때와 없을 때", lv=4, dur=9, max=1, dec=3,
          rows=[["위치 없음 — 보통 문장", R_np[1], "dim"], ["위치 없음 — '말고' 문장", R_np[2], "red"], ["위치 있음 — 보통 문장", R_tf[1], "teal"], ["위치 있음 — '말고' 문장", R_tf[2], "green"]],
          cap=[[0, "어텐션은 단어들의 '집합'을 봅니다. 순서를 섞어도 결과가 같습니다."], [.5, f"위치 임베딩을 빼면 '말고' 문장 {R_np[2]:.3f}(단어 주머니와 비슷). 위치를 더하면 {R_tf[2]:.3f}."]]),
     dict(t="tokens", name="언어 모델 — 앞 단어를 보고 다음 단어를 고른다", lv=5, dur=11, prompt="어제", steps=steps or [[" ", [[" ", 1]], [0]]],
          cap=[[0, "앞 한 단어 다음에 어떤 단어가 몇 번 나왔는지 세어 확률을 만들었습니다(바이그램 언어 모델)."], [.5, "가장 높은 후보를 하나씩 이어 쓰면 문장이 됩니다. 대규모 언어 모델(LLM)도 같은 일 — 다음 말 맞히기 — 을 트랜스포머로, 훨씬 긴 앞 문맥과 엄청난 양의 글로 합니다."]]),
     dict(t="bars", name="당혹도 — 다음 단어 후보를 평균 몇 개 중에서 고르나", lv=5, dur=8, max=60, dec=1,
          rows=[["앞을 안 봄(한 단어 빈도)", PP.get("uni", 0), "red"], ["앞 한 단어", PP.get("bi", 0), "teal"], ["앞 두 단어", PP.get("tri", 0), "green"]],
          cap=[[0, f"시험 문장에서 실제 다음 단어에 준 확률로 잽니다. 단어 종류는 {D.get('nw', 0)}개."], [.5, f"앞을 안 보면 {PP.get('uni', 0):.1f}개 중 고르는 셈, 앞 한 단어를 보면 {PP.get('bi', 0):.1f}개, 두 단어면 {PP.get('tri', 0):.1f}개. 앞 문맥이 길수록 잘 맞힙니다."]]),
     dict(t="bars", name="찾아서 답한다(RAG) — 정책 문서 12개, 질문 36개", lv=6, dur=10, max=1, dec=3,
          rows=[["검색 없이 한 가지 답만", D.get("acc_none", 0), "dim"], ["TF-IDF 검색 1등 적중", H.get("t1", 0), "teal"], ["임베딩 검색 1등 적중", H.get("e1", 0), "cyan"], ["둘을 반반 1등 적중", H.get("h1", 0), "green"], ["둘을 반반 3등 안 적중", H.get("h3", 0), "green"]],
          cap=[[0, "질문과 가장 비슷한 정책 문서를 찾아, 그 문서에 적힌 숫자로 답합니다. 언어 모델이 기억으로 지어내는 대신 근거를 찾아 보게 하는 방법입니다."], [.5, f"같은 단어(TF-IDF)와 비슷한 뜻(임베딩)을 반반 섞으면 1등 적중 {H.get('h1', 0):.3f}, 3등 안 {H.get('h3', 0):.3f}. 틀린 1등 문서를 고르면 틀린 근거로 답합니다."]]),
     dict(t="bars", name="담판 — 라벨 붙은 문의 300개로", lv=6, dur=10, max=1, dec=3,
          rows=[["기준선: 가장 흔한 문의", D.get("base", 0), "dim"], ["초파리: 두 단어 묶음 + 로지스틱", c3[0][0], "red"], ["주판봇: 트랜스포머", c3[1][0], "green"],
                ["초파리 — '말고' 문장", c3[0][2], "red"], ["주판봇 — '말고' 문장", c3[1][2], "green"]],
          cap=[[0, "3,000문장으로 배우면 둘 다 1.000입니다. X2가 실제로 라벨을 붙인 문의는 300개 — 같은 300개로 다시 겨뤘습니다(트랜스포머는 시작값 세 번 평균)."], [.5, f"{c3[0][0]:.3f} 대 {c3[1][0]:.3f} — 초파리 승. '말고 환불' 같은 두 단어 묶음 하나로 순서를 잡았고, 무게는 트랜스포머의 6분의 1입니다."]]),
    ])

WEEKS[14] = w14
def w15():
    D = P(15); G = dict(NR=D.get("NR", 4), NC=D.get("NC", 12), gap=D.get("gap", []), start=D.get("start", [3, 0]), goal=D.get("goal", [3, 11]))
    RT = D.get("ret", {}); QS = D.get("qs", {}); E = D.get("eps", {}); DU = D.get("duel", {}); BR = D.get("br", {})
    short = [[3, 0]] + [[2, c] for c in range(12)] + [[3, 11]]
    safe = [[3, 0], [2, 0], [1, 0], [0, 0]] + [[0, c] for c in range(1, 12)] + [[1, 11], [2, 11], [3, 11]]
    clip = lambda a: [max(-150, v) for v in a]
    xt = lambda n: [[i, str(i * 10)] for i in range(0, n, 10)]
    vh = D.get("vh", [[[0] * 12] * 4])
    sar, ql = DU.get("sarsa", {}), DU.get("q", {})
    return dict(title="15주 — 해 보고 보상으로 배운다", kicker=kicker(), scenes=[
     dict(t="gw", name="상태·행동·보상 — 공장 바닥 격자", lv=1, dur=10, **G, frames=[
          dict(t="틈 옆 최단 길(13걸음)", path=short, pc="orange", kv=[f"γ = 1 리턴 {RT.get('s1', 0):.0f}", f"γ = 0.9 리턴 {RT.get('s9', 0):.2f}"]),
          dict(t="위로 돌아가는 길(17걸음)", path=safe, pc="cyan", kv=[f"γ = 1 리턴 {RT.get('f1', 0):.0f}", f"γ = 0.9 리턴 {RT.get('f9', 0):.2f}"])],
          cap=[[0, "X1 공장 바닥을 4 × 12 격자로 줄인 연습용 환경입니다. S에서 G까지 가는데, 맨 아래 빨간 줄은 컨베이어 틈 — 빠지면 −100점, 출발점으로 돌아갑니다."], [.5, "한 걸음마다 −1점. 앞으로 받을 보상의 합(리턴)이 클수록 좋은 길입니다. 틈 옆 길은 13걸음(−13), 위로 돌아가면 17걸음(−17)."]]),
     dict(t="gw", name="가치 반복 — 도착점의 가치가 거꾸로 퍼진다", lv=2, dur=11, **G, lo=-15, hi=0, frames=[dict(t=f"반복 {i}회", v=vh[i]) for i in [0, 2, 5, 9, 13] if i < len(vh)] + [dict(t="수렴 — 가치가 가장 큰 쪽이 정책", v=vh[-1], p=D.get("pv"))],
          cap=[[0, "환경의 규칙(모델)을 알면, 벨만 식으로 '그 자리에서 앞으로 받을 보상의 합(가치)'을 거꾸로 계산할 수 있습니다."], [.5, f"반복할수록 G 근처부터 가치가 퍼져, 출발점 가치는 {D.get('vs', -13):.0f}(13걸음)에서 멈춥니다. 화살표 = 가치가 가장 큰 이웃 쪽 — 틈 바로 위를 따라갑니다."]]),
     dict(t="gw", name="Q-학습 — 해 보며 표를 채운다", lv=3, dur=12, **G, lo=-30, hi=0, frames=[dict(t=f"{k}번째 에피소드 뒤", v=QS[k]["v"], p=QS[k]["p"], path=QS[k]["path"], pc="orange") for k in ["1", "10", "50", "100", "500"] if k in QS],
          cap=[[0, "규칙을 모르는 로봇이 직접 움직이며, 받은 보상으로 Q(상태, 행동) 표를 고칩니다. 색 = 그 자리에서 가장 큰 Q, 화살표 = 지금 생각하는 가장 좋은 행동."], [.5, f"처음엔 엉뚱한 곳을 헤매다 500번째에는 틈 옆 최단 길(13걸음)을 찾았습니다(탐험을 끄고 표대로 간 길)."]]),
     dict(t="lines", name="Q-학습 학습 곡선 — 에피소드마다 받은 보상", lv=3, dur=9, xl="에피소드(10번씩 평균)", yl="한 에피소드 보상(−150 아래는 잘라 표시)", dec=0, lo=-150, hi=0,
          xt=xt(len(D.get("rq", []))), series=[["Q-학습(ε = 0.1)", "orange", clip(D.get("rq", []))]],
          cap=[[0, f"처음 10번은 평균 {D.get('rq10', 0):.0f}점 — 틈에 자주 빠집니다."], [.5, f"마지막 100번은 평균 {D.get('rq100', 0):.0f}점. 최단 길을 알아도 10%는 무작위로 움직여(탐험) 가끔 틈에 빠집니다."]]),
     dict(t="bars", name="탐험의 값 — ε에 따른 학습 중 보상(막대 길이 = 잃은 점수)", lv=4, dur=9, neg=True, dec=1, lw=190,
          rows=[[f"ε = {k}", E[k]["last"], "teal" if k in ("0.0", "0.05") else "orange"] for k in ["0.0", "0.05", "0.1", "0.3"] if k in E],
          cap=[[0, "ε = 무작위로 움직일 확률. 마지막 100에피소드의 평균 보상입니다(시작값 다섯 번 평균, 0에 가까울수록 좋음)."], [.5, "이 환경에서는 ε = 0도 최단 길을 찾았습니다 — 처음 Q를 0으로 두면 안 가 본 행동이 더 좋아 보여 저절로 탐험하기 때문(낙관적 초깃값). 탐험이 많을수록 학습 중 보상은 줄어듭니다."]]),
     dict(t="bars", name="배치가 바뀌면 — 틈을 덮은 뒤 찾은 길의 걸음 수", lv=4, dur=9, max=14, dec=1, lw=210,
          rows=[["ε = 0 (탐험 없음)", sum(BR.get("0.0", [13])) / max(1, len(BR.get("0.0", [13]))), "red"], ["ε = 0.1", sum(BR.get("0.1", [13])) / max(1, len(BR.get("0.1", [13]))), "green"], ["새 최단 길", 11, "dim"]],
          cap=[[0, "250번째 에피소드부터 틈을 덮개로 덮어 맨 아래 줄이 안전해졌습니다. 새 최단 길은 11걸음."], [.5, f"ε = 0은 다섯 번 모두 옛 길(13걸음)을 고집했고, ε = 0.1은 다섯 번 중 {sum(1 for v in BR.get('0.1', []) if v == 11)}번 새 길을 찾았습니다. 세상이 바뀔 수 있으면 탐험이 필요합니다."]]),
     dict(t="lines", name="DQN — 표 대신 신경망으로", lv=5, dur=9, xl="에피소드(10번씩 평균)", yl="한 에피소드 보상(−150 아래는 잘라 표시)", dec=0, lo=-150, hi=0,
          xt=xt(len(D.get("rd", []))), series=[["DQN(신경망)", "violet", clip(D.get("rd", []))], ["Q 표", "orange", clip(D.get("rq", []))]],
          cap=[[0, f"상태를 '몇째 줄 · 몇째 열' 표시 16개로 넣고 신경망이 행동 네 개의 Q를 냅니다. 경험 재생과 목표 신경망을 씁니다(매개변수 {D.get('npar', 0):,}개)."], [.5, f"처음엔 거의 무작위(탐험 1.0에서 줄여 감)라 보상이 낮다가, 마지막 50번 평균 {D.get('rdl', 0):.1f}. 탐험을 끄고 가면 {D.get('lpd', 0)}걸음으로 도착."]]),
     dict(t="gw", name="두 방식이 배운 길 — SARSA 대 Q-학습", lv=6, dur=10, **G, frames=[
          dict(t="Q-학습: 틈 바로 옆 최단 길", path=ql.get("path", short), pc="orange", kv=[f"학습 중 틈에 빠진 비율 {ql.get('falls', 0):.3f}"]),
          dict(t="SARSA: 한 줄 위를 돌아가는 길", path=sar.get("path", safe), pc="green", kv=[f"학습 중 틈에 빠진 비율 {sar.get('falls', 0):.3f}"])],
          cap=[[0, "Q-학습은 '다음엔 가장 좋은 행동을 할 것'이라 보고 배워, 틈 바로 옆 최단 길을 고릅니다."], [.5, "SARSA는 '실제로 할 행동(10%는 무작위)'으로 배워, 미끄러질 수 있는 틈 옆을 피해 위로 돌아갑니다."]]),
     dict(t="bars", name="담판 — 학습하면서 일할 때 잃은 점수(101~500번째 에피소드)", lv=6, dur=10, neg=True, dec=1, lw=230,
          rows=[["주판봇: Q-학습(최단 길)", ql.get("online", 0), "red"], ["초파리: SARSA(안전한 길)", sar.get("online", 0), "green"]],
          cap=[[0, "X1의 로봇은 일하면서 계속 배웁니다(ε = 0.1). 시작값 열 번 평균."], [.5, f"SARSA {sar.get('online', 0):.1f} 대 Q-학습 {ql.get('online', 0):.1f} — 초파리 승. 틈에 빠진 에피소드 비율 {sar.get('falls', 0):.3f} 대 {ql.get('falls', 0):.3f}. 탐험을 끄면 Q-학습의 길(13걸음)이 더 짧습니다."]]),
    ])

WEEKS[15] = w15
def wfin():
    D = P("기말"); A = D.get("a", {}); B = D.get("b", {}); Cc = D.get("c", {})
    import page_fin as _PF
    ss, sm = sum(_PF.SCORE["sia"].values()), sum(_PF.SCORE["moa"].values())
    G = dict(NR=4, NC=12, gap=Cc.get("gap", []), start=[3, 0], goal=[3, 11])
    yrs = B.get("years", [])
    return dict(title="최종 보스 — 현장 투입 허가 시험", kicker=kicker(), scenes=[
     dict(t="bars", name="의뢰 A — 공장 카메라 숫자 판독", lv=2, dur=9, max=1, dec=3,
          rows=[["시아판 · 깨끗한 시험 사진", A.get("sia_clean", 0), "dim"], ["시아판 · 카메라 사진(±1픽셀)", A.get("sia_cam", 0), "red"], ["모아판 · 깨끗한 시험 사진", A.get("moa_clean", 0), "dim"], ["모아판 · 카메라 사진(±1픽셀)", A.get("moa_cam", 0), "green"]],
          cap=[[0, "X1의 카메라는 흔들려 사진이 위아래·좌우로 1픽셀쯤 어긋납니다. 시아판은 깨끗한 시험 사진으로만 쟀습니다."], [.5, f"깨끗한 사진은 시아판 {A.get('sia_clean', 0):.3f}로 더 높지만, 카메라 사진에서는 {A.get('sia_cam', 0):.3f}로 무너집니다. 합성곱 + 이동 증강의 모아판은 {A.get('moa_cam', 0):.3f}."]]),
     dict(t="lines", name="의뢰 B — 1980년 이후 흑점 수와 두 예측", lv=3, dur=10, xl="연도", yl="흑점 수", dec=0, lo=0,
          xt=[[i, str(y)] for i, y in enumerate(yrs) if i % 5 == 0], series=[["실제", "txt", B.get("true", [])], ["시아판(구할 수 있는 값으로)", "red", B.get("sia", [])], ["모아판(지난 11년 값)", "green", B.get("moa", [])]],
          cap=[[0, f"시아판은 '앞뒤 5년 평균'(내년·내후년 값 포함)을 특징으로 써 검증 RMSE {B.get('sia_val', 0)}을 보고했습니다. 연말에 내년을 예측할 때는 그 값을 구할 수 없습니다."], [.5, f"구할 수 있는 값으로 실제로 써 보면 시아판 {B.get('sia_use', 0)}, 작년 값 그대로 {B.get('naive', 0)}, 모아판 {B.get('moa_use', 0)}."]]),
     dict(t="gw", name="의뢰 C — 미끄러운 창고에서 두 로봇이 배운 길", lv=4, dur=10, **G, frames=[
          dict(t="시아판: 미끄러짐 없는 시뮬레이터에서 배운 틈 옆 최단 길", path=Cc.get("sia_path", []), pc="red", kv=[f"실제 창고 사고 {Cc.get('sia_fall', 0):.3f}", f"평균 보상 {Cc.get('sia_real', 0)}"]),
          dict(t="모아판: 미끄러짐 10%를 넣고 배운 한 줄 위 길", path=Cc.get("moa_path", []), pc="green", kv=[f"실제 창고 사고 {Cc.get('moa_fall', 0):.3f}", f"평균 보상 {Cc.get('moa_real', 0)}"])],
          cap=[[0, "창고 바닥이 미끄러워 열 번에 한 번은 바퀴가 엉뚱한 쪽으로 갑니다. 시아판은 미끄러짐이 없는 시뮬레이터에서 배웠습니다."], [.5, f"실제 창고에서 1,000번 운반: 틈에 빠진 비율 시아판 {Cc.get('sia_fall', 0):.3f}, 모아판 {Cc.get('moa_fall', 0):.3f}."]]),
     dict(t="bars", name="하루 기록표 — 합계", lv=5, dur=8, max=100, dec=0,
          rows=[["시아판 하루", ss, "cyan"], ["모아판 하루", sm, "green"]],
          cap=[[0, "퀴즈는 시아판 9문항, 모아판 7문항. 의뢰는 '사용 조건에서 쓸 수 있는 결과' 12점 + '과정·근거' 8점."], [.5, f"모아판 {sm} : 시아판 {ss} — 중간 보스와 승자가 바뀌었습니다. 하루봇 3 현장 투입 허가."]]),
    ])

WEEKS["기말"] = wfin
_cache = {}
def get(week):
    """그 주의 장면 + 과정 애니메이션(procs.py). 과정 장면은 같은 단계의 결과 장면 앞에 둔다."""
    if week not in _cache:
        M = WEEKS[week]()
        import procs as _PR
        add = _PR.scenes(week)
        if add:
            base = M["scenes"]; last = 0; keyed = []
            for i, sc in enumerate(base):
                last = sc.get("lv") or last; keyed.append(((last, 1, i), sc))
            for j, sc in enumerate(add):
                keyed.append((((sc.get("lv") or 99), 0, j), sc))
            M["scenes"] = [sc for _, sc in sorted(keyed, key=lambda z: z[0])]
        _cache[week] = M
    return _cache[week]
# ---------------------------------------------------------------- 번역 가능한 JSON 블록 + 엔진 화면 글
import re as _re
HANGUL = _re.compile(r"[가-힣]")
def _js_strings(src):
    """'…' "…" 문자열 위치(주석 건너뜀) — 언어팩과 같은 규칙의 간단판."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            j = src.find("\n", i); i = n if j < 0 else j; continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            j = src.find("*/", i + 2); i = n if j < 0 else j + 2; continue
        if c in "'\"":
            j = i + 1
            while j < n and src[j] != c and src[j] != "\n":
                j += 2 if src[j] == "\\" else 1
            out.append((i, j + 1, src[i + 1:j])); i = j + 1; continue
        i += 1
    return out
def engine():
    """src/motion.js의 한글 화면 글을 Z(번호)로 바꾼 assets/motion.js와 한글 원문 목록 KO.
    페이지의 JSON 블록 'str'에 같은 순서로 KO를 넣으면 외국어판에서는 번역된 목록을 읽는다."""
    src = (ROOT / "motion.js").read_text(encoding="utf-8")
    ko, out, pos = [], [], 0
    for a, b, raw in _js_strings(src):
        if not HANGUL.search(raw): continue
        val = json.loads('"' + raw.replace('\\"', '"').replace('"', '\\"') + '"') if "\\" in raw else raw
        if val not in ko: ko.append(val)
        out.append(src[pos:a]); out.append(f"Z({ko.index(val)})"); pos = b
    out.append(src[pos:])
    js = "".join(out).replace('"use strict";', '"use strict";\nvar KO=' + json.dumps(ko, ensure_ascii=False) + ',STR=null;function Z(i){return (STR&&STR[i])||KO[i]}', 1)
    return js, ko
RAW_KEYS = {"tokens": ["prompt", "steps"]}
def _split(M):
    pub, raw = json.loads(json.dumps(M)), {"scenes": []}
    for sc in pub.get("scenes", []):
        r = {}
        for k in RAW_KEYS.get(sc.get("t"), []) + sc.pop("_raw", []):
            if k in sc: r[k] = sc.pop(k)
        raw["scenes"].append(r)
    return pub, raw
def _blk(i, obj, skip=False):
    t = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/json" id="{i}"{" data-i18n-skip" if skip else ""}>{t}</script>'
def blocks(week=None, cards=False):
    _, ko = engine()
    if cards:
        return _blk("motion-data", dict(str=ko, **globals()["cards"]()))
    pub, raw = _split(get(week)); pub["str"] = ko
    return _blk("motion-data", pub) + _blk("motion-raw", raw, True)
def js(week):
    return "window.MOTION=" + json.dumps(get(week), ensure_ascii=False, separators=(",", ":")) + ";"
def section(week):
    M = get(week)
    return (f'<section id="motion" class="motionsec"><div class="wrap"><div class="mstage" data-set="main"></div>'
            f'<p class="note mnote">▶ 장면은 저절로 넘어갑니다. ◀ ▶로 넘기고, 아래 장면 이름을 눌러 골라 볼 수 있어요. 숫자는 노트북에서 실제로 돌린 값이고, 원리만 보여 주는 그림은 캡션에 그렇게 적었습니다.</p></div></section>')
def mini(week, lv, proc_only=True):
    """그 단계(lv)에 붙은 과정 애니메이션을 단계 안에 작은 재생기로(결과 장면은 맨 위 재생기에만)."""
    M = get(week)
    return "".join(f'<div class="mstage" data-set="main" data-only="{i}"></div>' for i, s in enumerate(M["scenes"]) if s.get("lv") == lv and (s.get("t") == "proc" or not proc_only))
