# -*- coding: utf-8 -*-
TITLE = "최종 보스 — 현장 투입 허가 시험 (시아판 하루 대 모아판 하루)"
NB_NAME = "final_exam"
"""기말 시험 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)]). 함정 버전도 실제로 돌린 숫자를 씁니다."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/sunspots_yearly.csv"

CELLS = [
("setup", "시험 준비 — 숫자 사진, 흑점, 공장 바닥", f'''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
import keras
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
dg = load_digits(); I = dg.images / 16.0; y = dg.target
Ia, It, ya, yt = train_test_split(I, y, test_size=0.3, random_state=42, stratify=y)   # 시험 540장은 10·11주와 같음
def shift(img, dx, dy):                                               # 사진을 (dx, dy)픽셀 옮기고 빈자리는 0
    out = np.zeros_like(img); h, w = img.shape
    out[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = img[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
    return out
rng = np.random.default_rng(0)
It_cam = np.array([shift(im, *rng.integers(-1, 2, 2)) for im in It])   # X1 공장 카메라: 흔들려 사진이 위아래·좌우로 1픽셀씩 어긋남
print("숫자 사진 학습", len(Ia), "| 시험", len(It), "| 카메라 사진(±1픽셀 어긋남)", len(It_cam))
sun = pd.read_csv("{URL}"); s = sun["sunspots"].to_numpy(float); yr = sun["year"].to_numpy()
print("흑점", yr[0], "~", yr[-1], "년,", len(s), "해")''',
 [("시험 조건 = 실제 사용 조건(흔들리는 카메라)", "It_cam = np.array([shift(im, *rng.integers(-1, 2, 2)) for im in It])", "의뢰서가 말한 조건으로 시험 사진을 만듦")]),

("a_sia", "의뢰 A (X1 공장 카메라 숫자 판독) — 시아판 하루", '''keras.utils.set_random_seed(0); L = keras.layers
mlp = keras.Sequential([keras.Input((8, 8)), L.Flatten(), L.Dense(64, activation="relu"), L.Dense(10, activation="softmax")])
mlp.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"]); mlp.fit(Ia, ya, epochs=40, batch_size=32, verbose=0)
a_sia_clean = mlp.evaluate(It, yt, verbose=0)[1]; a_sia_cam = mlp.evaluate(It_cam, yt, verbose=0)[1]
print(f"시아판(다층 신경망) 시험 정확도 {a_sia_clean:.3f}  → 보고서: '숫자를 97% 읽습니다'")
print(f"X1 카메라 사진(±1픽셀)에서: {a_sia_cam:.3f}")''',
 [("깨끗한 시험 사진으로만 평가", "mlp.evaluate(It, yt, verbose=0)", "의뢰서의 '카메라가 흔들린다'는 조건을 시험에 넣지 않음")]),

("a_moa", "의뢰 A — 모아판 하루", '''aug_X = np.concatenate([Ia] + [np.array([shift(im, dx, dy) for im in Ia]) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]])   # 1픽셀씩 옮긴 사진을 학습에 더함(데이터 증강)
aug_y = np.concatenate([ya] * 5)
keras.utils.set_random_seed(0)
cnn = keras.Sequential([keras.Input((8, 8, 1)), L.Conv2D(16, 3, padding="same", activation="relu"), L.MaxPooling2D(), L.Conv2D(32, 3, padding="same", activation="relu"),
                        L.GlobalAveragePooling2D(), L.Dense(10, activation="softmax")])      # 11주의 합성곱 신경망
cnn.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"]); cnn.fit(aug_X[..., None], aug_y, epochs=25, batch_size=64, verbose=0)
a_moa_clean = cnn.evaluate(It[..., None], yt, verbose=0)[1]; a_moa_cam = cnn.evaluate(It_cam[..., None], yt, verbose=0)[1]
print(f"모아판(합성곱 + 증강) 시험 정확도 {a_moa_clean:.3f} | X1 카메라 사진에서 {a_moa_cam:.3f}  ← 보고서에 '흔들린 사진으로도 시험함'")''',
 [("증강: (사진, 정답) → (1픽셀 옮긴 사진, 같은 정답)", "np.array([shift(im, dx, dy) for im in Ia]) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]", "흔들려도 같은 숫자라는 것을 데이터로 알려 줌(13주)"),
  ("합성곱 + 전역 평균 풀링", "L.GlobalAveragePooling2D()", "위치가 조금 달라도 같은 특징을 찾음(11주)")]),

("b_sia", "의뢰 B (X2 내년 흑점 수 예측) — 시아판 하루", '''idx = np.arange(11, len(s) - 2); T = s[idx]; YR = yr[idx]
lag = lambda k: s[idx - k]
center5 = np.array([s[i - 2:i + 3].mean() for i in idx])            # 시아판: '그해 앞뒤 5년 평균'을 특징으로 — 올해와 내년·내후년 값이 들어 있음
past, fut = YR <= 1979, YR >= 1980                                 # 1979년까지로 만들고, 1980년부터는 실제로 써 보는 해
Xs = np.c_[lag(1), lag(2), center5]
from sklearn.model_selection import train_test_split as tts
a_, b_, c_, e_ = tts(Xs[past], T[past], test_size=0.3, random_state=0)   # 해를 무작위로 섞어 나눔
rmse = lambda p, t: float(np.sqrt(((p - t) ** 2).mean()))
m_sia = LinearRegression().fit(a_, c_); b_sia_val = rmse(m_sia.predict(b_), e_)
print(f"시아판 검증 RMSE {b_sia_val:.1f}  → 보고서: '흑점 수를 ±10 안팎으로 맞힙니다'")
m_sia = LinearRegression().fit(Xs[past], T[past])
trail5 = np.array([s[i - 5:i].mean() for i in idx])                 # 실제로 내년을 예측할 때는 미래 값을 모르니 '지난 5년 평균'밖에 쓸 수 없음
b_sia_use = rmse(m_sia.predict(np.c_[lag(1), lag(2), trail5][fut]), T[fut])
print(f"1980년 이후 실제로 써 보면(구할 수 있는 값으로): RMSE {b_sia_use:.1f} | '작년 값 그대로'는 {rmse(lag(1)[fut], T[fut]):.1f}")''',
 [("특징에 미래가 섞임: (xₜ₋₂ + … + xₜ₊₂)/5", "center5 = np.array([s[i - 2:i + 3].mean() for i in idx])", "맞힐 값(xₜ)과 그 뒤 값이 특징에 들어 있음 — 검증은 좋지만 실제로는 구할 수 없음")]),

("b_moa", "의뢰 B — 모아판 하루", '''Xm = np.array([s[i - 11:i] for i in idx])                           # 모아판: 지난 11년 값만(12주 AR(11))
tr = YR <= 1949; va = past & ~tr                                      # 시간 순서대로: 1949년까지로 배우고 1950~1979년으로 검증
m_moa = LinearRegression().fit(Xm[tr], T[tr]); b_moa_val = rmse(m_moa.predict(Xm[va]), T[va])
print(f"모아판 시간 순서 검증 RMSE {b_moa_val:.1f}")
m_moa = LinearRegression().fit(Xm[past], T[past]); b_moa_use = rmse(m_moa.predict(Xm[fut]), T[fut])
print(f"1980년 이후 실제로 써 보면: RMSE {b_moa_use:.1f} ({fut.sum()}해)")''',
 [("특징 = 예측하는 순간 이미 아는 값만", "Xm = np.array([s[i - 11:i] for i in idx])", "지난 11년 값 — 실제로 쓸 때도 그대로 구할 수 있음"),
  ("시간 순서 검증", "tr = YR <= 1949; va = past & ~tr", "과거로 배우고 그 뒤 해로 검증 — 쓰는 상황과 같음")]),

("c_sia", "의뢰 C (X3 창고 운반 로봇) — 시아판 하루", '''NR, NC = 4, 12; START, GOAL = (3, 0), (3, 11); GAP = {(3, c) for c in range(1, 11)}; ACTS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
sid = lambda q: q[0] * NC + q[1]
def step(q, a, rg=None, slip=0.0):
    if rg is not None and rg.random() < slip: a = int(rg.integers(4))   # 실제 창고 바닥: 10%는 바퀴가 미끄러져 엉뚱한 방향으로
    r, c = q; dr, dc = ACTS[a]; r2, c2 = min(NR - 1, max(0, r + dr)), min(NC - 1, max(0, c + dc))
    if (r2, c2) in GAP: return START, -100, False
    return (r2, c2), -1, (r2, c2) == GOAL
def train(slip, episodes, alpha, seed=0, eps=0.1):
    rg = np.random.default_rng(seed); Q = np.zeros((NR * NC, 4))
    for _ in range(episodes):
        q = START
        for _ in range(500):
            a = int(rg.integers(4)) if rg.random() < eps else int(rg.choice(np.flatnonzero(Q[sid(q)] == Q[sid(q)].max())))
            q2, r, d = step(q, a, rg, slip); Q[sid(q), a] += alpha * ((r if d else r + Q[sid(q2)].max()) - Q[sid(q), a]); q = q2
            if d: break
    return Q
def evaluate(Q, slip, n=1000, seed=99):                               # 배운 표대로만(탐험 없이) n번 운반
    rg = np.random.default_rng(seed); R, F = [], []
    for _ in range(n):
        q, tot, fell = START, 0, False
        for _ in range(200):
            q, r, d = step(q, int(np.argmax(Q[sid(q)])), rg, slip); tot += r; fell |= r == -100
            if d: break
        R.append(tot); F.append(fell)
    return float(np.mean(R)), float(np.mean(F))
Q_sia = train(0.0, 500, 0.5)                                          # 시아판: 미끄러짐이 없는 시뮬레이터에서 Q-학습
c_sia_sim = evaluate(Q_sia, 0.0); c_sia_real = evaluate(Q_sia, 0.1)
print(f"시아판 시뮬레이터에서 평균 보상 {c_sia_sim[0]:.1f}(13걸음 최단 길)  → 보고서: '최단 경로, 사고 0%'")
print(f"실제 창고(미끄러짐 10%)에서 1,000번 운반: 평균 보상 {c_sia_real[0]:.1f} | 틈에 빠진 운반 비율 {c_sia_real[1]:.3f}")''',
 [("시뮬레이터 ≠ 실제: 미끄러짐 10%", "if rg is not None and rg.random() < slip: a = int(rg.integers(4))", "의뢰서의 '바닥이 미끄럽다'를 학습 환경에 넣지 않음")]),

("c_moa", "의뢰 C — 모아판 하루", '''Q_moa = train(0.1, 3000, 0.1)                                         # 모아판: 미끄러짐을 넣은 시뮬레이터에서, 결과가 들쭉날쭉하니 α를 작게 하고 더 오래
c_moa_real = evaluate(Q_moa, 0.1)
print(f"모아판 실제 창고(미끄러짐 10%)에서 1,000번 운반: 평균 보상 {c_moa_real[0]:.1f} | 틈에 빠진 운반 비율 {c_moa_real[1]:.3f}")''',
 [("Q-학습의 목표에 미끄러짐까지 평균으로 들어감", "train(0.1, 3000, 0.1)", "미끄러지면 틈에 빠질 수 있는 자리를 스스로 피하게 됨(15주)")]),
]

PANEL_DUMP = r'''
def _gp(Q):
    q, P = START, [list(START)]
    for _ in range(40):
        q, r, d = step(q, int(np.argmax(Q[sid(q)]))); P.append(list(q))
        if d or r == -100: break
    return P
_ex = [int(i) for i in np.where((mlp.predict(It_cam, verbose=0).argmax(1) != yt) & (cnn.predict(It_cam[..., None], verbose=0).argmax(1) == yt))[0][:6]]
_OUT.write_text(_js.dumps(dict(
    a=dict(sia_clean=round(float(a_sia_clean), 3), sia_cam=round(float(a_sia_cam), 3), moa_clean=round(float(a_moa_clean), 3), moa_cam=round(float(a_moa_cam), 3),
           ex=[dict(img=[round(float(v), 2) for v in It_cam[i].ravel()], y=int(yt[i]), sia=int(mlp.predict(It_cam[i:i + 1], verbose=0).argmax()), moa=int(cnn.predict(It_cam[i:i + 1, ..., None], verbose=0).argmax())) for i in _ex]),
    b=dict(sia_val=round(b_sia_val, 1), sia_use=round(b_sia_use, 1), moa_val=round(b_moa_val, 1), moa_use=round(b_moa_use, 1), naive=round(rmse(lag(1)[fut], T[fut]), 1), nfut=int(fut.sum()),
           years=[int(v) for v in YR[fut]], true=[float(v) for v in T[fut]], sia=[round(float(v), 1) for v in m_sia.predict(np.c_[lag(1), lag(2), trail5][fut])], moa=[round(float(v), 1) for v in m_moa.predict(Xm[fut])]),
    c=dict(sia_sim=round(c_sia_sim[0], 1), sia_real=round(c_sia_real[0], 1), sia_fall=round(c_sia_real[1], 3), moa_real=round(c_moa_real[0], 1), moa_fall=round(c_moa_real[1], 3),
           sia_path=_gp(Q_sia), moa_path=_gp(Q_moa), gap=sorted(GAP))), ensure_ascii=False, default=float))
'''
