# 使い方: python3 tools/add_photos.py <写真フォルダ> <出力ページフォルダ> 番号 番号 ...
# 長辺1500px・JPEG品質80に縮め、撮影データ（位置情報など）を消して保存する
import os, sys
from PIL import Image, ImageOps
src, dst, nums = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(dst, exist_ok=True)
files = {f: f for f in os.listdir(src)}
for n in nums:
    f = next(x for x in files if n in x and x.lower().endswith(('.jpg','.jpeg','.png','.heic')))
    im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert('RGB')
    im.thumbnail((1500, 1500), Image.LANCZOS)
    out = os.path.join(dst, f'{n}.jpg')
    im.save(out, 'JPEG', quality=80, optimize=True, progressive=True)
    print(n, im.size, os.path.getsize(out)//1024, 'KB')
