#!/usr/bin/env python3
"""Membangun halaman /kapling-sukabumi/index.html (landing SEO "kapling/kavling Kota Sukabumi").
CSS & tag Google Ads diambil dari kawasan/index.html supaya tampilan seragam.
Jalankan: python3 scripts/build_kapling.py
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://exresproperty.com'
URL = SITE + '/kapling-sukabumi/'
WA = 'https://wa.me/6285864376785?text=Halo%20Exres%20Property%2C%20saya%20ingin%20tanya%20kapling%20di%20Kota%20Sukabumi%20yang%20masih%20tersedia%20beserta%20harganya.'

src = open(os.path.join(ROOT, 'kawasan/index.html'), encoding='utf-8').read()
css = re.search(r'(<link rel="preconnect".*?</style>)', src, re.S).group(1)
ads = re.search(r'(<!-- Google Ads.*?</script>\s*<script>.*?</script>)', src, re.S).group(1)

TITLE = 'Kapling &amp; Kavling di Kota Sukabumi · SHM, Mulai Rp1,2 Jt/m² · EXRES PROPERTY'
DESC = ('Jual kapling (kavling) siap bangun di Kota Sukabumi: 10 kawasan di Cibeureum, Baros, '
        'Jayaraksa, Cikondang &amp; Gedongpanjang. Rp1,2–1,5 juta/m², sudah termasuk AJB, BPHTB '
        '&amp; balik nama SHM. Tanpa bank, cicilan sampai 12 bulan.')

KAWASAN = [
    ('pesona-limusnunggal.html', 'Pesona Limusnunggal', 'Limusnunggal, Cibeureum', '± 14,2 ha · proyek kavling aktif, Blok A–H'),
    ('jembatan-merah-indah.html', 'Jembatan Merah Indah', 'Limusnunggal, Cibeureum', '± 12,0 ha · kawasan awal EXRES'),
    ('garuda-baros.html', 'Perumahan Garuda 1 &amp; 2', 'Baros', '± 3,2 ha + ± 4,8 ha'),
    ('bumi-ciwaringin-damai.html', 'Bumi Ciwaringin Damai', 'Jayaraksa, Baros', '± 3,8 ha'),
    ('kapling-baros-pentas.html', 'Kapling Baros Pentas', 'Jl. Larasati, Baros', '± 1,0 ha'),
    ('proklamasi-residence.html', 'Proklamasi Residence', 'Jayaraksa, Baros', '± 9.400 m²'),
    ('bukit-baros.html', 'Bukit Baros', 'Jl. Baros, Jubleg, Baros', '± 6.200 m² (2 bidang)'),
    ('bumi-panyawangan.html', 'Perumahan Bumi Panyawangan', 'Gedongpanjang, Citamiang', '± 3.400 m²'),
    ('kavling-lio.html', 'Kavling Lio', 'Cikondang, Citamiang', '± 1.800 m²'),
]

FAQ = [
    ('Mana yang benar: kapling, kavling, atau kaveling?',
     'Ketiganya bermakna sama: sebidang tanah yang sudah dipetak dengan ukuran tertentu untuk bangunan atau tempat tinggal. '
     'Bentuk baku menurut KBBI adalah <i>kaveling</i>, sedangkan <i>kavling</i> dan <i>kapling</i> adalah ejaan yang paling sering dipakai '
     'dalam iklan dan percakapan sehari-hari. Di halaman ini kami memakai ketiganya supaya mudah ditemukan.'),
    ('Berapa harga kapling EXRES di Kota Sukabumi?',
     'Rp1,2–1,5 juta per m², tergantung kawasan dan posisi kavling. Harga ini sudah termasuk AJB, BPHTB, dan balik nama SHM atas nama pembeli. '
     'Contoh: kavling 100 m² sekitar Rp120–150 juta. Coba tanyakan kavling mana yang masih tersedia di kawasan pilihan Anda.'),
    ('Apakah bisa dicicil? Lewat bank atau tidak?',
     'Kami tidak bekerja sama dengan bank (tanpa KPR, tanpa BI checking). Pilihannya cash keras atau cash tempo dengan cicilan paling lama 12 bulan. '
     'Besaran uang muka dibicarakan saat survei lokasi.'),
    ('Apakah bisa sekaligus dibangunkan rumah?',
     'Bisa. Anda boleh membeli tanahnya dulu, lalu membangun rumah sesuai model dan budget. Biaya bangun mulai Rp3 juta/m² (Standar), '
     'Rp3,5 juta/m² (Menengah), sampai Rp4 juta/m² (Atas). Contoh: tanah 100 m² + rumah tipe 36 mulai sekitar Rp228 juta.'),
    ('Sertifikatnya apa?',
     'SHM (Sertifikat Hak Milik) dibalik nama atas nama pembeli. Biaya AJB, BPHTB, dan balik nama sudah termasuk dalam harga tanah.'),
    ('Di mana kantor EXRES dan bagaimana cara survei?',
     'Kantor kami di Jl. Baros, Kp. Baru, Kel. Baros, Kec. Baros, Kota Sukabumi 43165. Hubungi 0858-6437-6785 untuk menjadwalkan survei; '
     'tim kami mengantar Anda melihat kavling yang masih tersedia.'),
]

def strip(h):
    return re.sub(r'<[^>]+>', '', h)

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": URL, "url": URL, "name": strip(TITLE.replace('&amp;', '&')),
     "description": strip(DESC.replace('&amp;', '&')), "inLanguage": "id-ID",
     "about": {"@id": SITE + "/#perusahaan"}, "isPartOf": {"@id": SITE + "/#situs"}},
    {"@type": "RealEstateAgent", "@id": SITE + "/#perusahaan", "name": "PT Exres Jati Manggung (EXRES PROPERTY)",
     "url": SITE + "/", "telephone": "+62-858-6437-6785",
     "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "16:00"}],
     "address": {"@type": "PostalAddress", "streetAddress": "Jl. Baros, Kp. Baru, Kel. Baros, Kec. Baros",
                 "addressLocality": "Kota Sukabumi", "addressRegion": "Jawa Barat", "postalCode": "43165", "addressCountry": "ID"}},
    {"@type": "Offer", "name": "Kapling (kavling) siap bangun di Kota Sukabumi",
     "seller": {"@id": SITE + "/#perusahaan"}, "areaServed": {"@type": "City", "name": "Kota Sukabumi"},
     "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": 1200000, "maxPrice": 1500000,
                            "priceCurrency": "IDR", "unitText": "m²"}},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
        "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Beranda", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Kapling Kota Sukabumi", "item": URL}]},
]}

rows = ''.join(f'<tr><td><a href="../kawasan/{f}">{n}</a></td><td>{w}</td><td>{l}</td></tr>' for f, n, w, l in KAWASAN)
faq_html = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ)

html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title><meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}"><meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:title" content="Kapling &amp; Kavling di Kota Sukabumi · EXRES PROPERTY"><meta property="og:description" content="{DESC}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:image" content="{SITE}/assets/img/satelit-pesona-limusnunggal.jpg"><meta property="og:locale" content="id_ID"><meta property="og:site_name" content="EXRES PROPERTY">
<link rel="icon" href="../assets/img/favicon-64.png" type="image/png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png"><meta name="theme-color" content="#0B5D3B">
{css}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>{ads}
</head><body>
<header><div class="wrap top"><a class="brand" href="../"><img src="/assets/img/logo-exres.png" alt="EXRES PROPERTY · PT Exres Jati Manggung" width="83" height="64" class="logo-img"></a>
<nav><a href="../#simulasi">Simulasi Harga</a><a href="../kawasan/">Kawasan</a><a href="../#legalitas">Legalitas</a><a href="../blog/">Blog</a></nav>
<a class="btn" href="../#survei">Jadwalkan Survei</a></div></header>
<div class="hero"><div class="wrap"><span class="tag">KAPLING · KAVLING · KOTA SUKABUMI</span><h1>Kapling siap bangun di Kota Sukabumi, SHM atas nama Anda.</h1><p>EXRES PROPERTY (PT Exres Jati Manggung), pengembang kavling di Kota Sukabumi sejak 1998. 10 kawasan seluas sekitar 41 ha. Harga Rp1,2–1,5 juta/m², sudah termasuk AJB, BPHTB, dan balik nama SHM.</p></div></div>
<article>
<div class="fakta"><div><span>HARGA TANAH</span><b>Rp1,2–1,5 jt/m²</b></div><div><span>SERTIFIKAT</span><b>SHM a.n. pembeli</b></div><div><span>PEMBAYARAN</span><b>Cash / tempo ≤12 bln</b></div><div><span>BERDIRI</span><b>Sejak 1998</b></div></div>
<h2>Ringkasnya</h2>
<ul>
<li><b>Lokasi:</b> semua kawasan ada di Kota Sukabumi: Kec. Cibeureum, Baros, dan Citamiang.</li>
<li><b>Harga sudah termasuk</b> AJB, BPHTB, dan balik nama SHM. Tidak ada biaya surat tambahan.</li>
<li><b>Tanpa bank:</b> tanpa KPR, tanpa BI checking, tanpa bunga. Cash keras atau cash tempo sampai 12 bulan.</li>
<li><b>Beli tanah dulu</b>, bangun rumah kapan saja dengan model dan ukuran sesuai budget (mulai Rp3 juta/m²).</li>
</ul>
<h2>Kawasan kapling EXRES di Kota Sukabumi</h2>
<table><thead><tr><th>Kawasan</th><th>Wilayah</th><th>Luas kawasan</th></tr></thead><tbody>{rows}</tbody></table>
<p class="meta">Luas kawasan dari batas sketsa tim di citra satelit © Google 2026 (perkiraan ±10%). Kavling yang masih tersedia berbeda di tiap kawasan. Coba tanyakan yang paling dekat dengan tempat kerja atau sekolah anak Anda.</p>
<h2>Contoh hitungan</h2>
<table><thead><tr><th>Pilihan</th><th>Perkiraan harga</th></tr></thead><tbody>
<tr><td>Kavling 100 m² saja</td><td>Rp120–150 juta</td></tr>
<tr><td>Tanah 100 m² + rumah tipe 36 (spek Standar)</td><td>mulai Rp228 juta</td></tr>
</tbody></table>
<p>Hitung sendiri kombinasi luas tanah, tipe rumah, dan spek di <a href="../#simulasi">kalkulator simulasi harga</a>.</p>
<h2>Pertanyaan yang sering diajukan</h2>
{faq_html}
<div class="cta"><p>Mau tahu kapling mana yang masih tersedia dan harganya? Tanyakan langsung, kami kirim daftar harga lengkap lewat WhatsApp.</p><a class="btn cu" href="{WA}" target="_blank" rel="noopener">Tanya via WhatsApp</a></div>
</article>
<footer><div class="wrap">© 2026 PT Exres Jati Manggung · Jl. Baros, Kp. Baru, Kel. Baros, Kec. Baros, Kota Sukabumi 43165 · Telp 0858-6437-6785 · <a href="../">Beranda</a> · <a href="../kawasan/">Kawasan</a> · <a href="../blog/">Blog</a></div></footer>
</body></html>
'''
os.makedirs(os.path.join(ROOT, 'kapling-sukabumi'), exist_ok=True)
open(os.path.join(ROOT, 'kapling-sukabumi/index.html'), 'w', encoding='utf-8').write(html)
print('OK kapling-sukabumi/index.html', len(html))
