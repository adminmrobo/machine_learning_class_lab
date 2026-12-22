# -*- coding: utf-8 -*-
TITLE = "5주 — 무엇을 볼지 줄인다: 특징추출과 차원 축소(PCA·LDA·거리 기반 방법)"
NB_NAME = "w05_feature_pca_lda"
"""5주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("curse", "차원의 저주 — 측정값이 늘수록 '가까움'이 흐려진다", f'''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

rng = np.random.default_rng(0)
for d in [2, 10, 100, 1000]:                                     # 무작위 점 500개, 차원 d
    P = rng.random((500, d))
    dist = np.linalg.norm(P[1:] - P[0], axis=1)                  # 첫 점에서 나머지까지
    print(f"차원 {{d:4d}}: (가장 먼 − 가장 가까운) ÷ 가장 가까운 = {{(dist.max() - dist.min()) / dist.min():.3f}}")

fish = pd.read_csv("{URL}")
X = fish[["length2_cm", "height_cm", "width_cm"]].to_numpy(); y = fish["species"].to_numpy()
for k in [0, 5, 20, 50]:                                         # 쓸모없는 측정값(잡음) k개를 덧붙이면
    Xn = np.c_[X, rng.normal(0, 1, (len(X), k))] if k else X
    a, b, ya, yb = train_test_split(Xn, y, test_size=0.3, random_state=42, stratify=y)
    m, s = a.mean(0), a.std(0)
    acc = KNeighborsClassifier(5).fit((a - m) / s, ya).score((b - m) / s, yb)
    print(f"잡음 측정값 {{k:2d}}개 덧붙임 → 5-NN 시험 정확도 {{acc:.3f}}")''',
 [("거리 대비 = (d_max − d_min) / d_min", "(dist.max() - dist.min()) / dist.min()", "차원이 커지면 0에 가까워짐 — 모두가 비슷하게 멂"),
  ("쓸모없는 측정값 → 성능 저하", "rng.normal(0, 1, (len(X), k))", "정보 없는 차원이 거리를 흐림")]),

("project", "선형 사영 Y = WᵀX — 숫자 사진 64차원을 2차원으로", '''from sklearn.datasets import load_digits
digits = load_digits()
Xd, yd = digits.data, digits.target                              # 1,797장 × 64픽셀(8×8)
Xa, Xb, ya, yb = train_test_split(Xd, yd, test_size=0.3, random_state=42, stratify=yd)
print("숫자 사진 학습", Xa.shape, "시험", Xb.shape)
Wr = rng.normal(size=(64, 2)); Wr /= np.linalg.norm(Wr, axis=0)    # 무작위 방향 2개(길이 1)
Ya, Yb = Xa @ Wr, Xb @ Wr                                         # y = Wᵀx (행 = 사진)
knn2 = lambda A, B: KNeighborsClassifier(5).fit(A, ya).score(B, yb)
print("64차원 그대로 5-NN 시험:", round(KNeighborsClassifier(5).fit(Xa, ya).score(Xb, yb), 3))
print("무작위 사영 2차원 5-NN 시험:", round(knn2(Ya, Yb), 3))''',
 [("y = Wᵀx (W: n × m)", "Ya, Yb = Xa @ Wr", "64차원 사진을 방향 2개 위의 숫자 2개로"),
  ("‖wⱼ‖ = 1", "Wr /= np.linalg.norm(Wr, axis=0)", "방향 벡터마다 길이 1"),
  ("Y = WᵀX", "Xa @ Wr", "모든 사진을 행렬 곱 한 번에")]),

("pca", "주성분 분석 — 가장 넓게 퍼지는 방향부터", '''mu = Xa.mean(0)
S = np.cov((Xa - mu).T)                                           # ① 평균과 공분산 Σx
lam, V = np.linalg.eigh(S)                                        # ② 고윳값 분해
order = np.argsort(lam)[::-1]; lam, V = lam[order], V[:, order]   # ③ 큰 고윳값부터
ratio = np.cumsum(lam) / lam.sum()                                # 누적 설명 비율
m90 = int(np.argmax(ratio >= 0.90) + 1)
print("고윳값 상위 5개:", lam[:5].round(1))
print("누적 설명 비율 m = 1, 2, 5, 10, 20:", ratio[[0, 1, 4, 9, 19]].round(3))
print("정보 90%를 남기는 최소 m =", m90)
Wp = V[:, :2]                                                     # ④ 고유벡터 2개 = 변환행렬 W
Pa, Pb = (Xa - mu) @ Wp, (Xb - mu) @ Wp
print("PCA 2차원 5-NN 시험:", round(knn2(Pa, Pb), 3))
from sklearn.decomposition import PCA
print("scikit-learn PCA 설명 비율(2개):", PCA(2).fit(Xa).explained_variance_ratio_.sum().round(3), "| 직접 계산:", ratio[1].round(3))
x0 = Xb[0]                                                        # 시험 사진 하나를 m개 주성분으로 복원
for m in [2, 5, 10, 21, 64]:
    rec = mu + (x0 - mu) @ V[:, :m] @ V[:, :m].T
    print(f"주성분 {m:2d}개로 복원 — 픽셀 오차(RMSE) {np.sqrt(((rec - x0) ** 2).mean()):.2f} (픽셀 값 0~16)")''',
 [("① μ = (1/N)Σxᵢ, Σx = 공분산", "mu = Xa.mean(0)|S = np.cov", "평균을 빼고 퍼짐을 잰다"),
  ("② Σx v = λ v (고윳값 분해)", "np.linalg.eigh(S)", "퍼짐이 큰 방향 = 고윳값이 큰 고유벡터"),
  ("③ λ₁ ≥ λ₂ ≥ … 에서 m개 선택, 설명 비율 Σᵐλ / Σλ", "np.cumsum(lam) / lam.sum()", "남길 정보량으로 m을 고름"),
  ("④ W = [v₁, …, v_m], y = Wᵀ(x − μ)", "Wp = V[:, :2]|(Xa - mu) @ Wp", "고유벡터를 열로 모은 변환행렬"),
  ("복원 x̂ = μ + W Wᵀ (x − μ)", "rec = mu + (x0 - mu) @ V[:, :m] @ V[:, :m].T", "m개 주성분으로 다시 그림")]),

("lda", "선형 판별 분석 — 정답을 써서 가장 잘 갈리는 방향", '''classes = np.unique(ya)
mk = {c: Xa[ya == c].mean(0) for c in classes}
Sw = sum(((Xa[ya == c] - mk[c]).T @ (Xa[ya == c] - mk[c])) for c in classes)          # 클래스 안 산점행렬
Sb = sum((ya == c).sum() * np.outer(mk[c] - mu, mk[c] - mu) for c in classes)          # 클래스 사이 산점행렬
ev, U = np.linalg.eig(np.linalg.solve(Sw + 1e-6 * np.eye(64), Sb))                   # S_W⁻¹ S_B 의 고유벡터
order = np.argsort(ev.real)[::-1]; U = U[:, order].real
print("S_W⁻¹S_B 고윳값 상위 10개:", ev.real[order][:10].round(2), "— 0이 아닌 것은 최대 (클래스 수 − 1) = 9개")
Wl = U[:, :2]
La, Lb = Xa @ Wl, Xb @ Wl
print("LDA 2차원 5-NN 시험:", round(knn2(La, Lb), 3))
print("LDA 9차원 5-NN 시험:", round(knn2(Xa @ U[:, :9], Xb @ U[:, :9]), 3))
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
sk = LinearDiscriminantAnalysis(n_components=2).fit(Xa, ya)
print("scikit-learn LDA 2차원 5-NN 시험:", round(knn2(sk.transform(Xa), sk.transform(Xb)), 3))''',
 [("S_W = Σ_k Σ_{x ∈ C_k} (x − m_k)(x − m_k)ᵀ", "Sw = sum(", "같은 클래스 안의 퍼짐 — 작게"),
  ("S_B = Σ_k N_k (m_k − m)(m_k − m)ᵀ", "Sb = sum(", "클래스 평균끼리의 퍼짐 — 크게"),
  ("J(W) = |WᵀS_BW| / |WᵀS_WW| 최대 ⇔ S_W⁻¹S_B 의 고유벡터", "np.linalg.solve(Sw + 1e-6 * np.eye(64), Sb)", "클래스 간은 크게, 클래스 안은 작게 — 방향은 최대 M − 1개")]),

("small", "작은 표본 문제 — 데이터가 차원보다 적으면", '''few = np.concatenate([np.where(ya == c)[0][:3] for c in classes])   # 숫자마다 3장, 모두 30장
Xf, yf = Xa[few], ya[few]
Swf = sum(((Xf[yf == c] - Xf[yf == c].mean(0)).T @ (Xf[yf == c] - Xf[yf == c].mean(0))) for c in classes)
print("학습 30장, 차원 64 → S_W 계수(rank):", np.linalg.matrix_rank(Swf), "/ 64  (역행렬 없음)")
try:
    np.linalg.inv(Swf); print("역행렬 계산됨(수치적으로 불안정)")
except np.linalg.LinAlgError:
    print("역행렬 계산 실패")
from sklearn.pipeline import make_pipeline
pca_lda = make_pipeline(PCA(15), LinearDiscriminantAnalysis(n_components=2)).fit(Xf, yf)   # 처방: PCA로 먼저 줄이기
shrink = LinearDiscriminantAnalysis(solver="eigen", shrinkage="auto").fit(Xf, yf)         # 처방: 축소(규제)
print("PCA(15) → LDA 시험 정확도(분류기로):", round(pca_lda.score(Xb, yb), 3))
print("축소 LDA 시험 정확도(분류기로):", round(shrink.score(Xb, yb), 3))''',
 [("N < n 이면 rank(S_W) < n → S_W⁻¹ 없음", "np.linalg.matrix_rank(Swf)", "30장으로 64차원 산점행렬은 납작함"),
  ("처방 1: PCA로 먼저 차원을 줄인 뒤 LDA", "make_pipeline(PCA(15)", "줄인 공간에서는 역행렬이 생김"),
  ("처방 2: S_W + αI (축소)", "shrinkage=\"auto\"", "대각선을 조금 키워 안정시킴")]),

("manifold", "거리 기반 방법 — MDS · t-SNE · Isomap", '''Xall = np.r_[Xa, Xb]; yall = np.r_[ya, yb]; ntr = len(Xa)
Dm = ((Xall[:, None] - Xall[None]) ** 2).sum(2)                  # 거리² 행렬
n = len(Xall); Jc = np.eye(n) - 1 / n                             # 고전 MDS: 이중 중심화
B = -0.5 * Jc @ Dm @ Jc
w_, v_ = np.linalg.eigh(B); o = np.argsort(w_)[::-1][:2]
M2 = v_[:, o] * np.sqrt(w_[o])
from sklearn.manifold import TSNE, Isomap
T2 = TSNE(2, init="pca", random_state=0).fit_transform(Xall)    # 새 사진을 넣는 함수가 없음 → 전체를 한 번에
iso = Isomap(n_components=2).fit(Xa)                              # 이웃 그래프의 최단 경로(측지 거리)
for name, A, B_ in [("고전 MDS(유클리드 = PCA와 같음)", M2[:ntr], M2[ntr:]), ("t-SNE", T2[:ntr], T2[ntr:]), ("Isomap", iso.transform(Xa), iso.transform(Xb))]:
    print(f"{name:28s} 2차원 5-NN 시험: {knn2(A, B_):.3f}")''',
 [("B = −½ J D⁽²⁾ J, 고윳값 분해", "B = -0.5 * Jc @ Dm @ Jc", "거리만 보고 좌표를 되살림(고전 MDS)"),
  ("t-SNE: 가까운 쌍의 조건부 확률을 2차원에서도 맞춤", "TSNE(2", "가까운 이웃 관계를 지키는 지도 — 새 데이터 변환 함수 없음"),
  ("Isomap: 이웃 그래프의 최단 경로 = 측지 거리", "Isomap(n_components=2)", "휘어진 면을 따라 잰 거리를 지킴")]),

("duel", "담판 — PCA 2차원 대 LDA 2차원", '''print("기준선(가장 흔한 숫자)           :", round(np.bincount(yb).max() / len(yb), 3))
print("(참고) 무작위 사영 2차원           :", round(knn2(Ya, Yb), 3))
print("초파리: PCA 2차원(정답 안 씀)      :", round(knn2(Pa, Pb), 3), " 설명 비율", ratio[1].round(3))
print("주판봇: LDA 2차원(정답 씀)         :", round(knn2(La, Lb), 3))
print("(참고) 64차원 그대로               :", round(KNeighborsClassifier(5).fit(Xa, ya).score(Xb, yb), 3))''',
 [("같은 5-NN, 같은 시험 사진 540장", "knn2(Pa, Pb)|knn2(La, Lb)", "특징 2개만 남겼을 때 무엇을 남기느냐의 비교")]),
]

PANEL_DUMP = r'''
import numpy as _n
_sel = _n.arange(0, len(Xb), 3)
_EV = (V[:, :8].T * 1).round(3).tolist()
def _pts(A, B_):
    return [[round(float(a), 2), round(float(b), 2), int(c)] for (a, b), c in zip(A[_sel] if len(A) > 500 else A, yb[_sel] if len(A) > 500 else yb)]
_maps = {}
for _nm, _A in [("rand", Yb), ("pca", Pb), ("lda", Lb), ("tsne", T2[ntr:]), ("iso", iso.transform(Xb))]:
    _A = _n.asarray(_A); _lo = _A.min(0); _hi = _A.max(0)
    _maps[_nm] = [[round(float((a - _lo[0]) / (_hi[0] - _lo[0])), 3), round(float((b - _lo[1]) / (_hi[1] - _lo[1])), 3), int(c)] for (a, b), c in zip(_A[_sel], yb[_sel])]
_acc = dict(rand=round(float(knn2(Ya, Yb)), 3), pca=round(float(knn2(Pa, Pb)), 3), lda=round(float(knn2(La, Lb)), 3),
            mds=round(float(knn2(M2[:ntr], M2[ntr:])), 3), tsne=round(float(knn2(T2[:ntr], T2[ntr:])), 3), iso=round(float(knn2(iso.transform(Xa), iso.transform(Xb))), 3),
            full=round(float(KNeighborsClassifier(5).fit(Xa, ya).score(Xb, yb)), 3), lda9=round(float(knn2(Xa @ U[:, :9], Xb @ U[:, :9])), 3),
            base=round(float(_n.bincount(yb).max() / len(yb)), 3))
_rec = {str(m): (mu + (Xb[0] - mu) @ V[:, :m] @ V[:, :m].T).clip(0, 16).round(1).tolist() for m in [1, 2, 5, 10, 21, 40, 64]}
_OUT.write_text(_js.dumps(dict(ratio=ratio.round(4).tolist(), lam=lam[:20].round(2).tolist(), m90=m90, ev=_EV, mu=mu.round(2).tolist(), x0=Xb[0].tolist(), y0=int(yb[0]), rec=_rec,
    maps=_maps, acc=_acc, Pa=[[round(float(a), 2), round(float(b), 2), int(c)] for (a, b), c in zip(Pa[::3], ya[::3])], V2=V[:, :2].round(4).tolist(),
    V30=V[:, :30].round(3).tolist(), xs="".join("0123456789abcdefg"[int(v)] for v in Xb[_sel].ravel()), ys=yb[_sel].tolist()), ensure_ascii=False))
'''
