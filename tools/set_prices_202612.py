#!/usr/bin/env python3
"""HPの白どら・あんバターどらの価格を切り替える（2026-12-01 値上げ用）。
使い方: python3 tools/set_prices_202612.py old  → 299/399（11/30まで）
        python3 tools/set_prices_202612.py new  → 320/420（12/1から）"""
import sys, pathlib
F = pathlib.Path.home() / "dorayama-hp/components/site/products-section.tsx"
OLD = "const PRICES: (string | undefined)[] = ['299', '299', '399', '450', '480', '450〜', '430', undefined]"
NEW = "const PRICES: (string | undefined)[] = ['299', '320', '420', '450', '480', '450〜', '430', undefined]"
want = {"old": OLD, "new": NEW}[sys.argv[1]]
other = NEW if want == OLD else OLD
s = F.read_text()
if want in s:
    print("すでにその価格です"); sys.exit(0)
if other not in s:
    print("価格の行が想定と違うので変更しません"); sys.exit(1)
F.write_text(s.replace(other, want))
print("変更しました:", sys.argv[1])
