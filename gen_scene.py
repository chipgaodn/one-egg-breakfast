#!/usr/bin/env python3
"""Generate scene.html — a top-down food-photograph scene of 'The Sunrise Nest':
one egg stretched by a crispy nest of golden potato threads.
Deterministic: fixed seed, no network, no external assets."""
import math, random

random.seed(7)

CX, CY = 512, 496          # plate centre
strands = []
palette = ["#c98a2e", "#d9a441", "#b5771f", "#e0b45a", "#a86a1c", "#d2943a"]

# Potato-thread nest: annulus of crispy strands around the egg white.
# Stratified by angle so no sector is left bare, like a real woven nest.
for sector in range(24):
    base = sector * (2 * math.pi / 24)
    for _ in range(9):
        ang = base + random.uniform(0, 2 * math.pi / 24)
        r = random.uniform(112, 262)
        x = CX + r * math.cos(ang)
        y = CY + r * math.sin(ang) * 0.96
        length = random.uniform(38, 82)
        thick = random.uniform(7, 12)
        # strands lie roughly tangentially, with jitter
        rot = math.degrees(ang) + 90 + random.uniform(-42, 42)
        color = random.choice(palette)
        dark = random.random() < 0.22
        strands.append((x, y, length, thick, rot, color, dark))

# Inner ring of strands tucked under the white, peeking out at its edge
for i in range(34):
    ang = random.uniform(0, 2 * math.pi)
    r = random.uniform(96, 140)
    x = CX + r * math.cos(ang)
    y = CY + r * math.sin(ang) * 0.96
    length = random.uniform(44, 80)
    thick = random.uniform(6, 10)
    rot = math.degrees(ang) + 90 + random.uniform(-30, 30)
    strands.append((x, y, length, thick, rot, random.choice(palette), False))

# Chive batons scattered on the nest
chives = []
for i in range(26):
    ang = random.uniform(0, 2 * math.pi)
    r = random.uniform(130, 262)
    x = CX + r * math.cos(ang)
    y = CY + r * math.sin(ang) * 0.96
    rot = random.uniform(0, 180)
    chives.append((x, y, rot))

# Flaky salt on the yolk and white
salt = [(random.uniform(CX - 70, CX + 70), random.uniform(CY - 60, CY + 60))
        for _ in range(16)]

def strand_div(x, y, length, thick, rot, color, dark):
    tip = ("background:linear-gradient(90deg," + color + "," +
           ("#7d4d12" if dark else color) + ");") if dark else f"background:{color};"
    return (f'<div class="strand" style="left:{x:.1f}px;top:{y:.1f}px;'
            f'width:{length:.1f}px;height:{thick:.1f}px;'
            f'transform:translate(-50%,-50%) rotate({rot:.1f}deg);{tip}"></div>')

