# -*- coding: utf-8 -*-
TITLE = "1주 — 규칙 대신 데이터로 판단한다: 머신러닝이란"
NB_NAME = "w01_what_is_ml"
"""1주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("rule", "손으로 쓴 규칙 vs 데이터로 배운 규칙", f'''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

fish = pd.read_csv("{URL}")
X = fish[["length2_cm", "height_cm", "width_cm"]].to_numpy()    # 측정값 3개
y = fish["species"].to_numpy()                                   # 정답: 7종 이름
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

def hand_rule(x):                        # X1의 선별 규칙 카드 (사람이 몇 년 동안 보고 쓴 규칙)
    length, height, width = x
    r = height / length                  # 몸높이 비율
    if r >= 0.36: return "Bream"         # 통통하면 도미
    if r < 0.18:                         # 아주 날씬하면
        return "Pike" if length >= 30 else "Smelt"
    return "Perch"                       # 나머지는 가장 흔한 농어

mu, sd = X_tr.mean(0), X_tr.std(0)       # 표준화: (x − 평균) / 표준편차
Z = lambda A: (A - mu) / sd
classes = np.unique(y_tr)
C = np.array([Z(X_tr)[y_tr == c].mean(0) for c in classes])     # 종마다 평균 벡터 = 학습 결과

def learned_rule(A):                     # 가장 가까운 평균의 종으로
    dist = ((Z(A)[:, None, :] - C[None]) ** 2).sum(2)
    return classes[dist.argmin(1)]

acc = lambda p, t: (np.asarray(p) == t).mean()
print("시험용", len(y_te), "마리")
print("기준선(가장 흔한 농어만 답함):", round(acc(np.full(len(y_te), "Perch"), y_te), 3))
print("손 규칙                     :", round(acc([hand_rule(x) for x in X_te], y_te), 3))
print("데이터로 배운 규칙(평균)    :", round(acc(learned_rule(X_te), y_te), 3))''',
 [("판단 = 사람이 쓴 IF … THEN …", "def hand_rule|if r >= 0.36", "기존 방법: 사람이 규칙을 직접 프로그램으로 씀"),
  ("학습: 데이터 → 종마다 평균 벡터 μ_c", "C = np.array", "머신러닝: 규칙(여기서는 평균)을 데이터에서 계산"),
  ("추론: ŷ = argmin_c ‖z − μ_c‖²", "dist = |dist.argmin", "새 물고기를 가장 가까운 평균의 종으로"),
  ("기준선", "np.full(len(y_te), \"Perch\")", "아무것도 배우지 않고 가장 흔한 답만 하기")]),

("vector", "물고기 한 마리 = 벡터, 데이터 전체 = 행렬", '''x1 = X[0]                                  # 첫 물고기: n = 3차원 열벡터
print("x₁ =", x1, " (길이, 높이, 너비 cm)")
Xmat = X.T                                 # 강의식 표기: 열이 물고기 → n × N 행렬
print("X 행렬 모양 (n, N) =", Xmat.shape)
mean_vec = Xmat.mean(axis=1)               # 평균 벡터 μ = (1/N) Σ x_i
print("평균 벡터 μ =", mean_vec.round(2))
x2 = X[100]
print("두 물고기의 거리 ‖x₁ − x₂‖ =", round(np.linalg.norm(x1 - x2), 2), "cm")
print("내적 x₁ · x₂ =", round(x1 @ x2, 1))''',
 [("x = (x₁, …, xₙ)ᵀ", "x1 = X[0]", "물고기 한 마리를 숫자 n개의 열벡터로"),
  ("X = [x₁, x₂, …, x_N] (n × N)", "Xmat = X.T", "열 하나가 물고기 한 마리"),
  ("μ = (1/N) Σ xᵢ", "mean_vec = Xmat.mean", "평균 벡터"),
  ("‖x₁ − x₂‖ = √Σ(x₁ⱼ − x₂ⱼ)²", "np.linalg.norm", "두 점 사이 거리(피타고라스)"),
  ("x₁ · x₂ = Σ x₁ⱼ x₂ⱼ", "x1 @ x2", "내적")]),

("sample", "모집단과 표본 — 50마리씩 네 번 뽑으면", '''rng = np.random.default_rng(7)
L = fish["length2_cm"].to_numpy()
print("159마리(모집단으로 봄) 길이 평균:", round(L.mean(), 2), "cm")
for k in range(4):                         # 크기 50인 표본을 네 번
    s = rng.choice(len(L), 50, replace=False)
    print(f"표본 {k+1}: 평균 {L[s].mean():.2f} cm, 표준편차 {L[s].std(ddof=1):.2f}")
S = np.cov(X.T)                            # 공분산 행렬 Σ (3 × 3)
print("공분산 행렬 Σ =\\n", S.round(1))
print("길이·높이 상관계수 =", round(S[0, 1] / np.sqrt(S[0, 0] * S[1, 1]), 3))''',
 [("표본 평균 x̄ = (1/n) Σ xᵢ", "L[s].mean()", "표본마다 조금씩 다른 평균"),
  ("Σ = (1/(N−1)) Σ (xᵢ − μ)(xᵢ − μ)ᵀ", "np.cov(X.T)", "측정값끼리 함께 움직이는 정도"),
  ("ρ = Σ₁₂ / √(Σ₁₁ Σ₂₂)", "S[0, 1] / np.sqrt", "상관계수: −1~1")]),

("project", "특징추출 — 방향 w로 사영해 숫자 하나 만들기", '''two = fish[fish["species"].isin(["Bream", "Perch"])]           # 도미 vs 농어
P = two[["length2_cm", "height_cm"]].to_numpy(); t = two["species"].to_numpy()
P = (P - P.mean(0)) / P.std(0)

def separation(w):                         # 두 종 평균 차이² / 두 종 분산 합 (클수록 잘 갈림)
    yv = P @ w                             # 사영: y = wᵀx
    a, b = yv[t == "Bream"], yv[t == "Perch"]
    return (a.mean() - b.mean()) ** 2 / (a.var() + b.var())

for deg in [0, 45, 90, 135]:
    th = np.deg2rad(deg)
    w = np.array([np.cos(th), np.sin(th)])  # 길이 1인 방향 벡터
    print(f"방향 {deg:3d}°  분리도 {separation(w):6.2f}")
best = max(range(0, 180), key=lambda d: separation(np.array([np.cos(np.deg2rad(d)), np.sin(np.deg2rad(d))])))
print("가장 잘 가르는 방향:", best, "°")''',
 [("y = wᵀx,  ‖w‖ = 1", "yv = P @ w|np.array([np.cos(th)", "2차원 측정값을 방향 w 위의 숫자 하나로"),
  ("분리도 = (m₁ − m₂)² / (s₁² + s₂²)", "return (a.mean() - b.mean())", "평균은 멀고 퍼짐은 작을수록 좋은 특징")]),

("evaluate", "성능 평가 — 학습 오차, 시험 오차, 교차검증", '''from sklearn.model_selection import StratifiedKFold

def fit_mean(Xa, ya):                      # 학습: 표준화 값과 종별 평균을 기억
    m, s = Xa.mean(0), Xa.std(0)
    cl = np.unique(ya)
    return m, s, cl, np.array([((Xa - m) / s)[ya == c].mean(0) for c in cl])

def predict_mean(model, A):
    m, s, cl, Cm = model
    return cl[((((A - m) / s)[:, None] - Cm[None]) ** 2).sum(2).argmin(1)]

model = fit_mean(X_tr, y_tr)
print("학습 오차:", round(1 - acc(predict_mean(model, X_tr), y_tr), 3))
print("시험 오차:", round(1 - acc(predict_mean(model, X_te), y_te), 3))
scores = []
for i, (a, b) in enumerate(StratifiedKFold(5, shuffle=True, random_state=0).split(X_tr, y_tr)):
    mdl = fit_mean(X_tr[a], y_tr[a])          # 4묶음으로 학습
    scores.append(acc(predict_mean(mdl, X_tr[b]), y_tr[b]))   # 남은 1묶음으로 검증
    print(f"묶음 {i+1}: 검증 정확도 {scores[-1]:.3f}")
print("5겹 교차검증 평균:", round(np.mean(scores), 3), "± 표준편차", round(np.std(scores), 3))''',
 [("학습 오차 = (1/N) Σ [ŷᵢ ≠ yᵢ] (학습 데이터)", "1 - acc(predict_mean(model, X_tr)", "외운 데이터에서의 오차"),
  ("시험 오차 (처음 보는 데이터)", "1 - acc(predict_mean(model, X_te)", "일반화 오차의 추정"),
  ("K겹 교차검증: K번 나눠 평균", "StratifiedKFold(5|np.mean(scores)", "적은 데이터로 성능과 흔들림을 함께")]),

("complex", "복잡도와 과적합 — 무게 맞히기 담판", '''from sklearn.preprocessing import PolynomialFeatures, StandardScaler
ok = fish["weight_g"] > 0                                   # 무게 0g으로 적힌 1마리는 뺌
Xw = fish.loc[ok, ["length2_cm", "height_cm", "width_cm"]].to_numpy()
tw = fish.loc[ok, "weight_g"].to_numpy()
Xa, Xb, ta, tb = train_test_split(Xw, tw, test_size=0.3, random_state=42)
rmse = lambda p, q: np.sqrt(((p - q) ** 2).mean())

print("기준선(학습 평균 무게):", round(rmse(np.full(len(tb), ta.mean()), tb), 1), "g")
v = Xa.prod(1)                                              # 길이 × 높이 × 너비 (부피 어림)
k = (v @ ta) / (v @ v)                                      # 최소제곱 k (매개변수 1개)
print(f"초파리: 무게 ≈ {k:.3f} × 길이×높이×너비  학습 {rmse(k * v, ta):.1f} g, 시험 {rmse(k * Xb.prod(1), tb):.1f} g")

sc = StandardScaler().fit(Xa)
for deg in [1, 2, 3, 4, 5, 6]:
    PF = PolynomialFeatures(deg)
    A = PF.fit_transform(sc.transform(Xa))
    w = np.linalg.lstsq(A, ta, rcond=None)[0]                # 다항식 계수(매개변수 A.shape[1]개)
    tr, te = rmse(A @ w, ta), rmse(PF.transform(sc.transform(Xb)) @ w, tb)
    print(f"{deg}차 다항식  매개변수 {A.shape[1]:3d}개  학습 {tr:8.1f} g  시험 {te:9.1f} g")''',
 [("ŷ = k·(L·H·W),  k = Σvᵢtᵢ / Σvᵢ²", "k = (v @ ta) / (v @ v)", "매개변수 1개짜리 단순한 모델"),
  ("ŷ = Σ_{차수 ≤ d} wⱼ φⱼ(x)", "PolynomialFeatures(deg)|np.linalg.lstsq", "차수 d가 클수록 복잡한 모델"),
  ("학습 오차 ↓, 일반화 오차 ↑ = 과적합", "tr, te = rmse", "학습은 계속 좋아지는데 시험은 망가짐")]),
]

PANEL_DUMP = r'''
import numpy as _n
_two = fish[fish["species"].isin(["Bream", "Perch"])]
_P = _two[["length2_cm", "height_cm"]].to_numpy(); _P = (_P - _P.mean(0)) / _P.std(0)
_t = (_two["species"].to_numpy() == "Bream").astype(int)
_sep = [round(float(separation(_n.array([_n.cos(_n.deg2rad(d)), _n.sin(_n.deg2rad(d))]))), 3) for d in range(0, 180, 3)]
_rng = _n.random.default_rng(11)
_L = fish["length2_cm"].to_numpy()
_means = {str(n): [round(float(_L[_rng.choice(len(_L), n, replace=False)].mean()), 2) for _ in range(200)] for n in (5, 20, 50)}
_curve = []
for _d in range(1, 7):
    _Pf = PolynomialFeatures(_d); _A = _Pf.fit_transform(sc.transform(Xa)); _w = _n.linalg.lstsq(_A, ta, rcond=None)[0]
    _curve.append([_d, int(_A.shape[1]), round(float(rmse(_A @ _w, ta)), 1), round(float(rmse(_Pf.transform(sc.transform(Xb)) @ _w, tb)), 1)])
_cv = [round(float(s), 3) for s in scores]
_pts = [[round(float(a), 3), round(float(b), 3), int(c)] for (a, b), c in zip(_P, _t)]
_pr = [hand_rule(x) for x in X_te]; _pl = list(learned_rule(X_te))
_sp = sorted(set(y_te))
_per = {s: [int((y_te == s).sum()), int(sum(1 for p, q in zip(_pr, y_te) if q == s and p == q)), int(sum(1 for p, q in zip(_pl, y_te) if q == s and p == q))] for s in _sp}
_OUT.write_text(_js.dumps(dict(sep=_sep, means=_means, pop=round(float(_L.mean()), 2), curve=_curve, cv=_cv, pts=_pts,
    per=_per, k=round(float(k), 4), fly=[round(float(rmse(k * v, ta)), 1), round(float(rmse(k * Xb.prod(1), tb)), 1)],
    base=round(float(rmse(_n.full(len(tb), ta.mean()), tb)), 1), nte=int(len(y_te)),
    tr=[[float(a), float(b), float(c), str(d)] for (a, b, c), d in zip(X_tr, y_tr)], te=[[float(a), float(b), float(c), str(d)] for (a, b, c), d in zip(X_te, y_te)],
    L=[float(x) for x in fish['length2_cm']],
    acc=[round(float(acc(_n.full(len(y_te), "Perch"), y_te)), 3), round(float(acc(_pr, y_te)), 3), round(float(acc(_pl, y_te)), 3)]), ensure_ascii=False))
'''
