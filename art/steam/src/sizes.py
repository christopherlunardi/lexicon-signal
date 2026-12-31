import numpy as np
from PIL import Image, ImageFilter, ImageDraw
plate=Image.open('art/steam/src/plate.png').convert('RGB'); T=Image.open('art/steam/src/title_layer.png'); T=T.crop(T.getbbox())
PW,PH=plate.size; RADIO_R=775
arr=np.asarray(plate).astype(float); BGC=tuple(int(v) for v in np.median(arr[600:900,1250:1600].reshape(-1,3),0))
def bgcanvas(w,h):
    yy,xx=np.mgrid[0:h,0:w]; r=np.sqrt(((xx-w*.55)/(w*.75))**2+((yy-h*.45)/(h*.75))**2)
    f=np.clip(1.15-0.45*r,0.55,1.15); c=np.array(BGC)[None,None,:]*f[...,None]
    return Image.fromarray(c.clip(0,255).astype('uint8'))
def feather(img,right=None,bottom=None):
    m=Image.new('L',img.size,255); d=ImageDraw.Draw(m); w,h=img.size
    if right:
        for i in range(right): d.line([(w-right+i,0),(w-right+i,h)],fill=int(255*(1-i/right)))
    if bottom:
        mm=Image.new('L',img.size,255); dd=ImageDraw.Draw(mm)
        for i in range(bottom): dd.line([(0,h-bottom+i),(w,h-bottom+i)],fill=int(255*(1-i/bottom)))
        m=Image.fromarray(np.minimum(np.asarray(m),np.asarray(mm)))
    return m
def put_title(c,tw,cx,cy):
    s=tw/T.width; t=T.resize((round(T.width*s),round(T.height*s)),Image.LANCZOS)
    c=c.convert('RGBA'); c.alpha_composite(t,(round(cx-t.width/2),round(cy-t.height/2))); return c.convert('RGB')
def crop_plate(x0,y0,w,h):
    return plate.crop((x0,y0,x0+w,y0+h))
out='art/steam/'
def save(c,size,name): c.resize(size,Image.LANCZOS).save(out+name); print(name,size)
# main capsule 1232x706
w=round(PH*1232/706); c=crop_plate((PW-w)//2,0,w,PH); x0=(PW-w)//2
c=put_title(c,0.505*w,(RADIO_R-x0+w)/2-3,PH*0.47); save(c,(1232,706),'main_capsule_1232x706.png')
# header 920x430 (store + library header)
h=round(PW*430/920); y0=48; c=crop_plate(0,y0,PW,h); c=put_title(c,0.505*PW,(RADIO_R+PW)/2-3,h*0.47)
save(c,(920,430),'header_capsule_920x430.png')
# (the small capsule, title only, is finished art and is not remade here)
# vertical-ish: radio on top, title below
def portrait(W2,H2,name,size,ry,ty):
    c=bgcanvas(W2,H2); r=plate.crop((0,0,W2,PH)); c.paste(r,(0,ry),feather(r,right=160,bottom=170))
    if ry>0:
        top=plate.crop((0,0,W2,1)).resize((W2,ry)); c.paste(bgcanvas(W2,ry),(0,0))
    c=put_title(c,0.86*W2,W2/2,ty); save(c,size,name)
portrait(1000,round(1000*896/748),'vertical_capsule_748x896.png',(748,896),0,1060)
portrait(1000,1500,'library_capsule_600x900.png',(600,900),60,1220)
# library hero 3840x1240: the game's own room (room.js), each world pixel exactly 4 wide. No words allowed on it, so the glass is blank
room=Image.open('art/steam/src/room_hero.png').convert('RGB'); assert room.size==(1920,620)
room.resize((3840,1240),Image.NEAREST).save(out+'library_hero_3840x1240.png'); print('hero')
# page background 1438x810: the same room, darkened so it stays behind the page's text
pg=Image.open('art/steam/src/room_page.png').convert('RGB'); assert pg.size==(1440,810)
Image.blend(pg,Image.new('RGB',pg.size,(6,4,8)),0.55).crop((1,0,1439,810)).save(out+'page_background_1438x810.png'); print('page background')
# library logo, 1280 wide and transparent: enlarged with hard edges (big whole-number step, then averaged down), faint specks removed
a=np.asarray(T).astype(float); al=a[...,3]/255; al=np.clip((al-0.12)/0.88,0,1); pm=np.dstack([a[...,:3]*al[...,None],al*255])
big=[Image.fromarray(pm[...,k].astype('float32')).resize((T.width*8,T.height*8),Image.NEAREST).resize((1280,round(T.height*1280/T.width)),Image.BOX) for k in range(4)]
q=np.dstack([np.asarray(b) for b in big]); A=q[...,3:4]/255
rgb=np.where(A>0,q[...,:3]/np.maximum(A,1e-4),0); Image.fromarray(np.dstack([rgb,q[...,3]]).clip(0,255).round().astype('uint8')).save(out+'library_logo_1280.png'); print('logo')
# icons: the web app's icon cropped in close, so LS still reads when tiny. Steam takes the app icon as a JPG
ic=Image.open('web/icons/icon-512.png').convert('RGB').crop((132,139,380,387)); ic8=ic.resize((248*8,248*8),Image.NEAREST)
ic8.resize((512,512),Image.BOX).save(out+'shortcut_icon_512x512.png'); ic8.resize((184,184),Image.BOX).save(out+'app_icon_184x184.jpg',quality=95,subsampling=0); print('icons')
