# Підводка до рілса з розпаковкою боксу JOIA (оформлення сторіс №1): 1 — фото, 2 — відео, 3 — фото під репост рілса
import sys, os, subprocess
from PIL import Image, ImageOps
R = '/home/user/---'; sys.path.insert(0, f'{R}/stories/nalashtuvannia'); import ovtext
D = f'{R}/stories/pidvodka_joia'; W, H = 1080, 1920
VID = '/root/.claude/uploads/84abb0c0-1836-508d-a6e5-85eb4ec488ae/a6ebf37b-IMG_3930.mov'
def fit(p, fy=0.5):
    im = ImageOps.mirror(ImageOps.exif_transpose(Image.open(p)).convert('RGB'))  # фото з фронталки дзеркальне — розвертаємо, щоб читалось JOIA
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS); x = (im.width - W) // 2; y = int((im.height - H) * fy)
    return im.crop((x, y, x + W, y + H))
def ov(blocks, fn):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for lines, y, sh in blocks:
        t = f'{D}/_o.png'; ovtext.render(lines, y, t, shade=sh, bsz=50, rsz=44); o.alpha_composite(Image.open(t)); os.remove(t)
    o.save(fn); return o
def photo(src, blocks, n):
    im = fit(src).convert('RGBA'); im.alpha_composite(ov(blocks, f'{D}/_ov.png')); os.remove(f'{D}/_ov.png'); im.convert('RGB').save(f'{D}/{n}.jpg', quality=94)
# 1 — з коробкою перед собою: текст угорі над головою, питання внизу під наліпкою JOIA
photo(f'{D}/src_1.jpg', [([(1, 'Сьогодні мене чекав *сюрприз*', '🎁'), (0, '*JOIA* надіслали подарунок амбасадорам', '💗')], 165, 110),
                         ([(1, 'Вгадаєте, що всередині?', '👀')], 1150, 110)], 1)
# 2 — відео відкривання боксу: текст угорі на темному фоні
ov([([(1, 'Я ще не встигла все роздивитись,', None), (0, 'але вже *в шоці* від того,', None), (0, 'скільки там *краси*', '🥹')], 175, 110)], f'{D}/_ov2.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', f'{D}/_ov2.png', '-filter_complex',
                '[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[b];[b][1:v]overlay=0:0,format=yuv420p[v]',
                '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', f'{D}/2.mp4'], check=True)
os.remove(f'{D}/_ov2.png')
# 3 — тримаю коробку: текст угорі, внизу подяка; посередині місце під репост рілса
photo(f'{D}/src_3.jpg', [([(1, 'Розпакувала бокс *разом з вами*', None), (1, 'дивіться рілс', '👇')], 165, 110),
                         ([(0, 'Мені так приємно бути частиною *JOIA*', '🤍')], 1700, 110)], 3)
print('ok')
