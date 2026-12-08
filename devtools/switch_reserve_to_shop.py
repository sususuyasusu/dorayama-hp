"""HPの予約先をテイクイーツから自社オンラインショップへ切り替える（2026-12-08 本公開）。
何度流しても同じ結果になる（置換済みなら何もしない）。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOP = "https://dorayama.com/onlineshop/"

REPL = {
    "lib/site.ts": [
        ("export const RESERVE_URL = 'https://dorayama.take-eats.jp/'",
         f"export const RESERVE_URL = '{SHOP}'"),
    ],
    "app/layout.tsx": [
        ("h.indexOf('take-eats.jp')>=0?'click_order'",
         "(h.indexOf('take-eats.jp')>=0||h.indexOf('/onlineshop')>=0)?'click_order'"),
    ],
    "lib/i18n.ts": [
        ("reserveLong: 'ご予約（テイクイーツ）'", "reserveLong: 'ご予約（公式オンラインショップ）'"),
        ("ご予約はテイクイーツで翌日以降", "ご予約は公式オンラインショップで翌日以降"),
        ("ご予約はテイクイーツから、", "ご予約は公式オンラインショップから、"),
        ("reserveLong: 'Reservations (Take Eats, Japanese)'", "reserveLong: 'Reservations (online shop, Japanese)'"),
        ("are taken on Take Eats.", "are taken on our online shop."),
        ("Reservations are taken on Take Eats (in Japanese)", "Reservations are taken on our online shop (in Japanese)"),
        ("reserveLong: '预约（Take Eats・日文）'", "reserveLong: '预约（官方网店・日文）'"),
        ("在 Take Eats 可预约", "在官方网店可预约"),
        ("可在 Take Eats（日文）预约", "可在官方网店（日文）预约"),
        ("reserveLong: '예약(Take Eats・일본어)'", "reserveLong: '예약(공식 온라인숍・일본어)'"),
        ("Take Eats에서 예약을 받습니다", "공식 온라인숍에서 예약을 받습니다"),
        ("예약은 Take Eats(일본어)에서", "예약은 공식 온라인숍(일본어)에서"),
    ],
}

for rel, pairs in REPL.items():
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        if a in s:
            s = s.replace(a, b)
            print("置換", rel, a[:30])
        elif b in s:
            print("済み", rel, b[:30])
        else:
            print("見つからない", rel, a[:30])
    p.write_text(s, encoding="utf-8")
