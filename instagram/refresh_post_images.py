"""取り込み済みの投稿の写真を、インスタから読み直して全部の枚数にそろえる（2026-12-08・複数枚に対応する前に取り込んだ投稿用）。
使い方: refresh_post_images.py 投稿コード
all_posts.json のその投稿の写真の一覧を入れ替え、instagram/media/ に全枚を保存する（HPの1枚目の写真は変えない）"""
import json, os, subprocess, sys
import fetch_latest as F

code = sys.argv[1]
p = F.read_post(code)
if not p['images']:
    sys.exit(f'{code}: 写真が読めませんでした')
posts = json.load(open(F.ALL))
hit = [q for q in posts if q['code'] == code]
if not hit:
    sys.exit(f'{code}: 取り込み済みの投稿にありません')
old = len(hit[0].get('images') or [])
hit[0]['images'] = p['images']
json.dump(posts, open(F.ALL, 'w'), ensure_ascii=False)
print(f'{code}: 写真 {old}枚 → {len(p["images"])}枚')
r = subprocess.run(['/usr/bin/python3', os.path.join(F.HERE, 'download_images.py')], capture_output=True, text=True)
print((r.stdout + r.stderr).strip().splitlines()[-1])
