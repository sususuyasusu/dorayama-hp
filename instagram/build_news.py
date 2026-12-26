"""news_items/*.json（Instagram投稿を加工したもの）と manual_news.json（手で書いたお知らせ）から、
サイトが読む lib/news-data.json を作る。新しい順に並べる。"""
import json, os

import re

from news_same import same_news


def guess_shun(it):
    """旬どらのお知らせに shun が無いとき、題名「N月の旬どら『商品名』」から作る（2026-12-07 追加）。
    英中韓は各言語の題名の括弧内・コロンの後を使う。読めなければ None。"""
    if (it.get('category') or '') != '旬どら':
        return None
    m = re.search(r'(\d{1,2})月の旬どら[『「]([^』」]+)[』」]', it.get('title', ''))
    if not m:
        return None
    s = {'month': int(m.group(1)), 'ja': m.group(2)}
    pats = {'en': r'(?:[:：]\s*|“)([^”]+?)(?:”|$)', 'zh': r'「([^」]+)」', 'ko': r"['‘「]([^'’」]+)['’」]"}
    for k, p in pats.items():
        t = (it.get(k) or {}).get('title', '')
        mm = re.search(p, t)
        s[k] = mm.group(1).strip() if mm else s['ja']
    return s


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
items = []
for f in os.listdir(os.path.join(HERE, 'news_items')):
    if not f.endswith('.json'):
        continue
    it = json.load(open(os.path.join(HERE, 'news_items', f)))
    if not it.get('publish'):
        continue
    code = it['code']
    if not os.path.exists(os.path.join(ROOT, 'public', 'images', 'ig', code + '.jpg')):
        continue
    items.append({
        'slug': code,
        'date': it['date'],
        'category': it.get('category') or 'その他',
        'title': it['title'],
        'body': it.get('body') or [],
        'image': f'images/ig/{code}.jpg',
        'alt': it['title'],
        'media': it.get('media'),
        'instagram': f'https://www.instagram.com/p/{code}/',
        'i18n': {k: it[k] for k in ('en', 'zh', 'ko') if it.get(k)},
        'shun': it.get('shun') or guess_shun(it),
    })
manual = json.load(open(os.path.join(HERE, 'manual_news.json')))
items.extend(manual)
auto = os.path.join(HERE, 'auto_media.json')   # media_watch.py が見つけた掲載（2026-12-26〜）
if os.path.exists(auto):
    items.extend(json.load(open(auto)))
items.sort(key=lambda x: (x['date'], x['slug']), reverse=True)

# 旬どらは最新の1件だけ載せる（2026-11-09 本人指示: 過去の旬どらのお知らせは自動で削除）。
# 外した記事は lib/retired-news.json に残し、組み立て後に retire_pages.py が本番の古いページを消す。
RETIRED = os.path.join(ROOT, 'lib', 'retired-news.json')
retired = set(json.load(open(RETIRED))) if os.path.exists(RETIRED) else set()
# 同じ内容は1件だけ。メディア掲載は手で書いた方、それ以外は Instagram の投稿（投稿へのリンク付き）を残す
uniq = []
for x in sorted(items, key=lambda x: (bool(x.get('media')) == bool(x.get('instagram')), x['date'], x['slug'])):
    twin = next((k for k in uniq if same_news(k, x)), None)
    if twin:
        retired.add(x['slug'])
        print(f'同じ内容なので1件にした: 「{x["title"]}」({x["slug"]}) は載せず {twin["slug"]} を残す')
    else:
        uniq.append(x)
keep = {x['slug'] for x in uniq}
items = [x for x in items if x['slug'] in keep]
kept, latest_shun = [], None
for x in items:
    if x['category'] == '旬どら':
        if latest_shun is None:
            latest_shun = x
        else:
            retired.add(x['slug'])
            continue
    kept.append(x)
if latest_shun is not None and not latest_shun.get('shun'):
    raise SystemExit(f'中止: 最新の旬どら「{latest_shun["title"]}」から月と商品名を読めません。'
                     '題名を「N月の旬どら『商品名』」にするか、news_items に shun を入れてください'
                     '（このまま公開するとHP商品欄が古い月の文に戻る）')
retired -= {x['slug'] for x in kept}
items = kept
json.dump(sorted(retired), open(RETIRED, 'w'), ensure_ascii=False, indent=1)
json.dump(items, open(os.path.join(ROOT, 'lib', 'news-data.json'), 'w'), ensure_ascii=False, indent=1)
media = [i for i in items if i.get('media')]
print(f'お知らせ {len(items)} 件（うちメディア掲載 {len(media)} 件）を lib/news-data.json に書き出し')
print(f'旬どらは最新1件のみ: {latest_shun["title"] if latest_shun else "なし"}（過去分 {len(retired)} 件は削除扱い）')
