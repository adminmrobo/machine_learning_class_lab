# -*- coding: utf-8 -*-
"""과정 애니메이션(장면 종류 "proc") — 각 단계의 '숫자로 한 번 해 보기' 계산을 한 단계씩 그림으로.
숫자는 여기서 직접 계산하거나(작은 숫자 예), 노트북이 낸 out/*_panel.json에서 읽습니다."""
import json, math
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent

def P(name):
    try: return json.loads((ROOT / "out" / f"{name}_panel.json").read_text(encoding="utf-8"))
    except FileNotFoundError: return {}

def f(v, d=3):
    s = f"{v:.{d}f}"
    return s.replace("-", "−")

# ---------------- 도형
def box(x, y, w, h, t="", fill="panel", st="teal", tc="txt", fs=13): return ["r", x, y, w, h, fill, st, t, tc, fs]
def dot(x, y, r=7, fill="teal", st=None, t=None): return ["c", x, y, r, fill, st, t]
def tx(x, y, s, fs=13, c="txt", a="middle", w=None): return ["t", x, y, s, fs, c, a, w]
def ln(x1, y1, x2, y2, c="line", w=1.6, d=None): return ["l", x1, y1, x2, y2, c, w, d]
def ar(x1, y1, x2, y2, c="soft", w=1.8): return ["a", x1, y1, x2, y2, c, w]
def poly(pts, c="teal", w=2, fill=None): return ["p", [v for p in pts for v in p], c, w, fill]
def mv(x1, y1, x2, y2, r=7, c="yellow", t=None): return ["mv", x1, y1, x2, y2, r, c, t]
def eq(x, y, s, fs=15, c="yellow", a="start"): return tx(x, y, s, fs, c, a, 700)

class Sc:
    def __init__(self, name, lv, sec=3.2):
        self.name, self.lv, self.sec, self.steps, self._bg = name, lv, sec, [], []
    def bg(self, *d): self._bg += list(d); return self
    def step(self, cap, *d, clr=False):
        self.steps.append(dict(d=list(d), clr=clr, c=cap)); return self
    def out(self):
        n = len(self.steps)
        return dict(t="proc", name=self.name, lv=self.lv, dur=round(self.sec * n, 1), bg=self._bg,
                    steps=[dict(d=s["d"], clr=s["clr"]) for s in self.steps], cap=[[round(k / n, 4), s["c"]] for k, s in enumerate(self.steps)])

def plane(x0, y0, w, h, xr, yr):
    X = lambda v: x0 + w * (v - xr[0]) / (xr[1] - xr[0]); Y = lambda v: y0 + h - h * (v - yr[0]) / (yr[1] - yr[0])
    return X, Y, [box(x0, y0, w, h, "", "#0f172a", "grid")]

def bars_v(x0, ybase, vals, labels, vmax, w=46, gap=18, h=150, cols=None, fmt=lambda v: f(v, 3)):
    out = []
    for i, v in enumerate(vals):
        x = x0 + i * (w + gap); hh = h * v / vmax; c = (cols or ["teal"] * len(vals))[i]
        out += [box(x, ybase - hh, w, hh, "", c, None), tx(x + w / 2, ybase - hh - 6, fmt(v), 12, c), tx(x + w / 2, ybase + 16, labels[i], 11, "soft")]
    return out

# =========================================================== 1주
def w01():
    S = []
    # 거리로 판정
    X, Y, bg = plane(40, 40, 260, 260, [-0.5, 2.6], [-0.5, 2.0])
    s = Sc("과정: 평균까지 거리로 판정한다(손계산)", 2).bg(*bg)
    s.step("도미 평균 (2.0, 1.5), 농어 평균 (0, 0), 새 물고기 z = (1.2, 1.0) — 작은 숫자로 만든 예입니다.",
           dot(X(2.0), Y(1.5), 9, "teal", None, ""), tx(X(2.0), Y(1.5) - 14, "도미 평균", 12, "teal"),
           dot(X(0), Y(0), 9, "orange"), tx(X(0) + 4, Y(0) - 14, "농어 평균", 12, "orange"), dot(X(1.2), Y(1.0), 7, "yellow"), tx(X(1.2) + 10, Y(1.0) + 18, "z", 13, "yellow", "start"))
    s.step("도미 평균까지: 차이를 제곱해 더합니다.", ln(X(1.2), Y(1.0), X(2.0), Y(1.5), "teal", 2.5),
           eq(330, 100, "도미까지 거리²", 14, "teal"), eq(330, 128, "(1.2 − 2.0)² + (1.0 − 1.5)²", 15, "txt"), eq(330, 156, "= 0.64 + 0.25 = 0.89", 16))
    s.step("농어 평균까지도 같은 계산.", ln(X(1.2), Y(1.0), X(0), Y(0), "orange", 2.5),
           eq(330, 200, "농어까지 거리²", 14, "orange"), eq(330, 228, "1.2² + 1.0²", 15, "txt"), eq(330, 256, "= 1.44 + 1.00 = 2.44", 16))
    s.step("0.89 < 2.44 — 더 가까운 도미로 판정합니다. 규칙을 사람이 쓰지 않고 데이터의 평균이 정했습니다.",
           box(330, 280, 270, 40, "가까운 쪽: 도미", "teal", None, "#0b1220", 16), dot(X(1.2), Y(1.0), 9, "teal", "yellow"))
    S.append(s.out())
    # 사영
    s = Sc("과정: 방향 w로 그림자를 만든다(사영)", 4)
    X, Y, bg = plane(40, 30, 280, 290, [-0.3, 2.8], [-0.3, 2.8]); s.bg(*bg)
    s.step("점 x = (1, 2)와 길이 1인 방향 w = (0.6, 0.8) — 작은 숫자로 만든 예입니다.",
           ar(X(0), Y(0), X(0.6 * 2.6), Y(0.8 * 2.6), "cyan", 2), tx(X(1.6), Y(2.25), "w 방향", 12, "cyan"), dot(X(1), Y(2), 7, "yellow"), tx(X(1) - 10, Y(2) - 10, "x = (1, 2)", 12, "yellow", "end"))
    py = 2.2; px, pyy = 0.6 * py, 0.8 * py
    s.step("x에서 w 방향 직선으로 수직선을 내리면 그림자가 생깁니다.", ln(X(1), Y(2), X(px), Y(pyy), "yellow", 1.6, "4 4"), dot(X(px), Y(pyy), 6, "orange"))
    s.step("그림자의 위치(길이)는 내적 하나로 계산됩니다.", eq(350, 110, "y = w · x", 16, "txt"), eq(350, 140, "= 0.6 × 1 + 0.8 × 2", 15, "txt"), eq(350, 172, "= 2.2", 18))
    s.step("w = (6, 8)처럼 길이가 10이면 y = 22 — 방향은 같은데 값만 10배. 그래서 방향의 길이를 1로 맞춥니다.",
           eq(350, 220, "w = (6, 8) → y = 22 (10배)", 15, "orange"), eq(350, 250, "‖w‖ = √(0.36 + 0.64) = 1", 15, "teal"))
    S.append(s.out())
    # 교차검증
    D = P("w01"); CV = D.get("cv", [0.6] * 5); m = sum(CV) / len(CV)
    s = Sc("과정: 5겹 교차검증 — 돌아가며 시험을 맡는다", 5, 2.6)
    s.bg(*[tx(70, 70 + i * 46 + 20, f"{i + 1}회", 12, "soft", "end") for i in range(5)])
    for i in range(5):
        row = []
        for j in range(5):
            row.append(box(84 + j * 74, 66 + i * 46, 70, 34, "시험" if i == j else "학습", "orange" if i == j else "#1e293b", None, "#0b1220" if i == j else "soft", 12))
        row += [tx(470, 66 + i * 46 + 22, f"정확도 {f(CV[i])}", 13, "yellow", "start", 700)]
        s.step(f"{i + 1}회: {i + 1}번째 묶음으로 시험하고, 나머지 네 묶음으로 학습합니다. 정확도 {f(CV[i])}.", *row)
    s.step(f"다섯 번의 평균 = ({' + '.join(f(v) for v in CV)}) ÷ 5 = {f(m)}. 묶음마다 {f(max(CV) - min(CV))}나 흔들려, 한 번만 재면 운에 좌우됩니다.",
           box(84, 304, 366, 38, f"평균 {f(m)}", "teal", None, "#0b1220", 16))
    S.append(s.out())
    return S

