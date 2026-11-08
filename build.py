# Merge data/chN.json files into template.html -> 기본간호학_문제.html
# usage: python3 build.py   (includes every chapter whose data/chN.json exists)
import json, pathlib

TITLES = ["간호의 기본개념", "간호과정", "건강사정", "산소화 요구", "영양", "배설 요구", "개인위생",
          "체온유지 요구", "활동과 운동 요구", "안위 요구", "안전 요구", "성 요구", "임종간호",
          "상처 간호", "감염관리 간호", "투약 간호", "수술 주기 간호"]
here = pathlib.Path(__file__).parent
data = []
for n, name in enumerate(TITLES, 1):
    f = here / "data" / f"ch{n}.json"
    if not f.exists():
        continue
    qs = json.loads(f.read_text())
    for q in qs:  # fail loudly on bad data rather than ship a broken quiz
        assert len(q["choices"]) == 5 and q["answer"] in range(1, 6), (n, q.get("n"))
    nums = [q["n"] for q in qs]
    assert nums == list(range(1, len(qs) + 1)), f"ch{n} numbering gap: {nums}"
    data.append({"title": f"{n:02d} {name}", "qs": qs})
html = (here / "template.html").read_text().replace("/*DATA*/[]", json.dumps(data, ensure_ascii=False))
(here / "기본간호학_문제.html").write_text(html)
print({d["title"]: len(d["qs"]) for d in data}, "total", sum(len(d["qs"]) for d in data))