parts = []
parts.append('<!DOCTYPE html><html><head><meta charset="utf-8"><style>')
parts.append('''
*{margin:0;padding:0;box-sizing:border-box}
body{width:1024px;height:1024px;overflow:hidden;position:relative;
  background:
    radial-gradient(900px 700px at 30% 18%, rgba(255,236,190,.55), rgba(255,236,190,0) 60%),
    linear-gradient(115deg,#8a5a33 0%,#a06a3c 22%,#7c4f2c 48%,#96603a 72%,#6f4526 100%);
  font-family:"DejaVu Serif",Georgia,serif;}
body::after{content:"";position:absolute;inset:0;
  background:radial-gradient(720px 720px at 50% 48%, rgba(0,0,0,0) 55%, rgba(30,12,2,.42) 100%);}
.plank{position:absolute;left:0;right:0;height:2px;background:rgba(40,20,5,.28)}
.plank:nth-child(1){top:255px}.plank:nth-child(2){top:511px}.plank:nth-child(3){top:767px}
.grain{position:absolute;inset:0;opacity:.10;
  background:repeating-linear-gradient(93deg, rgba(60,30,8,.5) 0 2px, rgba(0,0,0,0) 2px 26px,
    rgba(255,220,160,.35) 26px 28px, rgba(0,0,0,0) 28px 61px);}
.napkin{position:absolute;left:78px;top:96px;width:880px;height:860px;
  background:
    repeating-linear-gradient(0deg, rgba(120,90,60,.10) 0 2px, rgba(0,0,0,0) 2px 14px),
    repeating-linear-gradient(90deg, rgba(120,90,60,.10) 0 2px, rgba(0,0,0,0) 2px 14px),
    linear-gradient(135deg,#f3ead6,#e9dcc0 60%,#dfcfae);
  transform:rotate(-2.4deg);border-radius:10px;
  box-shadow:0 18px 34px rgba(20,8,0,.45), inset 0 0 0 1px rgba(120,90,50,.25);}
.plate{position:absolute;left:132px;top:118px;width:760px;height:760px;border-radius:50%;
  background:radial-gradient(circle at 42% 36%, #fdf8ec 0%, #f7efdc 52%, #efe3c6 78%, #e2d0a8 100%);
  box-shadow:0 26px 48px rgba(25,10,0,.55), 0 4px 10px rgba(25,10,0,.35),
    inset 0 2px 6px rgba(255,255,255,.9), inset 0 -8px 18px rgba(150,110,60,.28);}
.plate::before{content:"";position:absolute;inset:26px;border-radius:50%;
  border:2px solid rgba(170,130,70,.35);
  box-shadow:inset 0 3px 8px rgba(150,110,60,.22), inset 0 -2px 5px rgba(255,255,255,.7);}
.plate::after{content:"";position:absolute;inset:150px;border-radius:50%;
  background:radial-gradient(circle at 50% 46%, #fbf4e2 0%, #f4e9cd 70%, #ecdcae 100%);
  box-shadow:inset 0 4px 14px rgba(140,100,50,.25);}
.strand{position:absolute;border-radius:6px;box-shadow:0 1px 2px rgba(60,30,0,.35)}
.white{position:absolute;left:352px;top:348px;width:320px;height:296px;z-index:5;
  background:radial-gradient(ellipse at 42% 34%, #ffffff 0%, #fffdf6 55%, #f6ecd2 88%, #ecdcae 100%);
  border-radius:52% 46% 55% 48% / 58% 52% 48% 54%;
  box-shadow:0 6px 14px rgba(120,70,10,.28), inset 0 -10px 22px rgba(210,170,90,.30),
    inset 6px 8px 18px rgba(255,255,255,.9);}
.white::after{content:"";position:absolute;left:52px;top:38px;width:120px;height:64px;
  border-radius:50%;background:rgba(255,255,255,.85);filter:blur(6px);transform:rotate(-14deg);}
.yolk{position:absolute;left:437px;top:421px;width:150px;height:150px;border-radius:50%;z-index:6;
  background:radial-gradient(circle at 36% 30%, #ffe98a 0%, #ffcf3d 30%, #ffb703 55%, #f48c06 82%, #dd7e00 100%);
  box-shadow:0 10px 20px rgba(120,55,0,.45), inset -6px -10px 18px rgba(160,80,0,.35),
    inset 4px 6px 12px rgba(255,240,170,.75);}
.yolk::before{content:"";position:absolute;left:30px;top:20px;width:56px;height:34px;border-radius:50%;
  background:rgba(255,255,255,.75);filter:blur(5px);transform:rotate(-18deg);}
.yolk::after{content:"";position:absolute;left:96px;top:96px;width:26px;height:16px;border-radius:50%;
  background:rgba(255,255,255,.35);filter:blur(3px);}
.oil{position:absolute;z-index:7;pointer-events:none}
.chive{position:absolute;width:16px;height:4px;border-radius:2px;background:#3f7a26;
  box-shadow:0 1px 1px rgba(0,0,0,.3)}
.chive::after{content:"";position:absolute;inset:0;border-radius:2px;
  background:linear-gradient(90deg,#5da332,#2c5a18);}
.salt{position:absolute;width:5px;height:5px;border-radius:50%;background:#fffdf4;z-index:8;
  box-shadow:0 1px 2px rgba(80,50,0,.4)}
.toast{position:absolute;z-index:4;border-radius:14px;
  background:
    radial-gradient(circle at 30% 22%, rgba(120,60,5,.35) 0 4px, rgba(0,0,0,0) 5px),
    radial-gradient(circle at 62% 55%, rgba(120,60,5,.30) 0 5px, rgba(0,0,0,0) 6px),
    radial-gradient(circle at 45% 80%, rgba(120,60,5,.28) 0 4px, rgba(0,0,0,0) 5px),
    radial-gradient(circle at 75% 30%, rgba(255,235,170,.45) 0 6px, rgba(0,0,0,0) 7px),
    linear-gradient(160deg,#e8b95c 0%,#d99a35 45%,#b5771f 100%);
  box-shadow:0 8px 16px rgba(60,25,0,.4), inset 0 0 0 6px #f3d68a, inset 0 0 0 9px rgba(150,90,20,.55);}
.toast::after{content:"";position:absolute;inset:12px;border-radius:8px;
  background:radial-gradient(circle at 30% 25%, rgba(255,240,190,.5), rgba(0,0,0,0) 55%);}
.toast1{left:724px;top:236px;width:64px;height:210px;transform:rotate(24deg);}
.toast2{left:782px;top:300px;width:58px;height:180px;transform:rotate(38deg);}
.fork{position:absolute;left:900px;top:330px;width:40px;height:330px;z-index:3;transform:rotate(4deg);
  filter:drop-shadow(2px 3px 3px rgba(40,15,0,.35));}
.fork .neck{position:absolute;left:14px;top:104px;width:12px;height:226px;background:linear-gradient(90deg,#a8a8a8,#f2f2f2 50%,#9a9a9a);border-radius:6px;}
.fork .head{position:absolute;left:0;top:0;width:40px;height:104px;}
.fork .head::after{content:"";position:absolute;left:0;top:88px;width:40px;height:18px;border-radius:4px;
  background:linear-gradient(90deg,#b0b0b0,#ececec 50%,#a0a0a0);}
.fork .tine{position:absolute;top:0;width:7px;height:96px;border-radius:3px 3px 0 0;
  background:linear-gradient(90deg,#b5b5b5,#f4f4f4 50%,#a2a2a2);}
.fork .tine:nth-child(1){left:1px}.fork .tine:nth-child(2){left:11px}
.fork .tine:nth-child(3){left:21px}.fork .tine:nth-child(4){left:31px}
.steam{position:absolute;z-index:9;filter:blur(10px);opacity:.5;border-radius:50%;
  background:radial-gradient(ellipse, rgba(255,255,255,.85), rgba(255,255,255,0) 70%);}
.card{position:absolute;left:64px;top:896px;z-index:10;transform:rotate(-2.5deg);
  background:#fdf6e3;border:1px solid #c9a86a;border-radius:4px;padding:10px 16px 9px;
  box-shadow:0 6px 14px rgba(20,8,0,.4);text-align:center;}
.card .t1{font-size:19px;letter-spacing:3px;color:#7a4a12;font-weight:bold;}
.card .t2{font-size:12.5px;letter-spacing:1px;color:#8a6a3a;margin-top:3px;font-style:italic;}
''')
parts.append('</style></head><body>')
parts.append('<div class="plank"></div>' * 3)
parts.append('<div class="grain"></div>')
parts.append('<div class="napkin"></div>')
parts.append('<div class="plate"></div>')
for s in strands:
    parts.append(strand_div(*s))