# =========================================================== 2주
def w02():
    S = []
    s = Sc("과정: 사전확률이 판정 문턱을 옮긴다", 2)
    s.step("r = 0.43인 물고기. 밀도(우도)는 도미 6.36, 파르키 19.0 — 노트북 학습 데이터의 정규분포로 계산한 값입니다.",
           *bars_v(80, 300, [6.36, 19.0], ["도미 밀도", "파르키 밀도"], 20, 70, 40, 200, ["teal", "orange"], lambda v: f(v, 2)))
    s.step("우도비 = 도미 밀도 ÷ 파르키 밀도.", eq(300, 110, "우도비 = 6.36 ÷ 19.0", 16, "txt"), eq(300, 140, "≈ 0.334", 18))
    s.step("사전확률이 같으면 문턱은 1. 0.334 < 1 → 파르키로 판정.", eq(300, 190, "문턱(사전확률 같음) = 1", 15, "soft"), eq(300, 216, "0.334 < 1 → 파르키", 15, "orange"))
    s.step("도미가 세 배 흔하면(0.75 : 0.25) 문턱 = 0.25 ÷ 0.75 = 0.333. 0.334 > 0.333 → 아슬아슬하게 도미. 흔한 쪽으로 경계가 밀렸습니다.",
           eq(300, 262, "문턱 = 0.25 ÷ 0.75 = 0.333", 15, "teal"), box(300, 280, 300, 40, "0.334 > 0.333 → 도미", "teal", None, "#0b1220", 15))
    S.append(s.out())
    s = Sc("과정: 판별함수 값이 큰 쪽으로", 3)
    X, Y, bg = plane(40, 40, 260, 260, [-0.6, 2.6], [-0.8, 1.8]); s.bg(*bg)
    s.step("σ² = 1, 평균 μ_A = (0, 0), μ_B = (2, 1), 사전확률 같음, 새 점 x = (1.2, 0.4) — 작은 숫자로 만든 예.",
           dot(X(0), Y(0), 9, "teal"), tx(X(0), Y(0) - 14, "A", 13, "teal"), dot(X(2), Y(1), 9, "orange"), tx(X(2), Y(1) - 14, "B", 13, "orange"), dot(X(1.2), Y(0.4), 7, "yellow"))
    s.step("l_A = −‖x − μ_A‖² ÷ 2", ln(X(1.2), Y(0.4), X(0), Y(0), "teal", 2.2), eq(320, 110, "l_A = −(1.2² + 0.4²) ÷ 2", 15, "txt"), eq(320, 138, "= −(1.44 + 0.16) ÷ 2 = −0.80", 15, "teal"))
    s.step("l_B = −‖x − μ_B‖² ÷ 2", ln(X(1.2), Y(0.4), X(2), Y(1), "orange", 2.2), eq(320, 186, "l_B = −(0.8² + 0.6²) ÷ 2", 15, "txt"), eq(320, 214, "= −(0.64 + 0.36) ÷ 2 = −0.50", 15, "orange"))
    s.step("−0.50 > −0.80 — 판별함수가 큰 B로 판정합니다. 거리가 가까운 쪽과 같은 결론입니다.", box(320, 250, 280, 40, "l_B가 더 큼 → B", "orange", None, "#0b1220", 15))
    S.append(s.out())
    s = Sc("과정: K-NN — 이웃을 거리순으로 세워 투표", 5, 2.8)
    cx, cy = 180, 190; nb = [("농어", 40, 150), ("로치", 62, 30), ("농어", 84, 110), ("농어", 106, 300), ("로치", 128, 250)]
    s.bg(dot(cx, cy, 8, "yellow"), tx(cx, cy + 26, "새 물고기", 12, "yellow"))
    pts = []
    for i, (sp, r, ang) in enumerate(nb):
        a = math.radians(ang); pts.append((cx + r * math.cos(a), cy - r * math.sin(a), sp))
    s.step("새 물고기 둘레의 물고기들 — 가까운 순서로 번호를 붙입니다.", *[d for i, (x, y, sp) in enumerate(pts) for d in (dot(x, y, 8, "orange" if sp == "농어" else "cyan", None, str(i + 1)),)],
           tx(380, 70, "가까운 순서", 13, "soft", "start"), *[tx(380, 98 + i * 24, f"{i + 1}. {sp}", 13, "orange" if sp == "농어" else "cyan", "start") for i, (_, _, sp) in enumerate(pts)])
    for K, res, cnt in [(1, "농어", "농어 1"), (3, "농어", "농어 2 : 로치 1"), (5, "농어", "농어 3 : 로치 2")]:
        rr = nb[K - 1][1] + 8
        s.step(f"K = {K}: 가장 가까운 {K}마리의 다수결 → {cnt} → {res}.", ["c", cx, cy, rr, "none", "yellow", None],
               box(500, 90 + (K // 2) * 54, 120, 40, f"K={K}: {res}", "orange", None, "#0b1220", 14))
    s.step("이웃 순서가 (로치, 농어, 농어, …)였다면 K = 1은 로치 — K에 따라 판정이 바뀔 수 있습니다.", tx(380, 330, "K는 교차검증으로 고릅니다.", 13, "yellow", "start", 700))
    S.append(s.out())
    return S

# =========================================================== 3주
def w03():
    S = []
    xs, ys = np.array([1, 2, 3.]), np.array([1, 2, 4.])
    Sx, Sy, Sxy, Sxx = xs.sum(), ys.sum(), (xs * ys).sum(), (xs ** 2).sum()
    w1 = (3 * Sxy - Sx * Sy) / (3 * Sxx - Sx ** 2); w0 = (Sy - w1 * Sx) / 3
    X, Y, bg = plane(40, 40, 250, 270, [0.4, 3.6], [0, 4.6])
    s = Sc("과정: 오차 제곱 합이 가장 작은 직선", 2).bg(*bg, *[dot(X(a), Y(b), 7, "yellow") for a, b in zip(xs, ys)])
    s.step("세 점 (1, 1), (2, 2), (3, 4) — 작은 숫자로 만든 예. 어떤 직선이 '가장 잘' 지날까요?", tx(330, 90, "점 세 개", 14, "soft", "start"))
    r1 = ys - xs
    s.step(f"직선 y = x를 그어 보면 세로 오차는 {', '.join(f(v, 0) for v in r1)} → 제곱 합 {f((r1 ** 2).sum(), 2)}.",
           ln(X(0.4), Y(0.4), X(3.6), Y(3.6), "orange", 2), *[ln(X(a), Y(b), X(a), Y(a), "orange", 1.4, "3 3") for a, b in zip(xs, ys)], eq(330, 120, f"y = x : 제곱 합 {f((r1 ** 2).sum(), 2)}", 15, "orange"))
    yh = w0 + w1 * xs; r2 = ys - yh
    s.step(f"최소제곱 공식: w₁ = (3Σxy − ΣxΣy) ÷ (3Σx² − (Σx)²) = (3×{Sxy:.0f} − {Sx:.0f}×{Sy:.0f}) ÷ (3×{Sxx:.0f} − {Sx:.0f}²) = {f(w1, 2)}, w₀ = {f(w0, 3)}.",
           eq(330, 170, f"w₁ = (51 − 42) ÷ (42 − 36) = {f(w1, 2)}", 14, "txt"), eq(330, 196, f"w₀ = (7 − 1.5 × 6) ÷ 3 = {f(w0, 3)}", 14, "txt"))
    s.step(f"이 직선의 오차 {', '.join(f(v, 3) for v in r2)} → 제곱 합 {f((r2 ** 2).sum(), 3)}. 다른 어떤 직선보다 작습니다.",
           ln(X(0.4), Y(w0 + w1 * 0.4), X(3.6), Y(w0 + w1 * 3.6), "teal", 2.6), *[ln(X(a), Y(b), X(a), Y(h), "teal", 1.4, "3 3") for a, b, h in zip(xs, ys, yh)],
           box(330, 230, 270, 40, f"제곱 합 {f((r2 ** 2).sum(), 3)} (최소)", "teal", None, "#0b1220", 15))
    S.append(s.out())
    sig = lambda z: 1 / (1 + math.exp(-z))
    X, Y, bg = plane(40, 40, 300, 260, [-4, 4], [-0.05, 1.05])
    s = Sc("과정: 직선 점수를 시그모이드로 확률로 바꾼다", 5).bg(*bg, poly([(X(v), Y(sig(2 * v + 1))) for v in np.linspace(-4, 4, 60)], "soft", 1.6), ln(X(-4), Y(.5), X(4), Y(.5), "line", 1, "4 4"), tx(X(-3.9), Y(.5) - 6, "0.5", 11, "soft", "start"))
    s.step("m = 2, b = 1인 직선 점수 z = 2x + 1을 φ(z) = 1 ÷ (1 + e⁻ᶻ)에 넣습니다(작은 숫자로 만든 예).", eq(370, 90, "z = 2x + 1", 16, "txt"), eq(370, 120, "φ(z) = 1 ÷ (1 + e⁻ᶻ)", 16, "txt"))
    for xv, cl in [(-2, "cyan"), (0, "yellow"), (2, "orange")]:
        z = 2 * xv + 1
        s.step(f"x = {xv} → z = {z} → φ({z}) = {f(sig(z))}.", mv(X(xv), Y(0), X(xv), Y(sig(z)), 7, cl), eq(370, 170 + 34 * [-2, 0, 2].index(xv), f"x = {xv}: φ({z}) = {f(sig(z))}", 15, cl))
    s.step("점수는 −∞~∞이지만 확률은 0~1 사이. 0.5를 넘으면 '그렇다'로 판정합니다.", box(370, 280, 230, 38, "0.5보다 크면 1", "teal", None, "#0b1220", 14))
    S.append(s.out())
    s = Sc("과정: 최대우도 — 기울기 쪽으로 한 걸음", 6)
    s.step("한 마리: 표준화한 x = 1, 정답 t = 1. 처음 무게 w = (0, 0) — 작은 숫자로 만든 예.", box(40, 60, 160, 46, "x = 1, t = 1", "#1e293b", "cyan", "txt", 15), box(240, 60, 160, 46, "w = (0, 0)", "#1e293b", "teal", "txt", 15))
    s.step("p = φ(w₀ + w₁x) = φ(0) = 0.5 — 반반이라고 봅니다.", ar(200, 83, 240, 83), eq(40, 150, "p = φ(0 + 0 × 1) = 0.5", 16, "txt"))
    s.step("로그 우도의 기울기 = (t − p) × (1, x) = (1 − 0.5) × (1, 1) = (0.5, 0.5).", eq(40, 190, "기울기 = (t − p)(1, x) = (0.5, 0.5)", 16, "orange"))
    s.step("학습률 1로 한 걸음: w = (0.5, 0.5). 새 p = φ(1) = 0.731 — 정답 1에 가까워졌습니다.", eq(40, 230, "w ← (0, 0) + 1 × (0.5, 0.5) = (0.5, 0.5)", 16, "teal"),
           *bars_v(460, 300, [0.5, sig(1)], ["처음 p", "한 걸음 뒤 p"], 1, 56, 30, 160, ["soft", "teal"]))
    S.append(s.out())
    return S

# =========================================================== 4주
def w04():
    S = []
    pts = [1, 2, 3, 8, 9, 10]; X = lambda v: 60 + 50 * v
    s = Sc("과정: K-평균 — 묶고, 대표를 옮기고, 다시 묶는다", 2, 3.0)
    s.bg(ln(40, 200, 600, 200, "line", 1.4), *[tx(X(v), 222, str(v), 12, "soft") for v in range(0, 12)], *[dot(X(v), 200, 8, "#64748b") for v in pts])
    def assign(c):
        return [0 if abs(v - c[0]) <= abs(v - c[1]) else 1 for v in pts]
    def frame(c, lab, txt):
        cols = ["teal", "orange"]
        return [*[dot(X(v), 200, 8, cols[l]) for v, l in zip(pts, lab)], *[d for k in range(2) for d in (["r", X(c[k]) - 3, 150, 6, 40, cols[k], None, "", None, 12], tx(X(c[k]), 140, f"대표 {f(c[k], 1)}", 12, cols[k]))], eq(40, 290, txt, 15, "txt")]
    c = [1, 2]
    s.step("1차원 점 1, 2, 3, 8, 9, 10. 대표 두 개를 1과 2에서 시작합니다(작은 숫자로 만든 예).", *frame(c, [0, 1, 1, 1, 1, 1], "대표 = 1, 2"), clr=True)
    lab = assign(c)
    s.step("① 묶기: 각 점을 가까운 대표에 붙입니다 — 1만 왼쪽, 나머지는 2 쪽.", *frame(c, lab, "묶음: {1} / {2, 3, 8, 9, 10}"), clr=True)
    c = [np.mean([v for v, l in zip(pts, lab) if l == k]) for k in range(2)]
    s.step(f"② 옮기기: 대표를 묶음의 평균으로 — (2 + 3 + 8 + 9 + 10) ÷ 5 = {f(c[1], 1)}.", *frame(c, lab, f"대표 = 1, {f(c[1], 1)}"), clr=True)
    lab = assign(c)
    s.step("① 다시 묶기: 2·3은 1이 더 가까워 왼쪽으로 넘어갑니다.", *frame(c, lab, "묶음: {1, 2, 3} / {8, 9, 10}"), clr=True)
    c = [np.mean([v for v, l in zip(pts, lab) if l == k]) for k in range(2)]
    s.step(f"② 다시 옮기기: 대표 = {f(c[0], 1)}, {f(c[1], 1)}. 다시 묶어도 바뀌지 않으니 멈춥니다.", *frame(c, lab, f"대표 = {f(c[0], 1)}, {f(c[1], 1)} — 멈춤"), clr=True)
    S.append(s.out())
    s = Sc("과정: 실루엣 — 내 군집과 옆 군집 거리 비교", 4)
    s.step("a = 내 군집 안 평균 거리, b = 가장 가까운 다른 군집까지 평균 거리. s = (b − a) ÷ max(a, b).", eq(40, 90, "s = (b − a) ÷ max(a, b)", 18, "yellow"))
    s.step("a = 1, b = 3이면 s = (3 − 1) ÷ 3 = 0.667 — 내 군집이 훨씬 가깝습니다.", *bars_v(60, 300, [1, 3], ["a", "b"], 3.5, 50, 20, 140, ["teal", "orange"], lambda v: f(v, 0)), eq(230, 200, "s = (3 − 1) ÷ 3 = 0.667", 15, "teal"))
    s.step("a = 2, b = 1이면 s = (1 − 2) ÷ 2 = −0.5 — 옆 군집이 더 가까움, 잘못 묶인 점입니다(작은 숫자로 만든 예).", *bars_v(480, 300, [2, 1], ["a", "b"], 3.5, 50, 20, 140, ["teal", "orange"], lambda v: f(v, 0)), eq(230, 240, "s = (1 − 2) ÷ 2 = −0.5", 15, "red"))
    S.append(s.out())
    s = Sc("과정: 계층적 군집화 — 가장 가까운 둘부터 합친다", 5, 3.0)
    P1 = {"A": 0, "B": 1, "C": 4, "D": 5, "E": 11}; X = lambda v: 60 + 46 * v; base = 300
    s.bg(ln(40, base, 600, base, "line", 1.2), *[d for k, v in P1.items() for d in (dot(X(v), base, 8, "teal"), tx(X(v), base + 24, f"{k}={v}", 12, "soft"))])
    s.step("1차원 점 A = 0, B = 1, C = 4, D = 5, E = 11(작은 숫자로 만든 예). 거리가 가장 가까운 짝부터 합칩니다.", tx(40, 60, "합친 높이 = 그때의 거리", 13, "soft", "start"))
    H = lambda d: base - 26 * d
    s.step("A·B(거리 1)와 C·D(거리 1)를 합칩니다.", poly([(X(0), base), (X(0), H(1)), (X(1), H(1)), (X(1), base)], "yellow", 2), poly([(X(4), base), (X(4), H(1)), (X(5), H(1)), (X(5), base)], "yellow", 2))
    s.step("{A, B}와 {C, D}의 거리: 최단 연결이면 |1 − 4| = 3, 최장 연결이면 |0 − 5| = 5. 여기서는 최단 연결.", poly([(X(.5), H(1)), (X(.5), H(3)), (X(4.5), H(3)), (X(4.5), H(1))], "orange", 2), eq(300, 110, "최단 3 · 최장 5", 15, "orange"))
    s.step("마지막으로 E: {A, B, C, D}에서 가장 가까운 D까지 11 − 5 = 6. 이 그림이 덴드로그램입니다 — 원하는 높이에서 자르면 군집 수가 정해집니다.",
           poly([(X(2.5), H(3)), (X(2.5), H(6)), (X(11), H(6)), (X(11), base)], "cyan", 2), ln(40, H(4.5), 600, H(4.5), "red", 1.4, "6 4"), tx(600, H(4.5) - 6, "여기서 자르면 2개", 12, "red", "end"))
    S.append(s.out())
    return S

# =========================================================== 5주
def w05():
    S = []
    s = Sc("과정: 방향 두 개로 3차원을 2차원으로", 2)
    s.step("x = (2, 1, 3)을 방향 w₁ = (1, 0, 0), w₂ = (0, 0.6, 0.8)로 사영합니다(작은 숫자로 만든 예).",
           box(40, 70, 170, 44, "x = (2, 1, 3)", "#1e293b", "yellow", "yellow", 15), box(250, 60, 200, 34, "w₁ = (1, 0, 0)", "#1e293b", "teal", "teal", 14), box(250, 104, 200, 34, "w₂ = (0, 0.6, 0.8)", "#1e293b", "orange", "orange", 14))
    s.step("y₁ = w₁ · x = 1×2 + 0×1 + 0×3 = 2", eq(40, 190, "y₁ = 1×2 + 0×1 + 0×3 = 2", 16, "teal"))
    s.step("y₂ = w₂ · x = 0×2 + 0.6×1 + 0.8×3 = 3.0", eq(40, 230, "y₂ = 0×2 + 0.6×1 + 0.8×3 = 3.0", 16, "orange"))
    s.step("측정값 세 개가 숫자 두 개 y = (2, 3.0)이 됐습니다. 어떤 방향을 고르느냐가 차원 축소의 전부입니다.", box(40, 270, 260, 44, "y = (2, 3.0)", "yellow", None, "#0b1220", 16))
    S.append(s.out())
    pts = np.array([[-2, -1.2], [-1, -0.4], [0, 0.3], [1, 0.5], [2, 0.8], [-1.5, -0.2], [1.5, 0.1]]); pts = pts - pts.mean(0)
    cov = np.cov(pts.T); ev, evec = np.linalg.eigh(cov); best = math.degrees(math.atan2(evec[1, 1], evec[0, 1])) % 180
    X, Y, bg = plane(40, 40, 280, 280, [-2.8, 2.8], [-2.8, 2.8])
    s = Sc("과정: PCA — 그림자가 가장 넓게 퍼지는 방향", 3).bg(*bg, *[dot(X(a), Y(b), 5, "yellow") for a, b in pts])
    def try_ang(ang, c):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))]); pr = pts @ u; v = pr.var(ddof=1)
        d = [ln(X(-2.7 * u[0]), Y(-2.7 * u[1]), X(2.7 * u[0]), Y(2.7 * u[1]), c, 2)] + [dot(X(p * u[0]), Y(p * u[1]), 4, c) for p in pr]
        return d, v
    s.step("점 일곱 개(가운데를 0으로 옮김, 작은 숫자로 만든 예). 직선 하나에 그림자를 내려 퍼짐(분산)을 잽니다.", tx(350, 70, "방향별 그림자 분산", 13, "soft", "start"))
    for i, (ang, c) in enumerate([(90, "cyan"), (0, "orange")]):
        d, v = try_ang(ang, c)
        s.step(f"{ang}° 방향: 그림자 분산 {f(v, 2)}.", *d, eq(350, 110 + 34 * i, f"{ang}°: 분산 {f(v, 2)}", 15, c), clr=(i == 1))
    d, v = try_ang(best, "teal")
    _d90, v90 = try_ang(90, "cyan"); _d0, v0 = try_ang(0, "orange")
    s.step(f"공분산 행렬의 첫 고유벡터({best:.0f}°): 분산 {f(v, 2)} — 어떤 방향보다 큽니다. 이것이 첫 주성분.", *d, eq(350, 110, f"90°: 분산 {f(v90, 2)}", 15, "cyan"), eq(350, 144, f"0°: 분산 {f(v0, 2)}", 15, "orange"), eq(350, 178, f"{best:.0f}°: 분산 {f(v, 2)} (최대)", 15, "teal"), eq(350, 210, f"= 가장 큰 고윳값 {f(ev[1], 2)}", 14, "soft"), clr=True)
    S.append(s.out())
    s = Sc("과정: LDA — 떨어짐 ÷ 퍼짐 비율", 4)
    X = lambda v: 60 + 40 * v
    s.bg(ln(40, 140, 600, 140, "line"), ln(40, 270, 600, 270, "line"))
    A1, B1, A2, B2 = [1, 2, 3], [7, 8, 9], [-1, 2, 5], [5, 8, 11]
    s.step("사영값 A = (1, 2, 3), B = (7, 8, 9). 평균 2와 8(작은 숫자로 만든 예).", *[dot(X(v), 140, 7, "teal") for v in A1], *[dot(X(v), 140, 7, "orange") for v in B1])
    s.step("클래스 안 퍼짐 = (1 + 0 + 1) + (1 + 0 + 1) = 4, 사이 떨어짐 = (8 − 2)² = 36 → 비율 9.", eq(40, 90, "퍼짐 4 · 떨어짐 36 → 비율 9", 15, "teal"))
    s.step("A = (−1, 2, 5), B = (5, 8, 11): 평균은 그대로 2와 8인데 퍼짐 = (9 + 0 + 9) × 2 = 36 → 비율 1. 5에서 두 클래스가 겹칩니다.", *[dot(X(v) if v >= 0 else 40, 262, 7, "teal") for v in A2], *[dot(min(X(v), 600), 278, 7, "orange") for v in B2],
           eq(40, 220, "퍼짐 36 · 떨어짐 36 → 비율 1", 15, "orange"))
    s.step("LDA는 이 비율이 가장 큰 방향을 고릅니다 — 평균만 멀리가 아니라, 각 클래스가 좁게 모이는 방향.", box(330, 300, 280, 40, "위쪽 방향이 더 좋음(9 > 1)", "teal", None, "#0b1220", 14))
    S.append(s.out())
    return S

