import json,re,collections,sys
from PIL import Image,ImageDraw,ImageFont
M='/tmp/claude-0/s/694672757256/scratchpad/media/'
N=json.load(open('/tmp/claude-0/s/694672757256/scratchpad/notes.json'))
def groups(deck):
    g=collections.OrderedDict()
    for n in N:
        if n['type']=='Image Occlusion Enhanced' and n['deck']==deck:
            img=re.search(r'src="([^"]+)"',n['f']['Image']).group(1); o=re.search(r'src="([^"]+)"',n['f']['Original Mask']).group(1)
            g.setdefault(img,o)
    return g
def masked(img,osvg,out):
    im=Image.open(M+img).convert('RGB'); s=open(M+osvg).read()
    W,H=[float(x) for x in re.search(r'width="([\d.]+)" height="([\d.]+)"',s).groups()]
    sx,sy=im.width/W,im.height/H; d=ImageDraw.Draw(im)
    rects=[]
    for r in re.findall(r'<rect[^>]*>',s):
        a={k:float(v) for k,v in re.findall(r'\b(x|y|width|height)="([\d.]+)"',r)}
        if {'x','y','width','height'}<=a.keys(): rects.append((a['x']*sx,a['y']*sy,(a['x']+a['width'])*sx,(a['y']+a['height'])*sy))
    rects.sort(key=lambda r:(round(r[1]/(im.height/12)),r[0]))
    fs=max(14,int(min(im.width,im.height)/40))
    try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',fs)
    except: font=ImageFont.load_default()
    for k,(x0,y0,x1,y1) in enumerate(rects,1):
        d.rectangle([x0,y0,x1,y1],fill='#FFEBA2',outline='#2D2D2D',width=2)
        t=str(k); bb=d.textbbox((0,0),t,font=font); d.text(((x0+x1-(bb[2]-bb[0]))/2,(y0+y1-(bb[3]-bb[1]))/2-bb[1]),t,fill='#1d1d1f',font=font)
    im.save(out,quality=88); return len(rects)
if __name__=='__main__':
    for k,(img,o) in enumerate(groups(sys.argv[1]).items()): print(img,o)
