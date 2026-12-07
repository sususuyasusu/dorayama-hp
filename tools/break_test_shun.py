#!/usr/bin/env python3
"""写し(引数のフォルダ)で build_news.py を壊して試す。
1) shun を消しても題名から作れて通る  2) 題名も崩すと「中止」で止まる"""
import json, subprocess, sys, pathlib
S = pathlib.Path(sys.argv[1])
f = S / "instagram/news_items/DgRQ8McknUB.json"
d = json.loads(f.read_text())
d.pop("shun", None)
f.write_text(json.dumps(d, ensure_ascii=False))
r = subprocess.run(["python3", str(S / "instagram/build_news.py")], capture_output=True, text=True)
data = json.loads((S / "lib/news-data.json").read_text())
sh = next(x for x in data if x["category"] == "旬どら")["shun"]
print("試験1 shunなし:", "通過" if r.returncode == 0 else "失敗", "→", sh and (sh["month"], sh["ja"]))
d["title"] = "今月の旬どらのお知らせ"
f.write_text(json.dumps(d, ensure_ascii=False))
r = subprocess.run(["python3", str(S / "instagram/build_news.py")], capture_output=True, text=True)
print("試験2 題名崩し:", "止まった(正しい)" if r.returncode != 0 else "通ってしまった(NG)")
print("  ", (r.stderr or r.stdout).strip().splitlines()[-1][:120])
