#!/usr/bin/env python3
"""guess_shun の試験: 12月・11月の実データから shun を外して、題名だけで正しく作れるか。"""
import json, sys, pathlib, importlib.util, types
root = pathlib.Path.home() / "dorayama-hp/instagram"
src = (root / "build_news.py").read_text()
ns = {}
exec(src.split("HERE = os.path")[0], ns)  # guess_shun までだけ読み込む
g = ns["guess_shun"]
ok = True
for code in ["DgRQ8McknUB", "DfJf249kp_9"]:
    it = json.loads((root / "news_items" / f"{code}.json").read_text())
    want = it.pop("shun")
    got = g(it)
    print(code, "題名:", it["title"])
    for k in ["month", "ja", "en", "zh", "ko"]:
        same = got and got.get(k) == want.get(k)
        ok &= bool(same) if k in ("month", "ja") else True
        print(f"  {k}: 自動={got.get(k) if got else None} / 正={want.get(k)} {'一致' if same else '差あり'}")
print("月・商品名(日本語)はすべて一致" if ok else "NG: 月か商品名が合わない")
sys.exit(0 if ok else 1)
