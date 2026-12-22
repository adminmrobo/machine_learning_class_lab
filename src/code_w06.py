# -*- coding: utf-8 -*-
TITLE = "6주 — 여럿이 모이면 더 잘 판단할까: 앙상블(배깅·보팅·부스팅)"
NB_NAME = "w06_ensemble_bagging_boosting"
"""6주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("why", "왜 여럿인가 — 다수결이 맞을 확률", '''import numpy as np
from math import comb

def vote_ok(p, L):                                               # L명이 각각 확률 p로 맞힐 때, 과반이 맞을 확률
    return sum(comb(L, k) * p ** k * (1 - p) ** (L - k) for k in range(L // 2 + 1, L + 1))
for L in [1, 5, 11, 21, 51]:
    print(f"정확도 0.6인 판단자 {L:2d}명(서로 독립) → 다수결 정확도 {vote_ok(0.6, L):.3f}")
print("정확도 0.45인 판단자 21명 → 다수결", round(vote_ok(0.45, 21), 3), "(혼자보다 나빠짐)")

rng = np.random.default_rng(0)                                   # 서로 닮은(상관된) 판단자라면?
for rho in [0.0, 0.3, 0.6, 1.0]:
    shared = rng.random(20000) < 0.6                             # 모두가 보는 같은 단서
    own = rng.random((21, 20000)) < 0.6                          # 각자 보는 단서
    copy = rng.random((21, 20000)) < rho                         # 확률 ρ로 같은 단서를 그대로 따름
    right = np.where(copy, shared, own)
    print(f"닮은 정도 ρ = {rho:.1f}: 21명 다수결 정확도 {(right.sum(0) > 10).mean():.3f}")''',
 [("P(다수결 정답) = Σ_{k > L/2} C(L, k) pᵏ (1 − p)^(L − k)", "comb(L, k) * p ** k * (1 - p) ** (L - k)", "과반이 맞힐 확률 — 이항분포"),
  ("p > 0.5이고 서로 독립이면 L → ∞에서 → 1", "vote_ok(0.6, L)", "판단자가 많을수록 다수결이 좋아짐"),
  ("서로 닮을수록(ρ ↑) 효과 ↓", "np.where(copy, shared, own)", "같은 실수를 같이 하면 모여도 소용없음")]),

("bagging", "배깅 — 붓스트랩으로 여러 벌 배우고 평균한다", '''from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
digits = load_digits()
Xa, Xb, ya, yb = train_test_split(digits.data, digits.target, test_size=0.3, random_state=42, stratify=digits.target)
N = len(Xa)
idx = rng.integers(0, N, N)                                      # 붓스트랩: N장에서 N번 '복원' 추출
print(f"붓스트랩 표본 하나에 들어간 서로 다른 사진: {len(np.unique(idx)) / N:.3f}  (이론 1 − 1/e = {1 - np.exp(-1):.3f})")

def deep_rule():                                                 # 끝까지 질문을 이어 가는 규칙(7주에 만드는 법을 배움) — 흔들리기 쉬운 판단자
    return DecisionTreeClassifier(random_state=0)
print("판단자 하나(전체 학습 사진)      시험 정확도:", round(deep_rule().fit(Xa, ya).score(Xb, yb), 3))
votes = np.zeros((len(Xb), 10)); bag_acc = {}; preds = []
for t in range(1, 101):
    i = rng.integers(0, N, N)                                    # t번째 붓스트랩 표본
    p = deep_rule().fit(Xa[i], ya[i]).predict(Xb); preds.append(p)
    votes[np.arange(len(Xb)), p] += 1                            # 다수결 표 모으기
    if t in [1, 2, 5, 10, 25, 50, 100]:
        bag_acc[t] = (votes.argmax(1) == yb).mean()
        print(f"배깅 판단자 {t:3d}개 다수결     시험 정확도: {bag_acc[t]:.3f}")
P = np.array(preds)
print(f"판단자 둘이 서로 다르게 판정한 비율(평균): {np.mean([(P[i] != P[i + 1]).mean() for i in range(99)]):.3f}")''',
 [("붓스트랩: N개에서 N번 복원 추출", "rng.integers(0, N, N)", "같은 사진이 여러 번, 어떤 사진은 빠짐"),
  ("서로 다른 비율 → 1 − (1 − 1/N)ᴺ ≈ 1 − 1/e = 0.632", "len(np.unique(idx)) / N", "표본마다 약 63%만 들어감 — 그래서 판단자가 서로 달라짐"),
  ("배깅: ŷ = 다수결{h₁(x), …, h_T(x)}", "votes.argmax(1)", "흔들리는 판단자들의 표를 모아 흔들림(분산)을 줄임")]),

("voting", "보팅 — 서로 다른 판단자 셋의 투표", '''from sklearn.naive_bayes import GaussianNB
from sklearn.decomposition import PCA
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import VotingClassifier
members = [("가우스 베이즈(2주)", GaussianNB()),
           ("PCA 4 → 5-NN(2·5주)", make_pipeline(PCA(4, random_state=0), KNeighborsClassifier(5))),
           ("PCA 6 → 로지스틱(3·5주)", make_pipeline(PCA(6, random_state=0), LogisticRegression(max_iter=5000)))]
acc_m = {}
for name, m in members:
    acc_m[name] = m.fit(Xa, ya).score(Xb, yb); print(f"{name:20s} 혼자: {acc_m[name]:.3f}")
Pm = np.array([m.predict(Xb) for _, m in members])
print("셋 모두 틀린 사진 비율:", round((Pm != yb).all(0).mean(), 3), "| 하나라도 맞힌 비율:", round((Pm == yb).any(0).mean(), 3))
hard = VotingClassifier(members, voting="hard").fit(Xa, ya).score(Xb, yb)      # 표 세기
soft = VotingClassifier(members, voting="soft").fit(Xa, ya).score(Xb, yb)      # 확률 평균
w = [acc_m[n] for n, _ in members]                                              # 혼자 정확도로 가중치
wsoft = VotingClassifier(members, voting="soft", weights=w).fit(Xa, ya).score(Xb, yb)
print(f"다수결(하드) {hard:.3f} | 확률 평균(소프트) {soft:.3f} | 가중 소프트 {wsoft:.3f}")''',
 [("하드: ŷ = argmax_c Σⱼ 1[hⱼ(x) = c]", 'voting="hard"', "각자 한 표 — 가장 많이 나온 답"),
  ("소프트: ŷ = argmax_c Σⱼ Pⱼ(c | x) / L", 'voting="soft"', "각자의 확률을 평균 — 자신 있는 판단자가 더 크게"),
  ("가중: ŷ = argmax_c Σⱼ wⱼ Pⱼ(c | x)", "weights=w", "잘하는 판단자에게 더 큰 무게")]),

("boost2d", "부스팅의 생각 — 틀린 것에 무게를 더해 다음 판단자에게", '''m38 = np.isin(digits.target, [3, 8])                             # 3과 8 — 헷갈리기 쉬운 두 숫자
X38, y38 = digits.data[m38], np.where(digits.target[m38] == 3, 1, -1)   # 3 → +1, 8 → −1
A38, B38, ya38, yb38 = train_test_split(X38, y38, test_size=0.3, random_state=42, stratify=y38)
pca = PCA(2, random_state=0).fit(A38)                            # 눈으로 보려고 2차원으로(5주)
Z2a, Z2b = pca.transform(A38), pca.transform(B38)

def best_stump(X, y, w):                                         # 질문 하나 규칙(그루터기): "j번째 값이 θ보다 큰가?"
    best = (1e9, 0, 0, 1)
    for j in range(X.shape[1]):
        for th in np.unique(X[:, j]):
            for s in (1, -1):
                h = np.where(X[:, j] > th, s, -s)
                e = w[h != y].sum()                              # 가중 오류
                if e < best[0]: best = (e, j, th, s)
    return best

def adaboost(X, y, T, keep=()):
    w = np.full(len(y), 1 / len(y)); model = []; snap = {}
    for t in range(1, T + 1):
        e, j, th, s = best_stump(X, y, w)
        e = max(e, 1e-10); a = 0.5 * np.log((1 - e) / e)          # 판단자의 발언권 α
        h = np.where(X[:, j] > th, s, -s)
        w = w * np.exp(-a * y * h); w /= w.sum()                  # 틀린 것은 키우고, 맞힌 것은 줄이고
        model.append((a, j, th, s, e))
        if t in keep: snap[t] = w.copy()
    return model, snap

def predict(model, X, T=None):
    F = sum(a * np.where(X[:, j] > th, s, -s) for a, j, th, s, _ in model[:T])
    return np.sign(F)
M2, W2 = adaboost(Z2a, ya38, 30, keep=(1, 2, 3, 5, 10, 30))
for t in [1, 2, 3, 5, 10, 30]:
    print(f"2차원 부스팅 {t:2d}번째까지: 학습 {(predict(M2, Z2a, t) == ya38).mean():.3f} 시험 {(predict(M2, Z2b, t) == yb38).mean():.3f}"
          f"  무게 상위 10장의 몫 {np.sort(W2[t])[-10:].sum():.2f}")''',
 [("그루터기: h(x) = s · sign(x_j − θ)", "np.where(X[:, j] > th, s, -s)", "질문 하나로 +1(3) 또는 −1(8)"),
  ("가중 오류 ε = Σ_{h(xᵢ) ≠ yᵢ} wᵢ", "e = w[h != y].sum()", "무게가 큰 사진을 틀리면 더 크게 벌점"),
  ("wᵢ ← wᵢ · exp(−α yᵢ h(xᵢ)), 합이 1이 되게", "w = w * np.exp(-a * y * h); w /= w.sum()", "틀린 사진(yh = −1)은 e^α배, 맞힌 사진은 e^(−α)배")]),

("adaboost", "AdaBoost의 식 — 오류 ε에서 발언권 α로", '''M64, _ = adaboost(A38, ya38, 200)                                  # 픽셀 64개 그대로, 그루터기 200개
for t in [1, 2, 3]:
    a, j, th, s, e = M64[t - 1]
    print(f"{t}번째 판단자: 픽셀 {j:2d}(행 {j // 8}, 열 {j % 8}) > {th:4.1f} 이면 {'3' if s > 0 else '8'} | ε = {e:.3f}, α = ½ln((1−ε)/ε) = {a:.3f}")
eps = np.array([m[4] for m in M64])
bound = np.cumprod(2 * np.sqrt(eps * (1 - eps)))                 # 학습 오류의 위쪽 한계
ada_acc = {}
for t in [1, 5, 20, 50, 200]:
    tr = (predict(M64, A38, t) != ya38).mean(); ada_acc[t] = (predict(M64, B38, t) == yb38).mean()
    print(f"그루터기 {t:3d}개: 학습 오류 {tr:.3f} ≤ 한계 {bound[t - 1]:.3f} | 시험 정확도 {ada_acc[t]:.3f}")
from sklearn.ensemble import AdaBoostClassifier
sk = AdaBoostClassifier(DecisionTreeClassifier(max_depth=1), n_estimators=50, random_state=0).fit(A38, ya38)
print("scikit-learn AdaBoost 50개 시험:", round(sk.score(B38, yb38), 3), "| 직접 구현 50개:", round(ada_acc[50], 3))''',
 [("α = ½ ln((1 − ε) / ε)", "a = 0.5 * np.log((1 - e) / e)", "오류가 작을수록 발언권이 큼, ε = 0.5면 0"),
  ("H(x) = sign(Σₜ αₜ hₜ(x))", "np.sign(F)", "발언권으로 가중한 투표"),
  ("학습 오류 ≤ Πₜ 2√(εₜ(1 − εₜ))", "np.cumprod(2 * np.sqrt(eps * (1 - eps)))", "εₜ < 0.5인 판단자를 더할 때마다 한계가 줄어듦")]),

("compare", "배깅 대 부스팅 — 무엇을 줄이나, 무엇에 약한가", '''from sklearn.ensemble import BaggingClassifier, StackingClassifier
stump = DecisionTreeClassifier(max_depth=1)
print("그루터기 하나          시험:", round((predict(M64, B38, 1) == yb38).mean(), 3))
print("그루터기 50개 배깅     시험:", round(BaggingClassifier(stump, n_estimators=50, random_state=0).fit(A38, ya38).score(B38, yb38), 3))
print("그루터기 50개 부스팅   시험:", round(ada_acc[50], 3))
print("깊은 규칙 하나         시험:", round(deep_rule().fit(A38, ya38).score(B38, yb38), 3))
print("깊은 규칙 50개 배깅    시험:", round(BaggingClassifier(deep_rule(), n_estimators=50, random_state=0).fit(A38, ya38).score(B38, yb38), 3))
flip = rng.random(len(ya38)) < 0.15                              # 학습 사진 15%의 정답을 일부러 뒤집으면(잘못 적힌 정답)
yn = np.where(flip, -ya38, ya38)
Mn, Wn = adaboost(A38, yn, 50, keep=(50,))
print(f"정답 15% 오염 → 부스팅 50개 시험 {(predict(Mn, B38) == yb38).mean():.3f}, 배깅 50개 시험 {BaggingClassifier(deep_rule(), n_estimators=50, random_state=0).fit(A38, yn).score(B38, yb38):.3f}")
print(f"  오염된 사진이 받은 무게의 몫: {Wn[50][flip].sum():.2f} (사진 수로는 {flip.mean():.2f})")
stack = StackingClassifier(members, final_estimator=LogisticRegression(max_iter=5000)).fit(Xa, ya)   # 판단자의 답을 입력으로 받는 판단자
print("(숫자 10개) 스태킹 시험:", round(stack.score(Xb, yb), 3), "| 소프트 보팅:", round(soft, 3))''',
 [("배깅: 서로 독립적으로 병렬 학습 → 분산 ↓", "BaggingClassifier(deep_rule()", "흔들리는(복잡한) 판단자에 효과"),
  ("부스팅: 앞 판단자의 실수에 맞춰 순차 학습 → 편향 ↓", "adaboost(A38, ya38, 200)", "약한(단순한) 판단자에 효과"),
  ("스태킹: ŷ = g(h₁(x), …, h_L(x))", "StackingClassifier(members, final_estimator=", "결합 규칙 g까지 데이터로 배움")]),

("duel", "담판 — 같은 그루터기 50개, 배깅 대 부스팅", '''print("기준선(더 흔한 숫자)        :", round(max((yb38 == 1).mean(), (yb38 == -1).mean()), 3))
print("(참고) 그루터기 하나          :", round((predict(M64, B38, 1) == yb38).mean(), 3))
print("초파리: 그루터기 50개 배깅    :", round(BaggingClassifier(stump, n_estimators=50, random_state=0).fit(A38, ya38).score(B38, yb38), 3))
print("주판봇: 그루터기 50개 부스팅  :", round(ada_acc[50], 3))
print("(참고) 정답 15% 오염 때 부스팅:", round((predict(Mn, B38) == yb38).mean(), 3))''',
 [("같은 판단자 50개, 같은 시험 사진 108장", "n_estimators=50|ada_acc[50]", "모으는 방식만 다름 — 독립 다수결 대 실수 따라가기")]),
]

PANEL_DUMP = r'''
import numpy as _n
_lo, _hi = Z2a.min(0), Z2a.max(0)
_nz = lambda Z: ((Z - _lo) / (_hi - _lo)).round(3)
_G = 24; _gx = _n.linspace(_lo[0], _hi[0], _G); _gy = _n.linspace(_lo[1], _hi[1], _G)
_grid = _n.array([[x, y] for y in _gy[::-1] for x in _gx])
_b2 = {}
for _t in [1, 2, 3, 5, 10, 30]:
    _b2[str(_t)] = dict(g="".join("1" if v > 0 else "0" for v in predict(M2, _grid, _t)), w=(W2[_t] * len(ya38)).round(2).tolist(),
        tr=round(float((predict(M2, Z2a, _t) == ya38).mean()), 3), te=round(float((predict(M2, Z2b, _t) == yb38).mean()), 3))
_imp = _n.zeros(64)
for a, j, th, s, e in M64: _imp[j] += a
_tecurve = [round(float((predict(M64, B38, t) == yb38).mean()), 3) for t in range(1, 201)]
_trcurve = [round(float((predict(M64, A38, t) != ya38).mean()), 3) for t in range(1, 201)]
_OUT.write_text(_js.dumps(dict(
    bag=bag_acc, bag1=round(float(deep_rule().fit(Xa, ya).score(Xb, yb)), 3),
    vote=dict(m=[round(float(v), 3) for v in acc_m.values()], names=list(acc_m.keys()), hard=round(float(hard), 3), soft=round(float(soft), 3), wsoft=round(float(wsoft), 3),
              allw=round(float((Pm != yb).all(0).mean()), 3), oracle=round(float((Pm == yb).any(0).mean()), 3), P=Pm[:, ::3].tolist(), y=yb[::3].tolist()),
    pts=_nz(Z2a).tolist(), lab=[int(v) for v in ya38], b2=_b2,
    eps=[round(float(m[4]), 4) for m in M64], alpha=[round(float(m[0]), 3) for m in M64], pix=[int(m[1]) for m in M64[:20]],
    bound=bound.round(4).tolist(), te=_tecurve, tr=_trcurve, imp=_imp.round(3).tolist(), ada=ada_acc,
    x3=A38[ya38 == 1].mean(0).round(1).tolist(), x8=A38[ya38 == -1].mean(0).round(1).tolist()), ensure_ascii=False, default=float))
'''
