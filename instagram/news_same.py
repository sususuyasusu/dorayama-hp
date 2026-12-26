"""2つのお知らせが「同じ内容」かを見分ける（build_news.py と media_watch.py が使う・2026-12-26 追加）。
同じ内容として1件にするのは、出どころが違う組み合わせ（手書き・自動追加 と Instagram の投稿）だけ。
迷うときは別のお知らせとして残す（新しいお知らせを消さないため）。"""
import datetime, difflib, re


def days(d):
    y, m, dd = (d + '-01-01').split('-')[:3]
    return datetime.date(int(y), int(m), int(dd)).toordinal()


def plain(t):
    return re.sub(r'[\s『』「」“”"\'【】（）()・、。!！]', '', t)


def article_urls(x):
    return {re.sub(r'^https?://(www\.)?', '', u).rstrip('/') for b in x.get('body') or [] for u in re.findall(r'https?://[^\s）)」]+', b)}


def same_news(a, b):
    ua, ub = article_urls(a), article_urls(b)
    if ua and ub:
        return bool(ua & ub) and bool(a.get('media')) == bool(b.get('media'))
    if bool(a.get('instagram')) == bool(b.get('instagram')):
        return False
    near = abs(days(a['date']) - days(b['date']))
    if a.get('media') and b.get('media'):
        o, q = plain(a['media']['outlet']), plain(b['media']['outlet'])
        return len(a['date']) == len(b['date']) == 10 and near <= 10 and (o in q or q in o)
    if a.get('media') or b.get('media') or '旬どら' in (a['category'], b['category']) or near > 30:
        return False
    s, t = plain(a['title']), plain(b['title'])
    if re.findall(r'\d+', s) != re.findall(r'\d+', t):      # 日付や回数だけ違うお知らせは別物
        return False
    return difflib.SequenceMatcher(None, s, t).ratio() >= 0.9
