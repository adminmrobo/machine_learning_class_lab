# -*- coding: utf-8 -*-
TITLE = "중간 보스 — 첫 현장 의뢰 (시아판 하루 대 모아판 하루)"
NB_NAME = "midterm_exam"
"""중간 시험 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)]). 함정 버전도 실제로 돌린 숫자를 씁니다."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/fish_market_full.csv"

CELLS = [
("setup", "시험 준비 — 물고기와 설문", f'''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

fish = pd.read_csv("{URL}")
fish = fish[fish["weight_g"] > 0].copy()                          # 무게 0g으로 적힌 1마리는 뺌
F6 = ["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
Xa, Xb, ya, yb = train_test_split(fish[F6].to_numpy(), fish["species"].to_numpy(), test_size=0.3, random_state=42, stratify=fish["species"])
base = pd.Series(yb).value_counts().max() / len(yb)
print("물고기 학습·시험", len(Xa), len(Xb), "| 기준선(가장 흔한 종만 답하기)", round(base, 3))
print("측정값 범위: 무게", Xa[:, 0].min(), "~", Xa[:, 0].max(), "g | 길이", Xa[:, 2].min(), "~", Xa[:, 2].max(), "cm")''',
 [("1~8주와 같은 나누기: 시험 30%", "test_size=0.3, random_state=42", "지난 숫자와 비교할 수 있게")]),

("a_sia", "의뢰 A (X1 물고기 7종) — 시아판 하루", '''knn_sia = KNeighborsClassifier(5).fit(Xa, ya)                    # 측정값 여섯 개를 그대로
print("시아판 5-NN 시험 정확도:", round(knn_sia.score(Xb, yb), 3))
d = np.abs(Xb[0] - Xa).mean(axis=0)
print("시험 물고기 첫 마리와 학습 물고기의 평균 차이(측정값별):", {k: round(float(v), 1) for k, v in zip(F6, d)})''',
 [("거리 = √Σ (xᵢ − zᵢ)²", "KNeighborsClassifier(5).fit(Xa, ya)", "단위가 다른 측정값을 그대로 더함 — 무게(g)가 거리를 독차지")]),

("a_moa", "의뢰 A — 모아판 하루", '''knn_moa = make_pipeline(StandardScaler(), KNeighborsClassifier(5)).fit(Xa, ya)   # 학습용 기준으로 표준화한 뒤 5-NN
print("모아판 5-NN 시험 정확도:", round(knn_moa.score(Xb, yb), 3))''',
 [("x̃ = (x − μ학습) / σ학습", "make_pipeline(StandardScaler(), KNeighborsClassifier(5))", "모든 측정값을 같은 눈금으로 — 2주 6단계")]),

("b_moa", "의뢰 B (X2 고객 설문 500문항) — 모아판 하루", '''from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(7)
S = rng.normal(size=(60, 500)); s_y = rng.integers(0, 2, 60)       # 응답자 60명 × 문항 500개, 해지 여부(0·1)
S_new = rng.normal(size=(200, 500)); s_new_y = rng.integers(0, 2, 200)   # 다음 달에 들어올 새 응답자 200명
cvk = StratifiedKFold(5, shuffle=True, random_state=0)
sel = SelectKBest(f_classif, k=10).fit(S, s_y)                     # 모아판: 60명 '전체'로 해지와 관련 깊어 보이는 문항 10개를 먼저 고르고
cv_moa = cross_val_score(LogisticRegression(), sel.transform(S), s_y, cv=cvk)
print(f"모아판 교차검증 정확도: {cv_moa.mean():.3f} ± {cv_moa.std():.3f}  → 보고서: '해지를 78% 맞힙니다'")
print("새 응답자 200명에서:", round(LogisticRegression().fit(sel.transform(S), s_y).score(sel.transform(S_new), s_new_y), 3))''',
 [("문항 고르기 → 교차검증 (순서가 거꾸로)", "SelectKBest(f_classif, k=10).fit(S, s_y)", "검증용 응답자까지 보고 문항을 골랐으니 검증이 이미 오염됨")]),

("b_sia", "의뢰 B — 시아판 하루", '''pipe = make_pipeline(SelectKBest(f_classif, k=10), LogisticRegression())   # 시아판: 문항 고르기를 교차검증 '안'에서, 겹마다 새로
cv_sia = cross_val_score(pipe, S, s_y, cv=cvk)
print(f"시아판 교차검증 정확도: {cv_sia.mean():.3f} ± {cv_sia.std():.3f}  | 기준선 {max(s_y.mean(), 1 - s_y.mean()):.3f}")
print("새 응답자 200명에서:", round(pipe.fit(S, s_y).score(S_new, s_new_y), 3))
print("보고서: '응답자 60명, 문항 500개로는 해지를 기준선보다 뚜렷이 맞히지 못합니다. 응답자를 더 모아야 합니다.'")''',
 [("겹마다: 학습 겹으로만 문항 고르기 → 학습 → 검증 겹으로 평가", "make_pipeline(SelectKBest(f_classif, k=10), LogisticRegression())", "검증 겹은 끝까지 보지 않음 — 4주의 교차검증 규칙")]),

("c_moa", "의뢰 C (X3 큰 물고기 무게) — 모아판 하루", '''from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
G = ["length2_cm", "height_cm", "width_cm"]
small, big = fish[fish["length2_cm"] < 35], fish[fish["length2_cm"] >= 35]   # 지금까지 들어온 물고기는 35cm 미만, 다음 달부터 큰 물고기
ta, tb = train_test_split(small, test_size=0.3, random_state=42)
rmse = lambda p, t: float(np.sqrt(((p - t) ** 2).mean()))
rf = RandomForestRegressor(n_estimators=300, random_state=0).fit(ta[G], ta["weight_g"])   # 모아판: 랜덤 포레스트(7주)
print(f"모아판 시험(35cm 미만) RMSE: {rmse(rf.predict(tb[G]), tb['weight_g']):.1f} g  → 보고서: '평균 42g 오차'")
print(f"큰 물고기 {len(big)}마리에서: {rmse(rf.predict(big[G]), big['weight_g']):.1f} g | 학습한 최대 무게 {ta['weight_g'].max()} g, 큰 물고기 평균 {big['weight_g'].mean():.0f} g")''',
 [("나무의 예측 = 잎에 든 학습 무게의 평균", "RandomForestRegressor(n_estimators=300", "학습 범위(최대 700g) 밖으로는 예측이 올라가지 못함 — 7주 6단계")]),

("c_sia", "의뢰 C — 시아판 하루", '''lg = LinearRegression().fit(np.log(ta[G]), np.log(ta["weight_g"]))   # 시아판: 로그 선형 회귀(3주) — 무게 ∝ 길이^a · 높이^b · 너비^c
pred = lambda d: np.exp(lg.predict(np.log(d[G])))
print("지수 a, b, c =", lg.coef_.round(3))
print(f"시아판 시험(35cm 미만) RMSE: {rmse(pred(tb), tb['weight_g']):.1f} g")
print(f"큰 물고기 {len(big)}마리에서: {rmse(pred(big), big['weight_g']):.1f} g  ← 보고서에 '큰 물고기로도 따로 시험함'")''',
 [("log w = a log L + b log H + c log W + d", "LinearRegression().fit(np.log(ta[G]), np.log(ta[\"weight_g\"]))", "크기와 무게의 관계를 식으로 — 범위 밖으로도 이어짐")]),
]

PANEL_DUMP = r'''
_OUT.write_text(_js.dumps(dict(base=round(float(base), 3),
    a=dict(sia=round(float(knn_sia.score(Xb, yb)), 3), moa=round(float(knn_moa.score(Xb, yb)), 3), d=[round(float(v), 1) for v in d]),
    b=dict(moa_cv=[round(float(v), 3) for v in cv_moa], sia_cv=[round(float(v), 3) for v in cv_sia],
           moa_new=round(float(LogisticRegression().fit(sel.transform(S), s_y).score(sel.transform(S_new), s_new_y)), 3), sia_new=round(float(pipe.fit(S, s_y).score(S_new, s_new_y)), 3)),
    c=dict(rf_t=round(rmse(rf.predict(tb[G]), tb["weight_g"]), 1), rf_b=round(rmse(rf.predict(big[G]), big["weight_g"]), 1),
           lg_t=round(rmse(pred(tb), tb["weight_g"]), 1), lg_b=round(rmse(pred(big), big["weight_g"]), 1),
           big=[[float(a_), float(b_), round(float(c_)), round(float(e_))] for a_, b_, c_, e_ in zip(big["length2_cm"], big["weight_g"], rf.predict(big[G]), pred(big))],
           small=[[float(a_), float(b_)] for a_, b_ in zip(ta["length2_cm"], ta["weight_g"])])), ensure_ascii=False, default=float))
'''
