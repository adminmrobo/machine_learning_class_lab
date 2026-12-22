# -*- coding: utf-8 -*-
"""주차별 애니메이션 대시보드 장면 (motion.js가 그림).
숫자가 들어간 장면은 out/wNN.json·out/wNN_panel.json(노트북에서 실제로 돌린 값)이나 data/*.csv에서 빌드 때 계산합니다.
식으로 원리만 보여 주는 장면(등고선, 분포 그림 등)은 캡션에 '예시'라고 밝힙니다."""
import csv, json, math, random
import numpy as np
from build import ROOT, REPO

def P(w):
    try: return json.loads((ROOT / "out" / f"w{w:02d}_panel.json").read_text(encoding="utf-8"))
    except FileNotFoundError: return {}
def r(v, d=3): return round(float(v), d)
def down(a, n=60):
    a = list(a)
    g = lambda x: float(f"{float(x):.4g}")
    if len(a) <= n: return [g(x) for x in a]
    return [g(a[int(round(i * (len(a) - 1) / (n - 1)))]) for i in range(n)]
SP = {"Bream": "도미", "Roach": "로치", "Whitefish": "화이트피시", "Parkki": "파르키", "Perch": "농어", "Pike": "강꼬치", "Smelt": "빙어"}

def fish():
    with open(REPO / "data" / "fish_market_full.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def digit8(k=0):
    from sklearn.datasets import load_digits
    d = load_digits(); return d.images[k] / 16.0, d.images

def kicker(): return "하루봇 3 · 판단 편 · 한눈에 보기"


# ---------------------------------------------------------------- 처음 화면 카드판
import data_common as _C
CARD_ICON = {1: "neuron", 2: "scatter", 3: "descent", 4: "scatter", 5: "tensor", 6: "optim", 7: "mlp", 8: "scatter", "중간": "boss",
             9: "neuron", 10: "mlp", 11: "conv", 12: "rnn", 13: "resnet", 14: "attn", 15: "gpt", "기말": "boss"}
def cards():
    cs = []
    for w, f, t, s, it, part, pub in _C.WEEKS:
        h, _, sub = t.partition(" — ")
        cs.append(dict(w=w, h=h, s=sub or s, icon=CARD_ICON.get(w, "neuron"), href=f if pub else "", boss=it is None))
    return dict(kicker="하루봇 3 · 판단 편 · 15주 한 장 요약", title="15주, 판단 도구 열다섯 개", sub="카드에 마우스를 올리거나 누르면 그 주로 갑니다", cards=cs)

WEEKS = {}
# ---------------------------------------------------------------- 1주
def O(w):
    try: return json.loads((ROOT / "out" / f"w{w:02d}.json").read_text(encoding="utf-8"))
    except FileNotFoundError: return {}

def w01():
    D = P(1)
    acc = D.get("acc", [0, 0, 0]); cur = D.get("curve", [])
    return dict(title="1주 — 규칙 대신 데이터로 판단한다", kicker=kicker(), scenes=[
     dict(t="nest", name="인공지능 ⊃ 머신러닝 ⊃ 딥러닝", lv=1, dur=8,
          rings=[["인공지능", "사람처럼 판단하는 기계 전체"], ["머신러닝", "규칙을 데이터에서 배움"], ["딥러닝", "깊은 신경망으로 배움"]],
          cap=[[0, "가장 바깥이 <b>인공지능</b>입니다. 손으로 쓴 규칙(IF … THEN …)도 인공지능입니다."], [.3, "그 안의 <b>머신러닝</b>은 규칙을 사람이 쓰지 않고 <b>데이터에서 배웁니다</b>. 이 책의 주제입니다."], [.55, "가장 안쪽 <b>딥러닝</b>은 깊은 신경망을 쓰는 머신러닝입니다(하루봇 2의 주제, 이 책 11~14주)."]]),
     dict(t="flow", name="머신러닝의 처리 과정 — 학습 단계와 추론 단계", lv=1, dur=9,
          blocks=[["학습 데이터", "물고기 111마리", .45, 1, "cyan"], ["특징 추출", "길이·높이·너비", .45, 1, "teal"], ["학습", "종마다 평균", .5, 2, "orange"], ["모델", "판단 규칙", .5, 1, "yellow"], ["추론", "새 물고기 48마리", .45, 1, "violet"], ["평가", "시험 정확도", .45, 1, "green"]],
          cap=[[0, "<b>학습 단계</b>: 정답이 붙은 데이터에서 특징을 뽑아 판단 규칙(모델)을 만듭니다."], [.5, "<b>추론 단계</b>: 처음 보는 물고기에 같은 규칙을 적용하고, 맞혔는지 시험 데이터로 잽니다."]]),
     dict(t="bars", name="손 규칙 대 데이터로 배운 규칙 — 시험용 48마리", lv=1, dur=8, max=1, dec=3,
          rows=[["기준선(농어만)", acc[0], "dim"], ["X1의 손 규칙", acc[1], "orange"], ["배운 규칙(평균)", acc[2], "teal"]], ref=[acc[0], "기준선"],
          cap=[[0, f"아무것도 배우지 않고 '농어'만 외쳐도 <b>{acc[0]:.3f}</b>입니다. 이것이 기준선입니다."], [.4, f"X1이 몇 년 동안 보고 쓴 손 규칙은 <b>{acc[1]:.3f}</b>, 데이터로 1초 만에 배운 가장 단순한 규칙(종마다 평균)은 <b>{acc[2]:.3f}</b>."], [.75, "이번엔 사람이 이겼습니다. 그런데 새 종이 들어오거나 카메라가 바뀌면? 손 규칙은 사람이 다시 써야 하고, 배운 규칙은 다시 배우면 됩니다."]]),
     dict(t="pair", name="물고기 한 마리 = 벡터 하나", lv=2, dur=8, tt="측정한 물고기 (첫 마리, 도미)", bt="열벡터 x (n = 3)",
          top=[["길이 25.4cm", "몸길이"], ["높이 11.52cm", "등~배"], ["너비 4.02cm", "옆 두께"]],
          bot=[["x₁ = 25.4", "첫째 성분"], ["x₂ = 11.52", "둘째 성분"], ["x₃ = 4.02", "셋째 성분"]],
          cap=[[0, "측정값을 순서대로 세워 적으면 <b>벡터</b>가 됩니다."], [.5, "159마리를 열로 나란히 붙이면 3 × 159 <b>행렬</b> X. 거리·내적·평균이 모두 이 표기로 계산됩니다."]]),
     dict(t="means", name="표본마다 다른 평균 — 표본이 클수록 덜 흔들린다", lv=3, dur=10, groups=D.get("means", {}), pop=D.get("pop", 0), lo=18, hi=40, unit="cm",
          cap=[[0, "159마리를 모집단으로 보고, 표본을 200번씩 뽑아 길이 평균을 찍었습니다(노트북 실행값)."], [.3, "5마리씩 뽑으면 평균이 크게 흔들립니다."], [.6, "50마리씩이면 모집단 평균(노란 선) 근처에 모입니다. 데이터가 적으면 배운 규칙도 이만큼 흔들립니다."]]),
     dict(t="proj", name="특징추출 — 방향 w로 사영해 숫자 하나로", lv=4, dur=11, pts=D.get("pts", []), sep=D.get("sep", [0]), step=3, cls=["농어", "도미"],
          xl="길이(표준화)", yl="높이(표준화)",
          cap=[[0, "도미(주황)와 농어(파랑)를 길이·높이 평면에 놓고, 노란 방향 w 위로 그림자를 내립니다: y = wᵀx."], [.35, "방향을 0°에서 180°까지 돌리면 오른쪽 히스토그램의 겹침이 바뀝니다."], [.75, "분리도가 가장 큰 방향(약 120°)은 '길이에 비해 높이가 얼마나 큰가'입니다 — 몸높이 비율이라는 특징을 데이터가 찾아낸 셈입니다."]]),
     dict(t="kfold", name="5겹 교차검증 — 묶음이 돌아가며 검증을 맡는다", lv=5, dur=9, scores=D.get("cv", []),
          cap=[[0, "학습 데이터를 다섯 묶음으로 나눕니다. 네 묶음으로 배우고, 남은 한 묶음으로 잽니다."], [.5, "다섯 번 돌리면 점수 다섯 개 — 평균과 흔들림을 함께 볼 수 있습니다(노트북 실행값)."]]),
     dict(t="lines", name="복잡도와 과적합 — 다항식 차수에 따른 무게 오차", lv=6, dur=10, log=True, xl="다항식 차수 1 → 6", yl="오차(RMSE, g, 로그 눈금)",
          xt=[[i, str(c[0])] for i, c in enumerate(cur)], series=[["학습 오차", "cyan", [c[2] for c in cur]], ["시험 오차", "orange", [c[3] for c in cur]]],
          ref=[D.get("fly", [0, 0])[1], "초파리 k·L·H·W"],
          cap=[[0, "차수를 올릴수록 학습 오차(파랑)는 계속 줄어듭니다."], [.45, "시험 오차(주황)는 3차까지 줄다가, 5·6차에서 폭발합니다 — <b>과적합</b>."], [.8, "학습 데이터만 보고는 알 수 없습니다. 처음 보는 데이터(또는 교차검증)로 재야 합니다."]]),
    ])

WEEKS[1] = w01
_cache = {}
def get(week):
    if week not in _cache: _cache[week] = WEEKS[week]()
    return _cache[week]
# ---------------------------------------------------------------- 번역 가능한 JSON 블록 + 엔진 화면 글
import re as _re
HANGUL = _re.compile(r"[가-힣]")
def _js_strings(src):
    """'…' "…" 문자열 위치(주석 건너뜀) — 언어팩과 같은 규칙의 간단판."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            j = src.find("\n", i); i = n if j < 0 else j; continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            j = src.find("*/", i + 2); i = n if j < 0 else j + 2; continue
        if c in "'\"":
            j = i + 1
            while j < n and src[j] != c and src[j] != "\n":
                j += 2 if src[j] == "\\" else 1
            out.append((i, j + 1, src[i + 1:j])); i = j + 1; continue
        i += 1
    return out
def engine():
    """src/motion.js의 한글 화면 글을 Z(번호)로 바꾼 assets/motion.js와 한글 원문 목록 KO.
    페이지의 JSON 블록 'str'에 같은 순서로 KO를 넣으면 외국어판에서는 번역된 목록을 읽는다."""
    src = (ROOT / "motion.js").read_text(encoding="utf-8")
    ko, out, pos = [], [], 0
    for a, b, raw in _js_strings(src):
        if not HANGUL.search(raw): continue
        val = json.loads('"' + raw.replace('\\"', '"').replace('"', '\\"') + '"') if "\\" in raw else raw
        if val not in ko: ko.append(val)
        out.append(src[pos:a]); out.append(f"Z({ko.index(val)})"); pos = b
    out.append(src[pos:])
    js = "".join(out).replace('"use strict";', '"use strict";\nvar KO=' + json.dumps(ko, ensure_ascii=False) + ',STR=null;function Z(i){return (STR&&STR[i])||KO[i]}', 1)
    return js, ko
RAW_KEYS = {"tokens": ["prompt", "steps"]}
def _split(M):
    pub, raw = json.loads(json.dumps(M)), {"scenes": []}
    for sc in pub.get("scenes", []):
        r = {}
        for k in RAW_KEYS.get(sc.get("t"), []) + sc.pop("_raw", []):
            if k in sc: r[k] = sc.pop(k)
        raw["scenes"].append(r)
    return pub, raw
def _blk(i, obj, skip=False):
    t = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/json" id="{i}"{" data-i18n-skip" if skip else ""}>{t}</script>'
def blocks(week=None, cards=False):
    _, ko = engine()
    if cards:
        return _blk("motion-data", dict(str=ko, **globals()["cards"]()))
    pub, raw = _split(get(week)); pub["str"] = ko
    return _blk("motion-data", pub) + _blk("motion-raw", raw, True)
def js(week):
    return "window.MOTION=" + json.dumps(get(week), ensure_ascii=False, separators=(",", ":")) + ";"
def section(week):
    M = get(week)
    return (f'<section id="motion" class="motionsec"><div class="wrap"><div class="mstage" data-set="main"></div>'
            f'<p class="note mnote">▶ 장면은 저절로 넘어갑니다. ◀ ▶로 넘기고, 아래 장면 이름을 눌러 골라 볼 수 있어요. 숫자는 노트북에서 실제로 돌린 값이고, 원리만 보여 주는 그림은 캡션에 그렇게 적었습니다.</p></div></section>')
def mini(week, lv):
    """그 단계(lv)에 붙은 장면들을 단계 안에 작은 재생기로."""
    M = get(week)
    return "".join(f'<div class="mstage" data-set="main" data-only="{i}"></div>' for i, s in enumerate(M["scenes"]) if s.get("lv") == lv)