# =========================================================== 6주
def w06():
    S = []
    s = Sc("과정: 판단자 셋의 다수결이 맞을 확률", 1)
    rows = []
    import itertools
    for i, c in enumerate(itertools.product([1, 0], repeat=3)):
        p = np.prod([0.6 if v else 0.4 for v in c]); ok = sum(c) >= 2
        rows.append((c, p, ok))
    s.step("세 명이 각자 0.6의 확률로 맞힙니다. 맞음(○)·틀림(×) 경우는 2³ = 8가지(작은 숫자로 만든 예).",
           *[tx(60 + 70 * i, 80, "".join("○" if v else "×" for v in c), 15, "txt") for i, (c, p, ok) in enumerate(rows)])
    s.step("경우마다 확률을 곱합니다 — ○○○ = 0.6³ = 0.216.", *[tx(60 + 70 * i, 110, f(p), 12, "soft") for i, (c, p, ok) in enumerate(rows)])
    s.step("둘 이상 맞힌 경우만 다수결이 맞습니다: ○○○ 0.216 + 둘만 맞힘 3 × 0.144 = 0.432.", *[box(30 + 70 * i, 62, 60, 60, "", "none", "yellow") for i, (c, p, ok) in enumerate(rows) if ok])
    s.step("합 0.648 > 혼자 0.6. 판단자가 서로 다르게 틀릴수록(독립일수록) 다수결이 강해집니다. 21명이면 0.826(노트북).",
           *bars_v(160, 320, [0.6, 0.648, 0.826], ["혼자", "3명", "21명"], 1, 60, 40, 150, ["soft", "teal", "green"]))
    S.append(s.out())
    s = Sc("과정: 부트스트랩 — 복원 추출로 새 학습 묶음", 2)
    s.step("사진 3장 A, B, C에서 한 장씩 뽑고 다시 넣기를 3번(작은 숫자로 만든 예).", *[box(60 + 80 * i, 60, 60, 60, k, "#1e293b", "teal", "teal", 20) for i, k in enumerate("ABC")])
    for j, k in enumerate("AAC"):
        s.step(f"{j + 1}번째 뽑기: {k}.", mv(90 + 80 * "ABC".index(k), 90, 90 + 80 * j, 200, 9, "yellow"), box(60 + 80 * j, 180, 60, 60, k, "teal", None, "#0b1220", 20))
    s.step("B가 한 번도 뽑히지 않았습니다. 그럴 확률 (2/3)³ = 0.296. 사진이 많으면 약 0.368이 빠져 — 묶음마다 다른 나무가 자랍니다.", eq(330, 210, "(2/3)³ = 0.296", 17, "orange"), eq(330, 240, "n이 크면 → 0.368", 15, "soft"))
    S.append(s.out())
    s = Sc("과정: AdaBoost — 틀린 사진의 무게를 키운다", 4)
    w0 = [0.25] * 4; a = 0.55; w1 = [0.25 * math.exp(-a)] * 3 + [0.25 * math.exp(a)]; Z = sum(w1); w2 = [v / Z for v in w1]
    s.step("사진 4장, 무게 각 0.25(작은 숫자로 만든 예).", *bars_v(60, 300, w0, ["1", "2", "3", "4"], 0.6, 46, 18, 220, ["teal"] * 4))
    s.step("첫 판단자가 4번만 틀렸고 발언권 α = 0.55.", box(300, 60, 300, 40, "4번 사진 틀림 · α = 0.55", "#1e293b", "red", "red", 14), clr=False)
    s.step(f"맞힌 사진 × e⁻⁰·⁵⁵ = {f(w1[0])}, 틀린 사진 × e⁰·⁵⁵ = {f(w1[3])}.", *bars_v(330, 300, w1, ["1", "2", "3", "4"], 0.6, 46, 18, 220, ["teal"] * 3 + ["red"]))
    s.step(f"합 {f(Z)}로 나눠 다시 합 1로: {f(w2[0])} × 3, {f(w2[3])}. 다음 판단자는 4번 사진을 맞히는 데 힘을 쏟습니다.",
           *bars_v(60, 300, w2, ["1", "2", "3", "4"], 0.6, 46, 18, 220, ["teal"] * 3 + ["orange"]), clr=True)
    S.append(s.out())
    return S

