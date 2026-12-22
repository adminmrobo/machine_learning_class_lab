# -*- coding: utf-8 -*-
"""커밋 전 점검: 금지 표현, 원 자료 흔적, 빌드된 페이지 크기. 사용: python3 verify.py"""
import pathlib, re, sys
REPO = pathlib.Path(__file__).parent.parent
BANNED = ["칸", "사다리", "관통", "수포자", "통포자", "강의록", "붓꽃", "방송통신", r"(?<!\d)(?<!\d )장부(?!터)"]   # 장부 → 기록표 ('50장부터'는 제외)
files = [f for f in REPO.glob("*.html") if not re.search(r"\.(en|zh|ja|uz|ru|vi)\.html$", f.name)] + list((REPO / "src").glob("*.py")) + list((REPO / "src").glob("*.js")) + [f for f in [REPO / "README.md", REPO / "CHATGPT_IMAGE_PROMPTS.md", REPO / "assets" / "motion.js"] if f.exists()] + list((REPO / "kg" / "pages").glob("*.json"))
bad = 0
for f in files:
    if f.name == "verify.py": continue
    t = re.sub(r"data:[^\"')]+", "", f.read_text(encoding="utf-8"))
    for w in BANNED:
        for m in re.finditer(w, t):
            print(f"[금지어] {f.name}: …{t[max(0, m.start() - 20):m.end() + 10]}…"); bad += 1
def own(t):   # 다른 작업이 덧붙인 조각(언어 고르기·지식 색인·픽셀 보정)은 빼고 잰다
    for a, b in [("<!-- i18n:switcher -->", "<!-- /i18n:switcher -->"), ("<!-- lab-kg:head -->", "<!-- /lab-kg:head -->"), ("<!-- lab-kg:body -->", "<!-- /lab-kg:body -->"), ("<!-- lab-kg:script -->", "<!-- /lab-kg:script -->"), ("<!-- px-fix", "<!-- /px-fix -->")]:
        t = re.sub(re.escape(a) + ".*?" + re.escape(b), "", t, flags=re.S)
    return re.sub(r'<link rel="alternate" hreflang=[^\n]*', "", t)
for f in list(REPO.glob("w*.html")) + list(REPO.glob("*_boss.html")):
    if re.search(r"\.(en|zh|ja|uz|ru|vi)\.html$", f.name): continue
    kb = len(own(f.read_text(encoding="utf-8")).encode("utf-8")) // 1024
    if kb > 500: print(f"[크기] {f.name} {kb} KB"); bad += 1
print("점검 통과" if not bad else f"문제 {bad}건"); sys.exit(1 if bad else 0)
