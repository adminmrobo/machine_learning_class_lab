# -*- coding: utf-8 -*-
TITLE = "2주 — 확률로 나눌까, 이웃에게 물을까: 분류(베이즈 분류기와 K-최근접 이웃)"
NB_NAME = "w02_classification_bayes_knn"
"""2주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("bayes1d", "베이즈 결정규칙 — 특징 하나로 도미와 파르키 가르기", f'''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

fish = pd.read_csv("{URL}")
fish["r"] = fish["height_cm"] / fish["length2_cm"]                 # 몸높이 비율(1주에 찾은 특징)
two = fish[fish["species"].isin(["Bream", "Parkki"])]
r_tr, r_te, c_tr, c_te = train_test_split(two["r"].to_numpy(), two["species"].to_numpy(),
                                          test_size=0.3, random_state=42, stratify=two["species"])

def gauss(x, mu, sd):                                               # 가우시안 확률밀도 p(x | C)
    return np.exp(-(x - mu) ** 2 / (2 * sd ** 2)) / (np.sqrt(2 * np.pi) * sd)

par = {{c: (r_tr[c_tr == c].mean(), r_tr[c_tr == c].std(ddof=1)) for c in ["Bream", "Parkki"]}}
prior = {{c: (c_tr == c).mean() for c in ["Bream", "Parkki"]}}       # 사전확률 P(C)
for c in par: print(f"{{c:6s}} 평균 {{par[c][0]:.4f}}  표준편차 {{par[c][1]:.4f}}  사전확률 {{prior[c]:.3f}}")

def posterior(x, use_prior=True):                                   # P(C | x) ∝ p(x | C) P(C)
    s = {{c: gauss(x, *par[c]) * (prior[c] if use_prior else 0.5) for c in par}}
    tot = sum(s.values())
    return {{c: s[c] / tot for c in s}}

x = 0.43
print("r = 0.43:", {{c: round(v, 3) for c, v in posterior(x, False).items()}}, "(사전확률 같다고 볼 때)")
print("r = 0.43:", {{c: round(v, 3) for c, v in posterior(x).items()}}, "(실제 사전확률)")
grid = np.linspace(0.36, 0.52, 16001)
for up in [False, True]:
    pb = np.array([posterior(g, up)["Bream"] for g in grid])
    b = grid[np.argmax(pb >= 0.5)]
    pred = np.where(r_te >= b, "Bream", "Parkki")
    print(("실제 사전확률" if up else "같은 사전확률"), "결정경계 r =", round(b, 4), " 시험 정확도", round((pred == c_te).mean(), 3))''',
 [("p(x | Cᵢ) = 1/(√(2π)σᵢ) · exp(−(x − μᵢ)²/(2σᵢ²))", "def gauss|np.exp(-(x - mu)", "클래스마다 특징값의 분포(우도)"),
  ("P(Cᵢ | x) = p(x | Cᵢ) P(Cᵢ) / Σⱼ p(x | Cⱼ) P(Cⱼ)", "def posterior|s[c] / tot", "베이즈 정리: 사후확률"),
  ("ŷ = argmaxᵢ P(Cᵢ | x)", "pb >= 0.5", "사후확률이 큰 클래스로 — 결정경계는 두 사후확률이 같은 곳"),
  ("P(Cᵢ) = Nᵢ / N", "prior = |(c_tr == c).mean()", "사전확률: 학습 데이터에서 그 클래스의 비율")]),

("lrt", "우도비 검정 — 사전확률을 문턱으로 옮긴다", '''def lrt(x):                                                         # 우도비 p(x|C₁) / p(x|C₂)
    return gauss(x, *par["Bream"]) / gauss(x, *par["Parkki"])
thr = prior["Parkki"] / prior["Bream"]                              # 문턱 P(C₂) / P(C₁)
for x in [0.42, 0.43, 0.44, 0.45, 0.46]:
    print(f"r = {x:.2f}  우도비 {lrt(x):6.3f}  문턱 {thr:.3f}  →", "도미" if lrt(x) > thr else "파르키")
for pb in [0.25, 0.5, 0.75, 0.9]:                                   # 사전확률 P(도미)를 바꾸면
    t = (1 - pb) / pb
    b = grid[np.argmax(np.array([lrt(g) for g in grid]) > t)]
    print(f"P(도미) = {pb:.2f} → 문턱 {t:.3f}, 결정경계 r = {b:.4f}")''',
 [("g_LRT(x) = p(x|C₁)/p(x|C₂) − P(C₂)/P(C₁)", "def lrt|thr = prior", "우도비가 문턱보다 크면 C₁"),
  ("문턱 = P(C₂)/P(C₁)", "t = (1 - pb) / pb", "사전확률이 크면 문턱이 낮아져 그 클래스 쪽으로 경계가 밀림")]),

("gauss3", "가우시안 판별함수 세 경우 — 7종을 측정값 3개로", '''X = fish[["length2_cm", "height_cm", "width_cm"]].to_numpy()
y = fish["species"].to_numpy()
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
classes = np.unique(y_tr)
mu = {c: X_tr[y_tr == c].mean(0) for c in classes}
P = {c: (y_tr == c).mean() for c in classes}
S_i = {c: np.cov(X_tr[y_tr == c].T) for c in classes}                            # 클래스별 공분산 Σᵢ
S_w = sum((y_tr == c).sum() * np.cov(X_tr[y_tr == c].T, bias=True) for c in classes) / (len(y_tr) - len(classes))  # 공통 Σ
s2 = np.mean(np.diag(S_w))                                                        # 공통 σ²I

def g(x, c, case):                                                                # 판별함수 lᵢ(x) = ln p(x|Cᵢ) + ln P(Cᵢ)
    d = x - mu[c]
    if case == 1: return -(d @ d) / (2 * s2) + np.log(P[c])                          # ① Σᵢ = σ²I
    if case == 2: return -0.5 * d @ np.linalg.solve(S_w, d) + np.log(P[c])           # ② Σᵢ = Σ (공통)
    return -0.5 * d @ np.linalg.solve(S_i[c], d) - 0.5 * np.log(np.linalg.det(S_i[c])) + np.log(P[c])  # ③ 일반

def predict(A, case):
    return np.array([classes[np.argmax([g(x, c, case) for c in classes])] for x in A])

for case, name in [(1, "① 단위 공분산 σ²I"), (2, "② 공통 공분산 Σ"), (3, "③ 일반 공분산 Σᵢ")]:
    print(f"{name:14s} 학습 {(predict(X_tr, case) == y_tr).mean():.3f}  시험 {(predict(X_te, case) == y_te).mean():.3f}")

from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
print("scikit-learn LDA(②) 시험:", round(LinearDiscriminantAnalysis().fit(X_tr, y_tr).score(X_te, y_te), 3),
      "| QDA(③) 시험:", round(QuadraticDiscriminantAnalysis().fit(X_tr, y_tr).score(X_te, y_te), 3))''',
 [("lᵢ(x) = −‖x − μᵢ‖²/(2σ²) + ln P(Cᵢ)", "if case == 1", "① 모든 클래스가 같은 동그란 분포 — 거리로 판정(직선 경계)"),
  ("lᵢ(x) = −½ (x − μᵢ)ᵀ Σ⁻¹ (x − μᵢ) + ln P(Cᵢ)", "if case == 2", "② 같은 타원 분포 — 마할라노비스 거리(직선 경계)"),
  ("lᵢ(x) = −½ (x − μᵢ)ᵀ Σᵢ⁻¹ (x − μᵢ) − ½ ln|Σᵢ| + ln P(Cᵢ)", "return -0.5 * d @ np.linalg.solve(S_i[c]", "③ 클래스마다 다른 타원 — 곡선(2차) 경계"),
  ("y(x) = argmaxᵢ lᵢ(x)", "np.argmax([g(x, c, case)", "판별함수가 가장 큰 클래스로")]),

("rank", "측정값을 늘리면 — 일반 공분산이 무너지는 순간", '''cols5 = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
X5 = fish[cols5].to_numpy()
X5_tr, X5_te, _, _ = train_test_split(X5, y, test_size=0.3, random_state=42, stratify=y)
for c in ["Whitefish", "Smelt", "Perch"]:
    A = X5_tr[y_tr == c]
    ev = np.linalg.eigvalsh(np.cov(A.T))
    print(f"{c:9s} 학습 {len(A):2d}마리, 차원 5 → 공분산 가장 작은 고윳값 {ev.min():.2e}")
lda5 = LinearDiscriminantAnalysis().fit(X5_tr, y_tr)
print("측정값 5개 ② 공통 공분산 시험:", round(lda5.score(X5_te, y_te), 3))
try:
    QuadraticDiscriminantAnalysis().fit(X5_tr, y_tr)
except Exception as e:
    print("측정값 5개 ③ 일반 공분산: 학습 실패 →", type(e).__name__)''',
 [("Σᵢ⁻¹ 이 있으려면 |Σᵢ| ≠ 0", "np.linalg.eigvalsh|ev.min()", "고윳값이 0에 가까우면 역행렬이 없음(데이터 < 차원)"),
  ("공통 Σ = 모든 클래스의 데이터로 추정", "LinearDiscriminantAnalysis().fit(X5_tr", "데이터를 모아 쓰면 안정")]),

("nn1", "최근접 이웃(1-NN) — 가장 가까운 한 마리를 따라 한다", '''mu_s, sd_s = X_tr.mean(0), X_tr.std(0)
Z_tr, Z_te = (X_tr - mu_s) / sd_s, (X_te - mu_s) / sd_s          # 표준화(거리를 공정하게)

def knn_predict(Z_train, y_train, Z_new, k=1, p=2):
    out = []
    for z in Z_new:
        d = (np.abs(Z_train - z) ** p).sum(1) ** (1 / p)          # 모든 학습 데이터와의 거리
        nn = np.argsort(d)[:k]                                    # 가장 가까운 k개
        vals, cnt = np.unique(y_train[nn], return_counts=True)
        out.append(vals[np.argmax(cnt)])                          # 다수결
    return np.array(out)

print("1-NN 학습:", (knn_predict(Z_tr, y_tr, Z_tr, 1) == y_tr).mean(), " 시험:", round((knn_predict(Z_tr, y_tr, Z_te, 1) == y_te).mean(), 3))
from sklearn.neighbors import KNeighborsClassifier
print("scikit-learn 1-NN 시험:", round(KNeighborsClassifier(1).fit(Z_tr, y_tr).score(Z_te, y_te), 3))''',
 [("d(x, xᵢ) = (Σⱼ |xⱼ − xᵢⱼ|ᵖ)^(1/p)", "d = (np.abs(Z_train - z) ** p)", "모든 학습 데이터와의 거리(p = 2 유클리드)"),
  ("가장 가까운 k개 → 다수결", "np.argsort(d)[:k]|np.argmax(cnt)", "k = 1이면 가장 가까운 한 마리의 종")]),

("knn", "K-최근접 이웃 — K와 거리를 고른다", '''from sklearn.model_selection import StratifiedKFold
skf = StratifiedKFold(5, shuffle=True, random_state=0)
cv = {}
for k in [1, 3, 5, 7, 9, 11, 15, 21]:
    s = []
    for a, b in skf.split(Z_tr, y_tr):
        m, sd = X_tr[a].mean(0), X_tr[a].std(0)                    # 묶음마다 학습 묶음으로 표준화
        s.append((knn_predict((X_tr[a] - m) / sd, y_tr[a], (X_tr[b] - m) / sd, k) == y_tr[b]).mean())
    cv[k] = np.mean(s)
    print(f"K = {k:2d}  5겹 교차검증 {cv[k]:.3f}")
best_k = max(cv, key=cv.get)
print("교차검증으로 고른 K =", best_k, " 시험:", round((knn_predict(Z_tr, y_tr, Z_te, best_k) == y_te).mean(), 3))
print("같은 K, 맨해튼 거리(p = 1) 시험:", round((knn_predict(Z_tr, y_tr, Z_te, best_k, p=1) == y_te).mean(), 3))
print("같은 K, 표준화 안 함 시험:", round((knn_predict(X_tr, y_tr, X_te, best_k) == y_te).mean(), 3))''',
 [("K를 교차검증으로 고른다", "for k in [1, 3|best_k = max(cv", "K가 작으면 들쭉날쭉, 크면 뭉개짐"),
  ("p = 1 맨해튼 / p = 2 유클리드", "p=1", "거리함수를 바꾸면 이웃이 바뀜"),
  ("표준화 z = (x − μ)/σ", "knn_predict(X_tr, y_tr, X_te", "단위가 큰 측정값이 거리를 독차지하지 않게")]),

("duel", "담판 — K-최근접 이웃 대 일반 공분산 베이즈", '''base = (y_te == pd.Series(y_tr).mode()[0]).mean()
knn_acc = (knn_predict(Z_tr, y_tr, Z_te, best_k) == y_te).mean()
qda_acc = (predict(X_te, 3) == y_te).mean()
lda_acc = (predict(X_te, 2) == y_te).mean()
print("기준선(농어만)            :", round(base, 3))
print(f"초파리: K-NN (K = {best_k})       :", round(knn_acc, 3), " — 가정 없음, 학습 데이터 111마리를 모두 들고 다님")
print("주판봇: 일반 공분산 베이즈  :", round(qda_acc, 3), " — 종마다 평균 3 + 공분산 6 = 매개변수 9개 × 7종")
print("(참고) 공통 공분산 베이즈   :", round(lda_acc, 3))''',
 [("기준선 = 가장 흔한 클래스 비율", "base = ", "담판 표에 늘 함께"),
  ("같은 시험용 48마리로 비교", "knn_acc|qda_acc", "판정은 처음 보는 데이터의 숫자로")]),
]

PANEL_DUMP = r'''
import numpy as _n
_SP = list(classes)
_Z2tr = Z_tr[:, :2]; _Z2te = Z_te[:, :2]
_xr = [-2.0, 3.2]; _yr = [-1.9, 2.6]; _GX, _GY = 46, 34
_gx = _n.linspace(_xr[0], _xr[1], _GX); _gy = _n.linspace(_yr[0], _yr[1], _GY)
_G = _n.array([[a, b] for b in _gy for a in _gx])
def _grid(pred):
    idx = _n.array([_SP.index(p) for p in pred]).reshape(_GY, _GX)
    return ["".join(chr(48 + int(v)) for v in row) for row in idx]
_knn_frames = []
for _k in (1, 5, 15):
    _pr = knn_predict(_Z2tr, y_tr, _G, _k); _te = knn_predict(_Z2tr, y_tr, _Z2te, _k)
    _knn_frames.append(dict(k=_k, g=_grid(_pr), acc=round(float((_te == y_te).mean()), 3)))
_m2 = {c: _Z2tr[y_tr == c].mean(0) for c in classes}
_Sw2 = sum((y_tr == c).sum() * _n.cov(_Z2tr[y_tr == c].T, bias=True) for c in classes) / (len(y_tr) - len(classes))
_Si2 = {c: _n.cov(_Z2tr[y_tr == c].T) for c in classes}; _s22 = float(_n.mean(_n.diag(_Sw2)))
def _g2(x, c, case):
    d = x - _m2[c]
    if case == 1: return -(d @ d) / (2 * _s22) + _n.log(P[c])
    if case == 2: return -0.5 * d @ _n.linalg.solve(_Sw2, d) + _n.log(P[c])
    return -0.5 * d @ _n.linalg.solve(_Si2[c], d) - 0.5 * _n.log(_n.linalg.det(_Si2[c])) + _n.log(P[c])
def _p2(A, case): return [classes[_n.argmax([_g2(x, c, case) for c in classes])] for x in A]
_bay_frames = [dict(case=cs, g=_grid(_p2(_G, cs)), acc=round(float((_n.array(_p2(_Z2te, cs)) == y_te).mean()), 3)) for cs in (1, 2, 3)]
_pts = [[round(float(a), 3), round(float(b), 3), _SP.index(c)] for (a, b), c in zip(_Z2tr, y_tr)]
_rb = {c: [round(float(v), 4) for v in r_tr[c_tr == c]] for c in ["Bream", "Parkki"]}
_cvk = {str(k): round(float(v), 3) for k, v in cv.items()}
_OUT.write_text(_js.dumps(dict(sp=_SP, pts=_pts, xr=_xr, yr=_yr, knn=_knn_frames, bay=_bay_frames,
    par={c: [round(float(par[c][0]), 4), round(float(par[c][1]), 4)] for c in par}, prior={c: round(float(prior[c]), 3) for c in prior},
    rb=_rb, rte=[[round(float(a), 4), str(b)] for a, b in zip(r_te, c_te)], cvk=_cvk, best_k=int(best_k),
    acc=dict(base=round(float(base), 3), knn=round(float(knn_acc), 3), qda=round(float(qda_acc), 3), lda=round(float(lda_acc), 3),
             case1=round(float((predict(X_te, 1) == y_te).mean()), 3)),
    tr=[[float(a), float(b), float(c), str(d)] for (a, b, c), d in zip(X_tr, y_tr)], te=[[float(a), float(b), float(c), str(d)] for (a, b, c), d in zip(X_te, y_te)]), ensure_ascii=False))
'''