parts.append('''<svg class="oil" width="1024" height="1024" viewBox="0 0 1024 1024">
<path d="M 300 560 C 380 640, 520 690, 640 620" fill="none" stroke="#5c7a1e" stroke-width="7"
  stroke-linecap="round" opacity=".75"/>
<path d="M 330 640 C 430 700, 560 720, 690 660" fill="none" stroke="#6b8a24" stroke-width="5"
  stroke-linecap="round" opacity=".6"/>
<path d="M 700 380 C 760 470, 740 560, 680 620" fill="none" stroke="#5c7a1e" stroke-width="6"
  stroke-linecap="round" opacity=".7"/>
<path d="M 340 380 C 300 450, 310 520, 360 570" fill="none" stroke="#6b8a24" stroke-width="5"
  stroke-linecap="round" opacity=".55"/>
</svg>''')
parts.append('<div class="white"></div>')
parts.append('<div class="yolk"></div>')
for (x, y, rot) in chives:
    parts.append(f'<div class="chive" style="left:{x:.1f}px;top:{y:.1f}px;'
                 f'transform:translate(-50%,-50%) rotate({rot:.1f}deg);z-index:7"></div>')
for (x, y) in salt:
    parts.append(f'<div class="salt" style="left:{x:.1f}px;top:{y:.1f}px"></div>')
parts.append('<div class="toast toast1"></div><div class="toast toast2"></div>')
parts.append('''<div class="fork"><div class="head">
<div class="tine"></div><div class="tine"></div><div class="tine"></div><div class="tine"></div>
</div><div class="neck"></div></div>''')
parts.append('<div class="steam" style="left:452px;top:300px;width:120px;height:90px"></div>')
parts.append('<div class="steam" style="left:520px;top:270px;width:90px;height:70px;opacity:.35"></div>')
parts.append('''<div class="card"><div class="t1">THE SUNRISE NEST</div>
<div class="t2">one egg &middot; potato threads &middot; herb oil</div></div>''')
parts.append('</body></html>')

html = "".join(parts)
with open("/home/hatch/workspace/makefun/one-egg/scene.html", "w") as f:
    f.write(html)
print("scene.html bytes:", len(html), "strands:", len(strands))
