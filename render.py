"""Draw one six-story newspaper front page using only Pillow primitives."""
from pathlib import Path
import json
import math
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / 'out'
OUT.mkdir(exist_ok=True)
S = 3
PAPER = '#F5F0E5'
RED = '#A61D2B'
INK = '#191C21'
MUTED = '#5F5C57'
im = Image.new('RGB', (1024*S, 1024*S), PAPER)
d = ImageDraw.Draw(im)

def rect(box, fill, outline=None, width=1):
    d.rectangle(tuple(round(v*S) for v in box), fill, outline, width*S)

def line(points, fill=INK, width=2):
    d.line([(round(x*S), round(y*S)) for x,y in points], fill, width*S, joint='curve')

def poly(points, fill, outline=None, width=1):
    d.polygon([(round(x*S), round(y*S)) for x,y in points], fill, outline, width*S)

def ellipse(box, fill, outline=None, width=1):
    d.ellipse(tuple(round(v*S) for v in box), fill, outline, width*S)

def text(t, x, y, size, color=INK, maxwidth=None):
    font = ImageFont.truetype('DejaVuSans-Bold.ttf', round(size*S))
    bbox = font.getbbox(t)
    w,h = bbox[2]-bbox[0],bbox[3]-bbox[1]
    tile = Image.new('RGBA',(w+4*S,h+4*S))
    ImageDraw.Draw(tile).text((2*S-bbox[0],2*S-bbox[1]),t,font=font,fill=color)
    if maxwidth and tile.width > maxwidth*S:
        tile = tile.resize((round(maxwidth*S),tile.height),Image.Resampling.LANCZOS)
    im.paste(tile,(round(x*S)-2*S,round(y*S)-2*S),tile)

def satellite(x,y):
    # Two gridded solar arrays and a central communications body.
    poly([(x,y+12),(x+35,y),(x+54,y+49),(x+18,y+61)],RED)
    poly([(x+81,y+36),(x+116,y+24),(x+135,y+73),(x+99,y+85)],RED)
    for i in (1,2):
        line([(x+12*i,y+8-4*i),(x+18+12*i,y+57-4*i)],PAPER,2)
        line([(x+81+12*i,y+32-4*i),(x+99+12*i,y+81-4*i)],PAPER,2)
    line([(x+7,y+31),(x+44,y+19)],PAPER,2)
    line([(x+90,y+56),(x+126,y+44)],PAPER,2)
    poly([(x+48,y+24),(x+76,y+16),(x+91,y+61),(x+62,y+70)],INK)
    line([(x+68,y+41),(x+95,y+12)],INK,5)
    ellipse((x+91,y+6,x+101,y+16),RED)

def jet(x,y):
    poly([(x,y+25),(x+50,y+22),(x+76,y),(x+86,y+1),(x+73,y+24),
          (x+114,y+29),(x+118,y+36),(x+72,y+40),(x+88,y+62),
          (x+79,y+64),(x+51,y+42),(x+9,y+43),(x+18,y+34)],INK)

def school(x,y):
    poly([(x,y+35),(x+54,y),(x+108,y+35)],RED)
    rect((x+10,y+35,x+98,y+98),INK)
    for xx in (x+24,x+68):
        rect((xx,y+48,xx+15,y+65),PAPER)
    rect((x+45,y+72,x+64,y+98),PAPER)
    line([(x+54,y),(x+54,y-20)],INK,3)
    poly([(x+55,y-20),(x+83,y-20),(x+76,y-6),(x+55,y-6)],RED)

def waves(x,y):
    for yy in (0,22,44):
        pts=[]
        for xx in range(145):
            pts.append((x+xx,y+yy+7*math.sin(xx*math.pi/35)))
        line(pts,RED,6)

# Masthead: date has the strongest contrast on the page.
rect((0,0,1024,109),RED)
text('SUNDAY',32,21,24,PAPER)
text('29 NOVEMBER 2026',171,15,48,PAPER,maxwidth=819)
text('THE WORLD IN ONE PAGE — NIGHT FINAL',32,78,22,PAPER)