# =========================================================== 7주
def w07():
    S = []
    s = Sc("과정: 질문을 따라 내려가 판정한다", 1)
    s.step("시험 물고기 첫 마리: 높이 비율 0.445, 높이 15.1cm.", box(220, 40, 200, 40, "높이 비율 ≤ 0.380?", "#1e293b", "teal", "txt", 13), box(40, 300, 140, 36, "물고기: 0.445, 15.1", "yellow", None, "#0b1220", 12))
    s.step("0.445 > 0.380 → 아니오, 오른쪽으로.", ar(380, 80, 470, 140, "yellow", 2.4), tx(450, 104, "아니오", 12, "yellow"), box(400, 140, 200, 40, "높이 ≤ 11.444?", "#1e293b", "teal", "txt", 13), ar(260, 80, 170, 140, "line"), tx(190, 104, "예", 12, "soft"), box(80, 140, 180, 40, "…", "#1e293b", "line", "soft"))
    s.step("15.1 > 11.444 → 아니오, 다시 오른쪽.", ar(560, 180, 560, 240, "yellow", 2.4), box(500, 240, 120, 40, "잎: 도미", "teal", None, "#0b1220", 15))
    s.step("질문 두 번으로 '도미'(정답 도미). 판정 과정을 그대로 읽을 수 있는 것이 나무의 장점입니다.", tx(320, 330, "질문 2번 → 도미 ✓", 15, "green", "middle", 700))
    S.append(s.out())
    H = lambda ps: -sum(p * math.log2(p) for p in ps if p > 0)
    s = Sc("과정: 엔트로피와 지니 손계산", 2)
    s.step("농어 8, 로치 2가 섞인 상자: 비율 0.8, 0.2(작은 숫자로 만든 예).", *[dot(60 + 28 * i, 80, 10, "orange" if i < 8 else "cyan") for i in range(10)])
    s.step("엔트로피 = −(0.8 × log₂0.8 + 0.2 × log₂0.2) = −(0.8 × (−0.322) + 0.2 × (−2.322)) = 0.722.", eq(40, 150, "엔트로피 = −Σ p log₂ p", 15, "txt"), eq(40, 180, f"= 0.258 + 0.464 = {f(H([.8, .2]))}", 16, "teal"))
    s.step("지니 = 1 − (0.8² + 0.2²) = 1 − 0.68 = 0.32.", eq(40, 230, "지니 = 1 − Σ p²", 15, "txt"), eq(40, 260, "= 1 − (0.64 + 0.04) = 0.320", 16, "orange"))
    s.step("한 종만 있으면 둘 다 0, 반반이면 가장 큼(엔트로피 1, 지니 0.5). 나무는 이 값을 줄이는 질문을 찾습니다.", *bars_v(420, 320, [1, H([.8, .2]), 0], ["5:5", "8:2", "10:0"], 1.1, 46, 22, 150, ["red", "teal", "green"]))
    S.append(s.out())
    s = Sc("과정: 정보 이득 — 어떤 질문이 더 잘 가르나", 3)
    hA = H([5 / 6, 1 / 6]); igA = 1 - 0.6 * hA; hB = H([.6, .4]); igB = 1 - hB
    s.step("부모 상자: 농어 5, 로치 5 → 엔트로피 1.", box(250, 40, 140, 40, "5 : 5 (H = 1)", "#1e293b", "yellow", "yellow", 14))
    s.step(f"질문 A로 나누면 [5, 1] / [0, 4]: H(왼) = {f(hA)}, H(오) = 0 → 가중 평균 0.6 × {f(hA)} = {f(.6 * hA)}.", ar(300, 80, 140, 140, "teal"), ar(340, 80, 140 + 120, 140, "teal"),
           box(60, 140, 120, 36, "[5, 1]", "#1e293b", "teal", "txt"), box(200, 140, 120, 36, "[0, 4]", "#1e293b", "teal", "txt"), eq(60, 210, f"IG(A) = 1 − {f(.6 * hA)} = {f(igA)}", 15, "teal"))
    s.step(f"질문 B로 나누면 [3, 2] / [2, 3]: 양쪽 H = {f(hB)} → IG(B) = 1 − {f(hB)} = {f(igB)}.", ar(330, 80, 440, 140, "orange"), ar(350, 80, 570, 140, "orange"),
           box(380, 140, 110, 36, "[3, 2]", "#1e293b", "orange", "txt"), box(510, 140, 110, 36, "[2, 3]", "#1e293b", "orange", "txt"), eq(380, 210, f"IG(B) = {f(igB)}", 15, "orange"))
    s.step(f"{f(igA)} > {f(igB)} — 질문 A를 먼저 합니다. 섞임을 가장 많이 줄이는 질문이 위로 갑니다.", box(160, 260, 320, 44, "질문 A 선택", "teal", None, "#0b1220", 16))
    S.append(s.out())
    return S

# =========================================================== 8주
def w08():
    S = []
    s = Sc("과정: 점과 직선 사이 거리(마진의 재료)", 1)
    X, Y, bg = plane(40, 40, 280, 280, [-1, 5], [-1, 5]); s.bg(*bg)
    s.step("직선 3x + 4y − 5 = 0과 점 (3, 4)(학교 수학 공식).", ln(X(-1), Y(2), X(3), Y(-1), "teal", 2.4), dot(X(3), Y(4), 7, "yellow"), tx(X(3) + 10, Y(4) - 8, "(3, 4)", 12, "yellow", "start"))
    t = (3 * 3 + 4 * 4 - 5) / 25; fx, fy = 3 - 3 * t, 4 - 4 * t
    s.step("점에서 직선으로 수직선을 내립니다.", ln(X(3), Y(4), X(fx), Y(fy), "orange", 2, "4 4"))
    s.step("거리 = |3×3 + 4×4 − 5| ÷ √(3² + 4²) = 20 ÷ 5 = 4.", eq(340, 120, "|3·3 + 4·4 − 5|", 16, "txt"), eq(340, 150, "÷ √(9 + 16)", 16, "txt"), eq(340, 186, "= 20 ÷ 5 = 4", 18))
    s.step("SVM은 양쪽에서 가장 가까운 점까지의 이 거리(마진)가 가장 큰 직선을 고릅니다.", box(340, 230, 260, 40, "가장 가까운 점까지 거리 ↑", "teal", None, "#0b1220", 14))
    S.append(s.out())
    s = Sc("과정: 1차원 하드 마진을 손으로 푼다", 2)
    X = lambda v: 80 + 120 * v
    s.bg(ln(40, 200, 600, 200, "line"), *[tx(X(v), 224, str(v), 12, "soft") for v in range(0, 5)])
    s.step("강꼬치 쪽 가장 가까운 값 x = 1, 도미 쪽 x = 3(작은 숫자로 만든 예).", dot(X(1), 200, 9, "orange"), dot(X(0.3), 200, 7, "orange"), dot(X(3), 200, 9, "teal"), dot(X(3.8), 200, 7, "teal"))
    s.step("두 점이 길의 양쪽 가장자리: w·3 + b = 1, w·1 + b = −1.", eq(40, 90, "w·3 + b = +1", 16, "teal"), eq(40, 120, "w·1 + b = −1", 16, "orange"))
    s.step("두 식을 빼면 2w = 2 → w = 1, b = −2. 경계는 w·x + b = 0 → x = 2.", eq(330, 90, "w = 1, b = −2", 16, "txt"), ln(X(2), 150, X(2), 250, "yellow", 2.6), tx(X(2), 140, "경계 x = 2", 12, "yellow"))
    s.step("길의 폭 = 2 ÷ |w| = 2 (1에서 3까지). 경계에 붙은 두 점이 서포트 벡터입니다.", ["r", X(1), 170, X(3) - X(1), 60, "rgba(253,224,71,.12)", None, "", None, 12], eq(330, 300, "폭 = 2 ÷ |w| = 2", 16, "yellow"))
    S.append(s.out())
    s = Sc("과정: 직선으로 안 되면 x²을 더한다(특징 공간)", 4)
    A, B = [-1, 0, 1], [-3, -2, 2, 3]; X = lambda v: 320 + 60 * v
    s.step("1차원: 가운데 셋(청록)과 바깥 넷(주황). 점 하나로는 가를 수 없습니다(작은 숫자로 만든 예).", ln(100, 300, 540, 300, "line"), *[dot(X(v), 300, 8, "teal") for v in A], *[dot(X(v), 300, 8, "orange") for v in B], clr=True)
    Y = lambda v: 300 - 24 * v
    s.step("각 점에 x²을 두 번째 좌표로 붙여 (x, x²)로 올립니다.", ln(100, 300, 540, 300, "line"), *[mv(X(v), 300, X(v), Y(v * v), 8, "teal") for v in A], *[mv(X(v), 300, X(v), Y(v * v), 8, "orange") for v in B], clr=True)
    s.step("이제 가로선 x² = 2.5 하나로 갈라집니다. 2차원에서의 직선 = 1차원에서는 경계 두 개(x = ±1.58).", ln(100, 300, 540, 300, "line"), *[dot(X(v), Y(v * v), 8, "teal") for v in A], *[dot(X(v), Y(v * v), 8, "orange") for v in B],
           ln(100, Y(2.5), 540, Y(2.5), "yellow", 2.4), tx(540, Y(2.5) - 8, "x² = 2.5", 12, "yellow", "end"), clr=True)
    s.step("커널 트릭: 올린 좌표를 직접 만들지 않고, 두 점의 내적 K(x, z)만 계산해 같은 일을 합니다.", eq(60, 60, "K(x, z) = φ(x) · φ(z)", 16, "cyan"))
    S.append(s.out())
    return S

