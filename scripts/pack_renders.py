"""Crops the pictures of render_hand.py and render_hourglass.py and writes the
WebP files embedded in daily_timer.html (--img-...): python pack_renders.py DIR"""
from PIL import Image,ImageFilter,ImageChops,ImageDraw
import base64,io,math,sys
D=sys.argv[1].rstrip('/')+'/'
px=3.3; Hmm=126; n=4
g=[Image.open(f'{D}g{k}.png').convert('RGBA') for k in range(n)]; m=[Image.open(f'{D}m{k}.png').convert('RGBA') for k in range(n)]
w,h=g[0].size; h2=round(Hmm*px)
back=Image.new('RGBA',(w,h2*n)); front=Image.new('RGBA',(w,h2*n))
for k in range(n):
    im=g[k].crop((0,0,w,h2)); back.paste(im,(0,h2*k))
    a=ImageChops.multiply(m[k].getchannel('R'),m[k].getchannel('A')).crop((0,0,w,h2)); a=a.point(lambda v:min(255,int(v*1.0)))
    # only the part of the thumb that can lie over the card: fade out towards the ball of the thumb
    f=Image.new('L',(w,h2),0); d=ImageDraw.Draw(f); e=round((46+34)*px); d.rectangle((0,0,e,h2),fill=255)
    a=ImageChops.multiply(a,f); th=im.copy(); th.putalpha(ImageChops.multiply(im.getchannel('A'),a))
    # contact shadow on the card, cut off at the card's edge (62 mm from the left)
    sh=a.transform((w,h2),Image.AFFINE,(1,0,-2.2*px*(1+k),0,1,-2.6*px*(1+k))).filter(ImageFilter.GaussianBlur((1.5+k*1.2)*px)).point(lambda v:int(v*(.42-.07*k)))
    c=Image.new('L',(w,h2),0); ImageDraw.Draw(c).rectangle((0,0,round(61.5*px),h2),fill=255 if k==0 else 0); sh=ImageChops.multiply(sh,c)
    s=Image.new('RGBA',(w,h2),(12,10,20,0)); s.putalpha(sh); s.alpha_composite(th); front.paste(s,(0,h2*k))
fw=round(82*px); front=front.crop((0,0,fw,h2*n))
sh=g[0].crop((0,0,w,h2)).getchannel('A').resize((w//6,h2//6)); s=Image.new('RGBA',sh.size,(0,0,0,0)); pad=0
sh=sh.filter(ImageFilter.GaussianBlur(3.2)); s.putalpha(sh)
hb=Image.open(D+'hb.png').convert('RGBA'); hf=Image.open(D+'hf.png').convert('RGBA'); bb=hb.getbbox(); print('hg',hb.size,bb)
W0,H0=hb.size; bb=(W0//2-max(W0//2-bb[0],bb[2]-W0//2),bb[1],W0//2+max(W0//2-bb[0],bb[2]-W0//2),bb[3]); hb=hb.crop(bb); hf=hf.crop(bb); print('crop',bb,hb.size)
out={}
for nme,im,q in (('hand',back,80),('thumb',front,80),('handshadow',s,60),('hgback',hb,82),('hgglass',hf,50)):
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6,alpha_quality=(55 if nme=='hgglass' else 88)); out[nme]=b.getvalue(); open(D+nme+'.webp','wb').write(b.getvalue()); print(nme,im.size,len(b.getvalue()))
print('hand cell',w,h2,'mm',w/px,h2/px,'front mm',fw/px)
