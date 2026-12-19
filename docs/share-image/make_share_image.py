from PIL import Image, ImageDraw, ImageFont
W,H=1200,630
PAPER=(0xFB,0xF6,0xEC); BURG=(0x6E,0x1E,0x22); GOLD=(0xC9,0x97,0x3F); INK=(0x2A,0x20,0x22)
im=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(im)
logo=Image.open('/mnt/project-files/brand-kit/Maplewing-Brand-Kit/01-Logos/Maplewing-Press/Maplewing-Press-landed-color-3200px.png').convert('RGBA')
logo=logo.crop(logo.getbbox())
lw=760; lh=round(logo.height*lw/logo.width); logo=logo.resize((lw,lh),Image.LANCZOS)
band=118
top=70
im.paste(logo,((W-lw)//2,top),logo)
bold=ImageFont.truetype("/tmp/og/fonts/f2.ttf",46)
reg=ImageFont.truetype('/tmp/og/fonts/f1.ttf',40)
y=top+lh+8

t='Large print coloring stories for older adults'
tw=d.textlength(t,font=bold); d.text(((W-tw)/2,y+30),t,font=bold,fill=BURG)
d.rectangle([0,H-band,W,H],fill=BURG)
u='maplewingpress.com'; uw=d.textlength(u,font=reg)
bb=d.textbbox((0,0),u,font=reg); d.text(((W-uw)/2,H-band+(band-(bb[3]-bb[1]))/2-bb[1]),u,font=reg,fill=PAPER)
print('logo h',lh,'text bottom',y+24+60)
im.save('/tmp/og/out/share-image.jpg',quality=90,optimize=True,progressive=False)
