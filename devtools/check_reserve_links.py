"""本番HP（dorayama.com）の予約リンクがショップに向いているか・テイクイーツへのリンクが残っていないかを数える。"""
import re, urllib.request
for path in ["/", "/en/", "/zh/", "/ko/"]:
    url = "https://dorayama.com" + path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 dorayama-check", "Cache-Control": "no-cache"})
        h = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    except Exception as e:
        print(path, "開けない", e)
        continue
    hrefs = re.findall(r'href="([^"]+)"', h)
    shop = sum(1 for x in hrefs if "dorayama.com/onlineshop" in x)
    te = sum(1 for x in hrefs if "take-eats" in x)
    txt = re.sub(r"<[^>]+>", " ", h)
    print(path, "ショップへのリンク", shop, "／テイクイーツへのリンク", te,
          "／本文の『テイクイーツ』", txt.count("テイクイーツ") + txt.count("Take Eats"),
          "／『公式オンラインショップ』", txt.count("公式オンラインショップ"))
