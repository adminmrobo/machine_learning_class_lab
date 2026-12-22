# -*- coding: utf-8 -*-
TITLE = "12주 — 순서를 기억하며 판단한다: 순환 신경망(RNN)·LSTM·GRU"
NB_NAME = "w12_rnn_lstm_gru"
"""12주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

URL = "https://raw.githubusercontent.com/adminmrobo/machine_learning_class_lab/main/data/sunspots_yearly.csv"

CELLS = [
("seq", "순서가 있는 데이터 — 흑점 수 309년", f'''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
import keras
from sklearn.linear_model import LinearRegression

sun = pd.read_csv("{URL}")                                          # 1700~2008년 해마다의 태양 흑점 수
s = sun["sunspots"].to_numpy(); years = sun["year"].to_numpy()
print("기간", years[0], "~", years[-1], "|", len(s), "년 | 최소·최대", s.min(), s.max())
def windows(x, p):                                                  # 지난 p년 → 다음 해
    return np.array([x[i:i + p] for i in range(len(x) - p)]), x[p:]
N_TE = 60                                                           # 마지막 60년(1949~2008)을 시험용으로
P = 11
Xw, yw = windows(s, P)
Xa, ya, Xt, yt = Xw[:-N_TE], yw[:-N_TE], Xw[-N_TE:], yw[-N_TE:]
rmse = lambda p_: float(np.sqrt(((p_ - yt) ** 2).mean()))
print(f"기준선 ① 학습 기간 평균으로 맞히기: RMSE {{rmse(np.full(len(yt), ya.mean())):.2f}}")
print(f"기준선 ② 올해 값 = 작년 값: RMSE {{rmse(Xt[:, -1]):.2f}}")
ar = {{}}
for p in [1, 2, 3, 5, 11, 22]:
    Xp, yp = windows(s, p)
    m = LinearRegression().fit(Xp[:-N_TE], yp[:-N_TE])              # 3주의 선형 회귀: 지난 p년의 가중합
    ar[p] = float(np.sqrt(((m.predict(Xp[-N_TE:]) - yp[-N_TE:]) ** 2).mean()))
    print(f"자기회귀 AR({{p:2d}}) — 지난 {{p:2d}}년의 가중합: RMSE {{ar[p]:.2f}}")''',
 [("xₜ ≈ w₁xₜ₋₁ + w₂xₜ₋₂ + … + w_p xₜ₋ₚ + b", "LinearRegression().fit(Xp[:-N_TE], yp[:-N_TE])", "지난 p년의 가중합 — 3주 선형 회귀를 시간에 쓴 것(자기회귀)"),
  ("창 크기 p: 몇 해를 볼지 미리 정해야 함", "windows(s, p)", "11년 주기를 다 보려면 p ≥ 11")]),

("rnn", "순환 신경망 — 은닉 상태를 다음 시점에 넘긴다", '''rng = np.random.default_rng(0)
H = 4
Wx, Wh, b = rng.normal(0, 0.5, (1, H)), rng.normal(0, 0.5, (H, H)), np.zeros(H)
x_seq = (Xt[0] - ya.mean()) / ya.std()                             # 시험 첫 창(11년)을 표준화
h = np.zeros(H); hs = []
for t, x in enumerate(x_seq):
    h = np.tanh(x * Wx[0] + h @ Wh + b)                            # hₜ = tanh(Wₓxₜ + Wₕhₜ₋₁ + b) — 같은 무게를 시점마다 재사용
    hs.append(h.copy())
    if t in (0, 1, 10): print(f"t = {t:2d}: 입력 {x:+.2f} → 은닉 상태 {np.round(h, 3)}")
print("매개변수 수: Wₓ", Wx.size, "+ Wₕ", Wh.size, "+ b", b.size, "=", Wx.size + Wh.size + b.size, "— 시점이 몇 개든 같음")''',
 [("hₜ = tanh(Wₓ xₜ + Wₕ hₜ₋₁ + b)", "h = np.tanh(x * Wx[0] + h @ Wh + b)", "지금 입력 + 지난 은닉 상태 → 새 은닉 상태(기억)"),
  ("같은 Wₓ, Wₕ를 모든 시점에", "for t, x in enumerate(x_seq)", "가중치 공유 — 11주 CNN이 위치마다 같은 필터를 쓴 것의 시간판")]),

("bptt", "시간을 거슬러 역전파 — 멀리 갈수록 기울기가 사라지거나 터진다", '''def grad_decay(scale, T=40, H=16, seed=1):
    r = np.random.default_rng(seed)
    W = r.normal(0, 1, (H, H)); W *= scale / np.max(np.abs(np.linalg.eigvals(W)))   # 가장 큰 고윳값의 크기를 scale로
    h = np.zeros(H); hs = []
    for t in range(T):
        h = np.tanh(h @ W + r.normal(0, 1, H)); hs.append(h)
    J = np.eye(H); norms = []
    for t in range(T - 1, 0, -1):                                   # ∂h_T/∂h_t = Π (W diag(1 − h²))
        J = J @ (np.diag(1 - hs[t] ** 2) @ W.T)                   # 한 시점 더 거슬러: tanh′와 Wₕ를 곱함
        norms.append(np.linalg.norm(J))
    return norms
bptt = {k: grad_decay(k) for k in [0.8, 1.0, 3.0]}
for k, v in bptt.items():
    print(f"Wₕ의 크기(고윳값) {k:3.1f}: 5·20·39걸음 앞까지 기울기 크기 {v[4]:.2e} · {v[19]:.2e} · {v[38]:.2e}")''',
 [("∂h_T/∂h_t = Π_{k=t+1}^{T} diag(1 − h_k²) Wₕᵀ", "J = J @ (np.diag(1 - hs[t] ** 2) @ W.T)", "한 시점 거슬러 갈 때마다 Wₕ와 tanh′를 곱함 — 11주의 층 대신 시점"),
  ("|고윳값| < 1 → 사라짐, 크고 포화되지 않으면 → 폭발", "W *= scale / np.max(np.abs(np.linalg.eigvals(W)))", "먼 과거의 정보가 오늘의 학습에 거의 닿지 않음")]),

("lstm", "LSTM — 기억 상자와 세 개의 문", '''def sig(z): return 1 / (1 + np.exp(-z))
x, h0, c0 = 1.0, 0.0, 0.5                                          # 입력, 지난 은닉 상태, 지난 기억(셀)
f = sig(2.0 * x + 0.5 * h0 + 1.0)                                  # 잊음 문: 지난 기억을 얼마나 남길까
i = sig(1.0 * x - 0.5 * h0 - 1.0)                                  # 입력 문: 새 정보를 얼마나 넣을까
g = np.tanh(0.8 * x + 0.2 * h0)                                    # 새 정보 후보
o = sig(0.5 * x + 0.3 * h0)                                        # 출력 문: 기억을 얼마나 내보낼까
c = f * c0 + i * g                                                 # 기억 갱신: 곱하기와 더하기만 — 기울기가 덜 사라짐
h = o * np.tanh(c)
print(f"f = {f:.3f}, i = {i:.3f}, g = {g:.3f}, o = {o:.3f} → c = {f:.3f}×{c0} + {i:.3f}×{g:.3f} = {c:.3f}, h = {h:.3f}")

def memory_task(T, n, seed):                                         # 첫 값의 부호를 T걸음 뒤에 맞히기(원리 확인용)
    r = np.random.default_rng(seed); X = r.normal(0, 1, (n, T, 1)); first = r.choice([-1.0, 1.0], n)
    X[:, 0, 0] = first * 2; return X, (first > 0).astype(int)
mem = {}
for T in [10, 40]:
    Ma, ma = memory_task(T, 1200, 0); Mt, mt = memory_task(T, 400, 1)
    for kind, Layer in [("RNN", keras.layers.SimpleRNN), ("LSTM", keras.layers.LSTM), ("GRU", keras.layers.GRU)]:
        accs = []
        for seed in [0, 1, 2]:
            keras.utils.set_random_seed(seed)
            m = keras.Sequential([keras.Input((T, 1)), Layer(8), keras.layers.Dense(1, activation="sigmoid")])
            m.compile(keras.optimizers.Adam(0.01), "binary_crossentropy", metrics=["accuracy"])
            m.fit(Ma, ma, epochs=30, batch_size=32, verbose=0); accs.append(m.evaluate(Mt, mt, verbose=0)[1])
        mem[(T, kind)] = accs
        print(f"T = {T:2d}걸음 뒤 · {kind:4s}: 시작값 0·1·2 시험 정확도 {np.round(accs, 3)}")''',
 [("fₜ = σ(W_f[xₜ, hₜ₋₁] + b_f) (잊음 문)", "f = sig(2.0 * x + 0.5 * h0 + 1.0)", "0이면 잊고 1이면 그대로 남김"),
  ("cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ gₜ", "c = f * c0 + i * g", "기억 상자는 곱하기·더하기로만 이어짐 — f ≈ 1이면 기울기가 그대로 흐름"),
  ("hₜ = oₜ ⊙ tanh(cₜ)", "h = o * np.tanh(c)", "출력 문으로 기억의 일부만 내보냄")]),

("gru", "GRU — 문 두 개로 줄인 LSTM", '''counts = {}
for kind, Layer in [("RNN", keras.layers.SimpleRNN), ("LSTM", keras.layers.LSTM), ("GRU", keras.layers.GRU)]:
    m = keras.Sequential([keras.Input((P, 1)), Layer(16)]); counts[kind] = m.count_params()
n, d = 16, 1
print("은닉 16개, 입력 1개일 때 매개변수:", counts)
print("식으로: RNN (d + n + 1)·n =", (d + n + 1) * n, "| LSTM 4배 =", 4 * (d + n + 1) * n, "| GRU 3배(+ 편향 한 벌) =", 3 * (d + n + 1) * n + 3 * n)''',
 [("zₜ = σ(W_z[xₜ, hₜ₋₁]) (갱신 문),  rₜ = σ(W_r[xₜ, hₜ₋₁]) (재설정 문)", "keras.layers.GRU", "잊음·입력 문을 갱신 문 하나로 묶음"),
  ("hₜ = (1 − zₜ) ⊙ hₜ₋₁ + zₜ ⊙ h̃ₜ", "Layer(16)", "기억 상자 없이 은닉 상태 하나로 — LSTM보다 가볍다"),
  ("매개변수: RNN 1벌, GRU 3벌, LSTM 4벌", "m.count_params()", "문 하나마다 무게 한 벌")]),

("forecast", "흑점 예측 — 순환 신경망 셋을 자기회귀와 비교", '''mu, sd = ya.mean(), ya.std()
Xn, yn = ((Xa - mu) / sd)[..., None], (ya - mu) / sd
fc = {}
for kind, Layer in [("RNN", keras.layers.SimpleRNN), ("LSTM", keras.layers.LSTM), ("GRU", keras.layers.GRU)]:
    keras.utils.set_random_seed(0)
    m = keras.Sequential([keras.Input((P, 1)), Layer(16), keras.layers.Dense(1)])
    m.compile(keras.optimizers.Adam(0.01), "mse")
    m.fit(Xn[:-30], yn[:-30], epochs=200, batch_size=16, verbose=0, validation_data=(Xn[-30:], yn[-30:]),     # 학습 기간 마지막 30년은 검증용
          callbacks=[keras.callbacks.EarlyStopping(patience=20, restore_best_weights=True)])
    fc[kind] = m.predict(((Xt - mu) / sd)[..., None], verbose=0).ravel() * sd + mu
    print(f"{kind:4s}(은닉 16, 지난 11년): 시험 60년 RMSE {rmse(fc[kind]):.2f}")
ar11 = LinearRegression().fit(Xa, ya); fc["AR"] = ar11.predict(Xt)
print(f"AR(11)                 : 시험 60년 RMSE {rmse(fc['AR']):.2f}")''',
 [("입력: 지난 11년(표준화) → RNN/LSTM/GRU → 다음 해", "Layer(16), keras.layers.Dense(1)", "같은 창을 순서대로 읽으며 은닉 상태에 요약"),
  ("조기 종료: 학습 기간 마지막 30년으로 검증", "keras.callbacks.EarlyStopping(patience=20", "10주의 조기 종료")]),

("duel", "담판 — 지난 11년의 가중합(AR) 대 LSTM", '''print("기준선 — 학습 기간 평균            :", round(rmse(np.full(len(yt), ya.mean())), 2))
print("기준선 — 작년 값 그대로             :", round(rmse(Xt[:, -1]), 2))
print("초파리: 자기회귀 AR(11)(매개변수 12) :", round(rmse(fc["AR"]), 2))
print("주판봇: LSTM(16)(매개변수", counts["LSTM"] + 17, ")      :", round(rmse(fc["LSTM"]), 2))''',
 [("같은 지난 11년 창, 같은 시험 60년(1949~2008)", 'rmse(fc["AR"])|rmse(fc["LSTM"])', "가중합 한 번 대 기억 상자 있는 신경망")]),
]

PANEL_DUMP = r'''
import numpy as _n
_OUT.write_text(_js.dumps(dict(
    years=years.tolist(), s=s.tolist(), n_te=N_TE, ar={str(k): round(v, 2) for k, v in ar.items()},
    base_mean=round(rmse(_n.full(len(yt), ya.mean())), 2), base_last=round(rmse(Xt[:, -1]), 2),
    hs=[[round(float(v), 3) for v in h_] for h_ in hs], xseq=[round(float(v), 3) for v in x_seq], Wx=Wx.round(3).tolist(), Wh=Wh.round(3).tolist(),
    bptt={str(k): [float(v) for v in vv] for k, vv in bptt.items()},
    gate=dict(f=round(float(f), 3), i=round(float(i), 3), g=round(float(g), 3), o=round(float(o), 3), c=round(float(c), 3), h=round(float(h), 3)),
    mem={f"{T}-{k}": [round(float(a), 3) for a in v] for (T, k), v in mem.items()}, counts=counts,
    fc={k: [round(float(v), 1) for v in vv] for k, vv in fc.items()}, rm={k: round(rmse(v), 2) for k, v in fc.items()},
    yt=yt.tolist(), yrs_t=years[-N_TE:].tolist()), ensure_ascii=False, default=float))
'''