# =========================================================== 중간
def wmid():
    S = []
    D = P("wmid"); B = D.get("b", {}); A = D.get("a", {})
    s = Sc("과정: 표준화 없이 재면 한 측정값이 거리를 독차지한다", 2)
    s.step("두 물고기의 차이: 길이 10cm, 너비 1cm(작은 숫자로 만든 예).", box(40, 60, 250, 40, "차이 = (10cm, 1cm)", "#1e293b", "yellow", "yellow", 15))
    s.step("그대로 재면 √(10² + 1²) = √101 ≈ 10.05 — 너비가 거의 무시됩니다.", eq(40, 150, "√(100 + 1) ≈ 10.05", 16, "orange"), *bars_v(380, 300, [100, 1], ["길이²", "너비²"], 110, 60, 30, 180, ["orange", "cyan"], lambda v: f(v, 0)))
    s.step("표준편차(10cm, 1cm)로 나누면 차이 (1, 1) → √2 ≈ 1.41. 두 측정값이 같은 몫을 냅니다.", eq(40, 200, "(10 ÷ 10, 1 ÷ 1) = (1, 1)", 15, "teal"), eq(40, 230, "√(1 + 1) ≈ 1.41", 16, "teal"))
    if A:
        s.step(f"의뢰 A: 시아판의 KNN은 표준화를 빼 {f(A['sia'])}, 모아판은 표준화해 {f(A['moa'])}.", box(40, 280, 300, 40, f"{f(A['sia'])} → {f(A['moa'])}", "teal", None, "#0b1220", 15))
    S.append(s.out())
    s = Sc("과정: 고르기를 검증 밖에서 하면 성적이 부풀려진다", 3)
    s.step("설문 데이터: 정답이 무작위라 어떤 질문도 실제로는 쓸모가 없습니다.", box(40, 60, 560, 40, "질문 수백 개 · 정답은 무작위", "#1e293b", "line", "soft", 14))
    s.step("잘못된 순서: 전체 데이터로 정답과 상관이 큰 질문을 먼저 고르면, 시험 묶음의 정답이 고르기에 새어 들어갑니다.", ar(320, 100, 320, 140, "red"), box(140, 140, 360, 40, "① 전체로 질문 고르기 (시험 묶음 포함)", "red", None, "#0b1220", 13))
    mcv = B.get("moa_cv", [.8] * 5); mn = sum(mcv) / len(mcv)
    s.step(f"② 그다음 교차검증: {', '.join(f(v) for v in mcv)} → 평균 {f(mn)}. 쓸모없는 질문으로 좋아 보입니다.", ar(320, 180, 320, 210, "red"), box(140, 210, 360, 40, f"② 교차검증 평균 {f(mn)}", "#1e293b", "red", "red", 14))
    s.step(f"새 데이터에서는 {f(B.get('moa_new', .5))} — 찍기 수준. 고르기도 학습의 일부이므로 교차검증의 각 묶음 안에서 해야 합니다.", box(140, 280, 360, 40, f"새 데이터 {f(B.get('moa_new', .5))}", "orange", None, "#0b1220", 15))
    S.append(s.out())
    return S

# =========================================================== 9주
def w09():
    S = []
    s = Sc("과정: 뉴런 하나 — 가중합, 그리고 문턱", 1)
    s.bg(dot(80, 120, 18, "#1e293b", "cyan"), dot(80, 240, 18, "#1e293b", "cyan"), dot(320, 180, 28, "#1e293b", "yellow"), tx(320, 186, "Σ", 18, "yellow"), box(420, 160, 90, 40, "계단", "#1e293b", "teal", "teal"), ar(348, 180, 420, 180), ar(510, 180, 560, 180))
    s.step("무게 w = (0.8, 0.4), 편향 b = −0.5(작은 숫자로 만든 예).", ln(98, 120, 292, 175, "teal", 3), ln(98, 240, 292, 185, "teal", 1.8), tx(190, 132, "0.8", 13, "teal"), tx(190, 238, "0.4", 13, "teal"), tx(320, 236, "b = −0.5", 12, "soft"))
    s.step("입력 x = (1, 2): z = 0.8×1 + 0.4×2 − 0.5 = 1.1 > 0 → 출력 1.", tx(80, 125, "1", 14, "txt"), tx(80, 245, "2", 14, "txt"), mv(98, 120, 292, 175, 6, "yellow"), eq(40, 320, "z = 0.8 + 0.8 − 0.5 = 1.1 → 1", 16, "green"), dot(580, 180, 14, "green", None, "1"))
    s.step("입력 x = (−1, 0.5): z = −0.8 + 0.2 − 0.5 = −1.1 < 0 → 출력 0.", dot(80, 120, 18, "#1e293b", "cyan"), dot(80, 240, 18, "#1e293b", "cyan"), tx(80, 125, "−1", 14, "txt"), tx(80, 245, "0.5", 13, "txt"), eq(40, 290, "z = −0.8 + 0.2 − 0.5 = −1.1 → 0", 16, "red"), dot(580, 180, 14, "red", None, "0"))
    S.append(s.out())
    s = Sc("과정: 퍼셉트론 — 틀렸을 때만 무게를 고친다", 2)
    s.step("처음 w = (0, 0), b = 0. 정답 t = 1인 x = (2, 1)을 넣습니다(작은 숫자로 만든 예).", box(40, 50, 260, 40, "w = (0, 0), b = 0", "#1e293b", "teal", "txt", 15), box(340, 50, 260, 40, "x = (2, 1), t = 1", "#1e293b", "cyan", "txt", 15))
    s.step("z = 0 → 출력 y = 0. 정답 1과 다릅니다(틀림).", eq(40, 140, "z = 0 → y = 0 ✗", 16, "red"))
    s.step("고치기: w ← w + η(t − y)x = (0, 0) + 0.1 × 1 × (2, 1) = (0.2, 0.1), b ← 0 + 0.1 × 1 = 0.1.", eq(40, 190, "w ← (0, 0) + 0.1 × (2, 1) = (0.2, 0.1)", 15, "teal"), eq(40, 220, "b ← 0 + 0.1 = 0.1", 15, "teal"))
    s.step("다시 넣으면 z = 0.2×2 + 0.1×1 + 0.1 = 0.6 > 0 → 1(맞음). 맞히면 그대로 둡니다.", eq(40, 270, "z = 0.4 + 0.1 + 0.1 = 0.6 → y = 1 ✓", 16, "green"))
    S.append(s.out())
    s = Sc("과정: XOR — 은닉 뉴런 둘(OR·NAND)을 AND로", 3, 2.8)
    st = lambda z: 1 if z > 0 else 0
    s.bg(tx(70, 60, "x₁ x₂", 13, "soft"), tx(200, 60, "h₁ = OR", 13, "teal"), tx(330, 60, "h₂ = NAND", 13, "orange"), tx(470, 60, "y = AND(h₁, h₂)", 13, "yellow"))
    s.step("h₁ = step(x₁ + x₂ − 0.5), h₂ = step(−x₁ − x₂ + 1.5), y = step(h₁ + h₂ − 1.5).", eq(40, 330, "XOR = 둘 중 하나만 1일 때 1", 14, "soft"))
    for i, (a, b) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
        h1, h2 = st(a + b - .5), st(-a - b + 1.5); y = st(h1 + h2 - 1.5); yy = 100 + i * 52
        s.step(f"x = ({a}, {b}): h₁ = {h1}, h₂ = {h2} → y = {y}.", tx(70, yy, f"{a}  {b}", 15, "txt"), tx(200, yy, str(h1), 15, "teal"), tx(330, yy, str(h2), 15, "orange"), box(450, yy - 20, 40, 28, str(y), "green" if y else "#1e293b", None, "#0b1220" if y else "soft", 15))
    s.step("선 하나로는 못 가르던 XOR을, 선 두 개(은닉층)를 합쳐 풉니다. 층을 쌓는 이유입니다.", eq(40, 300, "선 두 개 + 합치기 = XOR", 15, "teal"))
    S.append(s.out())
    return S

# =========================================================== 10주
def w10():
    S = []
    X, Y, bg = plane(40, 40, 300, 270, [-0.5, 4], [-0.5, 9.5])
    s = Sc("과정: 경사하강법 — 기울기 반대쪽으로 한 걸음씩", 1).bg(*bg, poly([(X(k), Y((k - 3) ** 2)) for k in np.linspace(-0.08, 4, 50)], "soft", 1.6), tx(X(3), Y(0) + 18, "최솟값 k = 3", 11, "soft"))
    k, eta = 0.0, 0.25
    s.step("E(k) = (k − 3)², 기울기 dE/dk = 2(k − 3). k = 0에서 출발, 학습률 η = 0.25(작은 숫자로 만든 예).", dot(X(0), Y(9), 8, "yellow"), eq(360, 80, "k ← k − η × 2(k − 3)", 15, "txt"))
    for i in range(3):
        g = 2 * (k - 3); nk = k - eta * g
        s.step(f"{i + 1}걸음: 기울기 {f(g, 2)} → k ← {f(k, 3)} − 0.25 × ({f(g, 2)}) = {f(nk, 3)}.", mv(X(k), Y((k - 3) ** 2), X(nk), Y((nk - 3) ** 2), 8, "yellow"), eq(360, 120 + 34 * i, f"k = {f(nk, 3)}", 15, "teal"))
        k = nk
    s.step("걸음마다 남은 거리가 절반 — 3에 다가갑니다. η = 1을 넘으면 반대편으로 튀어 멀어집니다.", eq(360, 250, "η가 크면 발산", 14, "red"))
    S.append(s.out())
    s = Sc("과정: 연쇄 법칙 — 바깥 기울기 × 안쪽 기울기", 2)
    s.bg(box(40, 140, 90, 44, "x = 1", "#1e293b", "cyan"), box(220, 140, 130, 44, "u = 3x + 1", "#1e293b", "teal"), box(440, 140, 140, 44, "y = u²", "#1e293b", "yellow"), ar(130, 162, 220, 162), ar(350, 162, 440, 162))
    s.step("y = (3x + 1)²을 두 단계로 나눕니다(학교 수학).", tx(285, 120, "안쪽", 12, "soft"), tx(510, 120, "바깥", 12, "soft"))
    s.step("앞으로 계산: x = 1 → u = 4 → y = 16.", tx(285, 210, "u = 4", 15, "teal"), tx(510, 210, "y = 16", 15, "yellow"))
    s.step("뒤로: 바깥 dy/du = 2u = 8, 안쪽 du/dx = 3.", ar(440, 250, 350, 250, "orange"), tx(395, 272, "dy/du = 8", 13, "orange"), ar(220, 250, 130, 250, "orange"), tx(175, 272, "du/dx = 3", 13, "orange"))
    s.step("dy/dx = 8 × 3 = 24. 역전파는 이 곱셈을 층마다 거꾸로 이어 가는 것입니다.", box(200, 300, 240, 40, "dy/dx = 8 × 3 = 24", "orange", None, "#0b1220", 16))
    S.append(s.out())
    s = Sc("과정: 오차 신호 δ를 앞 층으로 보낸다", 3)
    s.bg(dot(120, 180, 22, "#1e293b", "teal"), tx(120, 186, "h", 14, "teal"), dot(460, 120, 22, "#1e293b", "yellow"), dot(460, 240, 22, "#1e293b", "yellow"), tx(460, 126, "p₁", 13, "yellow"), tx(460, 246, "p₂", 13, "yellow"),
         ln(142, 175, 438, 122, "line", 2), ln(142, 185, 438, 238, "line", 2), tx(290, 136, "0.5", 13, "soft"), tx(290, 232, "−0.2", 13, "soft"))
    s.step("출력 p = (0.7, 0.3), 정답 t = (1, 0)(작은 숫자로 만든 예).", tx(520, 126, "0.7 (정답 1)", 12, "txt", "start"), tx(520, 246, "0.3 (정답 0)", 12, "txt", "start"))
    s.step("출력층 오차 신호 δ² = p − t = (−0.3, +0.3).", tx(460, 90, "δ = −0.3", 13, "orange"), tx(460, 290, "δ = +0.3", 13, "orange"))
    s.step("무게만큼 나눠 뒤로 모읍니다: 0.5 × (−0.3) + (−0.2) × 0.3 = −0.21.", mv(438, 122, 142, 175, 6, "orange"), mv(438, 238, 142, 185, 6, "orange"), eq(40, 300, "0.5 × (−0.3) + (−0.2) × 0.3 = −0.21", 15, "orange"))
    s.step("활성화 기울기(tanh, h = 0.6이면 1 − h² = 0.64)를 곱해 δ¹ = −0.21 × 0.64 = −0.134.", eq(40, 330, "δ¹ = −0.21 × 0.64 = −0.134", 16, "yellow"))
    S.append(s.out())
    return S