# Dominant Spain headline, with a hand-drawn outline and election illustration.
text('SPAIN',32,131,143,RED,maxwidth=645)
# Mainland Spain silhouette; Portugal is the inset along the western edge.
spain=[(798,151),(817,143),(835,148),(850,142),(867,150),(889,149),
       (912,158),(940,159),(952,171),(938,185),(935,201),(920,211),
       (915,228),(898,237),(887,255),(866,253),(849,244),(832,245),
       (816,233),(819,217),(810,204),(817,188),(807,179),(798,178)]
poly(spain,RED)
ellipse((954,212,963,219),RED)
ellipse((968,207,975,212),RED)
text('TURNS RIGHT',33,283,101,RED,maxwidth=716)
# Perspective ballot box, a paper ballot, and a bold check.
poly([(797,332),(929,332),(966,355),(830,355)],INK)
poly([(830,355),(966,355),(966,450),(830,450)],RED)
poly([(797,332),(830,355),(830,450),(797,426)],'#751423')
line([(833,341),(916,341)],PAPER,7)
poly([(835,281),(912,293),(902,341),(825,329)],PAPER,INK,3)
line([(846,307),(861,323),(890,299)],RED,7)
text('PP + VOX WIN MAJORITY',35,400,35,INK,maxwidth=728)
text('SNAP ELECTION • FEIJÓO RETURNS',35,454,25,MUTED,maxwidth=728)
line([(32,495),(992,495)],RED,5)

# Four concise story panels, each with one unmistakable visual.
line([(512,516),(512,908)],'#B8B0A4',2)
line([(32,709),(992,709)],'#B8B0A4',2)

text('IRAN × STARLINK',33,518,35,RED,maxwidth=454)
text('USED TO ATTACK',33,573,28,maxwidth=310)
text('US BASES',33,614,43,maxwidth=311)
satellite(350,578)
text('WASHINGTON POST REPORT',33,678,20,MUTED,maxwidth=455)

text('MYANMAR',539,518,35,RED)
jet(861,520)
text('59',534,569,94,RED)
text('CIVILIANS',691,582,28,maxwidth=292)
text('KILLED',691,622,31)
text('MILITARY AIRSTRIKES',539,678,24,MUTED,maxwidth=453)

text('AFGHANISTAN',33,731,35,RED,maxwidth=455)
text('10',28,779,94,RED)
text('KILLED',176,790,31)
text('SCHOOL BLAST',33,886,24,MUTED)
text('110 WOUNDED',176,838,24,maxwidth=220)
school(374,793)

text('EL NIÑO',539,730,43,RED)
text('PERU + ECUADOR',539,789,28,maxwidth=455)
text('FLOODS',539,837,45,maxwidth=287)
waves(834,851)

# Sixth story adds the Americas and the economy without overcrowding.
rect((0,935,1024,1024),INK)
text('US BLACK FRIDAY',32,952,31,PAPER,maxwidth=425)
rect((478,951,482,1009),RED)
text('RECORD SPENDING',506,952,31,PAPER,maxwidth=486)
text('WEEKEND SHOPPERS SPEND BILLIONS',506,994,20,PAPER,maxwidth=486)
text('ECONOMY',33,994,20,'#D9B7A9')

im = im.resize((1024,1024),Image.Resampling.LANCZOS)
for target in (OUT/'candidateC.png', Path(__file__).resolve().parent/'entry.png'):
    im.save(target,optimize=True)
path=OUT/'candidateC.png'
with Image.open(path) as check:
    check.verify()
with Image.open(path) as check:
    dimensions=list(check.size)
    fmt=check.format
    check.load()
report={'file':'out/candidateC.png','format':fmt,'dimensions':dimensions,
        'bytes':path.stat().st_size,'limit_bytes':1048576,
        'valid':fmt=='PNG' and max(dimensions)<=1024 and path.stat().st_size<=1048576,
        'date':'29 NOVEMBER 2026','story_count':6,'minimum_font_size_px':20,
        'stories':['Spain election','Iran / Starlink','Myanmar airstrikes',
                   'Afghanistan school blast','Peru and Ecuador floods','US Black Friday'],
        'graphics':'Programmatic Pillow polygons, lines, shapes and type'}
assert report['valid']
(OUT/'self-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
