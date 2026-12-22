# -*- coding: utf-8 -*-
TITLE = "9주 — 사람이 그리던 경계를 배우게 한다: 신경망과 다층 퍼셉트론"
NB_NAME = "w09_neural_network_mlp"
"""9주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("neuron", "뉴런 하나 — 가중합을 내고 문턱을 넘으면 1", f'''import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

def neuron(x, w, b):                                             # 퍼셉트론: y = step(w · x + b)
    z = x @ w + b                                                # 가중합(입력마다 무게를 곱해 더하고 편향을 더함)
    return (z > 0).astype(int), z
x = np.array([[1.0, 2.0], [-1.0, 0.5], [0.5, -2.0]])
y, z = neuron(x, np.array([0.8, 0.4]), -0.5)
for xi, zi, yi in zip(x, z, y):
    print(f"입력 {{xi}} → 가중합 z = 0.8×{{xi[0]:4.1f}} + 0.4×{{xi[1]:4.1f}} − 0.5 = {{zi:5.2f}} → 출력 {{yi}}")

fish = pd.read_csv("{URL}")
fish = fish[fish["weight_g"] > 0].copy()''',
 [("z = w · x + b = Σ wᵢxᵢ + b", "z = x @ w + b", "입력마다 무게를 곱해 더함 — 3주 로지스틱의 점수와 같은 식"),
  ("y = step(z) = 1 (z > 0), 0 (그 밖)", "(z > 0).astype(int)", "문턱을 넘으면 1 — 결정경계는 w · x + b = 0인 직선")]),

("learn", "퍼셉트론 학습 규칙 — 틀릴 때만 무게를 고친다", '''def perceptron(X, t, eta=0.1, epochs=200, keep=()):
    w, b = np.zeros(X.shape[1]), 0.0; errs, snap = [], {}
    for ep in range(1, epochs + 1):
        e = 0
        for xi, ti in zip(X, t):
            yi = int(xi @ w + b > 0)
            if yi != ti:                                         # 틀렸을 때만
                w += eta * (ti - yi) * xi; b += eta * (ti - yi)  # w ← w + η(t − y)x
                e += 1
        errs.append(e)
        if ep in keep: snap[ep] = (w.copy(), b)
        if e == 0: snap[ep] = (w.copy(), b); break
    return w, b, errs, snap
bp = fish[fish["species"].isin(["Bream", "Parkki"])]
Zbp = StandardScaler().fit_transform(bp[["length2_cm", "height_cm"]]); tbp = np.where(bp["species"] == "Bream", 1, 0)
w, b, errs_bp, snap_bp = perceptron(Zbp, tbp, epochs=2000, keep=(1, 5, 20))
print(f"도미 대 파르키(길이·높이): {len(errs_bp)}번째 에포크에서 틀린 물고기 0 — 멈춤. 처음 다섯 에포크의 틀린 수 {errs_bp[:5]}")
grade = np.where((fish["weight_g"] >= 200) & (fish["weight_g"] <= 700), 1, 0)       # 8주의 횟감 등급(200~700g)
Zg_all = StandardScaler().fit_transform(fish[["length2_cm", "height_cm"]])
_, _, errs_g, _ = perceptron(Zg_all, grade, epochs=200)
print(f"횟감 등급: 200에포크 동안 한 번도 0이 되지 않음. 마지막 열 에포크의 틀린 수 {errs_g[-10:]}")''',
 [("w ← w + η (t − y) x,  b ← b + η (t − y)", "w += eta * (ti - yi) * xi; b += eta * (ti - yi)", "맞히면 그대로, 1을 0으로 틀리면 x 쪽으로, 0을 1로 틀리면 반대쪽으로"),
  ("직선으로 갈리면 유한 번에 멈춘다(수렴 정리)", "if e == 0", "도미·파르키는 86번째 에포크에서 멈춤"),
  ("직선으로 안 갈리면 영원히 흔들린다", "perceptron(Zg_all, grade, epochs=200)", "가운데 띠 모양의 횟감 등급")]),

("xor", "XOR — 뉴런 하나로는 못 하고, 층을 쌓으면 된다", '''Xx = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float); tx = np.array([0, 1, 1, 0])   # 둘 중 하나만 1일 때 1
_, _, errs_x, _ = perceptron(Xx, tx, epochs=100)
print("뉴런 하나로 XOR: 100에포크 뒤에도 틀린 수", errs_x[-1], "(마지막 다섯:", errs_x[-5:], ")")
h1, _ = neuron(Xx, np.array([1.0, 1.0]), -0.5)                    # 은닉 뉴런 ① OR  : x₁ + x₂ − 0.5 > 0
h2, _ = neuron(Xx, np.array([-1.0, -1.0]), 1.5)                   # 은닉 뉴런 ② NAND: −x₁ − x₂ + 1.5 > 0
H = np.c_[h1, h2]
out, _ = neuron(H, np.array([1.0, 1.0]), -1.5)                    # 출력 뉴런 AND : h₁ + h₂ − 1.5 > 0
for xi, hi, oi, ti in zip(Xx, H, out, tx):
    print(f"x = {xi.astype(int)} → 은닉 (OR, NAND) = {hi} → 출력 {oi} (정답 {ti})")''',
 [("XOR: 직선 하나로 가를 수 없음", "perceptron(Xx, tx, epochs=100)", "(0,1)·(1,0)과 (0,0)·(1,1)이 대각선으로 엇갈림"),
  ("h₁ = step(x₁ + x₂ − 0.5), h₂ = step(−x₁ − x₂ + 1.5)", "neuron(Xx, np.array([1.0, 1.0]), -0.5)|neuron(Xx, np.array([-1.0, -1.0]), 1.5)", "은닉 뉴런 둘 = 직선 둘"),
  ("y = step(h₁ + h₂ − 1.5)", "neuron(H, np.array([1.0, 1.0]), -1.5)", "두 직선 사이의 띠만 1 — 층을 쌓으면 직선 여러 개를 엮음")]),

("mlp", "다층 퍼셉트론 — 순전파와 활성화 함수", '''from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
Ga, Gb, ga_y, gb_y = train_test_split(fish[["length2_cm", "height_cm"]].to_numpy(), grade, test_size=0.3, random_state=42, stratify=grade)
sc = StandardScaler().fit(Ga); Ga_, Gb_ = sc.transform(Ga), sc.transform(Gb)
m3 = MLPClassifier(hidden_layer_sizes=(3,), activation="tanh", solver="lbfgs", max_iter=5000, random_state=0).fit(Ga_, ga_y)
W1, b1, W2, b2 = m3.coefs_[0], m3.intercepts_[0], m3.coefs_[1], m3.intercepts_[1]
print("모양: W¹", W1.shape, "b¹", b1.shape, "W²", W2.shape, "b²", b2.shape, "→ 매개변수", W1.size + b1.size + W2.size + b2.size, "개")
x0 = Ga_[:1]
h = np.tanh(x0 @ W1 + b1)                                         # 은닉층: h = tanh(W¹ᵀx + b¹)
p = 1 / (1 + np.exp(-(h @ W2 + b2)))                              # 출력층: p = σ(W²ᵀh + b²)
print("손으로 한 순전파 p =", p.ravel().round(4), "| scikit-learn predict_proba =", m3.predict_proba(x0)[:, 1].round(4))
zz = np.array([-2.0, -0.5, 0.0, 0.5, 2.0])
print("z         :", zz)
print("계단      :", (zz > 0).astype(int))
print("시그모이드:", (1 / (1 + np.exp(-zz))).round(3))
print("tanh      :", np.tanh(zz).round(3))
print("ReLU      :", np.maximum(0, zz))''',
 [("h = φ(W¹ᵀx + b¹)", "np.tanh(x0 @ W1 + b1)", "은닉 뉴런마다 가중합 → 활성화"),
  ("p = σ(W²ᵀh + b²)", "1 / (1 + np.exp(-(h @ W2 + b2)))", "출력 뉴런 — 3주 로지스틱이 은닉층 위에 얹힌 모양"),
  ("매개변수 = (입력 × 은닉 + 은닉) + (은닉 × 출력 + 출력)", "W1.size + b1.size + W2.size + b2.size", "2 × 3 + 3 + 3 × 1 + 1 = 13"),
  ("활성화 함수: 계단 · 시그모이드 · tanh · ReLU", "np.tanh(zz)|np.maximum(0, zz)", "미분할 수 있고 휘어져야 층을 쌓는 의미가 생김")]),

("hidden", "은닉 뉴런이 특징을 만든다 — 횟감 등급을 스스로", '''hid = {}
for k in [1, 2, 3, 8]:
    m = MLPClassifier(hidden_layer_sizes=(k,), activation="tanh", solver="lbfgs", max_iter=5000, random_state=0).fit(Ga_, ga_y)
    hid[k] = m
    print(f"은닉 뉴런 {k}개: 학습 {m.score(Ga_, ga_y):.3f}, 시험 {m.score(Gb_, gb_y):.3f}")
m2 = hid[2]
for j in range(2):
    w_, b_ = m2.coefs_[0][:, j], m2.intercepts_[0][j]
    print(f"  은닉 뉴런 {j + 1}의 경계선: {w_[0]:+.2f}·길이 {w_[1]:+.2f}·높이 {b_:+.2f} = 0, 출력 쪽 무게 {m2.coefs_[1][j, 0]:+.2f}")
seeds = [MLPClassifier(hidden_layer_sizes=(2,), activation="tanh", solver="lbfgs", max_iter=5000, random_state=s).fit(Ga_, ga_y).score(Gb_, gb_y) for s in range(5)]
print("은닉 2개, 시작값(시드) 0~4의 시험 정확도:", np.round(seeds, 3))''',
 [("은닉 뉴런 j의 경계 = W¹[:, j] · x + b¹ⱼ = 0", "m2.coefs_[0][:, j], m2.intercepts_[0][j]", "뉴런 하나 = 직선 하나 — 사람이 손으로 만들던 특징을 배움"),
  ("은닉 2개 = 직선 2개의 조합 = 띠", "hidden_layer_sizes=(2,)", "8주에 초파리가 2차 특징으로 만든 띠를 스스로 찾음"),
  ("시작값에 따라 결과가 다름", "random_state=s", "손실 면에 골짜기가 여럿 — 10·11주에 다룸")]),

("approx", "보편 근사 — 은닉 뉴런을 늘리면 어떤 곡선이든", '''from sklearn.neural_network import MLPRegressor
xs = np.linspace(-3, 3, 121).reshape(-1, 1)
target = np.sin(2 * xs.ravel()) + 0.3 * xs.ravel()                 # 원리 확인용 굽이치는 곡선(실제 데이터 아님)
approx = {}
for k in [1, 3, 10]:
    r = MLPRegressor(hidden_layer_sizes=(k,), activation="tanh", solver="lbfgs", max_iter=20000, random_state=0).fit(xs, target)
    approx[k] = r
    print(f"은닉 뉴런 {k:2d}개: RMSE {np.sqrt(((r.predict(xs) - target) ** 2).mean()):.3f}")''',
 [("f(x) ≈ Σⱼ vⱼ φ(wⱼx + bⱼ) + c", "MLPRegressor(hidden_layer_sizes=(k,)", "휘어진 조각(tanh)을 겹쳐 곡선을 만듦 — 은닉층 하나로 어떤 연속 함수든(보편 근사 정리)")]),

("duel", "담판 — 손으로 만든 2차 특징 대 스스로 배운 은닉층(횟감 등급)", '''from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
cvk = StratifiedKFold(5, shuffle=True, random_state=0)
fly = GridSearchCV(make_pipeline(StandardScaler(), PolynomialFeatures(2, include_bias=False), StandardScaler(), SVC(kernel="linear")),
                   {"svc__C": [0.1, 1, 10, 100, 1000]}, cv=cvk).fit(Ga, ga_y)
aba = GridSearchCV(make_pipeline(StandardScaler(), MLPClassifier(activation="tanh", solver="lbfgs", max_iter=5000, random_state=0)),
                   {"mlpclassifier__hidden_layer_sizes": [(2,), (3,), (4,), (8,), (16,)], "mlpclassifier__alpha": [1e-4, 1e-2, 1]}, cv=cvk).fit(Ga, ga_y)
print("기준선(모두 아님)                 :", round((gb_y == 0).mean(), 3))
print("(참고) 퍼셉트론 하나(직선)        :", round(hid[1].score(Gb_, gb_y), 3), "← 은닉 1개와 같은 직선 경계")
print("초파리: 2차 특징 + 직선 SVM(8주)  :", round(fly.score(Gb, gb_y), 3), "| 교차검증", round(fly.best_score_, 3))
print("주판봇: 다층 퍼셉트론              :", round(aba.score(Gb, gb_y), 3), "| 고른 구조", aba.best_params_["mlpclassifier__hidden_layer_sizes"], "α", aba.best_params_["mlpclassifier__alpha"], "| 교차검증", round(aba.best_score_, 3))''',
 [("같은 학습 물고기 110마리, 같은 시험 48마리, 설정은 학습 안 5겹 교차검증으로", "GridSearchCV(", "특징을 사람이 만들기 대 기계가 배우기")]),
]

PANEL_DUMP = r'''
import numpy as _n
def _box(Z): return Z.min(0) - .35, Z.max(0) + .35
def _nz(Z, lo, hi): return [[round(float((a - lo[0]) / (hi[0] - lo[0])), 3), round(float((b_ - lo[1]) / (hi[1] - lo[1])), 3)] for a, b_ in Z]
def _seg(w, b, lo, hi):
    P = []
    for x in (lo[0], hi[0]):
        if abs(w[1]) > 1e-9:
            y_ = -(b + w[0] * x) / w[1]
            if lo[1] - 1e-9 <= y_ <= hi[1] + 1e-9: P.append((x, y_))
    for y_ in (lo[1], hi[1]):
        if abs(w[0]) > 1e-9:
            x = -(b + w[1] * y_) / w[0]
            if lo[0] - 1e-9 <= x <= hi[0] + 1e-9: P.append((x, y_))
    P = sorted(set((round(float(a), 4), round(float(c), 4)) for a, c in P))
    if len(P) < 2: return None
    a, c = P[0], P[-1]
    return [round((a[0] - lo[0]) / (hi[0] - lo[0]), 3), round((a[1] - lo[1]) / (hi[1] - lo[1]), 3), round((c[0] - lo[0]) / (hi[0] - lo[0]), 3), round((c[1] - lo[1]) / (hi[1] - lo[1]), 3)]
def _grid(f, lo, hi, G=40):
    gx = _n.linspace(lo[0], hi[0], G); gy = _n.linspace(lo[1], hi[1], G)
    return "".join(str(int(v)) for v in f(_n.array([[x, y_] for y_ in gy for x in gx])))
lo1, hi1 = _box(Zbp)
_bp = dict(pts=[p + [0 if t_ else 1] for p, t_ in zip(_nz(Zbp, lo1, hi1), tbp)], errs=errs_bp, snap={str(k): _seg(v[0], v[1], lo1, hi1) for k, v in snap_bp.items()})
lo2, hi2 = _box(Ga_)
_hid = {}
for k, m in hid.items():
    _hid[str(k)] = dict(g=_grid(m.predict, lo2, hi2), tr=round(float(m.score(Ga_, ga_y)), 3), te=round(float(m.score(Gb_, gb_y)), 3),
                        lines=[_seg(m.coefs_[0][:, j], m.intercepts_[0][j], lo2, hi2) for j in range(k)] if k <= 3 else [])
_xg = _grid(lambda G: neuron(_n.c_[neuron(G, _n.array([1.0, 1.0]), -0.5)[0], neuron(G, _n.array([-1.0, -1.0]), 1.5)[0]], _n.array([1.0, 1.0]), -1.5)[0], _n.array([-.3, -.3]), _n.array([1.3, 1.3]))
_OUT.write_text(_js.dumps(dict(bp=_bp, errs_g=errs_g, errs_x=errs_x, xor=_xg,
    gpts=[p + [int(t_)] for p, t_ in zip(_nz(Ga_, lo2, hi2), ga_y)], hid=_hid, seeds=[round(float(s), 3) for s in seeds],
    W1=W1.round(3).tolist(), b1=b1.round(3).tolist(), W2=W2.round(3).ravel().tolist(), b2=round(float(b2[0]), 3),
    mu=sc.mean_.round(3).tolist(), sd=sc.scale_.round(3).tolist(),
    ap=dict(x=xs.ravel().round(2).tolist(), t=target.round(3).tolist(), **{str(k): r.predict(xs).round(3).tolist() for k, r in approx.items()}),
    fly=round(float(fly.score(Gb, gb_y)), 3), aba=round(float(aba.score(Gb, gb_y)), 3), base=round(float((gb_y == 0).mean()), 3)), ensure_ascii=False, default=float))
'''
