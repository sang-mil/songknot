#!/usr/bin/env python3
"""src/template.html 에 로고 이미지와 three.js 주소를 채워서 index.html 을 만듭니다.
사용법: python3 build.py"""
import base64, pathlib
root = pathlib.Path(__file__).parent
src = root / "src"
b64 = lambda name: "data:image/png;base64," + base64.b64encode((src / name).read_bytes()).decode()
html = (src / "template.html").read_text(encoding="utf-8")
html = (html.replace("__LOGO_NAV__", b64("nav.png"))
            .replace("__LOGO__", b64("hero.png"))
            .replace("__THREE__", "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js")
            .replace("const EMBED=false;", "const EMBED=true;"))   # 이 사이트에서는 영상을 페이지 안에서 재생
(root / "index.html").write_text(html, encoding="utf-8")
print("index.html 생성:", len(html), "bytes")