# =========================================================== 11주
def w11():
    S = []
    s = Sc("과정: 기울기가 층마다 4분의 1로 — 기울기 소실", 1, 2.4)
    vals = [0.25 ** i for i in range(9)]
    for i in range(1, 9):
        x = 40 + (8 - i) * 66
        s.step(f"시그모이드의 기울기는 최대 0.25. {i}층 지나면 0.25^{i} = {vals[i]:.2g}.", box(x, 300 - 240 * vals[i] ** .25, 50, 240 * vals[i] ** .25, "", "orange" if i < 8 else "red", None), tx(x + 25, 300 - 240 * vals[i] ** .25 - 8, f"{vals[i]:.2g}", 11, "orange"), tx(x + 25, 320, f"{i}층 앞", 11, "soft"))
    s.step("8층이면 0.0000153 — 앞쪽 층은 거의 배우지 못합니다(최악의 경우). ReLU는 양수 쪽 기울기가 1이라 줄지 않습니다. 막대 높이는 네제곱근 눈금.", eq(40, 50, "0.25⁸ = 0.0000153", 16, "red"))
    S.append(s.out())
    s = Sc("과정: 드롭아웃 — 끄고, 남은 것을 키운다", 3)
    v = [2, 4, 6, 8]
    s.step("뉴런 출력 (2, 4, 6, 8), 합 20. p = 0.5로 끕니다(작은 숫자로 만든 예).", *bars_v(80, 300, v, ["1", "2", "3", "4"], 13, 50, 20, 200, ["teal"] * 4, lambda x: f(x, 0)))
    s.step("둘째·넷째를 끕니다 → (2, 0, 6, 0).", *bars_v(80, 300, [2, 0, 6, 0], ["1", "2", "3", "4"], 13, 50, 20, 200, ["teal", "red", "teal", "red"], lambda x: f(x, 0)), clr=True)
    s.step("남은 값에 1 ÷ (1 − p) = 2를 곱해 (4, 0, 12, 0), 합 16 — 평균 크기를 원래와 비슷하게 맞춥니다(기댓값으로는 같음).", *bars_v(380, 300, [4, 0, 12, 0], ["1", "2", "3", "4"], 13, 50, 20, 200, ["orange", "red", "orange", "red"], lambda x: f(x, 0)), clr=False)
    s.step("학습 때마다 다른 뉴런을 꺼서, 특정 뉴런 몇 개에 기대 외우는 것을 막습니다. 시험 때는 끄지 않습니다.", eq(60, 60, "학습: 무작위로 끄기 · 시험: 모두 켜기", 15, "yellow"))
    S.append(s.out())
    I = np.array([[0, 0, 1, 1, 0], [0, 1, 2, 1, 0], [1, 2, 3, 2, 1], [0, 1, 2, 1, 0], [0, 0, 1, 1, 0]]); Kf = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])
    O = np.array([[(I[i:i + 3, j:j + 3] * Kf).sum() for j in range(3)] for i in range(3)])
    s = Sc("과정: 3 × 3 필터로 5 × 5 사진을 훑는다(합성곱)", 5, 2.2)
    cs = 34; x0, y0 = 40, 70
    s.bg(*[box(x0 + j * cs, y0 + i * cs, cs - 2, cs - 2, str(I[i, j]), "#1e293b", None, "txt", 13) for i in range(5) for j in range(5)],
         tx(x0 + 85, 56, "사진 5 × 5", 12, "soft"), *[box(250 + j * 30, 100 + i * 30, 28, 28, str(Kf[i, j]), "#1e293b", "cyan", "cyan", 12) for i in range(3) for j in range(3)], tx(295, 86, "필터", 12, "cyan"),
         tx(500, 56, "출력 3 × 3", 12, "soft"), *[box(440 + j * cs, y0 + i * cs, cs - 2, cs - 2, "", "#0f172a", "line") for i in range(3) for j in range(3)])
    for k in range(9):
        i, j = divmod(k, 3); prod = " + ".join(f"{I[i + a, j + b]}×{Kf[a, b]}" for a in range(3) for b in range(3) if Kf[a, b] != 0)
        s.step(f"자리 ({i + 1}, {j + 1}): 겹친 아홉 값끼리 곱해 더하면 {prod} = {O[i, j]}.",
               ["r", x0 + j * cs - 2, y0 + i * cs - 2, 3 * cs + 2, 3 * cs + 2, "none", "yellow", "", None, 12],
               box(440 + j * cs, y0 + i * cs, cs - 2, cs - 2, str(O[i, j]), "orange" if O[i, j] < 0 else "teal", None, "#0b1220", 13), clr=False)
    s.step("가운데가 주변보다 밝은 곳에서 큰 음수가 나옵니다 — 이 필터는 '튀는 점'을 찾습니다. CNN은 필터의 숫자를 학습합니다.", eq(40, 300, f"5 − 3 + 1 = 3 → 3 × 3 출력", 15, "yellow"))
    S.append(s.out())
    return S

# =========================================================== 12주
def w12():
    S = []
    s = Sc("과정: 순환 신경망 — 기억 h를 다음 시점으로 넘긴다", 2, 3.0)
    h = 0; xs = [1, 0, 0]
    s.bg(*[box(80 + 180 * t, 150, 110, 60, "", "#1e293b", "teal") for t in range(3)], *[tx(135 + 180 * t, 250, f"x{t + 1} = {xs[t]}", 13, "cyan") for t in range(3)],
         *[ar(135 + 180 * t, 236, 135 + 180 * t, 212, "cyan") for t in range(3)], *[ar(190 + 180 * t, 180, 260 + 180 * t, 180, "line") for t in range(2)])
    s.step("hₜ = tanh(0.5xₜ + 0.8hₜ₋₁), h₀ = 0, 입력 1, 0, 0(작은 숫자로 만든 예).", eq(40, 70, "hₜ = tanh(0.5xₜ + 0.8hₜ₋₁)", 16, "txt"))
    for t in range(3):
        z = 0.5 * xs[t] + 0.8 * h; nh = math.tanh(z)
        s.step(f"시점 {t + 1}: tanh(0.5×{xs[t]} + 0.8×{f(h, 3)}) = tanh({f(z, 3)}) = {f(nh, 3)}.", tx(135 + 180 * t, 186, f"h = {f(nh, 3)}", 14, "yellow", "middle", 700),
               *([mv(190 + 180 * (t - 1), 180, 260 + 180 * (t - 1), 180, 7, "yellow")] if t else []))
        h = nh
    s.step("입력이 0이어도 첫 입력의 흔적이 0.462 → 0.354 → 0.276로 남아 이어집니다 — 매번 0.8배쯤 흐려지면서.", eq(40, 320, "기억은 남지만 점점 흐려짐", 15, "orange"))
    S.append(s.out())
    G = P("w12").get("gate", {"f": .95, "i": .5, "g": .66, "o": .62, "c": .81, "h": .42})
    s = Sc("과정: LSTM 한 시점 — 잊기·넣기·내보내기 문", 4)
    s.step(f"노트북에서 학습한 LSTM의 한 시점: 잊기 f = {f(G['f'])}, 넣기 i = {f(G['i'])}, 후보 g = {f(G['g'])}, 내보내기 o = {f(G['o'])}. 지난 기억 c = 0.5.",
           *[box(40 + 150 * k, 60, 130, 40, f"{n} = {f(G[n])}", "#1e293b", c, c, 14) for k, (n, c) in enumerate([("f", "red"), ("i", "teal"), ("g", "cyan"), ("o", "orange")])])
    s.step(f"잊기: 지난 기억 × f = 0.5 × {f(G['f'])} = {f(0.5 * G['f'])} — 거의 다 지킵니다.", eq(40, 160, f"0.5 × {f(G['f'])} = {f(0.5 * G['f'])}", 16, "red"))
    s.step(f"넣기: 후보 × i = {f(G['g'])} × {f(G['i'])} = {f(G['g'] * G['i'])}. 더해서 새 기억 c = {f(G['c'])}.", eq(40, 200, f"{f(G['g'])} × {f(G['i'])} = {f(G['g'] * G['i'])}", 16, "teal"), eq(40, 236, f"c = {f(0.5 * G['f'])} + {f(G['g'] * G['i'])} = {f(G['c'])}", 16, "yellow"))
    s.step(f"내보내기: h = o × tanh(c) = {f(G['o'])} × {f(math.tanh(G['c']))} = {f(G['h'])}. 기억은 곱하기 대신 더하기로 넘어가 먼 과거까지 살아남습니다.", eq(40, 290, f"h = {f(G['o'])} × tanh({f(G['c'])}) = {f(G['h'])}", 16, "orange"))
    S.append(s.out())
    s = Sc("과정: GRU — 지난 상태와 후보를 섞는다", 5)
    X = lambda v: 320 + 300 * v
    s.bg(ln(80, 200, 560, 200, "line"), *[tx(X(v), 224, f(v, 1), 11, "soft") for v in [-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6]])
    s.step("지난 상태 0.6, 후보 −0.4(작은 숫자로 만든 예).", dot(X(.6), 200, 9, "teal"), tx(X(.6), 180, "지난 0.6", 12, "teal"), dot(X(-.4), 200, 9, "orange"), tx(X(-.4), 180, "후보 −0.4", 12, "orange"))
    s.step("업데이트 문 z = 0.25: 후보를 25%, 지난 상태를 75% 섞습니다.", eq(60, 80, "hₜ = (1 − z) × 지난 + z × 후보", 15, "txt"))
    s.step("hₜ = 0.75 × 0.6 + 0.25 × (−0.4) = 0.45 − 0.10 = 0.35 — 두 값을 3 : 1로 내분한 점.", mv(X(.6), 200, X(.35), 200, 9, "yellow"), tx(X(.35), 250, "hₜ = 0.35", 14, "yellow", "middle", 700), eq(60, 110, "= 0.45 − 0.10 = 0.35", 16, "yellow"))
    s.step("z가 0이면 지난 상태를 그대로 지키고, 1이면 후보로 바꿉니다. 문 두 개로 LSTM과 비슷한 일을 합니다.", eq(60, 320, "z = 0: 지킴 · z = 1: 바꿈", 15, "teal"))
    S.append(s.out())
    return S

