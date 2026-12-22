# -*- coding: utf-8 -*-
TITLE = "8주 — 가장 넓은 길을 낸다: 서포트 벡터 머신(SVM)과 커널"
NB_NAME = "w08_svm_kernel"
"""8주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("margin", "가장 넓은 길 — 둘을 가르는 선은 많다, 어느 선이 가장 안전한가", f'''import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression, Perceptron

fish = pd.read_csv("{URL}")
fish = fish[fish["weight_g"] > 0].copy()
fish["r"] = fish["height_cm"] / fish["length2_cm"]; fish["wr"] = fish["width_cm"] / fish["length2_cm"]   # 높이 비율, 너비 비율
bk = fish[fish["species"].isin(["Bream", "Pike"])]                # 도미 35마리, 강꼬치 17마리
Zbk = StandardScaler().fit_transform(bk[["r", "wr"]])            # 높이 비율·너비 비율(표준화)
ybk = np.where(bk["species"] == "Bream", 1, -1)                   # 도미 +1, 강꼬치 −1

def margin(w, b):                                                 # 선에서 가장 가까운 물고기까지의 거리
    return float(np.min(ybk * (Zbk @ w + b)) / np.linalg.norm(w))
lines = {{}}
for name, m in [("퍼셉트론", Perceptron(random_state=3)), ("로지스틱(3주)", LogisticRegression(C=100)), ("SVM", SVC(kernel="linear", C=1e6))]:
    m.fit(Zbk, ybk); w, b = m.coef_.ravel(), float(np.ravel(m.intercept_)[0]); lines[name] = (w, b)
    print(f"{{name:10s}} 학습 정확도 {{m.score(Zbk, ybk):.3f}} | 가장 가까운 물고기까지 {{margin(w, b):.3f}}")''',
 [("결정경계: w · x + b = 0", "m.coef_.ravel(), float(np.ravel(m.intercept_)[0])", "모두 같은 모양의 직선(3주 로지스틱과 같은 식)"),
  ("가장 가까운 점까지의 거리 = min yᵢ(w · xᵢ + b) / ‖w‖", "np.min(ybk * (Zbk @ w + b)) / np.linalg.norm(w)", "길의 반폭 — 클수록 안전"),
  ("SVM = 이 거리가 가장 큰 선", 'SVC(kernel="linear", C=1e6)', "가장 넓은 길의 한가운데")]),

("hard", "최적화 식 — ½‖w‖²를 가장 작게, 모든 물고기가 길 밖에", '''from scipy.optimize import minimize
cons = [{"type": "ineq", "fun": (lambda v, i=i: ybk[i] * (Zbk[i] @ v[:2] + v[2]) - 1)} for i in range(len(ybk))]   # yᵢ(w·xᵢ + b) ≥ 1
res = minimize(lambda v: 0.5 * v[:2] @ v[:2], x0=np.array([1.0, 1.0, 0.0]), constraints=cons, method="SLSQP")
w_h, b_h = res.x[:2], res.x[2]
print("직접 푼 w =", w_h.round(3), " b =", round(b_h, 3), " 길의 폭 2/‖w‖ =", round(2 / np.linalg.norm(w_h), 3))
svm = SVC(kernel="linear", C=1e6).fit(Zbk, ybk)
print("scikit-learn w =", svm.coef_.ravel().round(3), " b =", svm.intercept_.round(3))
print("서포트 벡터(길 가장자리에 닿은 물고기):", len(svm.support_), "마리 / 전체", len(ybk), "마리")
alpha_y = svm.dual_coef_.ravel()                                  # αᵢyᵢ (서포트 벡터만 0이 아님)
print("w = Σ αᵢ yᵢ xᵢ 로 되살리기:", (alpha_y @ svm.support_vectors_).round(3), "| Σ αᵢ yᵢ =", round(alpha_y.sum(), 6))
print("서포트 벡터의 yᵢ(w·xᵢ + b):", (ybk[svm.support_] * svm.decision_function(Zbk[svm.support_])).round(3))''',
 [("min ½‖w‖²  조건 yᵢ(w · xᵢ + b) ≥ 1", "minimize(lambda v: 0.5 * v[:2] @ v[:2]|ybk[i] * (Zbk[i] @ v[:2] + v[2]) - 1", "길 가장자리를 ±1로 정하면 폭 = 2/‖w‖ — ‖w‖를 줄이면 넓어짐"),
  ("w = Σ αᵢ yᵢ xᵢ (쌍대 문제)", "alpha_y @ svm.support_vectors_", "경계를 정하는 것은 서포트 벡터뿐"),
  ("Σ αᵢ yᵢ = 0", "alpha_y.sum()", "라그랑주 조건 — 양쪽 서포트 벡터의 힘이 맞섬")]),

("soft", "소프트 마진 — 길 안에 들어온 물고기를 얼마나 봐줄까(C)", '''from sklearn.model_selection import train_test_split
bp = fish[fish["species"].isin(["Bream", "Parkki"])]              # 도미 35, 파르키 11 — 길이·높이로는 아슬아슬하게 붙어 있음
Zbp = StandardScaler().fit_transform(bp[["length2_cm", "height_cm"]])
ybp = np.where(bp["species"] == "Bream", 1, -1)
soft = {}
for C in [0.01, 0.1, 1, 10, 1e4]:
    m = SVC(kernel="linear", C=C).fit(Zbp, ybp)
    xi = np.maximum(0, 1 - ybp * m.decision_function(Zbp))         # ξᵢ = max(0, 1 − yᵢ f(xᵢ)): 길을 넘은 만큼
    soft[C] = m
    print(f"C = {C:8.2f}: 길의 폭 {2 / np.linalg.norm(m.coef_):.3f}, 서포트 벡터 {len(m.support_):2d}, 길 안·반대편 물고기 {(xi > 1e-3).sum():2d}, Σξ = {xi.sum():6.2f}, 틀린 물고기 {(m.predict(Zbp) != ybp).sum()}")''',
 [("min ½‖w‖² + C Σ ξᵢ  조건 yᵢ(w · xᵢ + b) ≥ 1 − ξᵢ", 'SVC(kernel="linear", C=C)', "길을 넘는 물고기를 허용하되 넘은 만큼 벌점"),
  ("ξᵢ = max(0, 1 − yᵢ f(xᵢ))  (힌지 손실)", "np.maximum(0, 1 - ybp * m.decision_function(Zbp))", "길 밖이면 0, 길 안·반대편이면 넘은 깊이"),
  ("C ↑ → 폭 ↓, C ↓ → 폭 ↑", "2 / np.linalg.norm(m.coef_)", "C는 '봐주기'와 '넓은 길' 사이의 저울")]),

("mapping", "특징 공간으로 옮기기 — 직선으로 안 되면 차원을 올린다", '''y_g = np.where((fish["weight_g"] >= 200) & (fish["weight_g"] <= 700), 1, -1)   # 횟감 등급: 200~700g만 +1
Xg = fish[["length2_cm", "height_cm"]].to_numpy()
Ga, Gb, ga_y, gb_y = train_test_split(Xg, y_g, test_size=0.3, random_state=42, stratify=y_g)
sc_g = StandardScaler().fit(Ga); Ga_, Gb_ = sc_g.transform(Ga), sc_g.transform(Gb)
print("횟감 등급 비율:", round((y_g == 1).mean(), 3), "| 기준선(모두 아님):", round((gb_y == -1).mean(), 3))
lin_g = SVC(kernel="linear", C=1).fit(Ga_, ga_y)
print("직선 SVM(길이·높이)           시험:", round(lin_g.score(Gb_, gb_y), 3))
def phi(Z):                                                        # φ(x₁, x₂) = (x₁, x₂, x₁², x₂², x₁x₂): 2차 특징을 손으로
    return np.c_[Z, Z[:, 0] ** 2, Z[:, 1] ** 2, Z[:, 0] * Z[:, 1]]
quad_g = SVC(kernel="linear", C=100).fit(phi(Ga_), ga_y)
print("2차 특징 5개 + 직선 SVM       시험:", round(quad_g.score(phi(Gb_), gb_y), 3))
x, z = Ga_[0], Ga_[1]                                              # 커널 트릭: φ를 만들지 않고 내적만 계산
phi2 = lambda v: np.array([1, np.sqrt(2) * v[0], np.sqrt(2) * v[1], v[0] ** 2, v[1] ** 2, np.sqrt(2) * v[0] * v[1]])
print(f"K(x, z) = (1 + x·z)² = {(1 + x @ z) ** 2:.4f}  =  φ(x)·φ(z) = {phi2(x) @ phi2(z):.4f}")''',
 [("φ: 2차원 → 5차원(2차 항 추가)", "np.c_[Z, Z[:, 0] ** 2, Z[:, 1] ** 2, Z[:, 0] * Z[:, 1]]", "가운데 띠 모양 등급이 높은 차원에서는 평면으로 갈림"),
  ("K(x, z) = φ(x) · φ(z)", "(1 + x @ z) ** 2|phi2(x) @ phi2(z)", "옮긴 공간의 내적을 원래 공간에서 바로 계산 — 커널 트릭"),
  ("f(x) = Σ αᵢ yᵢ K(xᵢ, x) + b", 'SVC(kernel="linear", C=100).fit(phi(Ga_)', "SVM은 데이터를 내적으로만 쓰므로 K로 바꿔 끼울 수 있음")]),

("kernels", "커널의 종류 — 다항식과 RBF, γ가 너무 크면", '''ker = {}
for name, m in [("다항식 2차", SVC(kernel="poly", degree=2, coef0=1, C=10)), ("다항식 3차", SVC(kernel="poly", degree=3, coef0=1, C=10))] + \\
               [(f"RBF γ = {g}", SVC(kernel="rbf", gamma=g, C=1)) for g in [0.1, 1, 10, 100, 1000]]:
    m.fit(Ga_, ga_y); ker[name] = m
    print(f"{name:12s}: 서포트 벡터 {len(m.support_):3d}, 학습 {m.score(Ga_, ga_y):.3f}, 시험 {m.score(Gb_, gb_y):.3f}")
x, z = Ga_[0], Ga_[1]
for g in [0.1, 1, 10]:
    print(f"RBF K(x, z) = exp(−γ‖x − z‖²), ‖x − z‖² = {((x - z) ** 2).sum():.3f}, γ = {g:4}: K = {np.exp(-g * ((x - z) ** 2).sum()):.4f}")''',
 [("다항식 K(x, z) = (x · z + c)ᵈ", 'SVC(kernel="poly", degree=2, coef0=1', "d차 항까지의 특징 공간"),
  ("RBF K(x, z) = exp(−γ ‖x − z‖²)", 'SVC(kernel="rbf", gamma=g', "가까울수록 1, 멀수록 0 — 무한 차원 특징 공간"),
  ("γ ↑ → 영향 범위 ↓ → 경계가 구불구불", "np.exp(-g * ((x - z) ** 2).sum())", "γ가 너무 크면 물고기마다 섬을 만듦(과적합)")]),

("multi", "여러 종 가르기 — 일대다와 일대일", '''from sklearn.multiclass import OneVsRestClassifier, OneVsOneClassifier
from sklearn.pipeline import make_pipeline
fish["r"] = fish["height_cm"] / fish["length2_cm"]; fish["wr"] = fish["width_cm"] / fish["length2_cm"]
F = ["length2_cm", "height_cm", "width_cm", "r", "wr"]
Xa, Xb, ya, yb = train_test_split(fish[F].to_numpy(), fish["species"].to_numpy(), test_size=0.3, random_state=42, stratify=fish["species"])
for name, M in [("일대다(OvR)", OneVsRestClassifier), ("일대일(OvO)", OneVsOneClassifier)]:
    m = make_pipeline(StandardScaler(), M(SVC(kernel="linear", C=10))).fit(Xa, ya)
    print(f"{name}: 이진 SVM {len(m[-1].estimators_):2d}개, 시험 {m.score(Xb, yb):.3f}")''',
 [("일대다: 종마다 '이 종 대 나머지' — M개", "OneVsRestClassifier", "점수가 가장 큰 종으로"),
  ("일대일: 두 종씩 — M(M − 1)/2개", "OneVsOneClassifier", "7종이면 21번 대결, 가장 많이 이긴 종으로")]),

("duel", "담판 — 손으로 만든 2차 특징 + 직선 대 RBF 커널(횟감 등급)", '''from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.preprocessing import PolynomialFeatures
cvk = StratifiedKFold(5, shuffle=True, random_state=0)
fly = GridSearchCV(make_pipeline(StandardScaler(), PolynomialFeatures(2, include_bias=False), StandardScaler(), SVC(kernel="linear")),
                   {"svc__C": [0.1, 1, 10, 100, 1000]}, cv=cvk).fit(Ga, ga_y)
aba = GridSearchCV(make_pipeline(StandardScaler(), SVC(kernel="rbf")),
                   {"svc__C": [0.1, 1, 10, 100, 1000], "svc__gamma": [0.01, 0.1, 1, 10]}, cv=cvk).fit(Ga, ga_y)
print("기준선(모두 아님)                  :", round((gb_y == -1).mean(), 3))
print("(참고) 직선 SVM                    :", round(lin_g.score(Gb_, gb_y), 3))
print("초파리: 2차 특징 + 직선 SVM        :", round(fly.score(Gb, gb_y), 3), "| 고른 C", fly.best_params_["svc__C"], "| 교차검증", round(fly.best_score_, 3))
print("주판봇: RBF 커널 SVM               :", round(aba.score(Gb, gb_y), 3), "| 고른 C, γ", aba.best_params_["svc__C"], aba.best_params_["svc__gamma"], "| 교차검증", round(aba.best_score_, 3))''',
 [("같은 학습 물고기 110마리, 같은 시험 48마리, C·γ는 학습 안 5겹 교차검증으로", "GridSearchCV(", "특징을 손으로 옮기기 대 커널에 맡기기")]),
]

PANEL_DUMP = r'''
import numpy as _n
def _box(Z):
    lo = Z.min(0) - .35; hi = Z.max(0) + .35; return lo, hi
def _nz(Z, lo, hi):
    return [[round(float((a - lo[0]) / (hi[0] - lo[0])), 3), round(float((b - lo[1]) / (hi[1] - lo[1])), 3)] for a, b in Z]
def _seg(w, b, c, lo, hi):                                         # w·z + b = c 직선을 상자 안 선분으로(정규화 좌표)
    P = []
    for x in (lo[0], hi[0]):
        if abs(w[1]) > 1e-9:
            y_ = (c - b - w[0] * x) / w[1]
            if lo[1] <= y_ <= hi[1]: P.append((x, y_))
    for y_ in (lo[1], hi[1]):
        if abs(w[0]) > 1e-9:
            x = (c - b - w[1] * y_) / w[0]
            if lo[0] <= x <= hi[0]: P.append((x, y_))
    P = sorted(set((round(float(a), 4), round(float(b_), 4)) for a, b_ in P))[:2]
    if len(P) < 2: return None
    return [round((P[0][0] - lo[0]) / (hi[0] - lo[0]), 3), round((P[0][1] - lo[1]) / (hi[1] - lo[1]), 3), round((P[1][0] - lo[0]) / (hi[0] - lo[0]), 3), round((P[1][1] - lo[1]) / (hi[1] - lo[1]), 3)]
def _grid(m, lo, hi, G=40, f=None):
    gx = _n.linspace(lo[0], hi[0], G); gy = _n.linspace(lo[1], hi[1], G)
    g = _n.array([[x, y_] for y_ in gy for x in gx]); g = f(g) if f else g
    return "".join("1" if v > 0 else "0" for v in m.predict(g))
lo1, hi1 = _box(Zbk)
_bp = dict(pts=[p + [0 if c > 0 else 1] for p, c in zip(_nz(Zbk, lo1, hi1), ybk)], sv=[int(i) for i in svm.support_],
           lines={k: dict(m=_seg(w, b, 0, lo1, hi1), p=_seg(w, b, 1, lo1, hi1), n=_seg(w, b, -1, lo1, hi1), d=round(margin(w, b), 3)) for k, (w, b) in lines.items()})
lo2, hi2 = _box(Zbp)
_soft = {}
for C, m in soft.items():
    w = m.coef_.ravel(); b = float(m.intercept_[0])
    _soft[str(C)] = dict(m=_seg(w, b, 0, lo2, hi2), p=_seg(w, b, 1, lo2, hi2), n=_seg(w, b, -1, lo2, hi2), sv=[int(i) for i in m.support_],
                         width=round(float(2 / _n.linalg.norm(w)), 3), err=int((m.predict(Zbp) != ybp).sum()))
lo3, hi3 = _box(Ga_)
_gr = {"lin": dict(g=_grid(lin_g, lo3, hi3), tr=round(float(lin_g.score(Ga_, ga_y)), 3), te=round(float(lin_g.score(Gb_, gb_y)), 3), sv=int(len(lin_g.support_))),
       "quad": dict(g=_grid(quad_g, lo3, hi3, f=phi), tr=round(float(quad_g.score(phi(Ga_), ga_y)), 3), te=round(float(quad_g.score(phi(Gb_), gb_y)), 3), sv=int(len(quad_g.support_)))}
for k, m in ker.items():
    _gr[k] = dict(g=_grid(m, lo3, hi3), tr=round(float(m.score(Ga_, ga_y)), 3), te=round(float(m.score(Gb_, gb_y)), 3), sv=int(len(m.support_)))
_OUT.write_text(_js.dumps(dict(bp=_bp, soft=_soft, pr=[p + [0 if c > 0 else 1] for p, c in zip(_nz(Zbp, lo2, hi2), ybp)],
    gpts=[p + [1 if c > 0 else 0] for p, c in zip(_nz(Ga_, lo3, hi3), ga_y)], grade=_gr,
    gbox=[[round(float(v), 3) for v in sc_g.inverse_transform([lo3])[0]], [round(float(v), 3) for v in sc_g.inverse_transform([hi3])[0]]],
    fly=round(float(fly.score(Gb, gb_y)), 3), aba=round(float(aba.score(Gb, gb_y)), 3), base=round(float((gb_y == -1).mean()), 3)), ensure_ascii=False, default=float))
'''
