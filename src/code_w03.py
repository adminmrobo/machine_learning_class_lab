# -*- coding: utf-8 -*-
TITLE = "3주 — 선을 그어 값을 맞히고, 확률로 바꾼다: 회귀(선형 회귀와 로지스틱 회귀)"
NB_NAME = "w03_regression_linear_logistic"
"""3주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("interp", "보간 대 회귀 — 농어 7마리를 모두 지나는 곡선 대 직선", f'''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

fish = pd.read_csv("{URL}")
fish = fish[fish["weight_g"] > 0]                                   # 무게 0g으로 적힌 1마리는 뺌
perch = fish[fish["species"] == "Perch"].sort_values("length2_cm")
seven = perch.iloc[::8]                                             # 길이 순서로 8마리마다 1마리씩: 7마리
x7, y7 = seven["length2_cm"].to_numpy(), seven["weight_g"].to_numpy()
print("길이(cm):", x7)
print("무게(g) :", y7)
interp = np.polyfit(x7, y7, 6)                                     # 6차: 7점을 모두 지남(보간)
line = np.polyfit(x7, y7, 1)                                       # 1차: 오차가 가장 작은 직선(회귀)
for x in [30, 45]:
    print(f"길이 {{x}}cm → 보간 {{np.polyval(interp, x):9.1f}} g   직선 {{np.polyval(line, x):7.1f}} g")''',
 [("보간: 모든 점을 지나는 함수", "np.polyfit(x7, y7, 6)", "점 7개 → 6차 다항식이 정확히 지남"),
  ("회귀: 전체 경향을 나타내는 함수", "np.polyfit(x7, y7, 1)", "점을 다 지나지 않아도 오차가 가장 작은 선")]),

("ols", "최소제곱 손계산 — 오차 제곱의 합을 가장 작게", '''n = len(x7)
Sx, Sy, Sxx, Sxy = x7.sum(), y7.sum(), (x7 ** 2).sum(), (x7 * y7).sum()
w1 = (n * Sxy - Sx * Sy) / (n * Sxx - Sx ** 2)                     # ∂E/∂w₁ = 0, ∂E/∂w₀ = 0 을 푼 결과
w0 = (Sy - w1 * Sx) / n
print(f"Σx = {Sx}, Σy = {Sy}, Σx² = {Sxx:.2f}, Σxy = {Sxy:.2f}")
print(f"w₁ = {w1:.3f} g/cm,  w₀ = {w0:.1f} g")
e = y7 - (w1 * x7 + w0)                                            # 잔차 eᵢ = yᵢ − ŷᵢ
print("잔차:", e.round(1), " 제곱합 E =", round((e ** 2).sum(), 1))
print("numpy polyfit와 비교:", np.polyfit(x7, y7, 1).round(3))''',
 [("E(w₁, w₀) = Σ (yᵢ − w₁xᵢ − w₀)²", "e = y7 - (w1 * x7 + w0)|(e ** 2).sum()", "잔차 제곱의 합 — 줄일 목표"),
  ("w₁ = (NΣxy − ΣxΣy) / (NΣx² − (Σx)²)", "w1 = (n * Sxy", "기울기: ∂E/∂w₁ = 0에서"),
  ("w₀ = (Σy − w₁Σx) / N", "w0 = (Sy - w1 * Sx) / n", "절편: ∂E/∂w₀ = 0에서")]),

("evaluate", "예측과 평가 — 처음 보는 물고기로 재기", '''tr, te = train_test_split(fish, test_size=0.3, random_state=42)
xa, ya = tr["length2_cm"].to_numpy(), tr["weight_g"].to_numpy()
xb, yb = te["length2_cm"].to_numpy(), te["weight_g"].to_numpy()
w1a, w0a = np.polyfit(xa, ya, 1)
pred = w1a * xb + w0a                                              # ŷ_new = w₁ x_new + w₀
rmse = lambda p, q: np.sqrt(((p - q) ** 2).mean())
r2 = lambda p, q: 1 - ((q - p) ** 2).sum() / ((q - q.mean()) ** 2).sum()
print(f"7종 전체, 길이 하나: ŷ = {w1a:.2f}·x + ({w0a:.1f})")
print("기준선(평균 무게) 시험 RMSE:", round(rmse(np.full(len(yb), ya.mean()), yb), 1), "g")
print("직선 시험 RMSE:", round(rmse(pred, yb), 1), "g,  결정계수 R² =", round(r2(pred, yb), 3))
print("음수 무게로 예측한 시험 물고기:", int((pred < 0).sum()), "마리")''',
 [("ŷ_new = w₁ x_new + w₀", "pred = w1a * xb + w0a", "배운 직선으로 새 물고기 무게 예측"),
  ("RMSE = √((1/N) Σ (ŷ − y)²)", "rmse = lambda", "빗나간 정도(g)"),
  ("R² = 1 − Σ(y − ŷ)² / Σ(y − ȳ)²", "r2 = lambda", "평균만 쓸 때보다 오차를 얼마나 줄였나(1이 최고)")]),

("multi", "다변량 선형 회귀 — 정규방정식 w = (XᵀX)⁻¹Xᵀy", '''cols3 = ["length2_cm", "height_cm", "width_cm"]
def design(df, cols):                                              # 맨 앞에 1을 붙인 설계 행렬 X
    return np.c_[np.ones(len(df)), df[cols].to_numpy()]
Xa, Xb = design(tr, cols3), design(te, cols3)
w = np.linalg.solve(Xa.T @ Xa, Xa.T @ ya)                          # (XᵀX) w = Xᵀy
print("w =", w.round(2), " (절편, 길이, 높이, 너비)")
print("측정값 3개 직선 시험 RMSE:", round(rmse(Xb @ w, yb), 1), "g")
from sklearn.linear_model import LinearRegression
lr = LinearRegression().fit(tr[cols3], ya)
print("scikit-learn과 비교:", np.r_[lr.intercept_, lr.coef_].round(2))
cols5 = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
w5 = np.linalg.solve(design(tr, cols5).T @ design(tr, cols5), design(tr, cols5).T @ ya)
print("측정값 5개 계수:", w5[1:].round(1), " 시험 RMSE:", round(rmse(design(te, cols5) @ w5, yb), 1), "g")
print("길이 세 개의 상관계수:", np.corrcoef(tr[cols5[:3]].to_numpy().T)[0, 1:].round(4))''',
 [("f(x) = w₀ + w₁x₁ + … + wₙxₙ = Xw", "def design|np.ones(len(df))", "1을 붙여 절편까지 행렬 곱 하나로"),
  ("E(w) = (y − Xw)ᵀ(y − Xw)", "rmse(Xb @ w", "다변량 오차함수"),
  ("ŵ = (XᵀX)⁻¹ Xᵀy", "np.linalg.solve(Xa.T @ Xa, Xa.T @ ya)", "∂E/∂w = 0을 푼 정규방정식")]),

("logistic", "로지스틱 함수 — 직선을 0~1 확률로", '''def sigmoid(u):
    return 1 / (1 + np.exp(-u))                                    # φ(u) = 1/(1 + e⁻ᵘ)
for m, b in [(1, 0), (2, 1), (1, 1), (5, 0)]:
    print(f"m = {m}, b = {b}:  φ(m·x + b) at x = −2, 0, 2 →", sigmoid(m * np.array([-2, 0, 2]) + b).round(3))
two = fish[fish["species"].isin(["Roach", "Perch"])].copy()
two["r"] = two["height_cm"] / two["length2_cm"]                    # 몸높이 비율
two["wr"] = two["width_cm"] / two["length2_cm"]                    # 몸너비 비율
a, b = train_test_split(two, test_size=0.3, random_state=42, stratify=two["species"])
ta, tb = (a["species"] == "Roach").to_numpy().astype(float), (b["species"] == "Roach").to_numpy().astype(float)
print("로치 vs 농어 — 학습", len(a), "마리, 시험", len(b), "마리, 기준선(농어만) 시험", round(1 - tb.mean(), 3))
p = 0.8
print(f"확률 0.8 → 오즈 {p / (1 - p):.1f}, 로짓 ln(오즈) = {np.log(p / (1 - p)):.3f}")''',
 [("φ(u) = 1 / (1 + e⁻ᵘ)", "def sigmoid|1 / (1 + np.exp(-u))", "어떤 수든 0~1로 — S자"),
  ("P(C₁|x) = φ(mx + b)", "sigmoid(m * np.array", "m은 기울기(가파름), b는 좌우 위치"),
  ("오즈 = p/(1 − p), 로짓 = ln(p/(1 − p)) = mx + b", "p / (1 - p)|np.log(p / (1 - p))", "로짓은 다시 직선")]),

("mle", "최대우도 추정 — 경사 상승으로 m, b 찾기", '''def fit_logistic(F, t, lr=1.0, steps=30000):
    mu_f, sd_f = F.mean(0), F.std(0)
    Z = np.c_[np.ones(len(F)), (F - mu_f) / sd_f]                 # 표준화 + 절편
    w = np.zeros(Z.shape[1])
    for _ in range(steps):
        p = sigmoid(Z @ w)
        w += lr * Z.T @ (t - p) / len(t)                            # ∂l/∂w = Σ (tᵢ − pᵢ) zᵢ  (경사 상승)
    ll = np.sum(t * np.log(p) + (1 - t) * np.log(1 - p))          # 로그 우도 l(w)
    return w, mu_f, sd_f, ll

def prob(model, F):
    w, mu_f, sd_f, _ = model
    return sigmoid(np.c_[np.ones(len(F)), (F - mu_f) / sd_f] @ w)

for cols in [["r"], ["r", "wr"], ["length2_cm", "height_cm", "width_cm"]]:
    M = fit_logistic(a[cols].to_numpy(), ta)
    acc_te = ((prob(M, b[cols].to_numpy()) >= 0.5) == tb).mean()
    print(f"{str(cols):38s} 로그 우도 {M[3]:7.2f}  시험 정확도 {acc_te:.3f}")
M1 = fit_logistic(a[["r"]].to_numpy(), ta)
m_, b_ = M1[0][1] / M1[2][0], M1[0][0] - M1[0][1] * M1[1][0] / M1[2][0]   # 원래 단위로 되돌린 m, b
print(f"r 하나: m = {m_:.2f}, b = {b_:.2f}, 결정경계 r = −b/m = {-b_ / m_:.4f}")
from sklearn.linear_model import LogisticRegression
sk = LogisticRegression(penalty=None).fit(a[["r"]], ta)
print("scikit-learn과 비교: m =", round(sk.coef_[0][0], 2), " b =", round(sk.intercept_[0], 2))''',
 [("L = Π pᵢ^tᵢ (1 − pᵢ)^(1−tᵢ)  (베르누이)", "ll = np.sum(t * np.log(p)", "로그 우도 l = Σ[t ln p + (1 − t) ln(1 − p)]"),
  ("∂l/∂w = Σ (tᵢ − pᵢ) xᵢ", "w += lr * Z.T @ (t - p)", "우도가 커지는 쪽으로 한 걸음(경사 상승)"),
  ("결정경계: mx + b = 0 → x = −b/m", "-b_ / m_", "확률 0.5가 되는 곳")]),

("duel", "담판 — 로그 변환 측정값 3개 대 원래 단위 측정값 5개", '''base_rmse = rmse(np.full(len(yb), ya.mean()), yb)
L = LinearRegression().fit(np.log(tr[cols3]), np.log(ya))           # ln w = a + b ln L + c ln H + d ln W
fly = rmse(np.exp(L.predict(np.log(te[cols3]))), yb)
aba = rmse(design(te, cols5) @ w5, yb)
print("기준선(평균 무게)              :", round(base_rmse, 1), "g")
print("초파리: ln 무게 ~ ln 길이·높이·너비:", round(fly, 1), "g   지수", L.coef_.round(3), "(합", round(L.coef_.sum(), 3), ")")
print("주판봇: 원래 단위 측정값 5개 직선 :", round(aba, 1), "g")''',
 [("ln ŷ = a + b ln L + c ln H + d ln W", "LinearRegression().fit(np.log", "곱셈 관계(무게 ∝ 길이ᵇ·높이ᶜ·너비ᵈ)를 로그로 펴서 직선으로"),
  ("ŷ = exp(ln ŷ)", "np.exp(L.predict", "원래 단위(g)로 되돌려 비교")]),
]

PANEL_DUMP = r'''
import numpy as _n
_xs = _n.linspace(6, 46, 81)
_pts_all = [[float(x), float(y), str(s)] for x, y, s in zip(tr["length2_cm"], tr["weight_g"], tr["species"])]
_te_all = [[float(x), float(y)] for x, y in zip(xb, yb)]
_res = [[float(x), round(float(y - (w1a * x + w0a)), 1)] for x, y in zip(xb, yb)]
_lg = {}
for _c in [["r"], ["r", "wr"], ["length2_cm", "height_cm", "width_cm"]]:
    _M = fit_logistic(a[_c].to_numpy(), ta)
    _lg["+".join(_c)] = dict(tr=round(float(((prob(_M, a[_c].to_numpy()) >= .5) == ta).mean()), 3), te=round(float(((prob(_M, b[_c].to_numpy()) >= .5) == tb).mean()), 3), ll=round(float(_M[3]), 2))
_OUT.write_text(_js.dumps(dict(x7=[float(v) for v in x7], y7=[float(v) for v in y7], interp=[float(v) for v in interp], line=[float(v) for v in line],
    w1=float(w1), w0=float(w0), sums=[float(Sx), float(Sy), float(Sxx), float(Sxy)], e7=[round(float(v), 1) for v in e], E7=round(float((e ** 2).sum()), 1),
    pts=_pts_all, te=_te_all, res=_res, fit=[float(w1a), float(w0a)], base=round(float(base_rmse), 1), line_rmse=round(float(rmse(pred, yb)), 1), r2=round(float(r2(pred, yb)), 3),
    neg=int((pred < 0).sum()), w3=[round(float(v), 3) for v in w], rm3=round(float(rmse(Xb @ w, yb)), 1), w5=[round(float(v), 2) for v in w5[1:]], rm5=round(float(aba), 1),
    fly=round(float(fly), 1), expo=[round(float(v), 3) for v in L.coef_], lg=_lg, m=float(m_), b=float(b_), bd=float(-b_ / m_),
    rr=[[round(float(r), 4), int(t)] for r, t in zip(a["r"], ta)], rrte=[[round(float(r), 4), int(t)] for r, t in zip(b["r"], tb)], basecls=round(float(1 - tb.mean()), 3)), ensure_ascii=False))
'''