# =========================================================== 13주
def w13():
    S = []
    cs = 18
    def sq(x, y, c, d=None): return ["r", 60 + x * cs, 60 + y * cs, 8 * cs, 8 * cs, "none", c, "", None, 12]
    s = Sc("과정: IoU — 겹친 넓이 ÷ 합친 넓이", 1)
    s.bg(*[ln(60 + i * cs, 60, 60 + i * cs, 60 + 14 * cs, "#1e293b", 1) for i in range(15)], *[ln(60, 60 + i * cs, 60 + 14 * cs, 60 + i * cs, "#1e293b", 1) for i in range(15)])
    s.step("정답 상자(청록) 8 × 8 = 64픽셀.", sq(2, 2, "teal"), clr=True)
    s.step("예측 상자를 가로로 2픽셀 옮기면: 겹친 부분 6 × 8 = 48.", sq(2, 2, "teal"), sq(4, 2, "orange"), ["r", 60 + 4 * cs, 60 + 2 * cs, 6 * cs, 8 * cs, "rgba(253,224,71,.35)", None, "", None, 12], clr=True)
    s.step("합친 넓이 = 64 + 64 − 48 = 80 → IoU = 48 ÷ 80 = 0.6 (0.5 이상, 맞음).", eq(350, 120, "48 ÷ (64 + 64 − 48)", 15, "txt"), eq(350, 150, "= 48 ÷ 80 = 0.6 ✓", 17, "green"))
    s.step("가로·세로 2픽셀씩 옮기면: 겹친 6 × 6 = 36, 합친 128 − 36 = 92 → IoU = 0.391 (틀림).", sq(2, 2, "teal"), sq(4, 4, "orange"), ["r", 60 + 4 * cs, 60 + 4 * cs, 6 * cs, 6 * cs, "rgba(253,224,71,.35)", None, "", None, 12],
           eq(350, 210, "36 ÷ 92 = 0.391 ✗", 17, "red"), clr=True)
    S.append(s.out())
    boxes = [(0.95, 4, 4), (0.90, 5, 4), (0.80, 4, 5), (0.85, 14, 6), (0.60, 15, 7)]
    def iou(a, b):
        ox = max(0, 8 - abs(a[1] - b[1])); oy = max(0, 8 - abs(a[2] - b[2])); o = ox * oy; return o / (128 - o)
    cs = 13; x0, y0 = 40, 60
    def bx(b, c, sw=None): return ["r", x0 + b[1] * cs, y0 + b[2] * cs, 8 * cs, 8 * cs, "none", c, "", None, 12]
    s = Sc("과정: NMS — 점수 순으로 남기고, 겹치면 지운다", 2, 2.8)
    s.bg(box(x0, y0, 24 * cs, 16 * cs, "", "#0f172a", "grid"))
    order = sorted(range(5), key=lambda i: -boxes[i][0])
    s.step("숫자 두 개 둘레에 후보 상자 다섯 개(점수 0.95, 0.90, 0.85, 0.80, 0.60) — 작은 숫자로 만든 예.", *[bx(b, "soft") for b in boxes], *[tx(x0 + (b[1] + (8 if k in (1, 4) else 0)) * cs + (-4 if k in (1, 4) else 4), y0 + (b[2] + (8 if k == 2 else 0)) * cs + (-5 if k == 2 else 14), f(b[0], 2), 11, "soft", "end" if k in (1, 4) else "start") for k, b in enumerate(boxes)])
    keep, removed = [], set()
    for i in order:
        if i in removed: continue
        keep.append(i); rem = [j for j in order if j not in keep and j not in removed and iou(boxes[i], boxes[j]) >= .3]
        removed.update(rem)
        s.step(f"남은 것 중 최고점 {f(boxes[i][0], 2)}을 남기고, 그와 IoU ≥ 0.3인 상자 {len(rem)}개를 지웁니다" + (f"({', '.join(f(iou(boxes[i], boxes[j]), 2) for j in rem)})." if rem else "."),
               bx(boxes[i], "teal"), *[bx(boxes[j], "red") for j in rem], *[ln(x0 + boxes[j][1] * cs, y0 + boxes[j][2] * cs, x0 + (boxes[j][1] + 8) * cs, y0 + (boxes[j][2] + 8) * cs, "red", 1.4) for j in rem],
               tx(400, 90 + 30 * len(keep), f"남김: {f(boxes[i][0], 2)}" + (f" · 지움 {len(rem)}" if rem else ""), 13, "teal", "start", 700))
    s.step(f"숫자마다 상자 하나씩, {len(keep)}개가 남았습니다. 기준을 너무 낮추면 붙어 있는 다른 숫자의 상자까지 지웁니다.", eq(400, 300, f"최종 {len(keep)}개", 16, "yellow"))
    S.append(s.out())
    preds = [1, 1, 0, 1, 0, 1]; npos = 5
    s = Sc("과정: AP — 점수 순으로 받아들이며 정밀도·재현율", 3, 2.6)
    X, Y, bg = plane(330, 40, 270, 250, [0, 1.05], [0, 1.05]); s.bg(*bg, tx(465, 314, "재현율", 12, "soft"), tx(322, 34, "정밀도", 12, "soft", "start"))
    tp = 0; pr = []
    s.step(f"예측 6개를 점수 높은 순으로 줄 세움(○ 맞음, × 틀림), 실제 숫자는 {npos}개 — 작은 숫자로 만든 예.", *[tx(60 + 40 * i, 80, "○" if v else "×", 18, "green" if v else "red") for i, v in enumerate(preds)])
    for i, v in enumerate(preds):
        tp += v; p, r = tp / (i + 1), tp / npos; pr.append((r, p))
        s.step(f"{i + 1}개 받아들임: 정밀도 {tp}/{i + 1} = {f(p, 2)}, 재현율 {tp}/{npos} = {f(r, 2)}.", ["r", 44 + 40 * i, 60, 32, 30, "none", "yellow", "", None, 12], dot(X(r), Y(p), 5, "yellow"),
               *([ln(X(pr[-2][0]), Y(pr[-2][1]), X(r), Y(p), "yellow", 1.4)] if i else []), tx(60, 130 + 26 * i, f"{f(p, 2)} / {f(r, 2)}", 12, "txt", "start"))
    ap = np.mean([max([p for r, p in pr if r >= t] or [0]) for t in np.linspace(0, 1, 11)])
    s.step(f"재현율 0, 0.1, …, 1의 11곳에서 '그 재현율 이상일 때 최대 정밀도'를 평균 → AP = {f(ap)}. 재현율 1에는 못 닿아(5개 중 4개) 그 자리는 0.",
           box(40, 300, 260, 40, f"AP = {f(ap)}", "teal", None, "#0b1220", 16))
    S.append(s.out())
    return S

# =========================================================== 14주
def w14():
    S = []
    D = P("w14")
    s = Sc("과정: idf — 흔한 단어는 작게, 드문 단어는 크게", 1)
    s.bg(*[box(40 + 92 * j, 60 + 46 * i, 84, 36, wd, "#1e293b", "line", "txt", 13) for i, t in enumerate(["환불 확인 부탁", "배송 확인 부탁", "반품 확인 부탁", "고장 확인 부탁"]) for j, wd in enumerate(t.split())])
    s.step("문장 4개(N = 4, 작은 숫자로 만든 예). '확인'은 4개 모두에, '반품'은 1개에만 나옵니다.", *[box(132, 60 + 46 * i, 84, 36, "", "none", "yellow") for i in range(4)], box(40, 60 + 46 * 2, 84, 36, "", "none", "orange"))
    s.step("idf(확인) = ln((1 + 4) ÷ (1 + 4)) + 1 = ln 1 + 1 = 1.00", eq(350, 120, "idf(확인) = ln(5/5) + 1 = 1.00", 15, "yellow"))
    s.step("idf(반품) = ln((1 + 4) ÷ (1 + 1)) + 1 = ln 2.5 + 1 = 1.92", eq(350, 160, f"idf(반품) = ln(5/2) + 1 = {f(math.log(2.5) + 1, 2)}", 15, "orange"))
    s.step("TF-IDF = 문장 안 횟수 × idf. '반품 확인 부탁'에서 문의 종류를 알려 주는 '반품'이 더 큰 무게를 받습니다.", *bars_v(380, 320, [1.0, math.log(2.5) + 1], ["확인", "반품"], 2.2, 60, 40, 110, ["yellow", "orange"], lambda v: f(v, 2)))
    S.append(s.out())
    sm = np.exp([2, 1, 0]); sm = sm / sm.sum(); V = np.array([[1, 0], [0, 1], [1, 1]]); out = sm @ V
    s = Sc("과정: 어텐션 — 점수, 비율, 섞기", 3)
    s.bg(box(40, 60, 120, 40, "q = (1, 0)", "#1e293b", "yellow", "yellow", 14), *[box(220, 50 + 56 * i, 130, 40, f"k{i + 1} = {k}", "#1e293b", "cyan", "cyan", 13) for i, k in enumerate(["(2, 0)", "(1, 1)", "(0, 2)"])])
    s.step("질문 q 하나와 열쇠 셋(2차원, 작은 숫자로 만든 예).", ar(160, 80, 220, 70, "line"), ar(160, 80, 220, 126, "line"), ar(160, 80, 220, 182, "line"))
    s.step("점수 = q · k: 2, 1, 0 — 같은 방향일수록 큼.", *[tx(380, 76 + 56 * i, f"q·k = {v}", 14, "txt", "start") for i, v in enumerate([2, 1, 0])])
    s.step(f"소프트맥스로 합 1인 비율: e² : e¹ : e⁰ → {f(sm[0])}, {f(sm[1])}, {f(sm[2])}.", *[tx(500, 76 + 56 * i, f"→ {f(sm[i])}", 14, "yellow", "start", 700) for i in range(3)],
           *[box(380, 214 - 4 + 0 * i, 0, 0) for i in range(0)])
    s.step(f"값 v₁ = (1, 0), v₂ = (0, 1), v₃ = (1, 1)을 그 비율로 섞어 출력 = ({f(out[0])}, {f(out[1])}). 질문과 맞는 단어의 정보를 많이 가져옵니다.",
           eq(40, 260, f"{f(sm[0])}·(1, 0) + {f(sm[1])}·(0, 1) + {f(sm[2])}·(1, 1)", 14, "txt"), eq(40, 292, f"= ({f(out[0])}, {f(out[1])})", 17, "yellow"))
    S.append(s.out())
    if D.get("qs"):
        qi = 1; q, g = D["qs"][qi]; st, se = D["st"][qi], D["se"][qi]; hy = [.5 * a + .5 * b for a, b in zip(st, se)]
        top = sorted(range(len(hy)), key=lambda i: -hy[i])[:3]; ti, ei = int(np.argmax(st)), int(np.argmax(se))
        s = Sc("과정: RAG — 문서를 찾고 그 근거로 답한다", 6)
        s.step(f"고객 질문: '{q}'. 정책 문서 12개 중 근거를 찾습니다.", box(40, 50, 560, 40, q, "#1e293b", "yellow", "yellow", 15))
        s.step(f"같은 단어(TF-IDF)만 보면 1등은 문서 {ti} '{D['docs'][ti][:18]}…' — '반품'이라는 단어가 정책 문서에 없어 엉뚱한 곳을 찾습니다.", box(40, 110, 560, 36, f"TF-IDF 1등: 문서 {ti} ({f(st[ti])})", "#1e293b", "red", "red", 13))
        s.step(f"비슷한 뜻(임베딩)과 반반 섞으면 1등은 문서 {top[0]}(점수 {f(hy[top[0]])}). 임베딩이 '반품 ≈ 환불'을 알기 때문입니다.",
               *[box(40, 166 + 42 * k, 560, 34, f"{k + 1}등 문서 {i}: {D['docs'][i][:26]}… ({f(hy[i])})", "teal" if i == g else "#1e293b", None if i == g else "line", "#0b1220" if i == g else "soft", 12) for k, i in enumerate(top)])
        s.step(f"그 문서의 숫자로 답합니다: '{D['ans'][top[0]]}'. 근거 문장을 함께 보여 줘 사람이 확인합니다(질문 36개 중 1등 적중 {f(D['hit']['h1'])}).", box(160, 300, 320, 40, f"답: {D['ans'][top[0]]} (근거: 문서 {top[0]})", "yellow", None, "#0b1220", 15))
        S.append(s.out())
    return S


