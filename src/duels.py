# -*- coding: utf-8 -*-
"""담판 시즌 전적. 주차 페이지의 W["duel"]["win"]을 모아 처음 화면과 각 주에 보여 줍니다.
승패는 노트북 실행값으로 정하며, 여기에는 이미 정한 주만 적습니다(공개한 주차의 page_wNN.py가 값을 씀)."""
import importlib
import data_common as C

def results():
    out = []
    for w, f, t, s, it, part, pub in C.WEEKS:
        if it is None: continue
        win = None
        if pub:
            try:
                win = importlib.import_module("page_w%02d" % w).W["duel"]["win"]
            except Exception:
                win = None
        out.append((w, t.split(" — ")[0], win))
    return out

def season_html():
    R = results()
    lab = {"fly": "초파리", "aba": "주판봇", "draw": "무승부", None: "준비 중"}
    cls = {"fly": "fly", "aba": "aba", "draw": "draw", None: "todo"}
    cells = "".join(f'<span class="{cls[x]}" title="{t}">{w}주 {lab[x]}</span>' for w, t, x in R)
    n = {k: sum(1 for *_a, x in R if x == k) for k in ("fly", "aba", "draw")}
    return f'<p><b>초파리 {n["fly"]}승 · 주판봇 {n["aba"]}승 · 무승부 {n["draw"]}</b></p><div class="season">{cells}</div>'
