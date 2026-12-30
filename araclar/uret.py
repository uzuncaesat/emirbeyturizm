"""Siteyi üretir.  python araclar/uret.py          -> taslak (örnek veriler işaretli, arama motoruna kapalı)
                   python araclar/uret.py --yayin  -> yayın; onaysız (ornek:true) veri kalmışsa durur"""
import json,sys,html,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
V=json.load(open('icerik/firma-verisi.json',encoding='utf-8'));H=json.load(open('icerik/hizmetler.json',encoding='utf-8'));B=json.load(open('icerik/basvurular.json',encoding='utf-8'))
YAYIN='--yayin' in sys.argv;F=V['firma']
def ornekler(o,yol=''):
    if isinstance(o,dict):
        if o.get('ornek'):yield yol or '?'
        else:
            for k,v in o.items():yield from ornekler(v,f'{yol}/{k}')
    elif isinstance(o,list):
        for i,v in enumerate(o):yield from ornekler(v,f'{yol}[{v.get("etiket",v.get("tip",i)) if isinstance(v,dict) else i}]')
if YAYIN and (k:=list(ornekler(V))):sys.exit('Yayına hazır değil. Müşteri onayı bekleyen veriler:\n  '+'\n  '.join(k))
from PIL import Image
e=html.escape
d=lambda k:e(str(F[k]['deger']))
HARITA='https://www.google.com/maps/search/?api=1&amp;query='+__import__('urllib.parse',fromlist=['quote']).quote('Emirbey Turizm '+F['adres']['deger'])
POSTA=f'<a href="mailto:{d("eposta")}">{d("eposta")}</a>'
ADRES=f'<a href="{HARITA}" target="_blank" rel="noopener">{d("adres")}</a>'
SITE='https://www.emirbeyturizm.com/'
TEL='0532 364 24 41';TELH='tel:+905323642441';WA='https://wa.me/905323642441'
I={'tel':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
'pin':'<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
'posta':'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>','saat':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
'ekip':'<circle cx="9" cy="7" r="4"/><path d="M2 21v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v2M16 3.1a4 4 0 0 1 0 7.8M22 21v-2a4 4 0 0 0-3-3.9"/>',
'okul':'<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5M22 10v6"/>','kursu':'<path d="M2 3h20M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3M7 21l5-5 5 5"/>',
'dag':'<path d="m8 3 4 8 5-5 5 15H2L8 3z"/>','ucak':'<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5 5.7 4L6 14.5l-2.5-.5-1 1 3 2 2 3 1-1-.5-2.5 3.3-3.1 4 5.7.5-.3c.4-.2.6-.6.5-1.1z"/>',
'anahtar':'<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/>','rota':'<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
'otobus':'<path d="M4 17V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v11zM4 11h16M12 4v7M6 17v3M18 17v3M8 14h.01M16 14h.01"/>','takvim':'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
'tik':'<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>','ok':'<path d="M5 12h14M12 5l7 7-7 7"/>','asagi':'<path d="m6 9 6 6 6-6"/>','mesaj':'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>','kalkan':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>','menu':'<path d="M4 6h16M4 12h16M4 18h16"/>'}
ik=lambda n:f'<svg class="ik" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
def foto(n,alt,sizes='100vw',lazy=True):
    return f'<img src="assets/img/{n}-1200.webp" srcset="assets/img/{n}-720.webp 720w, assets/img/{n}-1200.webp 1200w, assets/img/{n}-1920.webp 1920w" sizes="{sizes}" width="1920" height="1088" alt="{e(alt)}"{" loading=lazy" if lazy else ""}>'
def arac(n,alt,sizes):
    w,h=Image.open(f'site/assets/img/arac-{n}-1400.webp').size
    return f'<img src="assets/img/arac-{n}-1400.webp" srcset="assets/img/arac-{n}-800.webp 800w, assets/img/arac-{n}-1400.webp 1400w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" loading=lazy>'
altm=lambda h:f'Emirbey Turizm logolu beyaz araç, {h["ad"].lower()}'
sayi=lambda n:f'{n:,}'.replace(',','.')
def satir(L):return '<ul class="satirlar">'+''.join(f'<li><span class="kutu">{ik(i)}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for i,a,b in L)+'</ul>'
def form(sec=''):
    h=next((x for x in H if x['id']==sec),None);a=h['alan'] if h else ["Nereden","Semt veya ilçe","Nereye","Varış noktası"]
    o='<option value="">Hizmet seçin</option>'+''.join(f'<option value="{x["id"]}"{" selected" if x["id"]==sec else ""}>{x["ad"]}</option>' for x in H)
    return f"""<form class="teklif" id="teklif" action="{WA}" method="get" target="_blank" novalidate aria-label="Teklif formu">
<h2>Teklif isteyin</h2>
<div class="alan genis"><label for="hizmet">Hizmet</label><select id="hizmet" name="hizmet" aria-describedby="hata">{o}</select><p class="hata" id="hata" role="alert"></p></div>
<div class="alan"><label for="nereden">{a[0]}</label><input id="nereden" name="nereden" autocomplete="off" placeholder="{a[1]}"></div>
<div class="alan"><label for="nereye">{a[2]}</label><input id="nereye" name="nereye" autocomplete="off" placeholder="{a[3]}"></div>
<div class="alan"><label for="kisi">Kişi sayısı</label><input id="kisi" name="kisi" inputmode="numeric" autocomplete="off" maxlength="6" placeholder="Yaklaşık"></div>
<div class="alan"><label for="tarih">Tarih</label><input id="tarih" name="tarih" autocomplete="off" placeholder="Gün ya da başlangıç"></div>
<button class="dugme" type="submit">WhatsApp’tan teklif al {ik("ok")}</button><p class="dip">Mesajınız WhatsApp’ta hazır açılır, göndermeden önce düzenleyebilirsiniz.</p></form>"""
def basvuru(b):
    def alan(n,ad,tur,zor,oto='off'):
        ek=f'id="{n}" name="{n}" aria-describedby="h-{n}"'+(' required' if zor else '')
        if isinstance(tur,list):g=f'<select {ek}><option value="">Seçin</option>'+''.join(f'<option>{x}</option>' for x in tur)+'</select>'
        elif tur=='uzun':g=f'<textarea {ek} rows="4" maxlength="800"></textarea>'
        else:g=f'<input {ek} '+{'metin':f'autocomplete="{oto}" maxlength="80"','tel':'type="tel" autocomplete="tel" maxlength="20" placeholder="05xx xxx xx xx"','sayi':'inputmode="numeric" autocomplete="off" maxlength="4"'}[tur]+'>'
        return f'<div class="alan{" genis" if tur=="uzun" else ""}"><label for="{n}">{ad}{"" if zor else " <span>(isteğe bağlı)</span>"}</label>{g}<p class="hata" id="h-{n}" role="alert"></p></div>'
    return f"""<form class="teklif basvuru" action="{WA}" method="get" target="_blank" novalidate data-mesaj="{e(b["mesaj"])}" aria-labelledby="form-baslik">
<h2 id="form-baslik">Bilgileriniz</h2>{''.join(alan(*a) for a in b["alan"])}
<button class="dugme" type="submit">WhatsApp’tan gönder {ik("ok")}</button><p class="dip">Başvurunuz WhatsApp’ta hazır mesaj olarak açılır. Site bilgilerinizi kaydetmez, göndermeden önce düzenleyebilirsiniz.</p></form>"""
def ust(ak):
    tf=''.join(f'<li><a href="{b["slug"]}.html"{" aria-current=page" if b["slug"]+".html"==ak else ""}>{ik(b["ikon"])}{b["ad"]}</a></li>' for b in B)
    ts='secili' if any(b['slug']+'.html'==ak for b in B) else ''
    hz=''.join(f'<li><a href="{h["slug"]}.html"{" aria-current=page" if h["slug"]+".html"==ak else ""}>{ik(h["ikon"])}{h["ad"]}</a></li>' for h in H)
    a=lambda s,t:f'<a href="{s}"{" aria-current=page" if s==ak else ""}>{t}</a>'
    hs=' secili' if any(h['slug']+'.html'==ak for h in H) else ''
    return f"""<a class="atla" href="#icerik">İçeriğe geç</a>
<header class="ust"><div class="kap"><a class="marka" href="index.html" aria-label="Emirbey Turizm ana sayfa"><img src="assets/img/logo.webp" width="640" height="153" alt="Emirbey Turizm"></a>
<nav id="menu" aria-label="Ana menü">{a("index.html","Ana Sayfa")}{a("hakkimizda.html","Kurumsal")}<div class="hz"><button type="button" class="{hs.strip()}" aria-expanded="false" aria-controls="hz-liste">Hizmetlerimiz{ik("asagi")}</button><ul id="hz-liste">{hz}</ul></div>{a("filo.html","Filomuz")}<div class="hz"><button type="button" class="{ts}" aria-expanded="false" aria-controls="tf-liste">Talep Formu{ik("asagi")}</button><ul id="tf-liste">{tf}</ul></div>{a("iletisim.html","İletişim")}</nav>
<a class="dugme kucuk" href="iletisim.html#teklif">Teklif al</a><button class="ac" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menü">{ik("menu")}</button></div></header>"""
def alt():
    tf=''.join(f'<li><a href="{b["slug"]}.html">{b["kisa"]}</a></li>' for b in B)
    hz=''.join(f'<li><a href="{h["slug"]}.html">{h["ad"]}</a></li>' for h in H)
    return f"""<footer class="alt"><div class="kap"><div class="alt-ic"><div><img src="assets/img/logo.webp" width="640" height="153" alt="Emirbey Turizm" loading="lazy"><p>{ADRES}</p><p><b>Telefon:</b> <a href="{TELH}">{TEL}</a><br><b>E-posta:</b> {POSTA}</p></div>
<div><h2>Kurumsal</h2><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="filo.html">Filomuz</a></li><li><a href="iletisim.html">İletişim</a></li></ul></div><div><h2>Hizmetlerimiz</h2><ul>{hz}</ul></div><div><h2>Talep Formu</h2><ul>{tf}</ul></div></div>
<p class="son">© 2026 {d("unvan")}. Tüm hakları saklıdır. Web tasarım: <b>Esat Berat Uzunca</b><br>Araç görselleri temsilîdir. Travego fotoğrafı: <a href="https://commons.wikimedia.org/wiki/File:Has_Turizm_Mercedes-Benz_Travego_16_SHD_Teslimat%C4%B1.jpg" target="_blank" rel="noopener">Omersakir</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.tr" target="_blank" rel="noopener license">CC BY-SA 4.0</a>, düzenlenmiştir.</p></div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp’tan yazın">{ik("mesaj")}</a>
{"" if YAYIN else '<p class="taslak">Taslak: onay bekleyen bilgiler var</p>'}"""
def cta(sec=''):
    return f"""<section class="bolum"><div class="kap"><div class="cta" data-nosnippet><div><h2>Taşımacılık ihtiyacınızı birlikte planlayalım</h2><p>Formu doldurun ya da doğrudan arayın. Güzergâhınıza ve kişi sayınıza uygun teklifi hazırlayalım.</p>
<ul><li>{ik("tel")}<span>Telefon: <a href="{TELH}">{TEL}</a></span></li><li>{ik("posta")}<span>E-posta: {POSTA}</span></li><li>{ik("saat")}<span>Çalışma saatleri: <b>{d("calismaSaatleri")}</b></span></li></ul></div>{form(sec)}</div></div></section>"""
def bant(baslik,yazi,gorsel,yol='',ek=''):
    return f"""<section class="bant">{foto(gorsel,"Emirbey Turizm logolu araçlar","(max-width:900px) 100vw, 64vw",lazy=False)}<div class="kap"><nav aria-label="Sayfa yolu"><a href="index.html">Ana Sayfa</a>{yol} <span aria-hidden="true">/</span> <span aria-current="page">{baslik}</span></nav><h1>{baslik}</h1><p{" class=slogan" if ek else ""}>{yazi}</p>{f"<p class=ek>{ek}</p>" if ek else ""}</div></section>"""
def sayfa(ad,baslik,acik,govde):
    ld=json.dumps({"@context":"https://schema.org","@type":"LocalBusiness","@id":SITE+"#firma","name":"Emirbey Turizm","url":SITE,"logo":SITE+"assets/img/ikon.png","image":SITE+"assets/img/paylasim.jpg","legalName":F["unvan"]["deger"],"foundingDate":"1993","telephone":"+905323642441","email":F["eposta"]["deger"],"address":{"@type":"PostalAddress","streetAddress":"Ömerağa Mah. Fethiye Cad. Öztalay İşhanı No: 40 K: 1/168","addressLocality":"İzmit","addressRegion":"Kocaeli","addressCountry":"TR"},"areaServed":["Kocaeli","İstanbul","Sakarya"],"openingHours":"Mo-Fr 09:00-17:00"},ensure_ascii=False)
    open(f'site/{ad}','w',encoding='utf-8',newline='\n').write(f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(baslik)}</title><meta name="description" content="{e(acik)}">
{"" if YAYIN else '<meta name="robots" content="noindex">'}
<meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(acik)}"><meta property="og:image" content="{SITE}assets/img/paylasim.jpg"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{"" if ad=="index.html" else ad}"><link rel="canonical" href="{SITE}{"" if ad=="index.html" else ad}"><meta property="og:locale" content="tr_TR">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="preload" href="assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/stil.css"><script type="application/ld+json">{ld}</script></head>
<body>{ust(ad)}<main id="icerik">{govde}</main>{alt()}<script src="assets/site.js" defer></script></body></html>""")
filo=V['filo'];r=V['rakamlar'];b=V['bizKimiz']
rakam='<dl class="rakam">'+''.join(f'<div><dd>{sayi(x["deger"])}{x.get("ek","")}</dd><dt>{x["etiket"]}</dt></div>' for x in r)+'</dl>'
K={'minibus':('okul','Küçük ekipler, okul güzergâhları ve transferler için pratik çözüm.',['Personel ve okul servisi','VIP ve havalimanı transferi','Küçük tur grupları']),
'midibus':('midibus','Bir minibüse sığmayan, otobüsü doldurmayan gruplar için dengeli seçenek.',['Orta ölçekli vardiyalar','Kongre ve seminer grupları','Günübirlik turlar']),
'otobus':('otobus','Kalabalık vardiyalar, kongreler ve uzun yol turları için yüksek kapasite.',['Kalabalık vardiyalar','Kongre ve toplu etkinlikler','Şehirlerarası turlar']),
'binek':('binek','Fiat Egea. Ofis, satış ve yönetim ekiplerinin günlük kullanımı için.',['Ofis ve satış ekipleri','Yönetici kullanımı','Kısa ya da uzun süreli kiralama']),
'ciftkabin':('ciftkabin','Ford Transit çift kabin kamyonet. Ekip kabinde, malzeme kasada.',['Şantiye ve saha ekipleri','Ekip ve malzeme bir arada','Kısa ya da uzun süreli kiralama'])}
ozellik=lambda x:(('Koltuk',x['koltuk']),('Filodaki adet',x['adet'])) if 'koltuk' in x else (('Model',x['model']),)
liste=lambda L:'<ul class="tikli">'+''.join(f'<li>{ik("tik")}{x}</li>' for x in L)+'</ul>'
kart=lambda h:f'<a class="kart" href="{h["slug"]}.html">{foto(h["gorsel"],altm(h),"(max-width:700px) 92vw, (max-width:1050px) 46vw, 410px")}<span class="kutu">{ik(h["ikon"])}</span><h3>{h["ad"]}</h3><p>{h["ozet"]}</p></a>'
Y=[y for y in V['yorumlar'] if not YAYIN or (y['yayinla'] and y['sahibi'])]
yorum='' if not Y else '<section class="bolum yorum-bolum"><div class="kap"><div class="orta"><h2>Müşterilerimiz ne diyor</h2></div><div class="yorumlar">'+''.join(f'<blockquote><p>{e(y["metin"])}</p><footer>{e(y["sahibi"]) or "İsim bekleniyor"}{"<small>"+e(y["unvan"])+"</small>" if y.get("unvan") else ""}</footer></blockquote>' for y in Y)+'</div></div></section>'
# --- Kayan otobüs: dört durağa uğrar (stil.css .sefer, site.js data-canli)
TEKER=''.join(f'<g transform="translate({x} 90)"><circle r="17" fill="#fff" stroke="#0b2341" stroke-width="3.5"/><g class="teker"><circle r="12.5" fill="#0b2341"/><circle r="6.5" fill="#fff"/><path d="M0-6.5V6.5M-6.5 0H6.5" stroke="#0b2341" stroke-width="2.2"/></g></g>' for x in (56,212))
OTOBUS=f'<svg viewBox="0 0 268 109" aria-hidden="true"><path d="M6 82V20Q6 6 20 6H238Q250 6 254 17L261 48Q262 52 262 57V82Q262 90 254 90H14Q6 90 6 82Z" fill="#fff" stroke="#0b2341" stroke-width="3.5" stroke-linejoin="round"/><path d="M6 79H262V82Q262 90 254 90H14Q6 90 6 82Z" fill="#d90916"/><g fill="#0b2341"><rect x="15" y="15" width="40" height="23" rx="4"/><rect x="59" y="15" width="40" height="23" rx="4"/><rect x="103" y="15" width="40" height="23" rx="4"/><rect x="147" y="15" width="40" height="23" rx="4"/><path d="M225 15H236Q244 15 246 22L252 47Q253 51 249 51H225Q221 51 221 47V19Q221 15 225 15Z"/></g><path d="M192 14V78M216 14V78M192 14H216" stroke="#0b2341" stroke-width="2" fill="none"/><rect x="196" y="18" width="16" height="33" rx="3" fill="#0b2341"/><path d="M250 58H261V67H254Q250 67 250 63Z" fill="#ffc83d"/><image href="assets/img/logo.webp" x="36" y="41.5" width="140" height="33.5"/>{TEKER}</svg>'
ADIM=[('Dinliyoruz','Kaç kişi, nereden nereye ve hangi saatte? İhtiyacınızı öğreniyoruz.'),('Güzergâhı çiziyoruz','Durakları ve saatleri adres listenize göre planlıyoruz.'),('Aracı seçiyoruz','Kişi sayınıza ve yolunuza uygun aracı belirliyoruz.'),('Yola çıkıyoruz','Onayınızın ardından servisiniz planlanan günde başlıyor.')]
sefer=f'<section class="bolum seferli"><div class="kap"><div class="orta"><h2>Servisiniz dört adımda hazır</h2><p>İlk görüşmeden ilk sefere kadar planı biz hazırlıyoruz.</p></div><div class="sefer"><span class="servis">{OTOBUS}</span><ol class="duraklar">'+''.join(f'<li><h3>{a}</h3><p>{t}</p></li>' for a,t in ADIM)+'</ol></div></div></section>'
# --- Ana sayfa
sek=''.join(f'<button type="button" role="tab" id="s-{x["gorsel"]}" aria-controls="p-{x["gorsel"]}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}><b>{x["tip"]}</b><span>{x["koltuk"]+" koltuk" if "koltuk" in x else x["model"]}</span></button>' for i,x in enumerate(filo))
pan=''.join(f'<div class="pano" role="tabpanel" id="p-{x["gorsel"]}" aria-labelledby="s-{x["gorsel"]}"{"" if i==0 else " hidden"}><div class="pano-gorsel">{arac(K[x["gorsel"]][0],"Emirbey Turizm logolu beyaz "+x["tip"].lower(),"(max-width:900px) 88vw, 620px")}</div><div><h3>{x["tip"]}</h3><p>{K[x["gorsel"]][1]}</p>{liste(K[x["gorsel"]][2])}<a class="dugme" href="filo.html#{x["gorsel"]}">Detaylı incele {ik("ok")}</a></div></div>' for i,x in enumerate(filo))
sayfa('index.html','Emirbey Turizm','1993’ten beri Kocaeli, İstanbul ve Sakarya’da personel ve okul servisi, kongre ulaşımı, turlar, VIP transfer ve filo kiralama. Teklif alın.',f"""
<section class="kahraman"><img class="arka" src="assets/img/afis-filo-1920.webp" srcset="assets/img/afis-filo-1200.webp 1200w, assets/img/afis-filo-1920.webp 1920w" sizes="(max-width:700px) 190vw, 100vw" width="1920" height="1708" alt="Boğaz kıyısında yan yana duran, Emirbey Turizm logolu beş beyaz minibüs" fetchpriority="high"><div class="kap"><h1>Güvenli ve kaliteli yolcu taşımacılığı</h1><div class="yan">{rakam}<div class="dugmeler"><a class="dugme" href="#teklif">Teklif al</a><a class="dugme beyaz" href="#hizmetler">Hizmetlerimiz</a></div></div></div></section>
<section class="bolum gri" id="hizmetler"><div class="kap"><div class="orta"><h2>Hizmetlerimiz</h2><p>Emirbey Turizm olarak Kocaeli, İstanbul ve Sakarya’da güvenli, konforlu ve zamanında ulaşım çözümleri sunuyoruz.</p></div><div class="kartlar">{''.join(map(kart,H))}</div></div></section>
<section class="bolum"><div class="kap"><div class="orta"><h2>Filomuz</h2><p>Yolcu taşımacılığı için minibüs, midibüs ve otobüs, işletmeniz için binek araç ve çift kabin kamyonet.</p></div><div class="vitrin">{pan}<div class="sekmeler" role="tablist" aria-label="Araç tipleri">{sek}</div></div></div></section>
<section class="bolum gri"><div class="kap ikili"><div class="koyu"><ul>{''.join(f'<li><span class="kutu">{ik(i)}</span><h3>{a}</h3><p>{t}</p></li>' for i,a,t in (("rota","Güzergâh planı","Duraklar, adres listenize göre belirlenir."),("saat","Saat planı","Vardiya, ders ve program saatleriniz esas alınır."),("otobus","Araç seçimi","Kişi sayısına uygun araç tipi önerilir."),("mesaj","Tek iletişim kanalı","Değişiklik ve taleplerinizi doğrudan iletirsiniz.")))}</ul></div>
<div class="metin"><h2>Planlı ve düzenli operasyon</h2><p>Her taşımanın arkasında bir plan vardır. Nereden nereye, kaç kişi ve hangi saatte sorularının cevabını sizden alır, güzergâhı ve aracı buna göre hazırlarız.</p><p>Vardiya değişikliği, yeni durak veya ek araç ihtiyacı gibi durumlarda planı sizinle birlikte güncelleriz.</p><div class="dugmeler"><a class="dugme" href="iletisim.html">İletişime geçin</a><a class="dugme cizgi" href="filo.html">Filomuz</a></div></div></div></section>
{sefer}
<section class="bolum gri"><div class="kap ikili"><div class="metin"><h2>Biz kimiz</h2><p>{b["metin"][0]}</p>{satir([("kalkan","Güven","Yolcularımızın beklentisi temiz ve güvenli bir araçtır."),("saat","Zamanında ulaşım","Güzergâhı ve kalkış saatini, yolcularınız vaktinde varsın diye baştan planlarız."),("ekip","Kuruma özel hizmet","Araç tipini ve güzergâhı ihtiyacınıza göre belirleriz.")])}<a class="dugme" href="hakkimizda.html">Hakkımızda {ik("ok")}</a></div>
<div class="kolaj">{foto("studyo-kirmizi","Emirbey Turizm logolu beyaz Travego otobüs","(max-width:900px) 90vw, 600px")}{foto("personel","Emirbey Turizm logolu personel servisi minibüsü","300px")}{foto("tur","Kapadokya’da Emirbey Turizm aracı","300px")}</div></div></section>{yorum}{cta()}""")
KIRA=[('binek','Binek araç (Fiat Egea)','Ofis, satış ve yönetim ekipleri için günlük kullanım.'),('ciftkabin','Çift kabin kamyonet (Ford Transit)','Şantiye ve saha ekipleri için: ekip kabinde, malzeme kasada.'),('okul','Minibüs','Ekip ve grup ulaşımı için 16+1 koltuk.')]
kira=f'<section class="bolum gri"><div class="kap"><div class="orta"><h2>Kiralık araçlarımız</h2><p>Midibüs ve otobüs için <a href="filo.html">filomuza</a> bakabilirsiniz.</p></div><div class="kartlar">'+''.join(f'<div class="kart sade">{foto(n,"Emirbey Turizm logolu beyaz "+t[0].lower()+t[1:],"(max-width:700px) 92vw, 410px")}<h3>{t}</h3><p>{m}</p></div>' for n,t,m in KIRA)+'</div></div></section>'
# --- Hizmet sayfaları
for h in H:
    yan=''.join(f'<li><a href="{x["slug"]}.html"{" aria-current=page" if x is h else ""}>{ik(x["ikon"])}{x["ad"]}</a></li>' for x in H)
    sayfa(h['slug']+'.html',f'{h["ad"]} | Emirbey Turizm',h['ozet']+' WhatsApp’tan hızlıca teklif alın.',bant(h['ad'],h['ozet'],h['gorsel'],' <span aria-hidden="true">/</span> <a href="index.html#hizmetler">Hizmetlerimiz</a>')+f"""
<section class="bolum"><div class="kap icerikli"><article class="metin"><h2>{h["baslik"]}</h2>{''.join(f"<p>{p}</p>" for p in h["metin"])}<p><b>Uygun araç:</b> <a href="filo.html">{h["arac_tip"]}</a></p>
<h2 class="ara">Teklif için gerekli bilgiler</h2>{satir([(i,a,t) for i,(a,t) in zip(("tik",)*3,h["liste"])])}</article>
<aside><nav class="yan-menu" aria-label="Hizmetler"><h2>Hizmetlerimiz</h2><ul>{yan}</ul></nav><div class="yan-tel"><h2>Hemen arayın</h2><p>Sorularınız için bize ulaşın.</p><a href="{TELH}">{ik("tel")}{TEL}</a></div></aside></div></section>{kira if h["id"]=="kiralama" else ""}{cta(h["id"])}""")
# --- Filo
kap=json.dumps([[x['tip'],int(x['koltuk'].split('+')[0]),x['gorsel']] for x in filo if 'koltuk' in x],ensure_ascii=False)
sayfa('filo.html','Filomuz: minibüs, midibüs, otobüs, binek ve çift kabin | Emirbey Turizm','Emirbey Turizm filosundaki minibüs, midibüs, otobüs, binek araç ve çift kabin kamyonetler. Kişi sayınızı seçin, size uygun aracı görün.',bant('Filomuz','Minibüs, midibüs, otobüs, binek araç ve çift kabin kamyonetlerden oluşan araç parkımız.','ana-filo')+f"""
<section class="bolum gri"><div class="kap"><div class="secici" data-kap="{e(kap)}"><div><h2>Size hangi araç uygun?</h2><label for="kac">Yolcu sayısını seçin</label><input type="range" id="kac" min="1" max="120" value="16"></div><div class="sonuc"><output for="kac">16</output><span>yolcu</span><p aria-live="polite"><a href="#minibus">1 minibüs yeterli</a></p></div></div></div></section>
<section class="bolum"><div class="kap filolar">{''.join(f'''<article class="filo" id="{x["gorsel"]}"><div class="pano-gorsel">{arac(K[x["gorsel"]][0],"Emirbey Turizm logolu beyaz "+x["tip"].lower(),"(max-width:900px) 88vw, 640px")}</div><div><h2>{x["tip"]}</h2><p>{K[x["gorsel"]][1]}</p><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in ozellik(x))}</dl>{liste(K[x["gorsel"]][2])}</div></article>''' for x in filo)}<p class="orta">Araçlarımızı kısa ya da uzun süreli kiralamak için <a href="filo-kiralama.html">filo kiralama</a> sayfamıza bakın.</p></div></section>{cta()}""")
# --- Hakkımızda
sayfa('hakkimizda.html','Hakkımızda | Emirbey Turizm',b['giris'],bant('Hakkımızda',b['slogan'],'ana-filo',ek=b['giris'])+f"""
<section class="bolum"><div class="kap ikili"><div class="metin"><h2>{b["baslik"]}</h2>{''.join(f"<p>{p}</p>" for p in b["metin"])}</div><div class="kolaj">{foto("studyo-kirmizi","Emirbey Turizm logolu beyaz Travego otobüs","(max-width:900px) 90vw, 600px")}{foto("personel","Personel servisi aracı","300px")}{foto("okul","Okul servisi aracı","300px")}</div></div></section>
<section class="bolum lacivert"><div class="kap">{rakam}</div></section>
<section class="bolum gri"><div class="kap"><div class="orta"><h2>Hizmetlerimiz</h2></div><div class="kartlar">{''.join(map(kart,H))}</div></div></section>{cta()}""")
# --- İletişim
sayfa('iletisim.html','İletişim ve teklif | Emirbey Turizm','Emirbey Turizm’den teklif alın: 0532 364 24 41. Formu doldurun, mesajınız WhatsApp’ta hazır açılsın.',bant('İletişim','Teklif, bilgi ve talepleriniz için bize ulaşın.','ana-filo')+f"""
<section class="bolum gri"><div class="kap ilet"><ul class="bilgi">{''.join(f'<li><span class="kutu">{ik(i)}</span><div><h2>{t}</h2><p>{v}</p></div></li>' for i,t,v in (("tel","Telefon ve WhatsApp",f'<a href="{TELH}">{TEL}</a>'),("posta","E-posta",POSTA),("pin","Adres",ADRES),("saat","Çalışma saatleri",d("calismaSaatleri")+"<br>Cumartesi ve pazar kapalı"),("rota","Hizmet bölgesi",d("bolge"))))}</ul>{form()}</div></section>""")
# --- Başvuru formları
for b_ in B:
    yan=''.join(f'<li><a href="{x["slug"]}.html"{" aria-current=page" if x is b_ else ""}>{ik(x["ikon"])}{x["ad"]}</a></li>' for x in B)
    sayfa(b_['slug']+'.html',f'{b_["ad"]} | Emirbey Turizm',b_['ozet'],bant(b_['ad'],b_['ozet'],b_['gorsel'])+f"""
<section class="bolum gri"><div class="kap icerikli">{basvuru(b_)}<aside><nav class="yan-menu" aria-label="Talep formları"><h2>Talep formları</h2><ul>{yan}</ul></nav><div class="yan-tel"><h2>Taşıma teklifi mi istiyorsunuz?</h2><p>Teklif formunu doldurun ya da arayın.</p><a href="{TELH}">{ik("tel")}{TEL}</a><a class="dugme beyaz" href="iletisim.html#teklif">Teklif formu</a></div></aside></div></section>""")
# --- Arama motorları
SAYFALAR=['','filo.html','hakkimizda.html','iletisim.html']+[x['slug']+'.html' for x in H+B]
open('site/sitemap.xml','w',encoding='utf-8',newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{x}</loc></url>\n' for x in SAYFALAR)+'</urlset>\n')
open('site/robots.txt','w',encoding='utf-8',newline='\n').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
print('tamam:',len(H)+len(B)+4,'sayfa','(yayın)' if YAYIN else '(taslak)')

# --- Dosya içeriği değişince adresi de değişsin (?v=), tarayıcı eski görseli göstermesin
import re,glob,hashlib,functools
@functools.lru_cache(None)
def surum(yol):return hashlib.md5(open('site/'+yol,'rb').read()).hexdigest()[:8]
for f in glob.glob('site/*.html'):
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'(assets/(?:img/[\w-]+\.\w+|stil\.css|site\.js))(?!\?)',lambda m:f'{m[1]}?v={surum(m[1])}',s)
    open(f,'w',encoding='utf-8',newline='\n').write(s)
