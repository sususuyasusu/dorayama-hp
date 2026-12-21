"""画面から控えた投稿コード（空白区切りのファイル）が raw/all_posts.json に既にあるかを並べる。
使い方: python3 compare_codes.py コード一覧ファイル"""
import json, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
posts = json.load(open(os.path.join(HERE, 'raw', 'all_posts.json')))
known = {p['code']: p for p in posts}
codes = open(sys.argv[1]).read().split()
for c in codes:
    print(c, '既知' if c in known else '★新しい')
latest = max(posts, key=lambda p: p['taken_at'])
print('取り込み済みの最新:', latest['code'], datetime.datetime.fromtimestamp(latest['taken_at']).strftime('%Y-%m-%d %H:%M'))
