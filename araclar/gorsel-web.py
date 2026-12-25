"""gorseller/ içindeki ana dosyalardan site/assets/img web sürümlerini üretir."""
from PIL import Image,ImageFilter
import numpy as np,glob,os
from concurrent.futures import ThreadPoolExecutor as T
O='site/assets/img/'
def foto(n):
    b=Image.open(f'gorseller/{n}.jpg').convert('RGB')
    for w in(1920,1200,720):b.resize((w,round(b.height*w/b.width)),Image.LANCZOS).save(f'{O}{n}-{w}.webp',quality=82,method=5)
def dek(p):
    n=os.path.basename(p)[:-4];b=Image.open(p)
    for w in(1400,800):b.resize((w,round(b.height*w/b.width)),Image.LANCZOS).save(f'{O}arac-{n}-{w}.webp',quality=84,alpha_quality=92,method=5)
def gok():
    # filo fotoğrafının gökyüzünü yukarı uzat (başlığa yer)
    a=np.asarray(Image.open('gorseller/ana-filo.jpg').convert('RGB')).astype(float);U=620
    ust=np.asarray(Image.fromarray(a[:40].mean(0,keepdims=True).astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))).astype(float)[0]
    t=np.linspace(1,0,U)[:,None,None];ek=ust[None]*(1-.38*t)+np.random.default_rng(1).normal(0,1.6,(U,a.shape[1],1))
    s=np.vstack([ek,a]);k=np.linspace(0,1,60)[:,None,None];s[U:U+60]=ust[None]*(1-k)+a[:60]*k
    b=Image.fromarray(np.clip(s,0,255).astype(np.uint8))
    for w in(1920,1200):b.resize((w,round(b.height*w/b.width)),Image.LANCZOS).save(f'{O}afis-filo-{w}.webp',quality=84,method=5)
    m=b.crop((330,300,1510,1708));m.resize((900,round(m.height*900/m.width)),Image.LANCZOS).save(f'{O}afis-filo-mobil.webp',quality=82,method=5);print(b.size,m.size)
def logo():
    for s,d in(('seffaf','logo'),('koyu-zemin','logo-koyu')):
        l=Image.open(f'gorseller/emirbey-logo-{s}.png');l.resize((640,round(l.height*640/l.width)),Image.LANCZOS).save(f'{O}{d}.webp',lossless=True)
    l=Image.open('gorseller/emirbey-logo-seffaf.png');a=np.asarray(l)[...,3]>40
    c=a[:300].any(0);x0=int(c.argmax());x1=x0+int((~c[x0:]).argmax());e=l.crop((x0,0,x1,300));e=e.crop(e.getbbox())
    q=Image.new('RGBA',(256,256),'white');k=172/max(e.size);e=e.resize((round(e.width*k),round(e.height*k)),Image.LANCZOS);q.paste(e,((256-e.width)//2,(256-e.height)//2),e);q=q.convert('RGB');q.save(O+'ikon.png')
    q.resize((192,192),Image.LANCZOS).save('site/favicon-192.png');q.resize((180,180),Image.LANCZOS).save('site/apple-touch-icon.png');q.save('site/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    N='ana-filo okul personel studyo-kirmizi otobus midibus vip kongre tur kiralama binek ciftkabin'.split()
    with T(6) as t:
        r=[t.submit(foto,n) for n in N]+[t.submit(dek,p) for p in glob.glob('gorseller/dekupe/*.png')]+[t.submit(gok),t.submit(logo)]
        [x.result() for x in r]
    a=Image.open('gorseller/ana-filo.jpg');a.resize((1200,680)).crop((0,25,1200,655)).save(O+'paylasim.jpg',quality=84)
