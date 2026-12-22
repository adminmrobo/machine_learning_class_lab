# -*- coding: utf-8 -*-
TITLE = "15주 — 해 보고 보상으로 배운다: 강화학습과 Q-학습"
NB_NAME = "w15_reinforcement_q"
"""15주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("mdp", "상태·행동·보상 — 공장 바닥 격자와 되돌려 받는 보상(리턴)", r'''import numpy as np
# X1 공장의 운반 로봇이 움직이는 바닥을 4 × 12 격자로 단순화한 연습용 환경(이 시리즈를 위해 만든 것)
# 출발 S = 맨 아래 왼쪽, 도착 G = 맨 아래 오른쪽, 그 사이 맨 아래 줄은 '컨베이어 틈'(빠지면 −100, 출발점으로 되돌아감)
NR, NC = 4, 12; START, GOAL = (3, 0), (3, 11)
GAP = {(3, c) for c in range(1, 11)}
ACTS = [(-1, 0), (0, 1), (1, 0), (0, -1)]; ANAME = ["위", "오른쪽", "아래", "왼쪽"]
def step(s, a, gap=GAP):
    r, c = s; dr, dc = ACTS[a]
    r2, c2 = min(NR - 1, max(0, r + dr)), min(NC - 1, max(0, c + dc))
    if (r2, c2) in gap: return START, -100, False                    # 틈에 빠짐 → 큰 벌점, 출발점으로
    return (r2, c2), -1, (r2, c2) == GOAL                            # 한 걸음마다 −1(시간 비용)
nS = NR * NC; sid = lambda s: s[0] * NC + s[1]
print("상태", nS, "개 | 행동 4개(위·오른쪽·아래·왼쪽) | 한 걸음 −1, 틈 −100, 도착하면 끝")
def ret(rs, g): return sum(r * g ** t for t, r in enumerate(rs))
short = [-1] * 13; safe = [-1] * 17
for g in [1.0, 0.9]:
    print(f"γ = {g}: 틈 옆 최단 길(13걸음) 리턴 {ret(short, g):.2f} | 위로 돌아가는 길(17걸음) {ret(safe, g):.2f}")
print("작은 숫자 예: 보상 (−1, −1, 10), γ = 0.9 → 리턴", round(ret([-1, -1, 10], 0.9), 2))''',
 [("Gₜ = rₜ₊₁ + γ rₜ₊₂ + γ² rₜ₊₃ + …", "def ret(rs, g): return sum(r * g ** t for t, r in enumerate(rs))", "앞으로 받을 보상의 합 — 먼 보상일수록 γ만큼씩 깎음"),
  ("(s, a) → (s′, r)", "def step(s, a):", "상태 s에서 행동 a를 하면 다음 상태 s′와 보상 r이 정해짐(환경)")]),

("vi", "가치 함수와 벨만 식 — 모델을 알면 거꾸로 계산한다", r'''def value_iteration(gamma=1.0, iters=30):
    V = np.zeros((NR, NC)); hist = [V.copy()]
    for _ in range(iters):
        V2 = V.copy()
        for r in range(NR):
            for c in range(NC):
                s = (r, c)
                if s == GOAL or s in GAP: continue
                V2[r, c] = max(rw + gamma * (0 if dn else V[s2]) for s2, rw, dn in (step(s, a) for a in range(4)))   # 벨만 최적 식
        V = V2; hist.append(V.copy())
    return V, hist
V, VH = value_iteration()
def greedy_from_V(V):
    P = np.zeros((NR, NC), int)
    for r in range(NR):
        for c in range(NC):
            P[r, c] = int(np.argmax([rw + (0 if dn else V[s2]) for s2, rw, dn in (step((r, c), a) for a in range(4))]))
    return P
PV = greedy_from_V(V)
print("반복 0 → 30, 출발점 가치:", [round(float(h[START]), 1) for h in VH[::5]])
print("수렴한 가치(맨 아래 줄 위 한 줄):", V[2].round(0))
print("출발점 가치 V(S) =", V[START], "→ 최단 13걸음")''',
 [("V(s) = maxₐ [ r(s, a) + γ V(s′) ]", "V2[r, c] = max(rw + gamma * (0 if dn else V[s2]) for s2, rw, dn in (step(s, a) for a in range(4)))", "지금 보상 + 도착한 곳의 가치가 가장 큰 행동의 값(벨만 최적 식)"),
  ("π(s) = argmaxₐ [ r + γ V(s′) ]", "P[r, c] = int(np.argmax([rw + (0 if dn else V[s2]) for s2, rw, dn in (step((r, c), a) for a in range(4))]))", "가치가 정해지면 가장 좋은 행동이 정책")]),

("ql", "Q-학습 — 모델 없이 해 보며 표를 채운다", r'''def run(method="q", episodes=500, alpha=0.5, eps=0.1, seed=0, gamma=1.0, snaps=(), bridge_at=None):
    rng = np.random.default_rng(seed); Q = np.zeros((nS, 4)); R = []; S = {}
    pick = lambda s: int(rng.integers(4)) if rng.random() < eps else int(rng.choice(np.flatnonzero(Q[sid(s)] == Q[sid(s)].max())))
    for ep in range(episodes):
        s = START; a = pick(s); tot = 0; gap = set() if bridge_at is not None and ep >= bridge_at else GAP   # bridge_at: 그 에피소드부터 틈을 덮음(배치 변경)
        for _ in range(500):
            s2, r, done = step(s, a, gap); tot += r; a2 = pick(s2)
            target = r if done else r + gamma * (Q[sid(s2)].max() if method == "q" else Q[sid(s2), a2])   # Q-학습: 다음 상태의 최댓값 / SARSA: 실제로 고른 다음 행동
            Q[sid(s), a] += alpha * (target - Q[sid(s), a])
            s, a = s2, a2
            if done: break
        R.append(tot)
        if ep + 1 in snaps: S[ep + 1] = Q.copy()
    return Q, np.array(R), S
def greedy_path(Q, limit=60, gap=GAP):
    s, path = START, [START]
    for _ in range(limit):
        a = int(np.argmax(Q[sid(s)])); s, r, d = step(s, a, gap); path.append(s)
        if d or r == -100: break
    return path
SN = (1, 10, 50, 100, 500)
Qq, Rq, Sq = run("q", snaps=SN)
pq = greedy_path(Qq)
print("Q-학습 500에피소드 — 처음 10번 평균 보상", Rq[:10].mean().round(1), "| 마지막 100번", Rq[-100:].mean().round(1))
print("탐험 없이 Q 표대로 가면:", len(pq) - 1, "걸음", "도착" if pq[-1] == GOAL else "실패")
print("작은 숫자 예: Q = 2, r = −1, 다음 상태 최대 Q = 5, α = 0.5, γ = 0.9 → Q =", 2 + 0.5 * (-1 + 0.9 * 5 - 2))''',
 [("Q(s, a) ← Q(s, a) + α [ r + γ maxₐ′ Q(s′, a′) − Q(s, a) ]", "Q[sid(s), a] += alpha * (target - Q[sid(s), a])", "해 본 결과(목표)와 지금 생각(Q)의 차이만큼 조금 고침"),
  ("목표 = r + γ maxₐ′ Q(s′, a′)", 'target = r if done else r + gamma * (Q[sid(s2)].max() if method == "q" else Q[sid(s2), a2])', "다음 상태에서 가장 좋은 행동을 할 거라고 보고 계산"),
  ("ε-탐욕: 확률 ε로 무작위, 나머지는 Q가 가장 큰 행동", "pick = lambda s: int(rng.integers(4)) if rng.random() < eps else int(rng.choice(np.flatnonzero(Q[sid(s)] == Q[sid(s)].max())))", "가끔은 처음 가 보는 길도 해 봄")]),

("eps", "탐험과 이용 — ε을 얼마로 할까", r'''EPS = {}
for e in [0.0, 0.05, 0.1, 0.3]:
    rs, ok = [], []
    for sd in range(5):                                                # 시작값 다섯 번 평균
        Q_, R_, _ = run("q", eps=e, seed=sd); rs.append(R_); p_ = greedy_path(Q_); ok.append(p_[-1] == GOAL and len(p_) - 1 == 13)
    rs = np.array(rs); EPS[e] = (rs.mean(0), float(np.mean(ok)), float(rs[:, -100:].mean()))
    print(f"ε = {e:4.2f}: 마지막 100에피소드 평균 보상 {EPS[e][2]:7.1f} | 탐험 없이 갈 때 최단 13걸음을 찾은 비율 {EPS[e][1]:.1f}")
# ε = 0도 최단 길을 찾은 이유: 처음 Q가 0이고 한 걸음마다 −1이라, 안 가 본 행동(0)이 늘 더 좋아 보여 저절로 탐험(낙관적 초깃값)
# 그럼 탐험은 언제 꼭 필요할까? — 250번째 에피소드부터 컨베이어 틈을 덮개로 덮어 맨 아래 줄이 안전해지면(배치 변경, 최단 11걸음)
BR = {}
for e in [0.0, 0.1]:
    L_ = [len(greedy_path(run("q", eps=e, seed=sd, bridge_at=250)[0], gap=set())) - 1 for sd in range(5)]
    BR[e] = L_
    print(f"ε = {e:4.2f}: 틈을 덮은 뒤 탐험 없이 갈 때 걸음 수(시작값 다섯 번) {L_} — 최단은 11")''',
 [("ε 크면 많이 알아보지만 학습 중 보상↓, ε = 0이면 처음 찾은 길만 고집", "for e in [0.0, 0.05, 0.1, 0.3]:", "탐험과 이용의 균형")]),

("dqn", "표 대신 신경망 — 심층 Q-신경망(DQN)", r'''def feat(s):                                                           # 상태를 '몇째 줄'(4) + '몇째 열'(12) 표시 16개로 — 48가지 상태를 모두 외우지 않고 줄과 열로 나눠 봄
    v = np.zeros(NR + NC); v[s[0]] = 1; v[NR + s[1]] = 1; return v
class Net:
    def __init__(s, seed):
        r = np.random.default_rng(seed); s.W = [r.normal(0, np.sqrt(2 / 16), (NR + NC, 64)), r.normal(0, np.sqrt(2 / 64), (64, 64)), r.normal(0, np.sqrt(2 / 64), (64, 4)) * .1]
        s.b = [np.zeros(64), np.zeros(64), np.zeros(4)]; s.m = [np.zeros_like(p) for p in s.W + s.b]; s.v = [np.zeros_like(p) for p in s.W + s.b]; s.t = 0
    def fwd(s, X):
        h1 = np.maximum(0, X @ s.W[0] + s.b[0]); h2 = np.maximum(0, h1 @ s.W[1] + s.b[1]); return h1, h2, h2 @ s.W[2] + s.b[2]
    def q(s, X): return s.fwd(X)[2]
    def train(s, X, A, Y, lr=1e-3):
        h1, h2, out = s.fwd(X); d = np.zeros_like(out); idx = np.arange(len(A))
        d[idx, A] = np.clip(out[idx, A] - Y, -1, 1) / len(A)          # 고른 행동의 Q만 목표에 맞춤(오차 크기는 1로 자름)
        g2 = h2.T @ d; d2 = (d @ s.W[2].T) * (h2 > 0); g1 = h1.T @ d2; d1 = (d2 @ s.W[1].T) * (h1 > 0); g0 = X.T @ d1
        gs = [g0, g1, g2, d1.sum(0), d2.sum(0), d.sum(0)]; s.t += 1
        for i, (p, g) in enumerate(zip(s.W + s.b, gs)):                 # 11주의 Adam
            s.m[i] = .9 * s.m[i] + .1 * g; s.v[i] = .999 * s.v[i] + .001 * g * g
            p -= lr * (s.m[i] / (1 - .9 ** s.t)) / (np.sqrt(s.v[i] / (1 - .999 ** s.t)) + 1e-8)
        return float(np.mean(np.abs(out[idx, A] - Y)))
    def copy_from(s, o): s.W = [w.copy() for w in o.W]; s.b = [b.copy() for b in o.b]
def dqn(episodes=400, seed=0, gamma=0.99):
    rng = np.random.default_rng(seed); net, tgt = Net(seed), Net(seed); tgt.copy_from(net)
    buf, R, L, steps = [], [], [], 0
    for ep in range(episodes):
        eps = max(0.05, 1 - ep / 250); s = START; tot = 0
        for _ in range(100):
            a = int(rng.integers(4)) if rng.random() < eps else int(np.argmax(net.q(feat(s)[None])[0]))
            s2, r, done = step(s, a); tot += r
            buf.append((feat(s), a, r / 100, feat(s2), done)); buf = buf[-5000:]   # 경험 저장(보상은 100으로 나눠 크기 맞춤)
            s = s2; steps += 1
            if len(buf) >= 500:
                B = [buf[i] for i in rng.integers(len(buf), size=64)]          # 경험 재생: 무작위로 64개
                X = np.array([b[0] for b in B]); A_ = np.array([b[1] for b in B]); X2 = np.array([b[3] for b in B])
                Y = np.array([b[2] for b in B]) + gamma * (1 - np.array([b[4] for b in B])) * tgt.q(X2).max(1)   # 목표는 따로 둔 목표 신경망으로
                L.append(net.train(X, A_, Y))
            if steps % 300 == 0: tgt.copy_from(net)
            if done: break
        R.append(tot)
    return net, np.array(R), np.array(L)
net, Rd, Ld = dqn(episodes=500)
Qn = np.array([net.q(feat((r, c))[None])[0] for r in range(NR) for c in range(NC)])
pd = greedy_path(Qn)
npar = sum(w.size for w in net.W) + sum(b.size for b in net.b)
print("DQN 매개변수", npar, "개 (Q 표는", nS * 4, "개) — 이 작은 격자에서는 표가 훨씬 작음")
print("DQN 처음 50에피소드 평균 보상", Rd[:50].mean().round(1), "| 마지막 50", Rd[-50:].mean().round(1))
print("탐험 없이 신경망대로 가면:", len(pd) - 1, "걸음", "도착" if pd[-1] == GOAL else "실패")
for nr, nc in [(4, 12), (40, 120), (400, 1200)]:
    print(f"격자 {nr} × {nc}: 상태 {nr * nc:,}개 → Q 표 {nr * nc * 4:,}개 / 같은 구조 신경망 {(nr + nc) * 64 + 64 + 64 * 64 + 64 + 64 * 4 + 4:,}개")''',
 [("손실 = ( Q_θ(s, a) − [ r + γ maxₐ′ Q_θ⁻(s′, a′) ] )²", "Y = np.array([b[2] for b in B]) + gamma * (1 - np.array([b[4] for b in B])) * tgt.q(X2).max(1)", "표 대신 신경망 θ가 Q를 냄 — 목표는 천천히 따라오는 목표 신경망 θ⁻로"),
  ("경험 재생: 지난 경험에서 무작위로 뽑아 학습", "B = [buf[i] for i in rng.integers(len(buf), size=64)]", "연달아 일어난 비슷한 경험만 배우는 것을 막음")]),

("duel", "담판 — 안전한 SARSA 대 최단 Q-학습(학습하면서 일할 때)", r'''res = {}
for m in ["sarsa", "q"]:
    rs, paths = [], []
    for sd in range(10):
        Q_, R_, _ = run(m, eps=0.1, seed=sd); rs.append(R_); paths.append(greedy_path(Q_))
    rs = np.array(rs); res[m] = dict(curve=rs.mean(0), online=float(rs[:, 100:].mean()), falls=float((rs[:, 100:] <= -100).mean()), plen=float(np.mean([len(p) - 1 for p in paths])), path=paths[0],
                  ok=float(np.mean([p[-1] == GOAL for p in paths])), lens=[len(p) - 1 for p in paths])
    print(f"{m:5s}: 학습 중(101~500번째) 평균 보상 {res[m]['online']:.1f} | 그 에피소드 중 틈에 빠진 비율 {res[m]['falls']:.3f} | 탐험을 끄고 갈 때 걸음(시작값 열 번) {res[m]['lens']} — 도착 비율 {res[m]['ok']:.1f}")
print("기준선 — 늘 무작위로 움직이면 평균 보상:", round(float(np.mean([run('q', episodes=50, eps=1.0, seed=s)[1].mean() for s in range(3)])), 1))''',
 [("SARSA 목표 = r + γ Q(s′, a′)  (a′ = 실제로 고른 다음 행동)", 'Q[sid(s2), a2]', "탐험까지 포함한 '실제로 할 행동'으로 계산 — 실수할 수 있는 길을 피함")]),
]

PANEL_DUMP = r'''
import numpy as _n
_d = lambda a, k=50: [round(float(v), 2) for v in _n.asarray(a).reshape(-1, k).mean(1)] if len(a) % k == 0 else [round(float(v), 2) for v in a]
def _pol(Q): return [[int(_n.argmax(Q[sid((r, c))])) for c in range(NC)] for r in range(NR)]
def _vmax(Q): return [[round(float(Q[sid((r, c))].max()), 1) for c in range(NC)] for r in range(NR)]
_OUT.write_text(_js.dumps(dict(NR=NR, NC=NC, start=START, goal=GOAL, gap=sorted(GAP), anames=ANAME,
    ret=dict(s1=ret(short, 1.0), s9=round(ret(short, .9), 2), f1=ret(safe, 1.0), f9=round(ret(safe, .9), 2), toy=round(ret([-1, -1, 10], .9), 2)),
    vh=[[[round(float(v), 1) for v in row] for row in h] for h in VH[:16]], pv=PV.tolist(), vs=float(V[START]),
    qs={str(k): dict(v=_vmax(Q_), p=_pol(Q_), path=[list(p) for p in greedy_path(Q_)]) for k, Q_ in Sq.items()},
    rq=_d(Rq, 10), rq10=round(float(Rq[:10].mean()), 1), rq100=round(float(Rq[-100:].mean()), 1), lpq=len(pq) - 1,
    eps={str(k): dict(c=_d(v[0], 10), ok=v[1], last=round(v[2], 1)) for k, v in EPS.items()}, br={str(k): v for k, v in BR.items()},
    rd=_d(Rd, 10), ld=_d(Ld[:len(Ld) // 100 * 100], len(Ld) // 100) if len(Ld) >= 100 else [], rd50=round(float(Rd[:50].mean()), 1), rdl=round(float(Rd[-50:].mean()), 1),
    qn=dict(v=_vmax(Qn), p=_pol(Qn), path=[list(p) for p in pd]), lpd=len(pd) - 1, okd=bool(pd[-1] == GOAL), npar=int(npar),
    duel={m: dict(c=_d(r_["curve"], 10), online=round(r_["online"], 1), falls=round(r_["falls"], 3), plen=round(r_["plen"], 1), ok=r_["ok"], lens=r_["lens"], path=[list(p) for p in r_["path"]]) for m, r_ in res.items()},
    toyq=2 + 0.5 * (-1 + 0.9 * 5 - 2)), ensure_ascii=False, default=float))
'''
