"""template.html 에 three.js 와 data.json 을 넣어 파일 하나짜리 대시보드를 만든다.

실행: python build.py   (precompute.py 로 data.json 을 먼저 만든다)
결과: chiller_dashboard.html  (인터넷 없이 브라우저에서 바로 열림)
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent

template = (HERE / "template.html").read_text(encoding="utf-8")
three = (HERE / "vendor" / "three.min.js").read_text(encoding="utf-8")
# r159 UMD 빌드 첫 줄의 '곧 없어짐' 경고는 콘솔만 어지럽히므로 지운다.
# 그 줄은 쉼표로 다음 식과 이어지므로 줄을 지우지 않고 경고만 void 0 으로 바꾼다.
first, rest = three.split("\n", 1)
if first.startswith("console.warn(") and first.endswith("),"):
    three = "void 0,\n" + rest
data = (HERE / "data.json").read_text(encoding="utf-8")

html = template.replace("/*__THREE__*/", three).replace("/*__DATA__*/", data)
assert "/*__" not in html, "자리표시자가 남았습니다"
out = HERE / "chiller_dashboard.html"
out.write_text(html, encoding="utf-8")
print(f"저장: {out} ({out.stat().st_size / 1024:.0f} KB)")