# =========================================================== 15주
def w15():
    S = []; D = P("w15")
    s = Sc("과정: 리턴 — 먼 보상일수록 γ만큼 깎는다", 1)
    rs = [-1, -1, 10]; g = 0.9
    s.bg(*[box(60 + 170 * t, 70, 120, 44, f"r{t + 1} = {r}", "#1e293b", "teal" if r > 0 else "red", "txt", 15) for t, r in enumerate(rs)], *[ar(180 + 170 * t, 92, 230 + 170 * t, 92) for t in range(2)])
    s.step("세 걸음 동안 받은 보상 −1, −1, 10. 할인율 γ = 0.9(작은 숫자로 만든 예).", eq(60, 160, "G = r₁ + γ r₂ + γ² r₃", 16, "txt"))
    tot = 0
    for t, r in enumerate(rs):
        v = r * g ** t; tot += v
        s.step(f"{t + 1}번째 보상 × γ^{t} = {r} × {f(g ** t, 2)} = {f(v, 2)}.", tx(120 + 170 * t, 140, f"× {f(g ** t, 2)} = {f(v, 2)}", 14, "yellow", "middle", 700))
    s.step(f"합 G = −1 − 0.9 + 8.1 = {f(tot, 1)}. 나중 보상일수록 작게 세지만, 먼 곳의 큰 보상도 지금 판단에 들어옵니다.", box(60, 220, 300, 44, f"G = {f(tot, 1)}", "yellow", None, "#0b1220", 17))
    S.append(s.out())
    V = D.get("vh", [[[0] * 12] * 4])[-1]
    up, rt, lf, st = V[1][1], V[2][2], V[2][0], V[3][0]
    s = Sc("과정: 벨만 식 — 이웃 넷 중 가장 좋은 쪽", 2)
    cx, cy, cs = 200, 190, 70
    s.bg(box(cx - cs / 2, cy - cs / 2, cs, cs, "?", "#1e293b", "yellow", "yellow", 18), box(cx - cs / 2, cy - cs * 1.5 - 6, cs, cs, f(up, 0), "#1e293b", "teal", "txt", 15), box(cx + cs / 2 + 6, cy - cs / 2, cs, cs, f(rt, 0), "#1e293b", "teal", "txt", 15),
         box(cx - cs * 1.5 - 6, cy - cs / 2, cs, cs, f(lf, 0), "#1e293b", "teal", "txt", 15), box(cx - cs / 2, cy + cs / 2 + 6, cs, cs, "틈", "#7f1d1d", None, "txt", 14))
    s.step("틈 바로 위 자리(2번째 열)의 가치를 구합니다. 이웃의 가치는 이미 계산된 값입니다(노트북의 수렴한 가치).", tx(400, 80, "이웃 가치", 14, "soft", "start"))
    cands = [("위", -1 + up), ("오른쪽", -1 + rt), ("왼쪽", -1 + lf), ("아래(틈)", -100 + st)]
    for i, (nm, v) in enumerate(cands):
        s.step(f"{nm}: 보상 {'−100(틈, 출발점으로)' if '틈' in nm else '−1'} + 그 자리 가치 = {f(v, 0)}.", eq(400, 116 + 34 * i, f"{nm}: {f(v, 0)}", 15, "teal" if v == max(c[1] for c in cands) else "txt"))
    best = max(cands, key=lambda z: z[1])
    s.step(f"가장 큰 값 {f(best[1], 0)} → 이 자리의 가치 V = {f(best[1], 0)}, 가장 좋은 행동 = {best[0]}. 모든 자리를 이렇게 되풀이하면 가치가 퍼집니다.", box(cx - cs / 2, cy - cs / 2, cs, cs, f(best[1], 0), "teal", None, "#0b1220", 18), box(400, 270, 220, 40, f"V = {f(best[1], 0)} ({best[0]})", "teal", None, "#0b1220", 15))
    S.append(s.out())
    s = Sc("과정: Q-학습 한 번 고치기", 3)
    s.step("지금 Q(s, a) = 2. 해 보니 보상 r = −1, 도착한 곳에서 가장 큰 Q = 5. α = 0.5, γ = 0.9(작은 숫자로 만든 예).", box(40, 60, 150, 44, "Q(s, a) = 2", "#1e293b", "teal", "teal", 15), box(240, 60, 150, 44, "r = −1", "#1e293b", "red", "red", 15), box(440, 60, 160, 44, "max Q(s′) = 5", "#1e293b", "cyan", "cyan", 15))
    s.step("목표 = r + γ × max Q(s′) = −1 + 0.9 × 5 = 3.5 — 해 보고 알게 된 값.", eq(40, 160, "목표 = −1 + 0.9 × 5 = 3.5", 16, "yellow"))
    s.step("차이 = 목표 − 지금 Q = 3.5 − 2 = 1.5 — 생각보다 좋았습니다.", eq(40, 200, "차이 = 3.5 − 2 = 1.5", 16, "orange"))
    s.step("Q ← 2 + α × 1.5 = 2 + 0.75 = 2.75. 한 번에 다 믿지 않고 절반만 고칩니다.", eq(40, 240, "Q ← 2 + 0.5 × 1.5 = 2.75", 17, "teal"), *bars_v(440, 320, [2, 2.75, 3.5], ["전", "후", "목표"], 4, 44, 16, 120, ["soft", "teal", "yellow"], lambda v: f(v, 2)))
    S.append(s.out())
    s = Sc("과정: ε-탐욕 — 대부분은 최선, 가끔은 무작위", 4)
    Qv = [-3, -1, -5, -2]; nm = ["위", "오른쪽", "아래", "왼쪽"]; e = 0.1
    pr = [e / 4 + (1 - e if i == 1 else 0) for i in range(4)]
    s.step("한 자리의 Q 값: 위 −3, 오른쪽 −1, 아래 −5, 왼쪽 −2(작은 숫자로 만든 예). 가장 큰 것은 오른쪽.", *[box(60 + 140 * i, 70, 110, 44, f"{nm[i]} {Qv[i]}", "#1e293b", "yellow" if i == 1 else "line", "txt", 14) for i in range(4)])
    s.step("ε = 0.1: 90%는 Q가 가장 큰 오른쪽, 10%는 네 방향 중 아무거나(각 2.5%).", eq(60, 160, "0.9 × 최선 + 0.1 × 무작위", 15, "txt"))
    s.step(f"그래서 오른쪽 확률 = 0.9 + 0.1 ÷ 4 = {f(pr[1], 3)}, 나머지 각 {f(pr[0], 3)}.", *bars_v(80, 320, pr, nm, 1, 70, 60, 130, ["soft", "yellow", "soft", "soft"]))
    s.step("가끔의 무작위 덕분에 Q 표에 아직 모르는 길도 알아봅니다. 대신 그만큼 실수(틈에 빠짐)도 합니다.", eq(360, 200, "탐험 ↔ 이용", 16, "orange"))
    S.append(s.out())
    s = Sc("과정: SARSA와 Q-학습의 목표가 다른 곳", 6)
    s.step("틈 바로 위 자리. 다음 자리에서 Q: 오른쪽 −12, 아래(틈) −110(작은 숫자로 만든 예). r = −1, γ = 1.", box(60, 60, 220, 44, "다음 자리 Q: 오른쪽 −12", "#1e293b", "teal", "txt", 13), box(320, 60, 260, 44, "다음 자리 Q: 아래(틈) −110", "#7f1d1d", None, "txt", 13))
    s.step("Q-학습: 다음엔 가장 좋은 행동(오른쪽)을 한다고 보고 목표 = −1 + (−12) = −13.", eq(60, 160, "Q-학습 목표 = −1 + max = −13", 16, "orange"))
    s.step("SARSA: 실제로 고른 다음 행동으로 계산 — 10% 무작위로 '아래'를 골랐다면 목표 = −1 + (−110) = −111.", eq(60, 200, "SARSA 목표 = −1 + Q(실제로 고른 행동) = −111", 15, "green"))
    s.step("그래서 SARSA는 '실수할 수도 있는 나'를 셈에 넣어 틈 옆 자리를 나쁘게 보고 한 줄 위로 돌아갑니다. Q-학습은 실수하지 않는 나를 가정합니다.", box(60, 250, 520, 44, "SARSA = 안전한 길 · Q-학습 = 최단 길", "teal", None, "#0b1220", 15))
    S.append(s.out())
    return S


# =========================================================== 기말
def wfin():
    S = []; D = P("wfin"); B = D.get("b", {}); C = D.get("c", {})
    s = Sc("과정: 특징에 미래가 섞이면 — 앞뒤 5년 평균", 3)
    yrs = [1977, 1978, 1979, 1980, 1981]
    s.bg(*[box(60 + 104 * i, 70, 92, 44, str(y), "#1e293b", "line", "txt", 14) for i, y in enumerate(yrs)])
    s.step("1979년 흑점 수를 맞히려 합니다. 시아판의 특징 '앞뒤 5년 평균'은 1977~1981년 값의 평균입니다.", box(268, 70, 92, 44, "1979", "#1e293b", "yellow", "yellow", 15))
    s.step("그 안에 맞힐 값(1979) 자체와, 아직 오지 않은 1980·1981년이 들어 있습니다.", *[box(60 + 104 * i, 70, 92, 44, str(y), "#7f1d1d", None, "txt", 14) for i, y in enumerate(yrs) if i >= 2], tx(320, 140, "맞힐 값 + 미래 값이 특징에 섞임", 14, "red", "middle", 700))
    s.step(f"그래서 해를 섞은 검증에서는 RMSE {B.get('sia_val', 0)} — 답을 보고 푼 셈입니다.", eq(60, 200, f"검증 RMSE {B.get('sia_val', 0)}", 16, "orange"))
    s.step(f"연말에 내년을 예측할 때는 지난 5년 평균밖에 없습니다. 그 값으로 돌리면 {B.get('sia_use', 0)} — 작년 값 그대로({B.get('naive', 0)})보다 나쁩니다.",
           *[box(60 + 104 * i, 240, 92, 40, str(y - 5), "#1e293b", "teal", "teal", 13) for i, y in enumerate(yrs)], eq(60, 320, f"실제로 써 보면 RMSE {B.get('sia_use', 0)}", 16, "red"))
    S.append(s.out())
    s = Sc("과정: 미끄러짐을 넣으면 Q-학습의 목표가 바뀐다", 4)
    s.step("틈 바로 위 자리에서 '오른쪽'으로 가려 합니다. 바닥이 미끄러워 10%는 네 방향 중 아무 쪽으로나 갑니다(각 2.5%).", box(60, 60, 520, 44, "오른쪽을 골라도 2.5%는 아래(틈)로", "#1e293b", "yellow", "yellow", 14))
    s.step("미끄러짐이 없는 시뮬레이터: 오른쪽의 값 = −1 + (다음 자리 가치). 틈은 셈에 들어가지 않습니다.", eq(60, 160, "시아판: Q(오른쪽) = −1 + V(다음)", 15, "red"))
    s.step("미끄러짐이 있으면: 2.5%의 확률로 −100(틈)이 섞여, 그 자리의 기대 가치가 크게 떨어집니다.", eq(60, 200, "모아판: Q(오른쪽) ≈ 0.975 × (−1 + V(다음)) + 0.025 × (−100 + V(출발))", 13, "green"))
    s.step(f"그래서 모아판 표는 틈 옆 자리를 나쁘게 보고 한 줄 위로 돌아갑니다. 실제 창고 사고: 시아판 {C.get('sia_fall', 0):.3f}, 모아판 {C.get('moa_fall', 0):.3f}.", box(60, 260, 520, 44, f"사고 {C.get('sia_fall', 0):.3f} → {C.get('moa_fall', 0):.3f}", "teal", None, "#0b1220", 15))
    S.append(s.out())
    return S

BUILDERS = {1: w01, 2: w02, 3: w03, 4: w04, 5: w05, 6: w06, 7: w07, 8: w08, "중간": wmid, 9: w09, 10: w10, 11: w11, 12: w12, 13: w13, 14: w14, 15: w15, "기말": wfin}
def scenes(week):
    b = BUILDERS.get(week)
    return b() if b else []
