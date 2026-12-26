"""news_same.py の試験。使い方: python3 instagram/test_news_same.py"""
from news_same import same_news


def n(title, date='2026-12-21', cat='新商品', ig=False, outlet=None, url=None):
    return {'title': title, 'date': date, 'category': cat, 'instagram': 'x' if ig else None,
            'media': {'outlet': outlet} if outlet else None, 'body': [f'記事：{url}'] if url else []}


T = 'https://www.tokyo-np.co.jp/article/'
CASES = [
    ('手書きとInstagramの同じ商品', n('クリスマス限定「ホワイトクリスマスどら」'), n('クリスマス限定『ホワイトクリスマスどら』', ig=True), True),
    ('日付だけ違う営業時間変更', n('12月20日の営業時間変更'), n('12月27日の営業時間変更', ig=True), False),
    ('Instagramの投稿どうし', n('営業時間変更のお知らせ', ig=True), n('営業時間変更のお知らせ', '2026-12-27', ig=True), False),
    ('手書きどうし', n('営業時間変更のお知らせ'), n('営業時間変更のお知らせ', '2026-12-27'), False),
    ('去年と今年', n('年末年始の営業について', '2025-12-21'), n('年末年始の営業について', ig=True), False),
    ('同じ新聞の別の記事', n('a', outlet='東京新聞', url=T + '1'), n('b', outlet='東京新聞デジタル「ぐるり東京」', url=T + '2'), False),
    ('同じ記事', n('a', outlet='東京新聞', url=T + '1'), n('b', outlet='東京新聞デジタル', url=T + '1/'), True),
    ('同じ番組をInstagramでも告知', n('a', outlet='テレビ朝日「じゅん散歩」'), n('b', '2026-12-25', outlet='じゅん散歩', ig=True), True),
    ('旬どら', n('12月の旬どら', cat='旬どら'), n('12月の旬どら', cat='旬どら', ig=True), False),
]
ng = [c[0] for c in CASES if same_news(c[1], c[2]) != c[3] or same_news(c[2], c[1]) != c[3]]
print(f'{len(CASES) - len(ng)}/{len(CASES)} 合格', ng or '')
raise SystemExit(bool(ng))
