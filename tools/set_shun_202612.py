#!/usr/bin/env python3
"""12月旬どらのお知らせに shun 情報（商品欄の自動切替に使う）を入れる。"""
import json, pathlib
p = pathlib.Path.home() / "dorayama-hp/instagram/news_items/DgRQ8McknUB.json"
d = json.loads(p.read_text())
d["shun"] = {"month": 12, "ja": "訳ありりんごカスタードどら",
             "en": "Apple Custard Dorayaki", "zh": "苹果卡仕达铜锣烧", "ko": "사과 커스터드 도라야키"}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("shun:", d["shun"]["month"], d["shun"]["ja"], "| image:", d.get("image"))
