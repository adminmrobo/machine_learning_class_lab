# -*- coding: utf-8 -*-
"""빌드 뒤에 다른 작업(번역·지식 색인·픽셀 보정)이 덧붙인 조각을 다시 붙입니다.
- i18n 언어 고르기(<!-- i18n:switcher -->), 픽셀 깨짐 보정(<!-- px-fix -->), 외국어판 링크(hreflang)는 git의 마지막 커밋본에서 가져옵니다.
- 지식 색인(lab-kg)은 kg/reapply.py가 다시 붙입니다.
사용: python3 build.py && python3 postbuild.py"""
import pathlib, re, subprocess, sys
REPO = pathlib.Path(__file__).parent.parent
def old(name):
    r = subprocess.run(["git", "show", f"HEAD:{name}"], cwd=REPO, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""
def block(s, a, b):
    i = s.find(a); j = s.find(b, i)
    return s[i:j + len(b)] if i >= 0 and j >= 0 else ""
n = 0
for f in sorted(REPO.glob("*.html")):
    if re.search(r"\.(en|zh|ja|uz|ru|vi)\.html$", f.name): continue
    o = old(f.name)
    if not o: continue
    s = f.read_text(encoding="utf-8"); ch = False
    sw = block(o, "<!-- i18n:switcher -->", "<!-- /i18n:switcher -->")
    if sw and "<!-- i18n:switcher -->" not in s:
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + sw, 1); ch = True
    px = block(o, "<!-- px-fix", "<!-- /px-fix -->")
    if px and "<!-- px-fix" not in s:
        s = s.replace("</head>", px + "\n</head>", 1); ch = True
    m = re.search(r'(<link rel="alternate" hreflang=[^\n]*)\n', o)
    if m and 'hreflang=' not in s:
        s = s.replace("</head>", m.group(1) + "\n</head>", 1); ch = True
    if ch:
        f.write_text(s, encoding="utf-8"); n += 1
print("덧붙인 조각을 다시 붙인 페이지:", n)
subprocess.run([sys.executable, str(REPO / "kg" / "reapply.py"), str(REPO)])
