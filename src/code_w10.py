# -*- coding: utf-8 -*-
TITLE = "10주 — 틀린 만큼 거꾸로 고친다: 오류 역전파와 숫자 인식"
NB_NAME = "w10_backprop_digits"
"""10주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("gd", "경사하강법 — 기울기의 반대쪽으로 조금씩", f'''import numpy as np
import pandas as pd

fish = pd.read_csv("{URL}")
fish = fish[fish["weight_g"] > 0]
v = (fish["length2_cm"] * fish["height_cm"] * fish["width_cm"]).to_numpy() / 1000    # 부피 비슷한 값(천 cm³)
w = fish["weight_g"].to_numpy() / 1000                                            # 무게(kg)
k_exact = (v * w).sum() / (v * v).sum()                                           # 1주에 식으로 바로 푼 k
print(f"식으로 푼 k = {{k_exact:.4f}} (물고기 158마리 전체로 — 1주에는 학습 110마리로 0.258)")
def loss(k): return np.mean((w - k * v) ** 2)                                     # E(k) = 평균 (y − k·v)²
def grad(k): return np.mean(-2 * v * (w - k * v))                                 # dE/dk
gd_path = {{}}
for eta in [0.01, 0.1, 0.25]:
    k = 0.0; path = [k]
    for step in range(30):
        k = k - eta * grad(k); path.append(k)                                    # k ← k − η · dE/dk
    gd_path[eta] = path
    print(f"η = {{eta:4}}: 1·5·30걸음 뒤 k = {{path[1]:.4f}}, {{path[5]:.4f}}, {{path[30]:.4f}}  손실 {{loss(path[30]):.5f}}")''',
 [("E(k) = (1/N) Σ (yᵢ − k vᵢ)²", "np.mean((w - k * v) ** 2)", "평균 제곱 오차 — 줄일 목표"),
  ("dE/dk = (1/N) Σ −2 vᵢ (yᵢ − k vᵢ)", "np.mean(-2 * v * (w - k * v))", "k를 조금 늘리면 손실이 얼마나 변하나(기울기)"),
  ("k ← k − η · dE/dk", "k = k - eta * grad(k)", "기울기의 반대쪽으로 η만큼 — 경사하강법")]),

("chain", "연쇄 법칙 — 겹친 함수의 기울기는 곱한다", '''x, t = 1.5, 1.0                                                   # 입력 하나, 정답 하나
w1, w2 = 0.4, -0.7
z1 = w1 * x; h = np.tanh(z1)                                       # 은닉: h = tanh(w₁x)
z2 = w2 * h; p = 1 / (1 + np.exp(-z2))                             # 출력: p = σ(w₂h)
E = 0.5 * (p - t) ** 2                                             # 손실: E = ½(p − t)²
dE_dp = p - t
dp_dz2 = p * (1 - p)                                               # σ′ = σ(1 − σ)
dE_dw2 = dE_dp * dp_dz2 * h                                        # ∂E/∂w₂ = (p − t) · σ′ · h
dE_dw1 = dE_dp * dp_dz2 * w2 * (1 - h ** 2) * x                    # ∂E/∂w₁ = (p − t) · σ′ · w₂ · tanh′ · x
eps = 1e-6
num = lambda f: (f(eps) - f(-eps)) / (2 * eps)                     # 수치 미분: 아주 조금 바꿔 보기
E_of = lambda a, b: 0.5 * (1 / (1 + np.exp(-b * np.tanh(a * x))) - t) ** 2
print(f"p = {p:.4f}, E = {E:.5f}")
print(f"∂E/∂w₂ 연쇄 법칙 {dE_dw2:.6f} | 수치 미분 {num(lambda e: E_of(w1, w2 + e)):.6f}")
print(f"∂E/∂w₁ 연쇄 법칙 {dE_dw1:.6f} | 수치 미분 {num(lambda e: E_of(w1 + e, w2)):.6f}")''',
 [("∂E/∂w₂ = ∂E/∂p · ∂p/∂z₂ · ∂z₂/∂w₂", "dE_dp * dp_dz2 * h", "바깥에서 안쪽으로 한 고리씩 곱함"),
  ("∂E/∂w₁ = ∂E/∂p · ∂p/∂z₂ · ∂z₂/∂h · ∂h/∂z₁ · ∂z₁/∂w₁", "dE_dp * dp_dz2 * w2 * (1 - h ** 2) * x", "앞 층의 무게는 고리가 더 김 — 뒤의 계산을 재사용"),
  ("σ′(z) = σ(1 − σ),  tanh′(z) = 1 − tanh²", "p * (1 - p)|(1 - h ** 2)", "활성화 함수의 기울기는 출력으로 바로 계산")]),

("backprop", "오류 역전파 — 출력의 오차 δ를 앞 층으로 보낸다", '''from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
digits = load_digits(); X = digits.data / 16.0; y = digits.target
Xa, Xt, ya, yt = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)        # 5·6주와 같은 시험 540장
Xa, Xv, ya, yv = train_test_split(Xa, ya, test_size=0.2, random_state=42, stratify=ya)     # 학습 1,005 · 검증 252
print("학습·검증·시험:", len(Xa), len(Xv), len(Xt))
onehot = lambda y_: np.eye(10)[y_]
def softmax(z): z = z - z.max(1, keepdims=True); e = np.exp(z); return e / e.sum(1, keepdims=True)
def init(H, seed=0):
    r = np.random.default_rng(seed)
    return [r.normal(0, 1 / np.sqrt(64), (64, H)), np.zeros(H), r.normal(0, 1 / np.sqrt(H), (H, 10)), np.zeros(10)]
def forward(P, X_):
    W1, b1, W2, b2 = P
    Hh = np.tanh(X_ @ W1 + b1)                                     # 은닉층
    return Hh, softmax(Hh @ W2 + b2)                               # 출력층(10개 숫자의 확률)
def ce(P, X_, T): return -np.mean(np.sum(T * np.log(forward(P, X_)[1] + 1e-12), 1))   # 교차 엔트로피
def backprop(P, X_, T):
    W1, b1, W2, b2 = P
    Hh, Pp = forward(P, X_)
    d2 = (Pp - T) / len(X_)                                        # 출력층 δ² = p − t (소프트맥스 + 교차 엔트로피)
    d1 = (d2 @ W2.T) * (1 - Hh ** 2)                               # 은닉층 δ¹ = (W² δ²) ⊙ tanh′
    return [X_.T @ d1, d1.sum(0), Hh.T @ d2, d2.sum(0)]            # ∂E/∂W = (앞 층 출력)ᵀ · δ
P0 = init(30); Tb = onehot(ya[:5]); G = backprop(P0, Xa[:5], Tb)
rel = []
for k, ix in [(0, (10, 3)), (1, 5), (2, (7, 4)), (3, 2)]:              # 무게 몇 개를 골라 확인
    Pp_ = [p.copy() for p in P0]; Pm_ = [p.copy() for p in P0]
    Pp_[k][ix] += 1e-6; Pm_[k][ix] -= 1e-6
    n_ = (ce(Pp_, Xa[:5], Tb) - ce(Pm_, Xa[:5], Tb)) / 2e-6; a_ = G[k][ix]
    rel.append(abs(n_ - a_) / max(abs(n_), abs(a_), 1e-12))
    print(f"{['W¹', 'b¹', 'W²', 'b²'][k]} 한 자리의 기울기: 역전파 {a_:+.8f} | 수치 미분 {n_:+.8f}")
print("가장 큰 상대 차이:", f"{max(rel):.1e}")''',
 [("출력층 δ² = p − t", "d2 = (Pp - T) / len(X_)", "소프트맥스 + 교차 엔트로피를 미분하면 '예측 − 정답'으로 깔끔해짐"),
  ("은닉층 δ¹ = (W² δ²) ⊙ φ′(z¹)", "d1 = (d2 @ W2.T) * (1 - Hh ** 2)", "뒤 층의 오차를 무게만큼 나눠 받고, 활성화의 기울기를 곱함"),
  ("∂E/∂W² = hᵀ δ²,  ∂E/∂W¹ = xᵀ δ¹", "return [X_.T @ d1, d1.sum(0), Hh.T @ d2, d2.sum(0)]", "모든 무게의 기울기를 한 번의 거꾸로 계산으로")]),

("rate", "학습률과 미니배치 — 얼마나 크게, 몇 장씩", '''import time
def train(H=30, eta=0.5, bs=32, epochs=30, seed=0, Xtr=None, ytr=None):
    Xtr = Xa if Xtr is None else Xtr; ytr = ya if ytr is None else ytr
    P = init(H, seed); T = onehot(ytr); r = np.random.default_rng(seed); hist = []
    for ep in range(epochs):
        idx = r.permutation(len(Xtr))
        for i in range(0, len(Xtr), bs):
            b = idx[i:i + bs]
            P = [p - eta * g for p, g in zip(P, backprop(P, Xtr[b], T[b]))]    # W ← W − η ∂E/∂W
        hist.append((ce(P, Xtr, T), ce(P, Xv, onehot(yv)), (forward(P, Xv)[1].argmax(1) == yv).mean()))
    return P, np.array(hist)
rate = {}
for eta in [0.01, 0.1, 0.5, 2.0]:
    P, hst = train(eta=eta); rate[eta] = hst
    print(f"η = {eta:4}: 30에포크 뒤 학습 손실 {hst[-1, 0]:7.3f}, 검증 손실 {hst[-1, 1]:7.3f}, 검증 정확도 {hst[-1, 2]:.3f}")
batch = {}
for bs, eta in [(1, 0.05), (32, 0.5), (len(Xa), 0.5)]:
    t0 = time.time(); P, hst = train(eta=eta, bs=bs); batch[bs] = (hst, time.time() - t0)
    print(f"미니배치 {bs:4d}장(η = {eta}): 무게 고침 {30 * int(np.ceil(len(Xa) / bs)):5d}번, 검증 손실 {hst[-1, 1]:.3f}, 검증 정확도 {hst[-1, 2]:.3f}")''',
 [("W ← W − η · ∂E/∂W", "P = [p - eta * g for p, g in zip(P, backprop(P, Xtr[b], T[b]))]", "모든 무게를 동시에 한 걸음"),
  ("η 너무 작음 → 느림, 너무 큼 → 발산", "for eta in [0.01, 0.1, 0.5, 2.0]", "알맞은 크기는 실험으로"),
  ("미니배치: 사진 bs장의 평균 기울기로 한 걸음", "b = idx[i:i + bs]", "1장(확률적) · 몇십 장(미니배치) · 전체(배치)")]),

("digits", "손글씨 숫자 인식 — 은닉 뉴런이 본 것", '''P, hist = train(H=30, eta=0.5, bs=32, epochs=40)
pred = forward(P, Xt)[1].argmax(1)
print(f"64 → 30 → 10 신경망, 시험 540장 정확도 {(pred == yt).mean():.3f}")
C = np.zeros((10, 10), int)
for a_, b_ in zip(yt, pred): C[a_, b_] += 1                          # 혼동 행렬: 행 = 정답, 열 = 판정
off = [(C[i, j], i, j) for i in range(10) for j in range(10) if i != j and C[i, j] > 0]
print("가장 많이 헷갈린 짝(정답 → 판정, 장수):", [(int(i), int(j), int(n)) for n, i, j in sorted(off, reverse=True)[:4]])
wrong = np.where(pred != yt)[0]
print("틀린 사진", len(wrong), "장 — 처음 다섯:", [(int(yt[i]), int(pred[i])) for i in wrong[:5]])
from sklearn.neural_network import MLPClassifier
sk = MLPClassifier(hidden_layer_sizes=(30,), activation="tanh", solver="sgd", learning_rate_init=0.5, batch_size=32, max_iter=40, random_state=0).fit(Xa, ya)
print("scikit-learn 같은 구조(SGD) 시험:", round(sk.score(Xt, yt), 3))''',
 [("혼동 행렬 Cᵢⱼ = 정답 i를 j로 판정한 수", "C[a_, b_] += 1", "어떤 숫자끼리 헷갈리나"),
  ("은닉 뉴런 j의 무게 W¹[:, j] → 8 × 8 그림", "P[0][:, j]", "그 뉴런이 '찾는' 획의 모양")]),

("overfit", "외우기 시작하면 멈춘다 — 과적합과 조기 종료", '''small = np.random.default_rng(1).choice(len(Xa), 150, replace=False)    # 학습 사진을 150장으로 줄이고
P_o, h_o = train(H=100, eta=0.5, bs=16, epochs=200, Xtr=Xa[small], ytr=ya[small])   # 큰 은닉층으로 오래
best = int(np.argmin(h_o[:, 1]))
print(f"학습 손실: 10 · 50 · 200에포크 {h_o[9, 0]:.3f} · {h_o[49, 0]:.4f} · {h_o[199, 0]:.5f}")
print(f"검증 손실: 가장 낮은 {best + 1}에포크 {h_o[best, 1]:.3f} → 200에포크 {h_o[199, 1]:.3f}")
P_e, _ = train(H=100, eta=0.5, bs=16, epochs=best + 1, Xtr=Xa[small], ytr=ya[small])   # 그 에포크에서 멈춘 모델
print(f"시험 정확도: 200에포크까지 {(forward(P_o, Xt)[1].argmax(1) == yt).mean():.3f} | {best + 1}에포크에서 멈춤 {(forward(P_e, Xt)[1].argmax(1) == yt).mean():.3f}")''',
 [("학습 손실 ↓ 그런데 검증 손실 ↑ = 외우기 시작", "h_o[:, 1]", "검증 손실이 가장 낮은 곳이 멈출 때"),
  ("조기 종료: 검증 손실 최저 에포크의 무게를 씀", "epochs=best + 1", "가장 간단한 규제")]),

("duel", "담판 — 은닉층 없는 소프트맥스 대 은닉층 30개(숫자 인식)", '''def train_soft(eta=0.5, bs=32, epochs=40):                            # 은닉층 없이 64 → 10 (3주 로지스틱의 여러 클래스판)
    W, b = np.zeros((64, 10)), np.zeros(10); T = onehot(ya); r = np.random.default_rng(0)
    for ep in range(epochs):
        idx = r.permutation(len(Xa))
        for i in range(0, len(Xa), bs):
            j = idx[i:i + bs]; d = (softmax(Xa[j] @ W + b) - T[j]) / len(j)
            W -= eta * Xa[j].T @ d; b -= eta * d.sum(0)
    return W, b
Ws, bs_ = train_soft()
print("기준선(가장 흔한 숫자)           :", round(np.bincount(yt).max() / len(yt), 3))
print("초파리: 소프트맥스(은닉층 없음)  :", round((softmax(Xt @ Ws + bs_).argmax(1) == yt).mean(), 3), "| 매개변수", 64 * 10 + 10)
print("주판봇: 64 → 30 → 10 신경망      :", round((pred == yt).mean(), 3), "| 매개변수", 64 * 30 + 30 + 30 * 10 + 10)''',
 [("같은 학습 1,005장·같은 시험 540장, 같은 η·미니배치·에포크", "train_soft()|pred == yt", "은닉층이 있느냐 없느냐만 다름")]),
]

PANEL_DUMP = r'''
import numpy as _n
_hx = lambda a: "".join("0123456789abcdefg"[int(round(v * 16))] for v in a)
_wimg = [(_n.clip(P[0][:, j] / (_n.abs(P[0][:, j]).max() + 1e-9), -1, 1)).round(2).tolist() for j in range(8)]
_OUT.write_text(_js.dumps(dict(
    gd={str(k): [round(float(v_), 4) for v_ in p] for k, p in gd_path.items()}, k_exact=round(float(k_exact), 4),
    lossk=[[round(float(kk), 3), round(float(loss(kk)), 5)] for kk in _n.linspace(0, 0.5, 51)],
    chain=dict(p=round(float(p), 4), E=round(float(E), 5), g1=round(float(dE_dw1), 6), g2=round(float(dE_dw2), 6), h=round(float(h), 4)),
    rel=float(max(rel)),
    rate={str(k): v_.round(4).tolist() for k, v_ in rate.items()},
    batch={str(k): dict(h=v_[0].round(4).tolist(), t=round(float(v_[1]), 2)) for k, v_ in batch.items()},
    acc=round(float((pred == yt).mean()), 3), C=C.tolist(), wrong=[[_hx(Xt[i]), int(yt[i]), int(pred[i])] for i in wrong[:12]], wimg=_wimg,
    over=dict(h=h_o.round(4).tolist(), best=best + 1, te_full=round(float((forward(P_o, Xt)[1].argmax(1) == yt).mean()), 3), te_es=round(float((forward(P_e, Xt)[1].argmax(1) == yt).mean()), 3)),
    soft=round(float((softmax(Xt @ Ws + bs_).argmax(1) == yt).mean()), 3), base=round(float(_n.bincount(yt).max() / len(yt)), 3)), ensure_ascii=False, default=float))
'''
