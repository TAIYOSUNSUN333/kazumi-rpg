"""Draw the original Soso base-form atlas. Requires Pillow for offline editing."""
from pathlib import Path

from PIL import Image, ImageDraw

INK = '#332435'
SHADOW = '#9b694b'
FUR = '#dca875'
LIGHT = '#f4cfa0'
CREAM = '#ffe4b7'
BLUE = '#416391'
BELL = '#f7c560'

atlas = Image.new('RGBA', (128 * 8, 128))
for index, (lift, stride, head, tail) in enumerate([
    (0, 0, 0, 0), (1, 0, 0, -3), (1, 8, 0, 3), (3, -9, 0, -3),
    (5, 13, -2, 7), (-2, 4, -12, -4), (-3, -3, -12, 3), (-10, 4, -8, 12),
]):
    frame = Image.new('RGBA', (64, 64))
    draw = ImageDraw.Draw(frame)
    body = 45 - lift
    face = 29 - lift - head
    if index in (5, 6):
        face = 39 - lift
    if index == 7:
        face = 43
    def shape(points, fill, outline=None):
        draw.polygon(points, fill=fill, outline=outline)
    # Curved tail and back paws behind the torso.
    tip = body - 11 + tail
    shape([(20,body+6),(12,body+4),(7,body),(4,tip+6),(5,tip),
           (8,tip-2),(11,tip),(11,tip+6),(14,body-1),(22,body+1)], SHADOW, INK)
    draw.line([(6,tip+1),(7,tip+6),(13,body+2),(18,body+3)], FUR, width=2)
    knee = min(56, body+10)
    for foot in (23 - stride//2, 41 + stride//2):
        shape([(foot-3,knee-6),(foot+1,knee-5),(foot+2,knee+2),
               (foot-5,knee+2),(foot-6,knee)], SHADOW, INK)
    shape([(17,body+2),(20,body-6),(28,body-10),(39,body-10),(49,body-6),
           (51,body+1),(45,body+7),(32,body+9),(21,body+7)], FUR, INK)
    shape([(20,body+1),(23,body-5),(29,body-8),(39,body-8),(43,body-6),
           (37,body-3),(30,body-2),(25,body+3)], LIGHT)
    shape([(19,body+2),(26,body+6),(35,body+7),(43,body+4),(48,body+1),
           (45,body+6),(32,body+8),(22,body+6)], SHADOW)
    for foot, shoulder in [(25 + stride//2, 26), (43 - stride//2, 43)]:
        bottom = min(58, body + (8 if stride and foot < 30 else 11))
        shape([(shoulder-3,body+1),(shoulder+3,body+1),(foot+2,bottom-3),
               (foot+4,bottom-2),(foot+4,bottom),(foot-3,bottom),(foot-4,bottom-3)],
              LIGHT, INK)
        draw.point((foot+2,bottom-1), fill=CREAM)
    shift = 3 if index == 4 else -5 if index in (5, 6) else 0
    def mask(points, fill, outline=None):
        shape([(x+shift, y+face) for x,y in points], fill, outline)
    mask([(35,5),(34,-9),(37,-12),(43,-7),(49,-7),(55,-13),(58,-9),
          (57,1),(60,5),(59,12),(55,16),(45,17),(38,12)], FUR, INK)
    mask([(36,-8),(38,-9),(42,-5),(37,-2)], '#c17a78')
    mask([(51,-6),(55,-10),(56,-8),(55,-3)], '#c17a78')
    mask([(39,-3),(47,-5),(54,-3),(56,0),(51,3),(44,3),(40,7)], LIGHT)
    mask([(49,9),(57,7),(59,8),(57,13),(53,15),(46,13)], CREAM)
    mask([(37,11),(42,15),(49,16),(54,15),(53,18),(47,20),(40,17)], BLUE, INK)
    draw.rectangle((47+shift,face+18,49+shift,face+20), fill=BELL)
    if index in (1, 5, 7):
        mask([(49,5),(53,6),(54,5),(53,7),(50,7)], INK)
    else:
        draw.rectangle((50+shift,face+4,52+shift,face+7), fill=INK)
        draw.point((51+shift,face+4), fill=CREAM)
    draw.point((58+shift,face+8), fill=INK)
    if index == 6:
        draw.line([(49+shift,face+13),(46+shift,face+16)], fill='#d48287', width=2)
    atlas.paste(frame.resize((128, 128), Image.Resampling.NEAREST), (index*128, 0))

atlas.save(Path(__file__).resolve().parents[2] / 'assets/soso-base-motion.webp',
           lossless=True, method=6)
