# -*- coding: utf-8 -*-
TITLE = "4주 — 정답 없이 비슷한 것끼리 묶는다: 군집화(K-평균과 계층적 군집화)"
NB_NAME = "w04_clustering_kmeans_hierarchy"
"""4주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("concept", "정답을 가리고 몸 모양만 본다 — 군집화의 입력", f'''import numpy as np
import pandas as pd

fish = pd.read_csv("{URL}")
F = np.c_[fish["height_cm"] / fish["length2_cm"], fish["width_cm"] / fish["length2_cm"]]   # 몸높이 비율, 몸너비 비율
species = fish["species"].to_numpy()                       # 정답 — 군집화에는 쓰지 않고, 끝나고 맞춰 보기만 함
mu, sd = F.mean(0), F.std(0)
Z = (F - mu) / sd                                          # 표준화
print("입력: 물고기", Z.shape[0], "마리 × 특징", Z.shape[1], "개 (정답 없음)")
print("몸높이 비율 범위:", F[:, 0].min().round(3), "~", F[:, 0].max().round(3))
print("몸너비 비율 범위:", F[:, 1].min().round(3), "~", F[:, 1].max().round(3))''',
 [("입력: X = {x₁, …, x_N} (정답 y 없음)", "species = |# 정답 — 군집화에는 쓰지 않고", "분류와 달리 학습에 정답을 쓰지 않음"),
  ("특징: (높이/길이, 너비/길이)", "F = np.c_[", "크기가 아니라 몸 모양으로 묶기")]),

("kmeans", "K-평균 — 대표 벡터를 옮기며 묶는다", '''def kmeans(Z, K, seed=0, iters=100):
    rng = np.random.default_rng(seed)
    m = Z[rng.choice(len(Z), K, replace=False)]            # ① 시작: 데이터 K개를 대표 벡터로
    history = []
    for t in range(iters):
        d = ((Z[:, None, :] - m[None]) ** 2).sum(2)        # 모든 데이터와 대표 벡터 사이 거리²
        lab = d.argmin(1)                                  # ② 묶기: 가장 가까운 대표의 군집으로
        J = d[np.arange(len(Z)), lab].sum()                # 목적함수 J = Σ ‖x − m_k‖²
        history.append(J)
        new = np.array([Z[lab == k].mean(0) if (lab == k).any() else m[k] for k in range(K)])  # ③ 대표 = 군집 평균
        if np.allclose(new, m): break                      # ④ 바뀌지 않으면 멈춤
        m = new
    return lab, m, history

lab, m, hist = kmeans(Z, 3, seed=0)
print("반복마다 J:", [round(float(j), 2) for j in hist])
print("대표 벡터(원래 단위 — 몸높이 비율, 몸너비 비율):")
print((m * sd + mu).round(3))
print(pd.crosstab(lab, species))
from sklearn.metrics import adjusted_rand_score
print("정답과 얼마나 맞나(조정 랜드 지수, 1이 완벽):", round(adjusted_rand_score(species, lab), 3))''',
 [("① 대표 벡터 m₁, …, m_K 초기화", "m = Z[rng.choice", "데이터 K개를 무작위로 골라 시작"),
  ("② 묶기: c(x) = argmin_k ‖x − m_k‖²", "lab = d.argmin(1)", "가장 가까운 대표의 군집으로"),
  ("③ 대표 수정: m_k = (1/N_k) Σ_{x ∈ C_k} x", "Z[lab == k].mean(0)", "군집의 평균으로 옮김"),
  ("J = Σ_k Σ_{x ∈ C_k} ‖x − m_k‖²", "J = d[np.arange(len(Z)), lab].sum()", "반복마다 줄어드는 목적함수")]),

("init", "시작점에 따라 — 초기값 의존성", '''res = []
for s in range(10):                                            # K = 4로 시작점만 바꿔 열 번
    l_, m_, h_ = kmeans(Z, 4, seed=s)
    res.append((round(h_[-1], 2), len(h_), round(adjusted_rand_score(species, l_), 3)))
for s, r in enumerate(res):
    print(f"시작 {s}: 마지막 J {r[0]:7.2f}  반복 {r[1]:2d}번  정답 일치 {r[2]}")
from sklearn.cluster import KMeans
km = KMeans(4, n_init=10, random_state=0).fit(Z)              # 시작점 10번 중 J가 가장 작은 것
print("scikit-learn(K = 4, 10번 시작, k-means++) J:", round(km.inertia_, 2), " 정답 일치:", round(adjusted_rand_score(species, km.labels_), 3))''',
 [("시작점이 다르면 다른 지역 최솟값", "for s in range(10)|kmeans(Z, 3, seed=s)", "J가 더 큰 곳에서 멈출 수 있음"),
  ("여러 번 시작해 J가 가장 작은 것", "n_init=10", "실무의 기본 처방")]),

("choosek", "K는 몇 개? — 팔꿈치와 실루엣", '''from sklearn.metrics import silhouette_score
Js, sil = {}, {}
for K in range(1, 9):
    best = min((kmeans(Z, K, seed=s) for s in range(10)), key=lambda r: r[2][-1])
    Js[K] = best[2][-1]
    if K > 1: sil[K] = silhouette_score(Z, best[0])
    print(f"K = {K}: J = {Js[K]:7.2f}" + (f"   실루엣 {sil[K]:.3f}" if K > 1 else ""))''',
 [("J(K)는 K가 늘면 늘 줄어든다", "Js[K] = best[2][-1]", "K = N이면 J = 0 — J만으로는 못 고름"),
  ("실루엣 s = (b − a) / max(a, b)", "silhouette_score", "a: 같은 군집 평균 거리, b: 가장 가까운 다른 군집 평균 거리")]),

("hier", "계층적 군집화 — 가장 가까운 두 군집을 합쳐 나간다", '''def agglomerative(Z, link="ward"):
    clusters = {i: [i] for i in range(len(Z))}             # ① 데이터 하나가 군집 하나
    merges = []
    D = np.sqrt(((Z[:, None] - Z[None]) ** 2).sum(2))
    def dist(A, B):                                         # 군집 사이 거리
        if link == "single":   return D[np.ix_(A, B)].min()           # 최단 연결
        if link == "complete": return D[np.ix_(A, B)].max()           # 최장 연결
        if link == "average":  return D[np.ix_(A, B)].mean()          # 평균 연결
        a, b = Z[A].mean(0), Z[B].mean(0)
        if link == "centroid": return np.linalg.norm(a - b)           # 중심 연결
        return np.sqrt(2 * len(A) * len(B) / (len(A) + len(B))) * np.linalg.norm(a - b)  # Ward
    while len(clusters) > 1:
        keys = list(clusters)
        best = min(((dist(clusters[p], clusters[q]), p, q) for i, p in enumerate(keys) for q in keys[i + 1:]))
        d_, p, q = best                                     # ② 가장 가까운 두 군집
        clusters[p] = clusters[p] + clusters.pop(q)         # ③ 합치기
        merges.append((round(float(d_), 4), len(clusters[p])))
    return merges

def cut(Z, link, K):                                        # K개가 남았을 때 멈춘 결과
    from scipy.cluster.hierarchy import linkage, fcluster
    return fcluster(linkage(Z, method=link), K, criterion="maxclust")

mw = agglomerative(Z, "ward")
print("Ward — 마지막 6번의 합치기 거리:", [m_[0] for m_ in mw[-6:]])
from scipy.cluster.hierarchy import linkage
print("scipy와 비교(마지막 6번):", linkage(Z, "ward")[-6:, 2].round(4).tolist())''',
 [("① N개의 군집 C₁, …, C_N", "clusters = {i: [i]", "처음엔 물고기 한 마리가 군집 하나"),
  ("② 가장 가까운 두 군집 찾기", "best = min(|d_, p, q = best", "모든 군집 쌍의 거리 중 최소"),
  ("최단 d = min ‖a − b‖ / 최장 max / 평균 mean", "if link == \"single\"|if link == \"complete\"|if link == \"average\"", "군집 사이 거리를 재는 방식"),
  ("Ward: 합쳤을 때 J가 늘어나는 양", "np.sqrt(2 * len(A) * len(B)", "J를 가장 조금 늘리는 쌍부터")]),

("dendro", "덴드로그램에서 군집 수 정하기, 연결 방식 비교", '''gaps = np.diff([m_[0] for m_ in mw])                         # 합치기 거리의 증가량
K_star = len(Z) - (np.argmax(gaps[-10:]) + len(gaps) - 10 + 1)   # 가장 크게 뛴 곳 직전에서 자르기
print("Ward 덴드로그램이 고른 K =", K_star)
for link in ["single", "complete", "average", "centroid", "ward"]:
    lb = cut(Z, link, 3)
    sizes = sorted(np.bincount(lb)[1:].tolist(), reverse=True)
    print(f"{link:8s} K = 3 군집 크기 {sizes}  정답 일치 {adjusted_rand_score(species, lb):.3f}")''',
 [("합치기 거리가 크게 뛰는 곳에서 자른다", "gaps = np.diff|np.argmax(gaps", "멀리 떨어진 군집을 억지로 합치기 직전"),
  ("연결 방식에 따라 군집 모양이 달라진다", "for link in", "최단 연결은 길게 이어 붙이는 경향")]),

("duel", "담판 — K-평균 대 최단 연결 계층 군집", '''from collections import Counter
km_lab = KMeans(3, n_init=10, random_state=0).fit(Z).labels_
sg_lab = cut(Z, "single", 3)
print("초파리: K-평균(K = 3, 10번 시작)    정답 일치", round(adjusted_rand_score(species, km_lab), 3), " 군집 크기", sorted(Counter(km_lab).values(), reverse=True))
print("주판봇: 최단 연결 계층(K = 3)       정답 일치", round(adjusted_rand_score(species, sg_lab), 3), " 군집 크기", sorted(Counter(sg_lab).values(), reverse=True))
print("(참고) Ward 계층(K = 3)            정답 일치", round(adjusted_rand_score(species, cut(Z, "ward", 3)), 3))''',
 [("같은 특징, 같은 K = 3으로 비교", "km_lab = |sg_lab = ", "정답은 끝에 맞춰 보기만"),
  ("조정 랜드 지수(ARI)", "adjusted_rand_score", "우연히 맞는 정도를 뺀 일치도: 0 = 무작위, 1 = 완벽")]),

("segment", "응용 — 그림의 색을 K개로 묶어 영역 나누기", '''H_, W_ = 48, 72
yy, xx = np.mgrid[0:H_, 0:W_]
img = np.zeros((H_, W_, 3))
img[:] = [0.55, 0.75, 0.92]                                          # 하늘
img[yy > 30] = [0.55, 0.38, 0.22]                                    # 좌판(나무)
for cx, cy, col in [(18, 34, [0.95, 0.55, 0.2]), (40, 36, [0.92, 0.92, 0.9]), (58, 33, [0.95, 0.55, 0.2])]:
    img[((xx - cx) / 9) ** 2 + ((yy - cy) / 3.5) ** 2 < 1] = col        # 물고기 세 마리
img = np.clip(img + np.random.default_rng(1).normal(0, 0.06, img.shape), 0, 1)   # 잡음
pix = img.reshape(-1, 3)
runs = [kmeans(pix, 4, seed=s) for s in range(10)]              # 시작점 열 번
print("시작점별 마지막 J:", [round(float(r[2][-1]), 1) for r in runs])
seg_lab, seg_m, seg_h = min(runs, key=lambda r: r[2][-1])       # J가 가장 작은 것
print("픽셀", len(pix), "개를 색 4개로 — 대표 색(RGB):")
print(seg_m.round(2))
print("군집별 픽셀 수:", np.bincount(seg_lab).tolist())''',
 [("픽셀 하나 = (R, G, B) 벡터", "pix = img.reshape(-1, 3)", "그림을 3차원 점 3,456개로"),
  ("K-평균으로 색 K개 → 영역 분할", "kmeans(pix, 4|min(runs", "비슷한 색끼리 묶으면 영역이 나뉨 — 시작점 열 번 중 J 최소")]),
]

PANEL_DUMP = r'''
import numpy as _n
from sklearn.cluster import KMeans as _KM
_steps = []
_rng = _n.random.default_rng(0); _m = Z[_rng.choice(len(Z), 3, replace=False)]
for _t in range(12):
    _d = ((Z[:, None, :] - _m[None]) ** 2).sum(2); _l = _d.argmin(1)
    _steps.append(dict(m=_m.round(3).tolist(), lab=_l.tolist(), J=round(float(_d[_n.arange(len(Z)), _l].sum()), 2)))
    _new = _n.array([Z[_l == k].mean(0) for k in range(3)])
    if _n.allclose(_new, _m): break
    _m = _new
_sp = sorted(set(species)); _spi = [_sp.index(s) for s in species]
_seg = dict(H=H_, W=W_, img=(img * 255).astype(int).reshape(-1, 3).tolist(), lab=seg_lab.tolist(), m=(seg_m * 255).astype(int).tolist())
_links = {}
for _lk in ["single", "complete", "average", "centroid", "ward"]:
    _links[_lk] = dict(lab=cut(Z, _lk, 3).tolist(), ari=round(float(adjusted_rand_score(species, cut(Z, _lk, 3))), 3))
_OUT.write_text(_js.dumps(dict(Z=Z.round(3).tolist(), sp=_sp, spi=_spi, steps=_steps, mu=mu.tolist(), sd=sd.tolist(),
    init=[list(r) for r in res], km=dict(J=round(float(km.inertia_), 2), ari=round(float(adjusted_rand_score(species, km.labels_)), 3), lab=km.labels_.tolist()),
    J={str(k): round(float(v), 2) for k, v in Js.items()}, sil={str(k): round(float(v), 3) for k, v in sil.items()},
    ward_last=[m_[0] for m_ in mw[-12:]], kstar=int(K_star), links=_links, seg=_seg,
    duel=dict(km=round(float(adjusted_rand_score(species, km_lab)), 3), sg=round(float(adjusted_rand_score(species, sg_lab)), 3), ward=round(float(adjusted_rand_score(species, cut(Z, "ward", 3))), 3),
              kms=sorted(Counter(km_lab).values(), reverse=True), sgs=sorted(Counter(sg_lab).values(), reverse=True))), ensure_ascii=False))
'''
