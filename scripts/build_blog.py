#!/usr/bin/env python3
"""Bangun halaman blog dari blog/_posts/*.json.
Jalankan dari root repo:  python3 scripts/build_blog.py
Setiap post JSON: slug, tag, title, description, date (YYYY-MM-DD), body_html (opsional: seo_title, updated, image).
Menghasilkan: blog/index.html, blog/<slug>/index.html, sitemap.xml (ikut memuat halaman kawasan/*.html).
"""
import json, glob, os, html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE='https://exresproperty.com'
WA='https://wa.me/6285864376785?text=Halo%20Exres%20Property%2C%20saya%20baca%20artikel%20di%20website%20dan%20ingin%20bertanya%20soal%20kavling.'
BULAN=['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
def tgl(d):
    y,m,dd=d.split('-'); return f'{int(dd)} {BULAN[int(m)-1]} {y}'
LOGO='<img src="/assets/img/logo-exres.png" alt="EXRES PROPERTY · PT Exres Jati Manggung" width="83" height="64" class="logo-img">'
CSS='''*{box-sizing:border-box}picture{display:contents}body{margin:0;font-family:'Montserrat',system-ui,sans-serif;color:#1F2A24;background:#F7F3E8}
a{color:#8E4F1E}a:hover{color:#6E3C15}
header{background:#fff;border-bottom:3px solid #B56A2D}.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
.top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;padding-top:14px;padding-bottom:14px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:#0B5D3B}.logo-img{display:block;height:64px;width:auto}.brand b{font-size:22px;letter-spacing:1px;display:block;line-height:1}.brand small{font-size:10px;letter-spacing:4px;font-weight:700}
nav a{color:#0B5D3B;text-decoration:none;font-weight:600;font-size:14px;margin-left:20px}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:10px 20px;border-radius:8px;background:#0B5D3B;color:#fff!important;text-decoration:none;font-weight:700}
.btn.cu{background:#B56A2D}
.hero{background:#0B5D3B;color:#fff;padding:56px 0 48px}.hero .tag{color:#D9B893;font-size:13px;font-weight:700;letter-spacing:3px}
.hero h1{margin:12px 0 10px;font-size:40px;line-height:1.15;font-weight:800}.hero p{margin:0;color:#E3EEE7;font-size:17px;line-height:1.6;max-width:720px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:22px;padding:48px 0}
.card{background:#fff;border-radius:14px;padding:26px;border-top:4px solid #B56A2D;text-decoration:none;color:#1F2A24;display:flex;flex-direction:column;gap:10px}
.card .k{font-size:12px;font-weight:700;letter-spacing:1px;color:#8E4F1E}.card h2{margin:0;font-size:20px;line-height:1.35;color:#073824}.card p{margin:0;font-size:14px;line-height:1.7;color:#3A463F}.card .more{margin-top:auto;font-weight:700;color:#8E4F1E}
article{background:#fff;border-radius:16px;padding:40px clamp(20px,5vw,56px);margin:40px auto;max-width:820px;line-height:1.8;font-size:17px}
article h2{color:#073824;font-size:24px;margin:34px 0 8px;line-height:1.3}article h3{color:#0B5D3B;font-size:19px;margin:24px 0 6px}
article ul,article ol{padding-left:22px}article li{margin:6px 0}
.note{background:#F7F3E8;border:1px solid #D9B893;border-radius:12px;padding:16px 20px;font-size:15px;line-height:1.7}
table{border-collapse:collapse;width:100%;font-size:15px;margin:12px 0}th,td{border-bottom:1px solid #E6E6E6;padding:10px 8px;text-align:left;vertical-align:top}th{color:#073824}
.cta{background:#0B5D3B;color:#fff;border-radius:14px;padding:26px;margin-top:36px;display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}.cta p{margin:0;font-size:16px;color:#E3EEE7;max-width:480px}
.meta{font-size:13px;color:#4A564F}
footer{background:#073824;color:#D3E3D9;padding:32px 0;font-size:14px;margin-top:40px}footer a{color:#D9B893}
@media(max-width:600px){.hero h1{font-size:30px}nav a{margin:0 14px 0 0}}'''
GTAG='''<!-- Google Ads: tag + konversi klik WhatsApp -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18462923846"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-18462923846');
document.addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href*="wa.me"],a[href*="api.whatsapp.com"]');if(a){gtag('event','conversion',{'send_to':'AW-18462923846/_MstCM7UhL8dEMa45-NE'});}},true);</script>
<!-- Meta Pixel Exres: PageView + Contact saat klik WhatsApp -->
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','2176095889946793');fbq('track','PageView');
document.addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href*="wa.me"],a[href*="api.whatsapp.com"]');if(a){fbq('track','Contact',{content_name:'WEB'});}},true);</script>
<!-- Konektor Tracking Code -->
<script>
!function(w,d,t,u,k,a,m){w['KonektorObject']=k;w[k]=w[k]||function(){
(w[k].q=w[k].q||[]).push(arguments)},w[k].l=1*new Date();a=d.createElement(t),
m=d.getElementsByTagName(t)[0];a.async=1;a.src=u;m.parentNode.insertBefore(a,m)
}(window,document,'script','https://cdn.konektor.id/tracker.min.js','konektor');
konektor('init', 'WS-0O56AH');
konektor('track', 'PageView');
</script>
<!-- End Konektor Tracking Code -->
'''

def abs_img(img):
    if not img: return f'{SITE}/assets/img/hero-rumah-gambar-kerja.jpg'
    if img.startswith('http'): return img
    return f'{SITE}/{img.lstrip("/")}'

def webp_for(src):
    if not src or not src.lower().endswith('.jpg'): return None
    rel = src.lstrip('/')
    wp_rel = os.path.splitext(rel)[0] + '.webp'
    if os.path.exists(os.path.join(ROOT, wp_rel)):
        return '/' + wp_rel if src.startswith('/') else wp_rel
    return None

def picture_tag(src, img_html):
    wp = webp_for(src)
    if wp:
        return f'<picture><source type="image/webp" srcset="{html.escape(wp)}">{img_html}</picture>'
    return img_html

def json_ld_script(obj):
    raw = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<script type="application/ld+json">{raw}</script>'

def make_title(title, seo_title=None):
    if seo_title:
        return seo_title
    t = f'{title} | Exres'
    if len(t) <= 60:
        return t
    return title[:51].rstrip(' :,-') + ' | Exres'

def page(title,desc,body,canon,depth='../',og_type='article',og_image=None,seo_title=None,ld_json=''):
    full_title = make_title(title, seo_title)
    og_img_url = abs_img(og_image)
    url = f'{SITE}/{canon}'
    return f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="{og_type}"><meta property="og:url" content="{url}"><meta property="og:image" content="{html.escape(og_img_url)}"><meta property="og:locale" content="id_ID"><meta property="og:site_name" content="EXRES PROPERTY"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{html.escape(og_img_url)}">
<link rel="icon" href="{depth}assets/img/favicon-64.png" type="image/png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png"><meta name="theme-color" content="#0B5D3B">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>{CSS}</style>{ld_json}{GTAG}</head><body>
<header><div class="wrap top"><a class="brand" href="{depth}">{LOGO}</a>
<nav><a href="{depth}#proyek">Proyek</a><a href="{depth}kawasan/">Kawasan</a><a href="{depth}#legalitas">Legalitas</a><a href="{depth}blog/">Blog</a><a href="{depth}#faq">FAQ</a></nav>
<a class="btn" href="{depth}#survei">Jadwalkan Survei</a></div></header>
{body}
<footer><div class="wrap">© 2026 PT Exres Jati Manggung · Jl. Baros, Kp. Baru, Kel. Baros, Kec. Baros, Kota Sukabumi · Telp 0858-6437-6785 · <a href="{depth}">Beranda</a> · <a href="{depth}kapling-sukabumi/">Kapling Sukabumi</a> · <a href="{depth}blog/">Blog</a><br><span style="font-size:12px">Artikel ini informasi umum, bukan nasihat hukum. Untuk kasus tertentu, konsultasikan dengan notaris/PPAT atau Kantor Pertanahan.</span></div></footer>
</body></html>'''

def cta():
    return f'<div class="cta"><p>Ingin melihat langsung dokumen dan kavlingnya? Kami temani survei ke lokasi di Kota Sukabumi.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn cu" href="../../#survei">Jadwalkan survei</a><a class="btn" style="border:2px solid #fff" href="{WA}" target="_blank" rel="noopener">Tanya via WhatsApp</a></div></div>'

def fig(p):
    if not p.get('image'): return ''
    img_el = f'<img src="{html.escape(p["image"])}" alt="{html.escape(p.get("image_alt",""))}" loading="lazy" style="width:100%;height:auto;max-height:420px;object-fit:cover;border-radius:12px;display:block">'
    pic = picture_tag(p['image'], img_el)
    credit = p.get('image_credit', '')
    src_link = p.get('image_source', '')
    if credit and src_link and 'pexels' in src_link.lower():
        cap = f'<figcaption style="font-size:12px;color:#4A564F;margin-top:6px">Foto: <a href="{html.escape(src_link)}" target="_blank" rel="noopener">{html.escape(credit)}</a> (gratis untuk dipakai)</figcaption>'
    elif credit:
        cap = f'<figcaption style="font-size:12px;color:#4A564F;margin-top:6px">Foto: {html.escape(credit)}</figcaption>'
    else:
        cap = ''
    return f'<figure style="margin:0 0 24px">{pic}{cap}</figure>'

def thumb(p):
    if not p.get('image'): return ''
    img_el = f'<img src="{html.escape(p["image"])}" alt="{html.escape(p.get("image_alt",""))}" loading="lazy" style="width:calc(100% + 52px);margin:-26px -26px 6px;height:180px;object-fit:cover;border-radius:10px 10px 0 0;display:block">'
    return picture_tag(p['image'], img_el)

def article_ld(p):
    url = f'{SITE}/blog/{p["slug"]}/'
    art = {
        "@type": "Article",
        "@id": f'{url}#article',
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "headline": p['title'],
        "description": p['description'],
        "image": abs_img(p.get('image')),
        "inLanguage": "id-ID",
        "datePublished": p['date'],
        "dateModified": p.get('updated', p['date']),
        "author": {"@type": "Organization", "name": "Tim EXRES PROPERTY", "url": f'{SITE}/'},
        "publisher": {
            "@type": "Organization",
            "name": "PT Exres Jati Manggung",
            "url": f'{SITE}/',
            "logo": {"@type": "ImageObject", "url": f'{SITE}/assets/img/logo-exres.png'}
        }
    }
    bc = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Beranda", "item": f'{SITE}/'},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f'{SITE}/blog/'},
            {"@type": "ListItem", "position": 3, "name": p['title'], "item": url}
        ]
    }
    return json_ld_script({"@context": "https://schema.org", "@graph": [art, bc]})

def main():
    posts=[json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(ROOT,'blog','_posts','*.json'))]
    posts.sort(key=lambda p:(p['date'],p['slug']),reverse=True)
    cards=''
    for p in posts:
        d=os.path.join(ROOT,'blog',p['slug']); os.makedirs(d,exist_ok=True)
        art=f'<div class="hero"><div class="wrap"><span class="tag">{html.escape(p["tag"])}</span><h1>{html.escape(p["title"])}</h1><p>{html.escape(p["description"])}</p></div></div><div class="wrap"><article><p class="meta"><a href="../">← Semua artikel</a> · Tim EXRES PROPERTY · {tgl(p["date"])}</p>{fig(p)}{p["body_html"]}{cta()}</article></div>'
        open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(
            page(p['title'],p['description'],art,f'blog/{p["slug"]}/','../../',
                 og_type='article',og_image=p.get('image'),seo_title=p.get('seo_title'),ld_json=article_ld(p))
        )
        cards+=f'<a class="card" href="{p["slug"]}/">{thumb(p)}<span class="k">{html.escape(p["tag"])} · {tgl(p["date"])}</span><h2>{html.escape(p["title"])}</h2><p>{html.escape(p["description"])}</p><span class="more">Baca artikel →</span></a>'
    idx=f'<div class="hero"><div class="wrap"><span class="tag">BLOG · EDUKASI PEMBELI</span><h1>Beli tanah dengan tenang.</h1><p>Panduan singkat seputar legalitas, jenis sertifikat, membangun rumah, dan kawasan Sukabumi, supaya Anda yakin sebelum memutuskan.</p></div></div><div class="wrap"><div class="grid">{cards}</div></div>'
    idx_bc = json_ld_script({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Beranda", "item": f'{SITE}/'},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f'{SITE}/blog/'}
        ]
    })
    open(os.path.join(ROOT,'blog','index.html'),'w',encoding='utf-8').write(
        page('Blog & edukasi pembeli kavling','Panduan legalitas kavling, sertifikat tanah, membangun rumah, dan info kawasan dari PT Exres Jati Manggung, Kota Sukabumi.',idx,'blog/',
             og_type='website',og_image='/assets/img/hero-rumah-gambar-kerja.jpg',seo_title='Blog & Edukasi Pembeli Kavling | Exres',ld_json=idx_bc)
    )
    last=posts[0]['date'] if posts else '2026-11-24'
    urls=[('',last),('kapling-sukabumi/',last),('blog/',last)]+[(f'blog/{p["slug"]}/',p['date']) for p in posts]
    kdir=os.path.join(ROOT,'kawasan')
    if os.path.isdir(kdir):
        urls+=[('kawasan/'+('' if f=='index.html' else f),last) for f in sorted(os.listdir(kdir)) if f.endswith('.html') and 'http-equiv="refresh"' not in open(os.path.join(kdir,f),encoding='utf-8').read()]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u,d in urls)+'</urlset>\n'
    open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf-8').write(sm)
    print(f'{len(posts)} artikel dibangun')
if __name__=='__main__': main()
