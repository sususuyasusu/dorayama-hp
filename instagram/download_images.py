"""all_posts.json の各投稿の1枚目の画像を取得し、横1200pxのJPEGで public/images/ig/<投稿コード>.jpg に保存する。
既にあるものは取り直さない（毎回の自動更新でも新着分だけ取る）。"""
import json, os, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'raw', 'all_posts.json')
OUT = os.path.join(HERE, '..', 'public', 'images', 'ig')
os.makedirs(OUT, exist_ok=True)

posts = json.load(open(SRC))
got = skip = fail = 0
for p in posts:
    dst = os.path.join(OUT, p['code'] + '.jpg')
    if os.path.exists(dst):
        skip += 1
        continue
    if not p.get('images'):
        fail += 1
        continue
    tmp = dst + '.tmp'
    try:
        subprocess.run(['curl', '-4', '-s', '-f', '-m', '40', '-A', 'Mozilla/5.0', '-o', tmp, p['images'][0]], check=True)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82', '-Z', '1200', tmp, '--out', dst],
                       check=True, capture_output=True)
        os.chmod(dst, 0o644)
        got += 1
    except Exception as e:
        fail += 1
        print('取得失敗', p['code'], e, file=sys.stderr)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
print(f'画像: 新規 {got} / 既存 {skip} / 失敗 {fail}')

# 旬どらの投稿は、全部の写真を instagram/media/<投稿>_<番号>.jpg に取っておく（オンラインショップの商品写真に使う・2026-12-08）
# HPには出さない置き場（public の外）。長辺1600px・色はsRGBにそろえる。既にあれば取り直さない
MEDIA = os.path.join(HERE, 'media')
os.makedirs(MEDIA, exist_ok=True)
SRGB = '/System/Library/ColorSync/Profiles/sRGB Profile.icc'
mg = mf = 0
import time  # noqa: E402
for p in posts:
    # 古い投稿の写真のURLは期限切れで取れないので、直近90日の旬どらだけ
    if '旬どら' not in (p.get('caption') or '') or int(p.get('taken_at') or 0) < time.time() - 90 * 86400:
        continue
    for n, url in enumerate(p.get('images') or [], 1):
        dst = os.path.join(MEDIA, f"{p['code']}_{n}.jpg")
        if os.path.exists(dst) or os.path.exists(dst + '.skip'):   # .skip＝一度取れなかった（URLの期限切れ）。毎回は取り直さない
            continue
        tmp = dst + '.tmp'
        try:
            subprocess.run(['curl', '-4', '-s', '-f', '-m', '40', '-A', 'Mozilla/5.0', '-o', tmp, url], check=True)
            subprocess.run(['sips', '-m', SRGB, '-s', 'format', 'jpeg', '-s', 'formatOptions', '82', '-Z', '1600', tmp, '--out', dst],
                           check=True, capture_output=True)
            mg += 1
        except Exception as e:
            mf += 1
            open(dst + '.skip', 'w').write(str(e)[:200])
            print('旬どら写真の取得失敗', p['code'], n, file=sys.stderr)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
print(f'旬どらの写真（全枚）: 新規 {mg} / 失敗 {mf}')
