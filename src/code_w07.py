# -*- coding: utf-8 -*-
TITLE = "7주 — 질문을 이어 판단한다: 결정 트리와 랜덤 포레스트"
NB_NAME = "w07_tree_random_forest"
"""7주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("tree3", "질문 세 번으로 물고기 종 가리기 — 결정 트리의 모양", f'''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

fish = pd.read_csv("{URL}")
fish = fish[fish["weight_g"] > 0].copy()                          # 무게 0g으로 적힌 1마리는 뺌
fish["r"] = fish["height_cm"] / fish["length2_cm"]                # 몸높이 비율(1주)
fish["wr"] = fish["width_cm"] / fish["length2_cm"]                # 몸너비 비율(4주)
F = ["length2_cm", "height_cm", "width_cm", "r", "wr"]
X, y = fish[F].to_numpy(), fish["species"].to_numpy()
Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
t3 = DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xa, ya)   # 질문을 최대 세 번까지
print(export_text(t3, feature_names=F, decimals=3))
print("잎(최종 판정) 수:", t3.get_n_leaves(), "| 학습", round(t3.score(Xa, ya), 3), "| 시험", round(t3.score(Xb, yb), 3))
print("시험 물고기 첫 마리:", Xb[0].round(3), "→ 판정", t3.predict(Xb[:1])[0], "/ 정답", yb[0])''',
 [("뿌리 마디: 첫 질문", "export_text(t3", "모든 물고기가 처음 받는 질문"),
  ("내부 마디: 다음 질문", "max_depth=3", "앞 답에 따라 다른 질문 — 최대 세 번"),
  ("잎 마디: 최종 판정", "t3.get_n_leaves()", "더 묻지 않고 종을 정함")]),

("impurity", "불순도 — 한 무리가 얼마나 섞였나", '''def entropy(c):
    p = np.asarray(c, float) / sum(c); p = p[p > 0]
    return abs(float(-(p * np.log2(p)).sum()))                         # 엔트로피 −Σ p log₂ p
def gini(c):
    p = np.asarray(c, float) / sum(c); return float(1 - (p ** 2).sum())    # 지니 1 − Σ p²
def miscls(c):
    return 1 - max(c) / sum(c)                                    # 오분류율 1 − max p
for c in [[10, 0], [8, 2], [5, 5], [4, 3, 3]]:
    print(f"무리 {str(c):11s}: 엔트로피 {entropy(c):.3f}  지니 {gini(c):.3f}  오분류율 {miscls(c):.3f}")
root = pd.Series(ya).value_counts()
print("학습 물고기 전체(뿌리):", {k: int(v) for k, v in root.items()})
print(f"뿌리의 엔트로피 {entropy(root.values):.3f} (7종이 고르게면 log₂7 = {np.log2(7):.3f}), 지니 {gini(root.values):.3f}")''',
 [("엔트로피 H = −Σ pₖ log₂ pₖ", "-(p * np.log2(p)).sum()", "한 종뿐이면 0, 고르게 섞일수록 큼"),
  ("지니 G = 1 − Σ pₖ²", "1 - (p ** 2).sum()", "아무 둘을 뽑았을 때 종이 다를 확률"),
  ("오분류율 = 1 − max pₖ", "1 - max(c) / sum(c)", "가장 많은 종으로 몽땅 판정할 때 틀리는 비율")]),

("split", "정보 이득 — 어떤 질문을 먼저 할까", '''def best_split(X, y, crit=entropy):
    parent = crit(pd.Series(y).value_counts().values); best = (-1, None, None); curves = {}
    for j in range(X.shape[1]):
        vals = np.unique(X[:, j]); ths = (vals[:-1] + vals[1:]) / 2              # 이웃한 값의 가운데를 기준값 후보로
        g = []
        for th in ths:
            L, R = y[X[:, j] <= th], y[X[:, j] > th]
            child = (len(L) * crit(pd.Series(L).value_counts().values) + len(R) * crit(pd.Series(R).value_counts().values)) / len(y)
            g.append(parent - child)                                              # 정보 이득 = 부모 − 자식의 가중 평균
        k = int(np.argmax(g)); curves[j] = (ths, np.array(g))
        if g[k] > best[0]: best = (g[k], j, ths[k])
    return best, curves
(gain, j, th), curves = best_split(Xa, ya)
for jj in range(len(F)):
    ths, g = curves[jj]; print(f"{F[jj]:10s} 가장 좋은 기준 {ths[g.argmax()]:7.3f} → 정보 이득 {g.max():.3f}")
print(f"→ 첫 질문: {F[j]} ≤ {th:.3f} ? (정보 이득 {gain:.3f})")
print("scikit-learn(엔트로피 기준)의 첫 질문:", F[DecisionTreeClassifier(criterion="entropy", max_depth=1).fit(Xa, ya).tree_.feature[0]])''',
 [("IG = H(부모) − Σ (Nᵢ / N) H(자식ᵢ)", "parent - child", "질문으로 나눈 뒤 덜 섞인 만큼"),
  ("기준값 후보 = 이웃한 두 값의 가운데", "(vals[:-1] + vals[1:]) / 2", "연속값은 정렬해 사이마다 시험"),
  ("가장 큰 IG의 (특징, 기준값)", "np.argmax(g)", "탐욕적으로 지금 가장 좋은 질문을 고름")]),

("prune", "끝까지 자라면 — 과적합과 가지치기", '''from sklearn.model_selection import cross_val_score, StratifiedKFold
for d in [1, 2, 3, 4, 5, None]:
    t = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xa, ya)
    print(f"최대 깊이 {str(d):4s}: 깊이 {t.get_depth()}, 잎 {t.get_n_leaves():2d}, 학습 {t.score(Xa, ya):.3f}, 시험 {t.score(Xb, yb):.3f}")
cvk = StratifiedKFold(5, shuffle=True, random_state=0)
cvs = {d: float(cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xa, ya, cv=cvk).mean()) for d in range(1, 9)}
d_best = max(cvs, key=cvs.get)
print("학습 데이터 5겹 교차검증:", {d: round(v, 3) for d, v in cvs.items()}, "→ 깊이", d_best)
path = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(Xa, ya)   # 비용-복잡도 가지치기: 잎 하나당 벌점 α
for a_ in [0.0, 0.01, 0.02, 0.05]:
    t = DecisionTreeClassifier(ccp_alpha=a_, random_state=0).fit(Xa, ya)
    print(f"  α = {a_:.2f}: 잎 {t.get_n_leaves():2d}, 시험 {t.score(Xb, yb):.3f}")''',
 [("깊이 ↑ → 학습 ↑, 시험은 어느 순간 멈추거나 ↓", "max_depth=d", "끝까지 자란 나무는 학습 물고기를 외움"),
  ("사전 가지치기: 깊이·잎 크기 제한", "cross_val_score(DecisionTreeClassifier(max_depth=d", "교차검증으로 깊이를 고름(4주)"),
  ("사후 가지치기: R_α(T) = R(T) + α|T|", "ccp_alpha=a_", "오류 + 잎 수 벌점이 가장 작은 가지만 남김")]),

("forest", "랜덤 포레스트 — 배깅 + 무작위 질문 후보", '''from sklearn.ensemble import RandomForestClassifier, BaggingClassifier
bag = BaggingClassifier(DecisionTreeClassifier(random_state=0), n_estimators=300, random_state=0).fit(Xa, ya)   # 6주 배깅(모든 특징을 후보로)
rf = RandomForestClassifier(n_estimators=300, max_features="sqrt", oob_score=True, random_state=0).fit(Xa, ya)   # 마디마다 √5 ≈ 2개 특징만 후보로
def mean_agree(models):
    P = np.array([m.predict(Xb) for m in models[:60]])
    return np.mean([(P[i] == P[j]).mean() for i in range(60) for j in range(i + 1, 60)])
print(f"나무끼리 같은 판정 비율: 배깅 {mean_agree(bag.estimators_):.3f}, 랜덤 포레스트 {mean_agree(rf.estimators_):.3f}")
print("시험 정확도: 나무 하나", round(DecisionTreeClassifier(random_state=0).fit(Xa, ya).score(Xb, yb), 3), "| 배깅", round(bag.score(Xb, yb), 3), "| 랜덤 포레스트", round(rf.score(Xb, yb), 3))
print("OOB(뽑히지 않은 물고기로 잰) 정확도:", round(rf.oob_score_, 3))
rf_curve = {}
for n in [1, 5, 10, 25, 50, 100, 300]:
    rf_curve[n] = RandomForestClassifier(n_estimators=n, random_state=0).fit(Xa, ya).score(Xb, yb)
print("나무 수별 시험:", {n: round(v, 3) for n, v in rf_curve.items()})
imp = {f_: round(float(v), 3) for f_, v in zip(F, rf.feature_importances_)}
print("특징 중요도(불순도 감소의 평균):", imp)''',
 [("랜덤 포레스트 = 붓스트랩 + 마디마다 특징 m개만 후보", 'max_features="sqrt"', "나무끼리 덜 닮게 — 6주 '서로 다름'"),
  ("m ≈ √(특징 수)", 'max_features="sqrt"', "특징 5개면 마디마다 2개만 보고 질문"),
  ("OOB 정확도", "rf.oob_score_", "각 나무가 안 본 물고기로 검증 — 따로 떼어 둔 데이터 없이"),
  ("특징 중요도 = Σ (그 특징으로 줄인 불순도)", "rf.feature_importances_", "어떤 측정값이 판단에 많이 쓰였나")]),

("regress", "회귀 나무 — 숫자를 맞히는 나무, 계단으로 맞힌다", '''from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
G = ["length2_cm", "height_cm", "width_cm"]
Wa, Wb, wa, wb = train_test_split(fish[G].to_numpy(), fish["weight_g"].to_numpy(), test_size=0.3, random_state=42)
rmse = lambda p: float(np.sqrt(((p - wb) ** 2).mean()))
for d in [1, 2, 3, 5, None]:
    print(f"회귀 나무 최대 깊이 {str(d):4s}: 시험 RMSE {rmse(DecisionTreeRegressor(max_depth=d, random_state=0).fit(Wa, wa).predict(Wb)):6.1f} g")
rfr = RandomForestRegressor(n_estimators=300, random_state=0).fit(Wa, wa)
v = Wa.prod(1); k = (v * wa).sum() / (v * v).sum()                # 1주 초파리의 부피 공식 k·L·H·W
print(f"랜덤 포레스트 회귀: {rmse(rfr.predict(Wb)):.1f} g | 1주 부피 공식 k·L·H·W: {rmse(k * Wb.prod(1)):.1f} g")
big = np.array([[60.0, 18.0, 9.0]])                               # 학습 범위를 넘는 큰 물고기
print("길이 60cm 물고기:", round(float(rfr.predict(big)[0])), "g (나무) vs", round(float(k * big.prod())), "g (부피 공식) | 학습 최대 무게", wa.max(), "g")''',
 [("잎의 예측값 = 그 잎에 든 학습 값의 평균", "DecisionTreeRegressor", "회귀 나무는 계단 모양 함수"),
  ("분할 기준: 분산(제곱 오차) 감소", "DecisionTreeRegressor(max_depth=d", "불순도 대신 잎 안의 흩어짐을 줄임"),
  ("학습 범위 밖은 가장 끝 잎의 평균", "rfr.predict(big)", "나무는 본 적 없는 크기를 넘어서 예측하지 못함")]),

("duel", "담판 — 가지친 나무 하나 대 랜덤 포레스트", '''from sklearn.model_selection import RepeatedStratifiedKFold
base = pd.Series(yb).value_counts().max() / len(yb)
fly_t = DecisionTreeClassifier(max_depth=d_best, random_state=0).fit(Xa, ya)
print("기준선(가장 흔한 종)                 :", round(base, 3))
print(f"초파리: 가지친 나무(깊이 {d_best}, 잎 {fly_t.get_n_leaves()}개)  :", round(fly_t.score(Xb, yb), 3))
print("주판봇: 랜덤 포레스트(나무 300그루)   :", round(rf.score(Xb, yb), 3))
rcv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=0)
s1 = cross_val_score(DecisionTreeClassifier(max_depth=d_best, random_state=0), X, y, cv=rcv)
s2 = cross_val_score(RandomForestClassifier(n_estimators=300, random_state=0), X, y, cv=rcv)
print(f"(참고) 5겹 × 10번 교차검증 평균: 나무 {s1.mean():.3f} ± {s1.std():.3f}, 숲 {s2.mean():.3f} ± {s2.std():.3f}")''',
 [("같은 학습 물고기 110마리, 같은 시험 물고기 48마리", "fly_t.score(Xb, yb)|rf.score(Xb, yb)", "질문 몇 줄 대 나무 300그루")]),
]

PANEL_DUMP = r'''
import numpy as _n
from sklearn.preprocessing import StandardScaler as _SS
_t = t3.tree_
_nodes = [dict(f=int(_t.feature[i]), th=round(float(_t.threshold[i]), 3), l=int(_t.children_left[i]), r=int(_t.children_right[i]),
               v=[int(round(x)) for x in (_t.value[i][0] * _t.n_node_samples[i])], n=int(_t.n_node_samples[i])) for i in range(_t.node_count)]
_cur = {F[jj]: [[round(float(a), 3), round(float(b), 4)] for a, b in zip(*curves[jj])] for jj in range(len(F))}
_cls = list(t3.classes_)
_lab = {c: i for i, c in enumerate(_cls)}
_sc = _SS().fit(Xa[:, 3:5]); _Za, _Zb = _sc.transform(Xa[:, 3:5]), _sc.transform(Xb[:, 3:5])
_lo, _hi = _Za.min(0) - .3, _Za.max(0) + .3
_G = 40; _gx = _n.linspace(_lo[0], _hi[0], _G); _gy = _n.linspace(_lo[1], _hi[1], _G)
_grid = _n.array([[x, yy] for yy in _gy for x in _gx])
_maps = {}
for _d in [1, 2, 3, 4, 6, 0]:
    _m = DecisionTreeClassifier(max_depth=_d or None, random_state=0).fit(_Za, ya)
    _maps[str(_d)] = dict(g="".join(str(_lab[c]) for c in _m.predict(_grid)), tr=round(float(_m.score(_Za, ya)), 3), te=round(float(_m.score(_Zb, yb)), 3), leaves=int(_m.get_n_leaves()))
_rfm = RandomForestClassifier(n_estimators=300, random_state=0).fit(_Za, ya)
_maps["rf"] = dict(g="".join(str(_lab[c]) for c in _rfm.predict(_grid)), tr=round(float(_rfm.score(_Za, ya)), 3), te=round(float(_rfm.score(_Zb, yb)), 3), leaves=0)
_nz = lambda Z: [[round(float((a - _lo[0]) / (_hi[0] - _lo[0])), 3), round(float((b - _lo[1]) / (_hi[1] - _lo[1])), 3)] for a, b in Z]
_xs = _n.linspace(Wa[:, 0].min() - 5, 70, 80)
_lw = _n.c_[_xs, _xs * _n.median(Wa[:, 1] / Wa[:, 0]), _xs * _n.median(Wa[:, 2] / Wa[:, 0])]
_steps = {str(d): DecisionTreeRegressor(max_depth=d, random_state=0).fit(Wa, wa).predict(_lw).round(0).tolist() for d in [1, 2, 3, 5]}
_OUT.write_text(_js.dumps(dict(F=F, cls=_cls, nodes=_nodes, Xb=Xb.round(3).tolist(), yb=[_lab[c] for c in yb], curves=_cur,
    maps=_maps, pa=[p + [_lab[c]] for p, c in zip(_nz(_Za), ya)], pb=[p + [_lab[c]] for p, c in zip(_nz(_Zb), yb)],
    depth={str(d): [round(float(DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xa, ya).score(Xa, ya)), 3), round(float(DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xa, ya).score(Xb, yb)), 3)] for d in range(1, 9)},
    cvs={str(d): round(float(v), 3) for d, v in cvs.items()}, d_best=int(d_best), rfc={str(n): round(float(v), 3) for n, v in rf_curve.items()}, imp=imp, oob=round(float(rf.oob_score_), 3),
    xs=_xs.round(1).tolist(), steps=_steps, rfline=rfr.predict(_lw).round(0).tolist(), kline=(k * _lw.prod(1)).round(0).tolist(),
    wpts=[[round(float(a), 1), float(b)] for a, b in zip(Wa[:, 0], wa)]), ensure_ascii=False, default=float))
'''
