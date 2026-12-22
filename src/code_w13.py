# -*- coding: utf-8 -*-
TITLE = "13주 — 사진에서 무엇을 어디에서 찾는다: 컴퓨터 비전 응용(탐지·분할·전이학습)"
NB_NAME = "w13_computer_vision"
"""13주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("scene", "분류에서 탐지로 — 숫자 여러 개가 든 장면과 IoU", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import keras
import tensorflow as tf
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
digits = load_digits(); I = digits.images / 16.0; y = digits.target
Ia, It, ya, yt = train_test_split(I, y, test_size=0.3, random_state=42, stratify=y)       # 학습 숫자 1,257장 · 시험 숫자 540장(장면에도 섞지 않음)

def make_scenes(imgs, labs, n, seed):                               # 24 × 24 장면에 숫자 1~3개를 놓는다(연습용 장면)
    r = np.random.default_rng(seed); S = np.zeros((n, 24, 24)); boxes = []
    for k in range(n):
        bx = []
        for c in r.choice(9, r.integers(1, 4), replace=False):     # 3 × 3 자리 중 몇 곳을 골라
            j = r.integers(len(imgs)); gy, gx = divmod(c, 3)
            oy = int(np.clip(gy * 8 + r.integers(-2, 3), 0, 16)); ox = int(np.clip(gx * 8 + r.integers(-2, 3), 0, 16))   # ±2픽셀 흔들어 놓기
            S[k, oy:oy + 8, ox:ox + 8] = np.maximum(S[k, oy:oy + 8, ox:ox + 8], imgs[j]); bx.append((ox, oy, int(labs[j])))
        boxes.append(bx)
    return S, boxes
Sa, Ba = make_scenes(Ia, ya, 1500, 0); St, Bt = make_scenes(It, yt, 300, 1)
print("학습 장면", len(Sa), "· 시험 장면", len(St), "| 시험 장면 속 숫자", sum(len(b) for b in Bt), "개")
print("시험 장면 첫 번째의 상자(왼쪽 위 x, y, 숫자):", Bt[0])

def iou(a, b):                                                      # 8 × 8 상자 둘의 겹침 비율
    ix = max(0, min(a[0] + 8, b[0] + 8) - max(a[0], b[0])); iy = max(0, min(a[1] + 8, b[1] + 8) - max(a[1], b[1]))
    inter = ix * iy; return inter / (64 + 64 - inter)
print("IoU 예: 같은 자리", iou((4, 4), (4, 4)), "| 2픽셀 어긋남", round(iou((4, 4), (6, 4)), 3), "| 2·2픽셀", round(iou((4, 4), (6, 6)), 3), "| 4·4픽셀", round(iou((4, 4), (8, 8)), 3))''',
 [("상자 = (왼쪽 위 x, y, 너비, 높이) + 종류", "bx.append((ox, oy, int(labs[j])))", "탐지는 '무엇'과 '어디'를 함께 답함"),
  ("IoU = 겹친 넓이 / 합친 넓이", "inter / (64 + 64 - inter)", "1이면 똑같은 상자, 0이면 안 겹침 — 보통 0.5 이상이면 맞힌 것으로")]),

("slide", "슬라이딩 윈도우 — 분류기를 장면 위로 밀며 묻는다", '''L = keras.layers
r = np.random.default_rng(2); P, PL = [], []
for S, bx in zip(Sa, Ba):
    for (x, y0, c) in bx: P.append(S[y0:y0 + 8, x:x + 8]); PL.append(c)            # 숫자 자리 조각 → 그 숫자
    for _ in range(5):
        x, y0 = r.integers(0, 17, 2)
        if max(iou((x, y0), b) for b in bx) < 0.5: P.append(S[y0:y0 + 8, x:x + 8]); PL.append(10)   # 어긋난 조각 → 배경(10)
P = np.array(P)[..., None]; PL = np.array(PL)
print("학습 조각", len(P), "개 | 배경 비율", round((PL == 10).mean(), 3))
keras.utils.set_random_seed(0)
clf = keras.Sequential([keras.Input((8, 8, 1)), L.Conv2D(16, 3, padding="same", activation="relu"), L.Conv2D(16, 3, padding="same", activation="relu"),
                        L.MaxPooling2D(2), L.Flatten(), L.Dense(32, activation="relu"), L.Dense(11, activation="softmax")])     # 11주 CNN + 배경 클래스
clf.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"]); clf.fit(P, PL, epochs=15, batch_size=64, verbose=0)

def nms(dets, th=0.3):                                              # 점수 높은 상자부터, 많이 겹치는 상자는 버림
    dets = sorted(dets, key=lambda d: -d[3]); keep = []
    for d in dets:
        if all(iou(d, k) < th for k in keep): keep.append(d)
    return keep
def slide(S, th=0.5, stride=1):
    pos = [(x, y0) for y0 in range(0, 17, stride) for x in range(0, 17, stride)]
    pr = clf.predict(np.array([S[y0:y0 + 8, x:x + 8] for x, y0 in pos])[..., None], verbose=0)
    raw = [(x, y0, int(p[:10].argmax()), float(p[:10].max())) for (x, y0), p in zip(pos, pr) if p[:10].max() >= th]
    return nms(raw), raw, len(pos)
keep0, raw0, nwin = slide(St[0])
print(f"시험 장면 1: 창 {nwin}개를 물어 점수 0.5 이상 {len(raw0)}개 → NMS 뒤 {len(keep0)}개:", [(d[0], d[1], d[2], round(d[3], 2)) for d in keep0])''',
 [("창을 한 픽셀씩 옮기며 분류기에 묻기", "pos = [(x, y0) for y0 in range(0, 17, stride) for x in range(0, 17, stride)]", "17 × 17 = 289번 — 위치를 모르니 모든 곳에 물음"),
  ("배경 클래스", "PL.append(10)", "숫자가 어긋나게 걸친 조각은 '배경'이라고 가르쳐야 엉뚱한 자리에 반응하지 않음"),
  ("NMS: 점수 순으로 남기고 IoU ≥ 0.3인 것은 버림", "if all(iou(d, k) < th for k in keep)", "한 숫자에 겹쳐 생긴 상자 여러 개를 하나로")]),

("evalap", "탐지를 평가한다 — 정밀도·재현율·AP", '''def evaluate(det_fn, scenes, boxes):
    allD, npos = [], 0
    for S, bx in zip(scenes, boxes):
        npos += len(bx); used = set()
        for d in det_fn(S):
            m, best = -1, 0.5
            for i, b in enumerate(bx):
                if i not in used and b[2] == d[2] and iou(d, b) >= best: m, best = i, iou(d, b)   # 같은 숫자 · IoU ≥ 0.5면 맞힘
            if m >= 0: used.add(m)
            allD.append((d[3], int(m >= 0)))
    allD.sort(key=lambda z: -z[0]); tp = np.cumsum([z[1] for z in allD]); fp = np.cumsum([1 - z[1] for z in allD])
    rec = tp / npos; prec = tp / np.maximum(tp + fp, 1)
    ap = np.mean([max([p for p, r_ in zip(prec, rec) if r_ >= t], default=0) for t in np.linspace(0, 1, 11)])   # 11점 평균 정밀도
    return ap, prec, rec
ap_s, prec_s, rec_s = evaluate(lambda S: slide(S)[0], St, Bt)
print(f"슬라이딩 윈도우: AP {ap_s:.3f} | 점수 0.5 이상을 모두 쓸 때 정밀도 {prec_s[-1]:.3f}, 재현율 {rec_s[-1]:.3f}")''',
 [("정밀도 = TP / (TP + FP)", "prec = tp / np.maximum(tp + fp, 1)", "찾았다고 한 것 중 맞은 비율"),
  ("재현율 = TP / (실제 물체 수)", "rec = tp / npos", "실제 물체 중 찾은 비율"),
  ("AP = 재현율 0, 0.1, …, 1에서의 최대 정밀도 평균", "np.mean([max([p for p, r_ in zip(prec, rec) if r_ >= t]", "점수 기준을 바꿔 가며 정밀도·재현율 곡선의 넓이")]),

("grid", "한 번에 보는 탐지 — 격자마다 '있나·무엇·어디'를 함께", '''def grid_targets(boxes):                                             # 3 × 3 격자 구역마다 (있음, 숫자 10개, 중심 어긋남 dx, dy)
    T = np.zeros((len(boxes), 3, 3, 13))
    for k, bx in enumerate(boxes):
        for (x, y0, c) in bx:
            cx, cy = x + 4, y0 + 4; gi, gj = min(cy // 8, 2), min(cx // 8, 2)
            T[k, gi, gj, 0] = 1; T[k, gi, gj, 1 + c] = 1; T[k, gi, gj, 11] = (cx - (gj * 8 + 4)) / 4; T[k, gi, gj, 12] = (cy - (gi * 8 + 4)) / 4
    return T
Ta = grid_targets(Ba)
def grid_loss(t, p):
    obj = t[..., 0]
    l_obj = tf.reduce_mean(keras.losses.binary_crossentropy(obj[..., None], tf.sigmoid(p[..., :1])))                      # 있나
    l_cls = tf.reduce_sum(tf.nn.softmax_cross_entropy_with_logits(t[..., 1:11], p[..., 1:11]) * obj) / tf.maximum(tf.reduce_sum(obj), 1)   # 무엇(있는 구역만)
    l_box = tf.reduce_sum(tf.reduce_sum(tf.square(t[..., 11:] - tf.tanh(p[..., 11:])), -1) * obj) / tf.maximum(tf.reduce_sum(obj), 1)    # 어디(있는 구역만)
    return l_obj + l_cls + l_box
keras.utils.set_random_seed(0)
inp = keras.Input((24, 24, 1)); h = L.Conv2D(16, 3, padding="same", activation="relu")(inp); h = L.Conv2D(16, 3, padding="same", activation="relu")(h); h = L.MaxPooling2D(2)(h)
h = L.Conv2D(32, 3, padding="same", activation="relu")(h); h = L.MaxPooling2D(2)(h); h = L.Conv2D(32, 3, padding="same", activation="relu")(h); h = L.MaxPooling2D(2)(h)
grid = keras.Model(inp, L.Conv2D(13, 1)(h)); grid.compile(keras.optimizers.Adam(0.003), grid_loss)       # 24 × 24 → 3 × 3 × 13
grid.fit(Sa[..., None], Ta, epochs=40, batch_size=32, verbose=0)
def grid_detect(S, th=0.5):
    o = grid.predict(S[None, ..., None], verbose=0)[0]; dets = []
    for i in range(3):
        for j in range(3):
            po = 1 / (1 + np.exp(-o[i, j, 0])); pc = np.exp(o[i, j, 1:11] - o[i, j, 1:11].max()); pc /= pc.sum(); c = int(pc.argmax())
            if po * pc[c] >= th:
                dx, dy = np.tanh(o[i, j, 11:]); dets.append((j * 8 + dx * 4, i * 8 + dy * 4, c, float(po * pc[c])))
    return dets
ap_g, prec_g, rec_g = evaluate(grid_detect, St, Bt)
print("격자 탐지기 매개변수", grid.count_params(), "| 장면 하나에 신경망 1번(슬라이딩 윈도우는", nwin, "번)")
print(f"격자 탐지기: AP {ap_g:.3f} | 정밀도 {prec_g[-1]:.3f}, 재현율 {rec_g[-1]:.3f}")''',
 [("출력 3 × 3 × (1 + 10 + 2)", "L.Conv2D(13, 1)(h)", "격자 구역마다 있을 확률 · 숫자 확률 · 중심 위치를 한 번에(YOLO의 생각)"),
  ("손실 = 있음(BCE) + 무엇(CE, 있는 구역만) + 어디(제곱 오차, 있는 구역만)", "return l_obj + l_cls + l_box", "세 가지 질문을 하나의 신경망으로 함께 배움")]),

("segment", "분할 — 픽셀마다 무엇인지", '''def seg_targets(imgs, labs, n, seed):                               # 같은 장면을 만들며 픽셀마다 정답(숫자 0~9, 배경 10)
    r = np.random.default_rng(seed); M = np.full((n, 24, 24), 10)
    for k in range(n):
        for c in r.choice(9, r.integers(1, 4), replace=False):
            j = r.integers(len(imgs)); gy, gx = divmod(c, 3)
            oy = int(np.clip(gy * 8 + r.integers(-2, 3), 0, 16)); ox = int(np.clip(gx * 8 + r.integers(-2, 3), 0, 16))
            patch = M[k, oy:oy + 8, ox:ox + 8]; patch[imgs[j] > 0.25] = labs[j]
    return M
Ma, Mt = seg_targets(Ia, ya, 1500, 0), seg_targets(It, yt, 300, 1)
keras.utils.set_random_seed(0)
fcn = keras.Sequential([keras.Input((24, 24, 1))] + [L.Conv2D(32, 3, padding="same", activation="relu") for _ in range(4)] + [L.Conv2D(11, 1, activation="softmax")])   # 완전 합성곱: 크기 유지
fcn.compile(keras.optimizers.Adam(0.003), "sparse_categorical_crossentropy"); fcn.fit(Sa[..., None], Ma, epochs=15, batch_size=32, verbose=0)
pm = fcn.predict(St[..., None], verbose=0).argmax(-1)
ious = [((pm == c) & (Mt == c)).sum() / max(((pm == c) | (Mt == c)).sum(), 1) for c in range(11)]
print("픽셀 정확도", round((pm == Mt).mean(), 3), "| 배경 픽셀 비율", round((Mt == 10).mean(), 3))
print("클래스별 IoU(0~9, 배경):", np.round(ious, 2), "| 숫자 10개 평균", round(np.mean(ious[:10]), 3))
print("(참고) 모든 픽셀을 배경이라고 하면 픽셀 정확도", round((Mt == 10).mean(), 3), "— 숫자 IoU는 모두 0")''',
 [("출력 24 × 24 × 11 (픽셀마다 소프트맥스)", 'L.Conv2D(11, 1, activation="softmax")', "풀링 없이 크기를 유지하는 완전 합성곱 신경망"),
  ("클래스별 IoU = 겹친 픽셀 / 합친 픽셀", "((pm == c) & (Mt == c)).sum() / max(((pm == c) | (Mt == c)).sum(), 1)", "배경이 대부분이라 픽셀 정확도만 보면 속음")]),

("transfer", "전이학습과 증강 — 배운 필터를 새 일에 빌려 쓴다", '''base_idx = ya < 5; new_tr = np.concatenate([np.where(ya == c)[0][:10] for c in range(5, 10)])   # 0~4로 배우고, 5~9는 숫자마다 10장만
te_new = yt >= 5
def small_cnn(freeze_from=None):
    keras.utils.set_random_seed(0)
    feat = keras.Sequential([keras.Input((8, 8, 1)), L.Conv2D(16, 3, padding="same", activation="relu"), L.Conv2D(16, 3, padding="same", activation="relu"), L.MaxPooling2D(2), L.Flatten()])
    if freeze_from is not None:
        feat.set_weights(freeze_from.get_weights()); feat.trainable = False                     # 0~4에서 배운 필터를 얼려 그대로
    m = keras.Sequential([feat, L.Dense(32, activation="relu"), L.Dense(5, activation="softmax")]); m.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
    return m, feat
src, src_feat = small_cnn(); src.fit(Ia[base_idx][..., None], ya[base_idx], epochs=15, batch_size=32, verbose=0)   # 원래 일: 0~4
scratch, _ = small_cnn(); scratch.fit(Ia[new_tr][..., None], ya[new_tr] - 5, epochs=60, batch_size=10, verbose=0)
tl, _ = small_cnn(freeze_from=src_feat); tl.fit(Ia[new_tr][..., None], ya[new_tr] - 5, epochs=60, batch_size=10, verbose=0)
acc_scratch = scratch.evaluate(It[te_new][..., None], yt[te_new] - 5, verbose=0)[1]; acc_tl = tl.evaluate(It[te_new][..., None], yt[te_new] - 5, verbose=0)[1]
print(f"5~9를 숫자마다 10장으로: 처음부터 {acc_scratch:.3f} | 0~4에서 배운 필터를 빌림(전이학습) {acc_tl:.3f}  (시험 {te_new.sum()}장)")
aug = np.concatenate([np.roll(Ia[new_tr], s, axis=2) for s in (-1, 0, 1)]); aug_y = np.tile(ya[new_tr] - 5, 3)                 # 증강: 좌우 1픽셀 옮긴 복사본
tla, _ = small_cnn(freeze_from=src_feat); tla.fit(aug[..., None], aug_y, epochs=60, batch_size=10, verbose=0)
acc_tla = tla.evaluate(It[te_new][..., None], yt[te_new] - 5, verbose=0)[1]
print(f"전이학습 + 좌우 1픽셀 증강(학습 사진 50 → 150장): {acc_tla:.3f}")''',
 [("특징 추출부를 얼리고(trainable = False) 새 출력층만 학습", "feat.trainable = False", "많은 데이터로 배운 필터를 적은 데이터 일에 빌림"),
  ("증강: 정답이 같은 변형(이동·회전 등)을 학습 데이터에 추가", "np.roll(Ia[new_tr], s, axis=2)", "옮겨도 같은 숫자 — 데이터를 늘리고 이동에 강하게")]),

("duel", "담판 — 슬라이딩 윈도우 대 격자 한 번에(숫자 탐지)", '''mode = int(np.bincount(ya).argmax())
ap_b = evaluate(lambda S: [(j * 8, i * 8, mode, 1.0) for i in range(3) for j in range(3)], St, Bt)[0]    # 기준선: 아홉 자리 모두에 가장 흔한 숫자
print("기준선(아홉 자리 모두 가장 흔한 숫자):  AP", round(ap_b, 3))
print("초파리: 슬라이딩 윈도우 + NMS     : AP", round(ap_s, 3), "| 장면당 신경망", nwin, "번 | 분류기 매개변수", clf.count_params())
print("주판봇: 격자 탐지기(한 번에)       : AP", round(ap_g, 3), "| 장면당 신경망 1번 | 매개변수", grid.count_params())''',
 [("같은 학습 장면 1,500개에서 만든 데이터, 같은 시험 장면 300개, 같은 AP(IoU ≥ 0.5)", "ap_s|ap_g", "분류기를 모든 곳에 묻기 대 탐지 자체를 배우기")]),
]

PANEL_DUMP = r'''
import numpy as _n
_hx = lambda a: "".join("0123456789abcdefg"[int(round(max(0, min(1, v)) * 16))] for v in _n.ravel(a))
_ex = []
for k in range(6):
    _ex.append(dict(img=_hx(St[k]), gt=[list(b) for b in Bt[k]], sl=[[int(d[0]), int(d[1]), d[2], round(d[3], 2)] for d in slide(St[k])[0]],
                    gr=[[round(float(d[0]), 1), round(float(d[1]), 1), d[2], round(d[3], 2)] for d in grid_detect(St[k])], seg="".join("0123456789a"[v] for v in pm[k].ravel())))
_raw = slide(St[0])[1]
_OUT.write_text(_js.dumps(dict(ex=_ex, raw0=[[int(d[0]), int(d[1]), d[2], round(d[3], 2)] for d in _raw], nwin=nwin,
    pr_s=[[round(float(r_), 3), round(float(p_), 3)] for r_, p_ in zip(rec_s[::3], prec_s[::3])], pr_g=[[round(float(r_), 3), round(float(p_), 3)] for r_, p_ in zip(rec_g[::2], prec_g[::2])],
    ap_s=round(float(ap_s), 3), ap_g=round(float(ap_g), 3), p_s=round(float(prec_s[-1]), 3), r_s=round(float(rec_s[-1]), 3), p_g=round(float(prec_g[-1]), 3), r_g=round(float(rec_g[-1]), 3),
    ious=[round(float(v), 3) for v in ious], pixacc=round(float((pm == Mt).mean()), 3), bgfrac=round(float((Mt == 10).mean()), 3),
    tl=dict(scratch=round(float(acc_scratch), 3), tl=round(float(acc_tl), 3), tla=round(float(acc_tla), 3), n=int(te_new.sum())),
    pc=int(clf.count_params()), pg=int(grid.count_params()), ap_b=round(float(ap_b), 3), npos=int(sum(len(b) for b in Bt))), ensure_ascii=False, default=float))
'''
