#!/usr/bin/env python3
"""Desenha assets/print.png e assets/demo.gif refletindo a UI escura real (PIL)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(__file__), "..")
BG = (23, 10, 16); ACENTO = (225, 29, 72); CLARO = (254, 205, 211); TEXTO = (240, 238, 255); MUTED = (168, 160, 200)
TITULO = 'Carreira em Tech'; SUB = 'trilhas, portfólio e primeiras vagas'; NUMEROS = [('120h', 'em 12 semanas'), ('5', 'trilhas'), ('4', 'fases do plano')]; CARTOES = [('fundamentos', 'semanas 1–3'), ('portfólio', 'projetos visíveis'), ('vagas', 'aplicar toda semana')]

def fonte(tam, negrito=False):
    nomes = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if negrito else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in nomes:
        if os.path.exists(n):
            return ImageFont.truetype(n, tam)
    return ImageFont.load_default()

def cartao(d, xy, r=22, fill=(255,255,255,14), outline=None):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline or ACENTO+(90,), width=2)

def heroi(d, caixa, t):
    x0,y0,x1,y1 = caixa
    # trilha de carreira: caminho sinuoso com marcos-pílula
    pts=[]
    for i in range(61):
        u=i/60; x=x0+60+u*(x1-x0-120); y=y1-90-u*(y1-y0-190)+math.sin(u*9)*26
        pts.append((x,y))
    d.line(pts,fill=ACENTO+(70,),width=10)
    feitos=int(60*t)
    if feitos>1: d.line(pts[:feitos],fill=ACENTO+(255,),width=10)
    marcos=["fundamentos","projetos","portfólio","vagas","1º emprego"]
    for i,rot in enumerate(marcos):
        x,y=pts[int(i*60/4)]
        d.ellipse([x-15,y-15,x+15,y+15],fill=CLARO+(255,) if i/4<=t else (255,255,255,30),outline=ACENTO+(255,),width=3)
        w=22+len(rot)*9
        d.rounded_rectangle([x-w/2,y-56,x+w/2,y-24],radius=16,fill=(255,255,255,20),outline=ACENTO+(120,))
        d.text((x-w/2+12,y-49),rot,font=fonte(15,True),fill=TEXTO)

def base(W,H,t):
    img = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(img,"RGBA")
    for i in range(28):
        d.ellipse([W*0.62+i*9,-H*0.45+i*7,W*1.25+i*9,H*0.35+i*7],fill=ACENTO+(4,))
    # pílulas de navegação
    x=48
    for i,rot in enumerate(["ARA 198","Fundamentos & Aprendizado","127.0.0.1:1980"]):
        w=30+len(rot)*11
        d.rounded_rectangle([x,36,x+w,72],radius=18,fill=ACENTO+(255,) if i==0 else (255,255,255,16))
        d.text((x+14,45),rot,font=fonte(17,True),fill=(255,255,255) if i==0 else TEXTO)
        x+=w+12
    d.text((48,96),TITULO,font=fonte(46,True),fill=TEXTO)
    d.text((48,152),SUB,font=fonte(20),fill=MUTED)
    caixa=(48,205,int(W*0.58),H-120)
    cartao(d,caixa); heroi(d,caixa,t)
    # números grandes
    nx=int(W*0.58)+28; nw=W-nx-48
    for i,(num,rot) in enumerate(NUMEROS):
        y=205+i*((H-325)//3)
        cartao(d,(nx,y,W-48,y+(H-325)//3-14))
        d.text((nx+24,y+16),num,font=fonte(42,True),fill=CLARO)
        d.text((nx+24,y+70),rot.upper(),font=fonte(15),fill=MUTED)
    # cartões inferiores
    cw=(W-96-28)//3
    for i,(tit,txt) in enumerate(CARTOES):
        x=48+i*(cw+14); y=H-96
        cartao(d,(x,y,x+cw,H-36),r=16)
        d.text((x+16,y+10),tit,font=fonte(17,True),fill=TEXTO)
        d.text((x+16,y+34),txt,font=fonte(14),fill=MUTED)
    return img

def main():
    os.makedirs(os.path.join(RAIZ,"assets"),exist_ok=True)
    base(1200,760,1.0).save(os.path.join(RAIZ,"assets","print.png"))
    quadros=[base(880,560,i/23) for i in range(24)]
    quadros[0].save(os.path.join(RAIZ,"assets","demo.gif"),save_all=True,append_images=quadros[1:],duration=110,loop=0)
    print("print.png e demo.gif gerados")

if __name__=="__main__":
    main()
