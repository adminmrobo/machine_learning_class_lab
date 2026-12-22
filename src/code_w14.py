# -*- coding: utf-8 -*-
TITLE = "14주 — 글을 숫자로 바꿔 판단한다: 자연어 처리와 대규모 언어 모델"
NB_NAME = "w14_nlp_llm"
"""14주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("bow", "글을 숫자로 — 단어 주머니와 TF-IDF", r'''import os, re, math
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import keras
from collections import Counter
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# X2 회사의 고객 문의를 흉내 낸 연습용 문장(이 시리즈를 위해 만든 규칙으로 생성) — 0 환불 · 1 배송 · 2 고장 · 3 계정
NAMES = ["환불", "배송", "고장", "계정"]
KW = [["환불", "반품", "취소", "결제취소"], ["배송", "택배", "배달", "도착"], ["고장", "수리", "불량", "파손"], ["로그인", "비밀번호", "계정", "아이디"]]
OBJ = [["상품", "주문", "금액", "카드값"], ["상품", "주문", "물건", "상자"], ["화면", "전원", "버튼", "충전기"], ["앱", "홈페이지", "회원정보", "인증번호"]]
VERB = [["돌려받고 싶어요", "해 주세요", "가능한가요", "언제 되나요"], ["언제 오나요", "너무 늦어요", "아직 안 왔어요", "조회하고 싶어요"],
        ["안 켜져요", "깨졌어요", "이상해요", "맡기고 싶어요"], ["안 돼요", "잊어버렸어요", "바꾸고 싶어요", "잠겼어요"]]
PRE = ["", "", "안녕하세요", "저기요", "급해요", "어제", "오늘", "지난주에", "제가"]
POST = ["", "", "확인 부탁드립니다", "빨리 부탁드려요", "문의드립니다"]
NEUTRAL = ["문의드려요", "질문 있어요", "알려 주세요", "궁금해요"]
def make(n, seed, p_malgo=0.2):
    r = np.random.default_rng(seed); X, y, mg = [], [], []
    for _ in range(n):
        c = int(r.integers(4)); pick = lambda L: L[int(r.integers(len(L)))]
        if r.random() < p_malgo:                                     # "A 말고 B" — 진짜 문의는 뒤쪽(B)
            a = int(r.choice([k for k in range(4) if k != c]))
            w = [pick(PRE), pick(KW[a]), "말고", pick(KW[c]), pick(NEUTRAL)]; mg.append(True)
        else:
            k = int(r.integers(4)); o = OBJ[c][k] if r.random() < .5 else pick(OBJ[c])   # 핵심어마다 잘 어울리는 대상이 조금씩 다름
            w = [pick(PRE), "주문한" if r.random() < .3 and c < 2 and o != "주문" else "", o, KW[c][k], pick(VERB[c]), pick(POST)]; mg.append(False)
        X.append(" ".join(t for t in w if t)); y.append(c)
    return X, np.array(y), np.array(mg)
Xa, ya, ma = make(3000, 0)
Xt, yt, mt = make(1000, 1)
print("학습", len(Xa), "문장 | 시험", len(Xt), "문장 | 시험 중 '말고' 문장", int(mt.sum()))
for i in range(4): print(f"  [{NAMES[yt[i]]}] {Xt[i]}")

tok = lambda s: s.split()                                            # 띄어쓰기로 자르기(이 연습 문장은 조사를 떼어 두었음)
cv = CountVectorizer(tokenizer=tok, token_pattern=None, lowercase=False).fit(Xa)
tf = TfidfVectorizer(tokenizer=tok, token_pattern=None, lowercase=False).fit(Xa)
V = cv.get_feature_names_out(); print("단어 사전 크기:", len(V))
s0 = Xt[0]; b0 = cv.transform([s0]).toarray()[0]; t0 = tf.transform([s0]).toarray()[0]
print("문장:", s0)
for j in np.nonzero(b0)[0]: print(f"  {V[j]:10s} 개수 {b0[j]} | idf {tf.idf_[j]:.2f} | TF-IDF {t0[j]:.3f}")
cos = lambda a, b: float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))
pairs = [("어제 주문한 상품 환불 해 주세요", "어제 주문한 상품 반품 해 주세요"), ("어제 주문한 상품 환불 해 주세요", "어제 주문한 상품 언제 오나요"), ("배송 말고 환불 문의드려요", "환불 말고 배송 문의드려요")]
sims = []
for a_, b_ in pairs:
    va, vb = tf.transform([a_, b_]).toarray(); sims.append(cos(va, vb)); print(f"코사인 유사도 {sims[-1]:.3f} : '{a_}' ↔ '{b_}'")
base = float((yt == np.bincount(ya).argmax()).mean())
lr_c = LogisticRegression(max_iter=2000).fit(cv.transform(Xa), ya); acc_c = lr_c.score(cv.transform(Xt), yt)
lr_t = LogisticRegression(max_iter=2000).fit(tf.transform(Xa), ya); acc_t = lr_t.score(tf.transform(Xt), yt)
pt_ = lr_t.predict(tf.transform(Xt)); acc_t_m = float((pt_[mt] == yt[mt]).mean()); acc_t_n = float((pt_[~mt] == yt[~mt]).mean())
print(f"기준선(가장 흔한 문의): {base:.3f} | 단어 개수 + 로지스틱 {acc_c:.3f} | TF-IDF + 로지스틱 {acc_t:.3f}")
print(f"TF-IDF + 로지스틱 — 보통 문장 {acc_t_n:.3f}, '말고' 문장 {acc_t_m:.3f}")''',
 [("TF-IDF(w, d) = tf(w, d) × idf(w),  idf(w) = ln((1 + N)/(1 + df(w))) + 1", "TfidfVectorizer(tokenizer=tok, token_pattern=None, lowercase=False).fit(Xa)", "문장 안에서 자주 나오고(tf), 다른 문장에는 드문(idf) 단어일수록 큰 값 — 모든 문장에 나오는 인사말은 작아짐"),
  ("cos(a, b) = a·b / (‖a‖‖b‖)", "cos = lambda a, b: float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))", "두 문장 벡터가 같은 방향이면 1, 겹치는 단어가 없으면 0"),
  ("P(문의 종류 | 문장) = softmax(W · TF-IDF + b)", "LogisticRegression(max_iter=2000).fit(tf.transform(Xa), ya)", "4주의 로지스틱 회귀(소프트맥스)를 단어 벡터에 그대로")]),

("emb", "단어의 뜻을 숫자로 — 함께 나오는 단어가 뜻을 정한다(단어 임베딩)", r'''toks = [s.split() for s in Xa]
vocab = sorted({w for t in toks for w in t}); wid = {w: i for i, w in enumerate(vocab)}; nV = len(vocab)
Cm = np.zeros((nV, nV))
for t in toks:
    for i, w in enumerate(t):
        for j in range(max(0, i - 2), min(len(t), i + 3)):           # 앞뒤 두 단어 안에 함께 나온 횟수
            if j != i: Cm[wid[w], wid[t[j]]] += 1
tot = Cm.sum(); pw = Cm.sum(1, keepdims=True) / tot; pc = Cm.sum(0, keepdims=True) / tot
with np.errstate(divide="ignore"): PMI = np.log((Cm / tot) / (pw * pc))
PPMI = np.maximum(PMI, 0)                                            # 우연보다 자주 함께 나오면 양수, 아니면 0
U, Sg, Vt = np.linalg.svd(PPMI)
EMB = U[:, :16] * Sg[:16]                                            # 단어마다 숫자 16개(임베딩)
EMBn = EMB / (np.linalg.norm(EMB, axis=1, keepdims=True) + 1e-12)
def near(w, k=4):
    s = EMBn @ EMBn[wid[w]]; o = [vocab[j] for j in np.argsort(-s) if vocab[j] != w][:k]
    return [(x, round(float(s[wid[x]]), 2)) for x in o]
for w in ["환불", "택배", "고장", "비밀번호"]: print(f"'{w}'와 가장 가까운 단어:", near(w))
oh = lambda w: np.eye(nV)[wid[w]]
print(f"원-핫으로 본 '환불'·'반품' 유사도 {cos(oh('환불'), oh('반품')):.2f} | 임베딩으로 본 유사도 {float(EMBn[wid['환불']] @ EMBn[wid['반품']]):.2f}")
print(f"임베딩 '환불'·'택배' 유사도 {float(EMBn[wid['환불']] @ EMBn[wid['택배']]):.2f}")''',
 [("PMI(w, c) = ln( P(w, c) / (P(w) P(c)) ),  PPMI = max(PMI, 0)", "PPMI = np.maximum(PMI, 0)", "두 단어가 우연보다 얼마나 자주 함께 나오나"),
  ("임베딩 = U₁₋₁₆ · Σ₁₋₁₆ (SVD)", "EMB = U[:, :16] * Sg[:16]", "5주의 차원 축소: 단어 수만큼 긴 표를 숫자 16개로 압축 — 비슷한 자리에 오는 단어는 비슷한 숫자"),
  ("원-핫: 서로 다른 단어의 유사도는 언제나 0", "oh = lambda w: np.eye(nV)[wid[w]]", "단어마다 자리 하나 — 뜻이 가까워도 0")]),

("attn", "어텐션 — 문장 안의 단어끼리 서로 얼마나 볼지 정한다", r'''def softmax(z, ax=-1):
    z = z - z.max(ax, keepdims=True); e = np.exp(z); return e / e.sum(ax, keepdims=True)
q = np.array([1.0, 0.0]); K_ = np.array([[2.0, 0.0], [1.0, 1.0], [0.0, 2.0]])   # 작은 숫자 예: 질문 하나, 열쇠 셋(2차원)
sc_ = K_ @ q; print("점수 q·k =", sc_, "→ 소프트맥스", np.round(softmax(sc_), 3))
sents = ["어제 주문한 택배 아직 안 왔어요", "배송 말고 환불 문의드려요", "비밀번호 잊어버렸어요 확인 부탁드립니다"]
ATT = {}
for s in sents:
    t = s.split(); Xe = np.array([EMB[wid[w]] for w in t]); d = Xe.shape[1]
    A = softmax(Xe @ Xe.T / np.sqrt(d))                              # softmax(QKᵀ/√d) — 여기서는 Q = K = 단어 임베딩(학습 전)
    ATT[s] = A; print(s); print(np.round(A, 2))''',
 [("Attention(Q, K, V) = softmax(QKᵀ / √d) V", "A = softmax(Xe @ Xe.T / np.sqrt(d))", "단어(질문 Q)마다 모든 단어(열쇠 K)와의 점수 → 소프트맥스 → 그 비율로 정보(V)를 섞음"),
  ("√d로 나누기", "Xe @ Xe.T / np.sqrt(d)", "숫자가 많을수록 점수가 커져 소프트맥스가 한쪽으로 쏠리는 것을 막음")]),

("tfm", "트랜스포머 분류기 — 어텐션 + 위치", r'''L = keras.layers
keras.utils.set_random_seed(0)
MAXLEN = 8; Vi = {w: i + 1 for i, w in enumerate(vocab)}                # 0은 빈자리
def enc(S): return np.array([[Vi.get(w, 0) for w in s.split()][:MAXLEN] + [0] * (MAXLEN - len(s.split()[:MAXLEN])) for s in S])
Ia, It = enc(Xa), enc(Xt)
class PosEmb(L.Layer):
    def __init__(self, use_pos=True, **kw):
        super().__init__(**kw); self.use_pos = use_pos
        self.tok = L.Embedding(len(Vi) + 1, 32); self.pos = L.Embedding(MAXLEN, 32)
    def call(self, x):
        e = self.tok(x)
        return e + self.pos(keras.ops.arange(MAXLEN)) if self.use_pos else e   # 단어 임베딩 + 위치 임베딩
def transformer(use_pos=True):
    inp = keras.Input((MAXLEN,), dtype="int32")
    x = PosEmb(use_pos)(inp)
    m_ = keras.ops.not_equal(inp, 0); am = keras.ops.repeat(keras.ops.expand_dims(m_, 1), MAXLEN, axis=1)   # 빈자리는 보지 않게(가리기)
    a, sc = L.MultiHeadAttention(num_heads=2, key_dim=16, name="mha")(x, x, attention_mask=am, return_attention_scores=True)
    x = L.LayerNormalization()(x + a)                                # 잔차 연결 + 층 정규화
    x = L.LayerNormalization()(x + L.Dense(32)(L.Dense(64, activation="relu")(x)))
    out = L.Dense(4, activation="softmax")(L.GlobalAveragePooling1D()(x, mask=m_))   # 실제 단어 자리만 평균
    m = keras.Model(inp, out); m.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
    return m, keras.Model(inp, sc)
tfm, tfm_att = transformer(True); tfm.fit(Ia, ya, epochs=25, batch_size=32, verbose=0)
nop, _ = transformer(False); nop.fit(Ia, ya, epochs=25, batch_size=32, verbose=0)
pt_f = tfm.predict(It, verbose=0).argmax(1); pt_n = nop.predict(It, verbose=0).argmax(1)
res = lambda p_: (float((p_ == yt).mean()), float((p_[~mt] == yt[~mt]).mean()), float((p_[mt] == yt[mt]).mean()))
R_tf, R_np = res(pt_f), res(pt_n)
print(f"트랜스포머(위치 있음) 전체 {R_tf[0]:.3f} | 보통 {R_tf[1]:.3f} | '말고' {R_tf[2]:.3f} | 매개변수 {tfm.count_params():,}")
print(f"트랜스포머(위치 없음) 전체 {R_np[0]:.3f} | 보통 {R_np[1]:.3f} | '말고' {R_np[2]:.3f}")
probe = "배송 말고 환불 문의드려요"
Al = tfm_att.predict(enc([probe]), verbose=0)[0].mean(0)[:len(probe.split()), :len(probe.split())]   # 두 머리 평균, 실제 단어 자리만
print("학습된 어텐션(두 머리 평균):"); print(np.round(Al, 2))
print("예측:", NAMES[int(tfm.predict(enc([probe]), verbose=0).argmax())], "| '환불 말고 배송 문의드려요' →", NAMES[int(tfm.predict(enc(["환불 말고 배송 문의드려요"]), verbose=0).argmax())])''',
 [("입력 = 단어 임베딩 + 위치 임베딩", "return e + self.pos(keras.ops.arange(MAXLEN)) if self.use_pos else e", "어텐션은 순서를 모름 — 몇 번째 자리인지를 숫자로 더해 줌"),
  ("x ← LayerNorm(x + MultiHead(x, x, x))", "x = L.LayerNormalization()(x + a)", "어텐션 결과를 원래 값에 더하고(잔차) 크기를 맞춤 — 11주의 정규화"),
  ("MultiHead = 머리 2개의 어텐션을 이어 붙임", "L.MultiHeadAttention(num_heads=2, key_dim=16, name=\"mha\")", "서로 다른 관계를 보는 어텐션 두 벌")]),

("lm", "다음 단어 맞히기 — 언어 모델", r'''S_ = [["<s>"] + s.split() + ["</s>"] for s in Xa]; T_ = [["<s>"] + s.split() + ["</s>"] for s in Xt]
uni = Counter(w for s in S_ for w in s[1:]); bi = Counter((s[i], s[i + 1]) for s in S_ for i in range(len(s) - 1))
tri = Counter((s[i], s[i + 1], s[i + 2]) for s in S_ for i in range(len(s) - 2)); ctx1 = Counter(s[i] for s in S_ for i in range(len(s) - 1))
ctx2 = Counter((s[i], s[i + 1]) for s in S_ for i in range(len(s) - 2))
W_ = sorted(uni); NW = len(W_); NU = sum(uni.values()); k_ = 0.1
p1 = lambda w: (uni[w] + k_) / (NU + k_ * NW)
p2 = lambda a, w: (bi[(a, w)] + k_) / (ctx1[a] + k_ * NW)
p3 = lambda a, b, w: 0.6 * (tri[(a, b, w)] / ctx2[(a, b)] if ctx2[(a, b)] else 0) + 0.3 * p2(b, w) + 0.1 * p1(w)
def ppl(f, n):
    lp, cnt = 0.0, 0
    for s in T_:
        for i in range(1, len(s)):
            lp += math.log(f(s, i)); cnt += 1
    return math.exp(-lp / cnt)
PP = dict(uni=ppl(lambda s, i: p1(s[i]), 1), bi=ppl(lambda s, i: p2(s[i - 1], s[i]), 2), tri=ppl(lambda s, i: p3(s[i - 2] if i > 1 else "<s>", s[i - 1], s[i]) if i > 1 else p2(s[0], s[1]), 3))
print(f"당혹도(perplexity, 낮을수록 좋음): 한 단어 {PP['uni']:.1f} | 앞 한 단어 {PP['bi']:.1f} | 앞 두 단어 {PP['tri']:.1f}  (단어 종류 {NW})")
nxt = lambda a: sorted(((w, p2(a, w)) for w in W_), key=lambda z: -z[1])
print("'주문한' 다음 단어 후보:", [(w, round(p, 3)) for w, p in nxt("주문한")[:5]])
def gen(tau, seed, n=4):
    r = np.random.default_rng(seed); out = []
    for _ in range(n):
        a, s = "<s>", []
        while len(s) < 10:
            ps = np.array([p2(a, w) for w in W_]) ** (1 / tau); ps /= ps.sum()
            a = W_[int(r.choice(NW, p=ps))]
            if a == "</s>": break
            s.append(a)
        out.append(" ".join(s))
    return out
GEN = {t: gen(t, 3) for t in [0.3, 1.0, 3.0]}
for t, g in GEN.items(): print(f"온도 τ = {t}:", g)''',
 [("P(w₁ … wₙ) = Π P(wᵢ | wᵢ₋₁)", "p2 = lambda a, w: (bi[(a, w)] + k_) / (ctx1[a] + k_ * NW)", "앞 단어 다음에 이 단어가 나온 비율(본 적 없으면 조금 나눠 줌)"),
  ("당혹도 = exp(−평균 ln P(정답 단어))", "return math.exp(-lp / cnt)", "다음 단어 후보를 평균 몇 개 중에서 고르는 셈인가 — 낮을수록 잘 맞힘"),
  ("pᵢ ∝ pᵢ^(1/τ)", "ps = np.array([p2(a, w) for w in W_]) ** (1 / tau); ps /= ps.sum()", "온도 τ: 작으면 가장 흔한 말만, 크면 엉뚱한 말도")]),

("rag", "찾아서 답한다 — 검색 증강 생성(RAG)", r'''DOCS = ["환불은 상품을 받은 날부터 14일 안에 신청할 수 있습니다.", "카드 결제의 환불 금액은 신청 후 3영업일 안에 카드사로 돌아갑니다.",
        "주문한 상품은 결제 후 2일 안에 택배로 출발합니다.", "3만원 이상 주문하면 배송비가 무료입니다.", "제주와 섬 지역은 배송에 5일이 더 걸릴 수 있습니다.",
        "제품 고장은 구입 후 1년 동안 무상으로 수리해 드립니다.", "수리를 맡긴 제품은 7일 안에 돌려보내 드립니다.",
        "배송 중 파손된 상품은 사진을 보내 주시면 4일 안에 새 상품으로 바꿔 드립니다.", "비밀번호를 5번 틀리면 계정이 30분 동안 잠깁니다.",
        "인증번호는 보낸 뒤 3분 동안만 쓸 수 있습니다.", "아이디는 가입 후 30일이 지나야 바꿀 수 있습니다.", "고객센터 상담은 평일 오전 9시부터 받습니다."]
QS = [("환불 기한이 며칠인가요", 0), ("반품은 언제까지 할 수 있나요", 0), ("받은 물건 취소 신청 언제까지 돼요", 0),
      ("카드 환불 금액은 언제 들어와요", 1), ("결제취소 하면 돈은 며칠 뒤에 돌아와요", 1), ("카드값 언제 돌려받나요", 1),
      ("주문하면 며칠 만에 출발해요", 2), ("택배 언제 보내 주나요", 2), ("배달 출발까지 얼마나 걸려요", 2),
      ("배송비 무료 기준이 얼마예요", 3), ("얼마 이상 사면 배송 공짜예요", 3), ("택배비 안 내려면 얼마 사야 해요", 3),
      ("제주도는 배송이 얼마나 더 걸려요", 4), ("섬에 사는데 택배 늦게 와요", 4), ("섬 지역 배달 기간", 4),
      ("무상 수리 기간이 얼마예요", 5), ("고장 나면 공짜로 고쳐 주나요 언제까지", 5), ("불량 무료 수리 기간", 5),
      ("수리 맡기면 며칠 걸려요", 6), ("고장 난 제품 언제 돌려받아요", 6), ("수리 기간 알려 주세요", 6),
      ("택배 받았는데 깨졌어요 교환 얼마나 걸려요", 7), ("배송 중 파손 교환 기간", 7), ("도착한 상품이 부서졌어요", 7),
      ("비밀번호 틀려서 잠겼어요 얼마나 기다려요", 8), ("로그인 계속 실패하면 잠기나요", 8), ("계정 잠김 시간", 8),
      ("인증번호 유효 시간", 9), ("인증번호 몇 분 안에 넣어야 해요", 9), ("문자로 온 번호 언제까지 써요", 9),
      ("아이디 바꾸고 싶어요 언제 되나요", 10), ("아이디 변경 가능 시기", 10), ("계정 이름 변경 며칠 뒤", 10),
      ("고객센터 몇 시에 열어요", 11), ("상담 시작 시간", 11), ("전화 상담 몇 시부터", 11)]
JOSA = ("으로", "에서", "부터", "까지", "은", "는", "이", "가", "을", "를", "에", "의", "로", "도", "만")
def jtok(s):                                                         # 아주 간단한 조사 떼기(형태소 분석의 흉내)
    out = []
    for w in re.sub(r"[.?!,]", "", s).split():
        for j in JOSA:
            if w.endswith(j) and len(w) > len(j) + 1: w = w[:-len(j)]; break
        out.append(w)
    return out
dv = TfidfVectorizer(tokenizer=jtok, token_pattern=None, lowercase=False).fit(DOCS)
Dt = dv.transform(DOCS).toarray(); Qt = dv.transform([q for q, _ in QS]).toarray()
S_tfidf = Qt @ Dt.T                                                   # 문서 단어로 본 유사도
def avgvec(s):
    v = [EMBn[wid[w]] for w in jtok(s) if w in wid]
    return np.mean(v, 0) if v else np.zeros(16)
De = np.array([avgvec(d) for d in DOCS]); Qe = np.array([avgvec(q) for q, _ in QS])
nz = lambda M: M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-12)
S_emb = nz(Qe) @ nz(De).T                                             # 임베딩 평균으로 본 유사도(1·2단계에서 만든 단어 뜻)
S_hyb = 0.5 * S_tfidf + 0.5 * S_emb
gold = np.array([g for _, g in QS])
hit = lambda S, k=1: float(np.mean([gold[i] in np.argsort(-S[i])[:k] for i in range(len(QS))]))
for nm, S in [("TF-IDF", S_tfidf), ("임베딩", S_emb), ("둘을 반반", S_hyb)]: print(f"{nm:8s} 검색: 1등 적중 {hit(S):.3f} | 3등 안 적중 {hit(S, 3):.3f}")
num = lambda s: re.search(r"\d+\s*(?:영업일|일|분|년|번|시|만원)", s).group()
ANS = [num(d) for d in DOCS]
ans_rag = [ANS[int(np.argmax(S_hyb[i]))] for i in range(len(QS))]
acc_rag = float(np.mean([a == ANS[g] for a, (_, g) in zip(ans_rag, QS)]))
mode_ans = Counter(ANS).most_common(1)[0][0]; acc_none = float(np.mean([mode_ans == ANS[g] for _, g in QS]))
print(f"검색 없이 문서 전체에서 가장 흔한 답('{mode_ans}')만 말하기: {acc_none:.3f} | 찾아서 그 문서의 숫자로 답하기: {acc_rag:.3f} ({len(QS)}문항)")
for i in [1, 13, 21]: print(f"  Q '{QS[i][0]}' → 문서 {int(np.argmax(S_hyb[i]))}: {DOCS[int(np.argmax(S_hyb[i]))]} → 답 {ans_rag[i]}")''',
 [("1등 문서 = argmaxᵢ sim(질문, 문서ᵢ)", "ans_rag = [ANS[int(np.argmax(S_hyb[i]))] for i in range(len(QS))]", "질문과 가장 비슷한 문서를 찾아 그 근거로 답함"),
  ("sim = ½ · TF-IDF 유사도 + ½ · 임베딩 유사도", "S_hyb = 0.5 * S_tfidf + 0.5 * S_emb", "같은 단어(TF-IDF)와 비슷한 뜻(임베딩)을 함께 봄"),
  ("적중률@k = 정답 문서가 상위 k개 안에 든 비율", "hit = lambda S, k=1: float(np.mean([gold[i] in np.argsort(-S[i])[:k] for i in range(len(QS))]))", "검색 성적")]),

("duel", "담판 — 두 단어 묶음 + 로지스틱 대 트랜스포머(라벨 붙은 문의가 적을 때)", r'''def bigram_lr(n):
    v = TfidfVectorizer(tokenizer=tok, token_pattern=None, lowercase=False, ngram_range=(1, 2)).fit(Xa[:n])
    return v, LogisticRegression(max_iter=3000).fit(v.transform(Xa[:n]), ya[:n])
tf2, lr2 = bigram_lr(3000); p2_ = lr2.predict(tf2.transform(Xt)); R_2 = res(p2_)
print(f"3,000문장으로 학습: 두 단어 묶음 + 로지스틱 전체 {R_2[0]:.3f} ('말고' {R_2[2]:.3f}) | 트랜스포머 {R_tf[0]:.3f} ('말고' {R_tf[2]:.3f})")
CURVE = {}
for n in [100, 300, 1000]:
    v, m = bigram_lr(n); a_lr = res(m.predict(v.transform(Xt)))
    a_tf = []
    for sd in range(3):                                              # 트랜스포머는 시작값 세 번 평균
        keras.utils.set_random_seed(sd); mm, _ = transformer(True)
        mm.fit(Ia[:n], ya[:n], epochs=min(250, 25 * 3000 // n), batch_size=32, verbose=0)
        a_tf.append(res(mm.predict(It, verbose=0).argmax(1)))
    a_tf = tuple(float(np.mean([a[j] for a in a_tf])) for j in range(3))
    CURVE[n] = (a_lr, a_tf)
    if n == 300: NW300 = int(m.coef_.size + 4)
    print(f"학습 {n:5d}문장 | 두 단어 묶음 + 로지스틱 전체 {a_lr[0]:.3f} ('말고' {a_lr[2]:.3f}) | 트랜스포머 {a_tf[0]:.3f} ('말고' {a_tf[2]:.3f})")
D_lr, D_tf = CURVE[300]
print(f"기준선(가장 흔한 문의): {base:.3f}")
print(f"초파리: TF-IDF(한 단어 + 두 단어 묶음) + 로지스틱 — 300문장: 전체 {D_lr[0]:.3f} | '말고' {D_lr[2]:.3f} | 무게 {NW300:,}개")
print(f"주판봇: 트랜스포머(위치 있음)                  — 300문장: 전체 {D_tf[0]:.3f} | '말고' {D_tf[2]:.3f} | 무게 {tfm.count_params():,}개")
print("'말고 환불'처럼 두 단어 묶음의 무게:", round(float(lr2.coef_[0][tf2.vocabulary_["말고 환불"]]), 2))''',
 [("두 단어 묶음(바이그램): '말고 환불'을 하나의 특징으로", "ngram_range=(1, 2)", "바로 붙은 순서만큼은 단어 주머니도 볼 수 있음")]),
]

PANEL_DUMP = r'''
import numpy as _n
_ex = ["어제 주문한 상품 환불 해 주세요", "안녕하세요 비밀번호 잊어버렸어요 확인 부탁드립니다", "배송 말고 환불 문의드려요", "지난주에 화면 불량 맡기고 싶어요"]
_bow = []
for s in _ex:
    b = cv.transform([s]).toarray()[0]; t = tf.transform([s]).toarray()[0]
    _bow.append(dict(s=s, w=[[str(V[j]), int(b[j]), round(float(tf.idf_[j]), 2), round(float(t[j]), 3)] for j in _n.nonzero(b)[0]]))
_P2 = (EMB[:, :2] - EMB[:, :2].mean(0))
_cls = {w: c for c in range(4) for w in KW[c] + OBJ[c]}
_words = [w for c in range(4) for w in KW[c] + OBJ[c][2:]] + ["말고", "안녕하세요", "어제", "주문한"]
_seen = []; _words = [w for w in _words if w in wid and not (w in _seen or _seen.append(w))]
from sklearn.manifold import MDS as _MDS
_E = EMBn[[wid[w] for w in _words]]
_p2 = _MDS(2, dissimilarity="precomputed", random_state=0, n_init=4).fit_transform(_n.clip(1 - _E @ _E.T, 0, None))   # 5주의 MDS: 1 − 코사인 유사도를 거리로
_emb = [[w, round(float(_p2[i, 0]), 3), round(float(_p2[i, 1]), 3), _cls.get(w, 4)] for i, w in enumerate(_words)]
_nb = {w: near(w, 5) for w in _words}
_att = {s: [[round(float(v), 3) for v in r] for r in A] for s, A in ATT.items()}
_tops = [w for w, _ in uni.most_common(60)] + ["<s>"]
_big = {a: [[w, round(p2(a, w), 4)] for w, _ in nxt(a)[:8]] for a in _tops}
_tst = []
for i in _n.where(mt & (pt_ != yt))[0][:8].tolist() + _n.where(~mt)[0][:4].tolist():
    _tst.append([Xt[i], int(yt[i]), int(pt_[i]), int(p2_[i]), int(pt_f[i]), int(pt_n[i])])
_OUT.write_text(_js.dumps(dict(names=NAMES, ntr=len(Xa), nte=len(Xt), nmg=int(mt.sum()), nv=int(len(V)), bow=_bow, sims=[round(v, 3) for v in sims], pairs=pairs,
    base=round(base, 3), acc_c=round(float(acc_c), 3), acc_t=round(float(acc_t), 3), acc_t_m=round(acc_t_m, 3), acc_t_n=round(acc_t_n, 3),
    emb=_emb, nb=_nb, oh=round(float(cos(oh("환불"), oh("반품"))), 2), e_hb=round(float(EMBn[wid["환불"]] @ EMBn[wid["반품"]]), 2), e_ht=round(float(EMBn[wid["환불"]] @ EMBn[wid["택배"]]), 2),
    toy=[round(float(v), 3) for v in softmax(sc_)], att=_att,
    R_tf=[round(v, 3) for v in R_tf], R_np=[round(v, 3) for v in R_np], R_2=[round(v, 3) for v in R_2], al=[[round(float(v), 3) for v in r] for r in Al], probe=probe,
    ptf=int(tfm.count_params()), curve={str(n): [[round(v, 3) for v in a], [round(v, 3) for v in b]] for n, (a, b) in CURVE.items()}, p2n=NW300, al2=[[round(float(v), 3) for v in r] for r in tfm_att.predict(enc(["환불 말고 배송 문의드려요"]), verbose=0)[0].mean(0)[:4, :4]], w_malgo=round(float(lr2.coef_[0][tf2.vocabulary_["말고 환불"]]), 2), tst=_tst,
    pp={k: round(v, 2) for k, v in PP.items()}, nw=NW, big=_big, gen={str(k): v for k, v in GEN.items()},
    docs=DOCS, qs=[[q, g] for q, g in QS], st=_n.round(S_tfidf, 3).tolist(), se=_n.round(S_emb, 3).tolist(), ans=ANS,
    hit=dict(t1=hit(S_tfidf), t3=hit(S_tfidf, 3), e1=hit(S_emb), e3=hit(S_emb, 3), h1=hit(S_hyb), h3=hit(S_hyb, 3)), acc_rag=round(acc_rag, 3), acc_none=round(acc_none, 3), mode_ans=mode_ans), ensure_ascii=False, default=float))
'''
