# -*- coding: utf-8 -*-
TITLE = "11주 — 깊게 쌓으면 생기는 문제와 해법: 딥러닝 기법과 합성곱 신경망(CNN)"
NB_NAME = "w11_deep_learning_cnn"
"""11주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("vanish", "깊게 쌓으면 — 기울기가 앞 층까지 오지 않는다", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import keras
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
digits = load_digits(); I = digits.images / 16.0; y = digits.target
Ia, It, ya, yt = train_test_split(I, y, test_size=0.3, random_state=42, stratify=y)          # 시험 540장은 5·6·10주와 같음
Ia, Iv, ya, yv = train_test_split(Ia, ya, test_size=0.2, random_state=42, stratify=ya)       # 학습 1,005 · 검증 252
Xa, Xv, Xt = Ia.reshape(-1, 64), Iv.reshape(-1, 64), It.reshape(-1, 64)

def layer_grads(act, std_fn, depth=8, width=32, seed=0):          # 10주의 역전파로 층마다 기울기 크기를 잰다
    r = np.random.default_rng(seed); sizes = [64] + [width] * depth + [10]
    Ws = [r.normal(0, std_fn(a), (a, b)) for a, b in zip(sizes[:-1], sizes[1:])]
    f = {"sigmoid": lambda z: 1 / (1 + np.exp(-z)), "relu": lambda z: np.maximum(0, z)}[act]
    df = {"sigmoid": lambda a: a * (1 - a), "relu": lambda a: (a > 0).astype(float)}[act]
    A = [Xa[:64]]
    for W in Ws[:-1]: A.append(f(A[-1] @ W))
    z = A[-1] @ Ws[-1]; p = np.exp(z - z.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
    d = (p - np.eye(10)[ya[:64]]) / 64; norms = []
    for i in range(len(Ws) - 1, -1, -1):
        norms.append(np.linalg.norm(A[i].T @ d))                   # 이 층 무게의 기울기 크기
        if i: d = (d @ Ws[i].T) * df(A[i])                         # δ를 앞 층으로(활성화의 기울기를 곱함)
    return norms[::-1]
g_sig = layer_grads("sigmoid", lambda n: 1.0)
g_relu = layer_grads("relu", lambda n: np.sqrt(2 / n))
print("층별 기울기 크기(1층 → 9층)")
print("  시그모이드 + N(0, 1)  :", np.round(g_sig, 5))
print("  ReLU + He 초기화      :", np.round(g_relu, 4))
print(f"  1층 ÷ 9층: 시그모이드 {g_sig[0] / g_sig[-1]:.2e}, ReLU {g_relu[0] / g_relu[-1]:.2f}")

def deep(act, init, bn=False, depth=8):
    keras.utils.set_random_seed(0)
    L = [keras.Input((64,))]
    for _ in range(depth):
        L.append(keras.layers.Dense(32, kernel_initializer=init))
        if bn: L.append(keras.layers.BatchNormalization())     # 배치 정규화: 층마다 평균 0·분산 1로 다시 맞춤
        L.append(keras.layers.Activation(act))
    m = keras.Sequential(L + [keras.layers.Dense(10, activation="softmax")])
    m.compile(keras.optimizers.SGD(0.1), "sparse_categorical_crossentropy", metrics=["accuracy"])
    return m
deep_res = {}
for name, act, init, bn in [("시그모이드", "sigmoid", "glorot_normal", False), ("tanh", "tanh", "glorot_normal", False),
                            ("ReLU + He", "relu", "he_normal", False), ("시그모이드 + 배치 정규화", "sigmoid", "glorot_normal", True)]:
    h = deep(act, init, bn).fit(Xa, ya, epochs=30, batch_size=32, validation_data=(Xv, yv), verbose=0).history
    deep_res[name] = h
    print(f"은닉층 8개 · {name:14s}: 30에포크 뒤 학습 손실 {h['loss'][-1]:.3f}, 검증 정확도 {h['val_accuracy'][-1]:.3f}")''',
 [("δˡ = (Wˡ⁺¹ δˡ⁺¹) ⊙ φ′(zˡ)", "d = (d @ Ws[i].T) * df(A[i])", "앞 층으로 갈 때마다 φ′를 곱함 — 시그모이드는 φ′ ≤ 0.25라 곱할수록 작아짐(기울기 소실)"),
  ("ReLU′ = 1 (z > 0)", '"relu": lambda a: (a > 0).astype(float)', "양수 쪽 기울기가 1이라 곱해도 줄지 않음"),
  ("배치 정규화: x̂ = (x − μ배치) / σ배치, y = γx̂ + β", "keras.layers.BatchNormalization()", "층마다 입력 분포를 다시 맞춰 포화를 막음")]),

("init", "초기화 — 처음 무게의 크기가 신호를 살리거나 죽인다", '''def act_std(std_fn, act, depth=8, width=256, seed=1):
    r = np.random.default_rng(seed); a = r.normal(size=(500, width)); out = []
    f = {"tanh": np.tanh, "relu": lambda z: np.maximum(0, z)}[act]
    for _ in range(depth):
        a = f(a @ r.normal(0, std_fn(width), (width, width))); out.append(a.std())
    return out
init_res = {
    "작은 무게 N(0, 0.01²) + tanh": act_std(lambda n: 0.01, "tanh"),
    "큰 무게 N(0, 1) + tanh": act_std(lambda n: 1.0, "tanh"),
    "Xavier √(1/n) + tanh": act_std(lambda n: np.sqrt(1 / n), "tanh"),
    "He √(2/n) + ReLU": act_std(lambda n: np.sqrt(2 / n), "relu")}
for k, v in init_res.items():
    print(f"{k:24s} 층별 출력 표준편차(1·4·8층): {v[0]:.4f} · {v[3]:.4f} · {v[7]:.4f}")''',
 [("Xavier: Var(w) = 1/n", "np.sqrt(1 / n)", "입력이 n개면 무게를 1/√n로 — 층을 지나도 신호 크기 유지(tanh·시그모이드)"),
  ("He: Var(w) = 2/n", "np.sqrt(2 / n)", "ReLU가 절반을 0으로 지우는 만큼 두 배로"),
  ("너무 작으면 신호가 0으로, 너무 크면 포화", "lambda n: 0.01|lambda n: 1.0", "둘 다 기울기가 사라짐")]),

("dropout", "드롭아웃 — 학습 때 뉴런을 무작위로 끈다", '''L = keras.layers
def big(drop):
    keras.utils.set_random_seed(0)
    ls = [keras.Input((64,))]
    for _ in range(2):
        ls += [L.Dense(256, activation="relu")] + ([L.Dropout(drop)] if drop else [])   # 학습 때만 뉴런의 drop 비율을 끔
    m = keras.Sequential(ls + [L.Dense(10, activation="softmax")])
    m.compile(keras.optimizers.Adam(0.001), "sparse_categorical_crossentropy", metrics=["accuracy"])
    return m
drop_res = {}
for p_ in [0.0, 0.3, 0.5]:
    m = big(p_); h = m.fit(Xa[:300], ya[:300], epochs=200, batch_size=32, validation_data=(Xv, yv), verbose=0).history   # 학습 사진 300장, 큰 신경망
    drop_res[p_] = (h, m.evaluate(Xt, yt, verbose=0)[1])
    print(f"드롭아웃 {p_:.1f}: 검증 손실 최저 {min(h['val_loss']):.3f}({int(np.argmin(h['val_loss'])) + 1}에포크) → 200에포크 {h['val_loss'][-1]:.3f}, 시험 정확도 {drop_res[p_][1]:.3f}")''',
 [("학습: hᵢ ← hᵢ · mᵢ / (1 − p),  mᵢ ~ 베르누이(1 − p)", "L.Dropout(drop)", "뉴런을 확률 p로 끄고 남은 것을 1/(1 − p)배 — 특정 뉴런에 기대지 못하게"),
  ("판정: 모든 뉴런을 켬", "m.evaluate(Xt, yt", "끈 뉴런 없이 평균적인 신경망으로 판정")]),

("optim", "최적화기 — 관성과 걸음 크기 조절", '''def mid(opt):
    keras.utils.set_random_seed(0)
    m = keras.Sequential([keras.Input((64,))] + [L.Dense(32, activation="relu", kernel_initializer="he_normal") for _ in range(4)] + [L.Dense(10, activation="softmax")])
    m.compile(opt, "sparse_categorical_crossentropy", metrics=["accuracy"]); return m
opt_res = {}
for name, opt in [("SGD η = 0.01", keras.optimizers.SGD(0.01)), ("모멘텀 η = 0.01, β = 0.9", keras.optimizers.SGD(0.01, momentum=0.9)), ("Adam η = 0.001", keras.optimizers.Adam(0.001))]:
    h = mid(opt).fit(Xa, ya, epochs=30, batch_size=32, validation_data=(Xv, yv), verbose=0).history
    opt_res[name] = h
    print(f"{name:22s}: 검증 손실 5·10·30에포크 {h['val_loss'][4]:.3f} · {h['val_loss'][9]:.3f} · {h['val_loss'][29]:.3f}")''',
 [("모멘텀: v ← βv − η∇E,  w ← w + v", "keras.optimizers.SGD(0.01, momentum=0.9)", "지난 걸음의 관성을 더해 골짜기를 따라 빨리"),
  ("Adam: 기울기의 평균·제곱 평균으로 무게마다 걸음 크기를 따로", "keras.optimizers.Adam(0.001)", "자주 크게 흔들리는 무게는 작게, 꾸준한 무게는 크게")]),

("conv", "합성곱 — 작은 필터를 사진 위로 밀며 곱해 더한다", '''img = It[0]                                                           # 시험 사진 한 장(8 × 8)
def conv2d(x, k, pad=0, stride=1):
    x = np.pad(x, pad); K = k.shape[0]; n = (x.shape[0] - K) // stride + 1
    out = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            out[i, j] = (x[i * stride:i * stride + K, j * stride:j * stride + K] * k).sum()   # 창 안의 같은 자리끼리 곱해 더함
    return out
k_v = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]], float)            # 세로 경계를 찾는 필터
k_h = k_v.T                                                            # 가로 경계를 찾는 필터
fv, fh = conv2d(img, k_v, pad=1), conv2d(img, k_h, pad=1)
print("사진 숫자:", yt[0], "| 출력 크기 (8 + 2·1 − 3)/1 + 1 =", fv.shape[0], "| 패딩 없이:", conv2d(img, k_v).shape[0], "| 보폭 2:", conv2d(img, k_v, pad=1, stride=2).shape[0])
print("세로 필터 출력의 가장 큰 값", fv.max().round(2), "· 가로 필터", fh.max().round(2))
pool = fv.reshape(4, 2, 4, 2).max(axis=(1, 3))                          # 2 × 2 최대 풀링
print("2 × 2 최대 풀링 뒤 크기:", pool.shape)''',
 [("출력 크기 = (n + 2P − K) / S + 1", "(x.shape[0] - K) // stride + 1", "사진 n, 패딩 P, 필터 K, 보폭 S"),
  ("(x ∗ k)[i, j] = Σₘ Σₙ x[i + m, j + n] · k[m, n]", "(x[i * stride:i * stride + K, j * stride:j * stride + K] * k).sum()", "필터 창 안의 같은 자리끼리 곱해 더함 — 같은 필터를 사진 전체에 재사용"),
  ("최대 풀링: 2 × 2 창의 가장 큰 값", "fv.reshape(4, 2, 4, 2).max(axis=(1, 3))", "크기를 반으로 줄이고 작은 이동에 덜 민감하게")]),

("cnn", "합성곱 신경망 — 사진을 펴지 않고 본다", '''def mlp_model():
    keras.utils.set_random_seed(0)
    m = keras.Sequential([keras.Input((8, 8, 1)), L.Flatten(), L.Dense(30, activation="relu"), L.Dense(10, activation="softmax")])   # 10주와 같은 64 → 30 → 10
    m.compile(keras.optimizers.Adam(0.003), "sparse_categorical_crossentropy", metrics=["accuracy"]); return m
def cnn_model():
    keras.utils.set_random_seed(0)
    m = keras.Sequential([keras.Input((8, 8, 1)),
                          L.Conv2D(16, 3, padding="same", activation="relu"),    # 3 × 3 필터 16장
                          L.Conv2D(16, 3, padding="same", activation="relu"),
                          L.MaxPooling2D(2),                                    # 8 × 8 → 4 × 4
                          L.Flatten(), L.Dense(32, activation="relu"), L.Dense(10, activation="softmax")])
    m.compile(keras.optimizers.Adam(0.003), "sparse_categorical_crossentropy", metrics=["accuracy"]); return m
def shift(A, dx):                                                     # 사진을 좌우로 dx픽셀 옮기기(빈 곳은 0)
    B = np.zeros_like(A)
    if dx > 0: B[:, :, dx:] = A[:, :, :-dx]
    elif dx < 0: B[:, :, :dx] = A[:, :, -dx:]
    else: B = A.copy()
    return B
mlp_m, cnn_m = mlp_model(), cnn_model()
mlp_m.fit(Ia[..., None], ya, epochs=40, batch_size=32, verbose=0); cnn_m.fit(Ia[..., None], ya, epochs=40, batch_size=32, verbose=0)
print("매개변수: 다층 신경망", mlp_m.count_params(), "| CNN", cnn_m.count_params(), "(첫 합성곱 층은 3·3·1·16 + 16 =", 3 * 3 * 16 + 16, ")")
sh = {}
for dx in [-2, -1, 0, 1, 2]:
    sh[dx] = (mlp_m.evaluate(shift(It, dx)[..., None], yt, verbose=0)[1], cnn_m.evaluate(shift(It, dx)[..., None], yt, verbose=0)[1])
    print(f"시험 사진을 {dx:+d}픽셀 옮기면: 다층 신경망 {sh[dx][0]:.3f}, CNN {sh[dx][1]:.3f}")
fmap = keras.Model(cnn_m.inputs, cnn_m.layers[0].output).predict(It[:1, ..., None], verbose=0)[0]   # 첫 합성곱 층의 특징 지도 16장''',
 [("Conv2D(16, 3): 필터 16장 × (3·3 + 편향)", 'L.Conv2D(16, 3, padding="same", activation="relu")', "필터 하나가 사진 전체를 훑음 — 위치마다 같은 무게(가중치 공유)"),
  ("합성곱 → 합성곱 → 풀링 → 펴기 → 완전 연결", "L.MaxPooling2D(2)|L.Flatten()", "앞쪽은 지역 모양, 뒤쪽은 그것을 모아 판정"),
  ("이동한 사진에서의 정확도", "shift(It, dx)", "필터와 풀링이 작은 이동을 흡수")]),

("duel", "담판 — 픽셀을 펴서 보는 다층 신경망 대 CNN", '''print("기준선(가장 흔한 숫자)           :", round(np.bincount(yt).max() / len(yt), 3))
print("초파리: 다층 신경망(64 → 30 → 10):", round(sh[0][0], 3), "| 매개변수", mlp_m.count_params(), "| ±1픽셀 평균", round((sh[-1][0] + sh[1][0]) / 2, 3))
print("주판봇: CNN(합성곱 2 + 풀링)     :", round(sh[0][1], 3), "| 매개변수", cnn_m.count_params(), "| ±1픽셀 평균", round((sh[-1][1] + sh[1][1]) / 2, 3))''',
 [("같은 학습 1,005장 · Adam · 40에포크 · 같은 시험 540장", "sh[0][0]|sh[0][1]", "사진을 한 줄로 펴서 보느냐, 2차원 그대로 보느냐")]),
]

PANEL_DUMP = r'''
import numpy as _n
_hist = lambda h, k: [round(float(v), 4) for v in h[k]]
_hx = lambda a: "".join("0123456789abcdefg"[int(round(max(0, min(1, v)) * 16))] for v in _n.ravel(a))
_fm = [(_n.clip(fmap[:, :, j] / (fmap[:, :, j].max() + 1e-9), 0, 1)).round(2).ravel().tolist() for j in range(16)]
_OUT.write_text(_js.dumps(dict(
    g_sig=[float(v) for v in g_sig], g_relu=[float(v) for v in g_relu],
    deep={k: dict(loss=_hist(v, "loss"), va=_hist(v, "val_accuracy")) for k, v in deep_res.items()},
    init={k: [round(float(x), 4) for x in v] for k, v in init_res.items()},
    drop={str(k): dict(vl=_hist(v[0], "val_loss"), tl=_hist(v[0], "loss"), te=round(float(v[1]), 3)) for k, v in drop_res.items()},
    opt={k: _hist(v, "val_loss") for k, v in opt_res.items()},
    img=_hx(img), y0=int(yt[0]), fv=fv.round(2).ravel().tolist(), fh=fh.round(2).ravel().tolist(), pool=pool.round(2).ravel().tolist(),
    imgs=[_hx(It[i]) for i in range(6)], ys=[int(v) for v in yt[:6]],
    sh={str(k): [round(float(a), 3), round(float(b), 3)] for k, (a, b) in sh.items()}, fmap=_fm,
    pm=int(mlp_m.count_params()), pc=int(cnn_m.count_params()), base=round(float(_n.bincount(yt).max() / len(yt)), 3)), ensure_ascii=False, default=float))
'''
