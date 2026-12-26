"""Arte original do mod. Uso: gerar_arte.py <pasta do mod> <pasta workshop>"""
import sys, io, struct, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MOD, WS = sys.argv[1:3]; random.seed(7); INK=(24,20,18)
def ovo(cx,cy,r,n=60):   # mais estreito em cima
    return [(cx+r*.78*math.sin(t)*(1-.16*math.cos(t)),cy-r*math.cos(t)) for t in (2*math.pi*i/n for i in range(n))]
def treme(p,a): return [(x+random.uniform(-a,a),y+random.uniform(-a,a)) for x,y in p]
MANCHAS=[(-.30,-.42,.13),(.22,-.55,.09),(.36,-.05,.15),(-.42,.12,.10),(-.05,.05,.08),(.12,.50,.14),(-.33,.55,.09)]
def ktex(im,nome,elem,uv=(1,1)):
    w,h=im.size; base=im.transpose(Image.FLIP_TOP_BOTTOM); mips=[]; i=0
    while w>>i and h>>i:
        n=w>>i; b=io.BytesIO(); base.resize((max(n,4),)*2,Image.LANCZOS).save(b,"DDS",pixel_format="DXT5"); mips.append((n,b.getvalue()[128:])); i+=1
    with open(nome+".tex","wb") as f:
        f.write(b"KTEX"+struct.pack("<I",0xFFF00000|(len(mips)<<13)|0x220))
        for n,x in mips: f.write(struct.pack("<HHHI",n,n,0,len(x)))
        for _,x in mips: f.write(x)
    e=.5/w; arq=nome.split("/")[-1]
    open(nome+".xml","w").write(f'<Atlas><Texture filename="{arq}.tex" /><Elements><Element name="{elem}.tex" u1="{e}" u2="{uv[0]-e}" v1="{1-uv[1]+e}" v2="{1-e}" /></Elements></Atlas>\n')
def espaco():
    K=8; N=68*K; im=Image.new("RGBA",(N,N)); d=ImageDraw.Draw(im); q=lambda m:[(m*K,m*K),(N-m*K,m*K),(N-m*K,N-m*K),(m*K,N-m*K)]
    d.polygon(treme(q(1.2),5),fill=(10,8,6)); d.polygon(q(3),fill=(98,74,48))
    f=Image.new("RGBA",(N,N),(150,154,128,255)); g=Image.new("L",(N,N)); ImageDraw.Draw(g).ellipse([N*.12,N*.12,N*.88,N*.88],fill=255)
    f.paste((206,208,182,255),(0,0),g.filter(ImageFilter.GaussianBlur(N*.13)))
    m=Image.new("L",(N,N)); ImageDraw.Draw(m).polygon(q(5),fill=255); im.paste(f,(0,0),m)
    c=N/2; r=N*.31; cinza=(146,149,130,255); claro=(190,192,168,255)
    d.polygon(ovo(c,c,r),fill=cinza)
    for x,y,s in MANCHAS: d.ellipse([c+x*r-s*r,c+y*r-s*r,c+x*r+s*r,c+y*r+s*r],fill=claro)
    return im.resize((68,68),Image.LANCZOS)
def cena(texto):
    N=1024; im=Image.new("RGB",(N,N),(70,84,92)); g=Image.new("L",(N,N)); ImageDraw.Draw(g).ellipse([180,40,844,704],fill=170)
    im.paste((196,206,190),(0,0),g.filter(ImageFilter.GaussianBlur(110))); c=Image.new("RGBA",(N,N)); d=ImageDraw.Draw(c)
    def forma(p,cor,l=18,a=5): p=treme(p,a); d.polygon(p,fill=cor); d.line(p+p[:2],fill=INK,width=l,joint="curve")
    forma([(250,470),(774,470),(760,560),(264,560)],(84,60,42))
    cx,cy,r=512,410,300; forma(ovo(cx,cy,r),(122,168,186))
    for x,y,s in MANCHAS: forma([(cx+x*r+s*r*math.cos(t),cy+y*r+s*r*math.sin(t)) for t in (math.pi*i/8 for i in range(16))],(70,104,124),6,3)
    forma([(230,520),(370,556),(512,566),(654,556),(794,520),(776,800),(700,880),(512,900),(324,880),(248,800)],(150,108,66),20)
    linha=[(262,578),(370,606),(512,616),(654,606),(762,578)]
    for (a,b),(e,f) in zip(linha,linha[1:]):
        for t in (.1,.4,.7): d.line([(a+(e-a)*t,b+(f-b)*t),(a+(e-a)*(t+.17),b+(f-b)*(t+.17))],fill=(232,212,170),width=12)
    if texto:
        c=c.resize((760,760),Image.LANCZOS); im.paste(c,(132,-50),c); d=ImageDraw.Draw(im); F="/mnt/c/Windows/Fonts/georgiab.ttf"
        for t,y,s in (("Bruno's",722,100),("Tallbird Pocket",850,118)): d.text((512,y),t,font=ImageFont.truetype(F,s),fill=(240,234,216),anchor="mm",stroke_width=9,stroke_fill=INK)
    else: im.paste(c,(0,-10),c)
    return im.resize((512,512),Image.LANCZOS)
e=espaco(); tela=Image.new("RGBA",(128,128)); tela.paste(e,(0,0)); ktex(tela,MOD+"/images/tallbird_pocket","tallbird_pocket",(68/128,68/128)); e.save(WS+"/espaco.png")
ic=cena(False); ic.save(WS+"/icone.png"); ktex(ic.convert("RGBA").resize((128,128),Image.LANCZOS),MOD+"/modicon","modicon")
for p in (WS,MOD): cena(True).save(p+"/preview.jpg",quality=90)
