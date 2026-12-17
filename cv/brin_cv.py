import base64, html, os, datetime
E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
MONTHS = ['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
_now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
PRINT_DATE = f'{_now.day} {MONTHS[_now.month-1]} {_now.year}'
src = open(os.path.join(HERE, 'build_cv.py'), encoding='utf-8').read()
head = src[:src.index('# ---------- Formal CV ----------')]
ns = {'__file__': os.path.join(HERE, 'build_cv.py')}
exec(head, ns)
PUBS, PROJECTS, PATENTS, BOOKS, REVIEW = ns['PUBS'], ns['PROJECTS'], ns['PATENTS'], ns['BOOKS'], ns['REVIEW']
ORAL, CERT, SCIMAGO, DOI_LINKS, IDS_URL = ns['ORAL'], ns['CERT'], ns['SCIMAGO'], ns['DOI_LINKS'], ns['IDS_URL']
sig = base64.b64encode(open(os.path.join(HERE, 'brin', 'tte_logo.jpeg'), 'rb').read()).decode()

FUND = [("2019","LPDP","1.600"),("2019","DIPA KLHK","75"),("2019","DIPA BLI 2019","550"),("2020","DIPA KLHK","350"),
        ("2021","DIPA KLHK","50"),("2022; 2023","Kemendikbudristek","50; 50"),("2023","ORHL","40"),("2024–2026","BRIN","85"),
        ("2024–2026","LPDP","196"),("2024–2027","LPDP","105"),("2026","LPDP","3.000"),("2025","LPDP","1.506"),
        ("2026","Kemendikti Sains dan Teknologi","420")]
VENUE = ["Bogor, 19 Agustus 2019","Tangerang, 24 Oktober 2019","Semarang, 8 Juli 2019","Bogor, 28 Agustus 2019",
         "Bogor, 28 Agustus 2019","Bogor, 1 September 2020","Bogor, 1 September 2020","Banjarbaru, 6 Agustus 2020",
         "Bogor, 7 September 2021","Bogor, 24 November 2022","Bogor, 24 November 2022","Bogor, Agustus 2022",
         "Bogor, Agustus 2022","Beijing, 9 Juli 2025 (daring)"]
assert len(FUND)==len(PROJECTS)==13 and len(VENUE)==len(ORAL)==14

def doi(t):
    d = DOI_LINKS.get(t)
    return f' <a href="{d}">DOI</a>' if d else ''

def tbl(headers, rows, widths):
    th = ''.join(f'<th style="width:{w}">{E(h)}</th>' for h, w in zip(headers, widths))
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'

ident = [
 ("Nama", "Dr. Nur Adi Saputra, S.Hut., M.Sc."),
 ("ORCID ID", f'<a href="{IDS_URL["ORCID"]}">0000-0003-1186-8529</a>'),
 ("Scopus ID", f'<a href="{IDS_URL["Scopus Author ID"]}">57215010539</a>'),
 ("Jenis Kelamin", "Pria"),
 ("NIP", "19800124 200912 1 002"),
 ("Kelahiran", "Kuningan, 24 Januari 1980"),
 ("E-mail", f'{E("nadisaputra@gmail.com")}; {E("nura033@brin.go.id")}'),
 ("No. Kontak", "0813 7337 0909"),
 ("Institusi", "Pusat Riset Biomassa dan Bioproduk, BRIN"),
 ("Alamat Kantor", "Gedung Pusdiklat (124), KST B.J. Habibie, Jl. Raya Puspiptek 60, Setu, Tangerang Selatan, Banten, 15314"),
]
ident_html = '<table class="kv">' + ''.join(f'<tr><td class="k">{E(a)}</td><td>:</td><td>{b if "<a" in b else E(b)}</td></tr>' for a, b in ident) + '</table>'

edu = [("D3","Konservasi Sumberdaya Hutan","Institut Pertanian Bogor","2003"),
       ("S1","Manajemen Hutan","Universitas Winaya Mukti","2004"),
       ("S2","Forest Resources and Ecological Restoration","Yeungnam University","2016"),
       ("S3","Teknologi Hasil Hutan","Institut Pertanian Bogor","2024")]
edu_html = tbl(["Pendidikan","Bidang","Universitas","Tahun Lulus"], [[E(a),E(b),E(c),E(d)] for a,b,c,d in edu], ["14%","40%","32%","14%"])

res_rows = []
for i,((t,f),(y,src_,amt)) in enumerate(zip(PROJECTS, FUND), 1):
    res_rows.append([str(i), E(y), E(t), E(src_), E(amt)])
res_html = tbl(["No","Tahun","Judul Penelitian","Sumber Dana","Dana (juta Rp)"], res_rows, ["5%","11%","54%","20%","10%"])

pub_rows = []
for i,(y,t,j) in enumerate(PUBS, 1):
    pub_rows.append([str(i), E(y), f'{E(t)}. <em>{E(j)}</em>.{doi(t)}'])
pub_html = tbl(["No","Tahun","Judul Artikel Ilmiah dan Nama Jurnal"], pub_rows, ["5%","10%","85%"])

oral_rows = []
for i,((t,e,y),v) in enumerate(zip(ORAL, VENUE), 1):
    oral_rows.append([str(i), f'{E(e)}', E(t), E(v)])
oral_html = tbl(["No","Nama Temu Ilmiah / Seminar","Judul Presentasi","Waktu dan Tempat"], oral_rows, ["5%","35%","40%","20%"])

book_rows = []
bookinfo = [("1–79","IPB Press","ISBN: 978-602-440-000-0"),("223–241","IPB Press","ISBN: 978-602-440-993-7")]
for i,((t,d),(hal,pen,isbn)) in enumerate(zip(BOOKS,bookinfo), 1):
    book_rows.append([str(i), E(t), E(d), E(hal), E(pen), E(isbn)])
book_html = tbl(["No","Judul Buku","Keterangan","Hal","Penerbit","ISBN"], book_rows, ["5%","30%","25%","9%","12%","19%"])

hki_rows = []
for i,(t,idn,y) in enumerate(PATENTS, 1):
    hki_rows.append([str(i), E(t), E(y), E(idn)])
hki_html = tbl(["No","Judul / Tema HKI","Tahun","Nomor P/ID"], hki_rows, ["5%","63%","10%","22%"])

rev_rows = []
quart = {"Fuel":"Q1","Materials Today Communications":"Q1","Chemical Papers":"Q2","SAINS TANAH Journal of Soil Science and Agroclimatology":"Q2"}
for i,(j,q,d) in enumerate(REVIEW, 1):
    rev_rows.append([str(i), f'<a href="{CERT[j]}">{E(j)}</a>', E(quart.get(j,q)), E(d), f'<a href="{SCIMAGO[j]}">SCImagoJR</a>'])
rev_html = tbl(["No","Jurnal","Kuartil","Keterangan","Sumber"], rev_rows, ["5%","45%","10%","30%","10%"])

css = """
@page { size: A4; margin: 14mm 15mm 14mm 15mm; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9pt; color:#000; line-height:1.35; margin:0; }
h1 { font-size: 13pt; text-align:center; margin: 0 0 8px; letter-spacing:.5px; }
h2 { font-size: 10pt; margin: 14px 0 5px; }
table { width:100%; border-collapse:collapse; margin-bottom:4px; }
th, td { border:0.6px solid #555; padding:3px 5px; vertical-align:top; text-align:left; font-size:8.5pt; }
th { background:#e9eef0; font-weight:bold; }
table.kv { border-collapse:collapse; }
table.kv td { border:0; padding:2px 4px; font-size:9pt; }
table.kv td.k { width:24%; }
a { color:#1d5fd1; }
tr { break-inside:avoid; }
thead { display:table-header-group; }
.sig { margin-top:18px; width:100%; }
.sig td { border:0; font-size:9pt; }
.stmt { font-size:8.5pt; margin:8px 0 10px; }
"""
doc = f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Daftar Riwayat Hidup - Nur Adi Saputra</title><style>{css}</style></head><body>
<h1>Daftar Riwayat Hidup</h1>
<h2>A. Identitas Diri</h2>
{ident_html}
<h2>B. Riwayat Pendidikan</h2>
{edu_html}
<h2>C. Pengalaman Penelitian (bukan skripsi, tesis, dan disertasi)</h2>
{res_html}
<h2>D. Publikasi Artikel Jurnal ({len(PUBS)})</h2>
{pub_html}
<h2>E. Pemakalah Seminar Ilmiah (Oral Presentation) ({len(ORAL)})</h2>
{oral_html}
<h2>F. Karya Buku</h2>
{book_html}
<h2>G. Perolehan HKI ({len(PATENTS)})</h2>
{hki_html}
<h2>H. Reviewer Jurnal</h2>
{rev_html}
<p class="stmt">Semua data yang saya isikan dan tercantum dalam biodata ini adalah benar dan dapat dipertanggungjawabkan secara hukum. Apabila di kemudian hari ternyata dijumpai ketidaksesuaian dengan kenyataan, saya sanggup menerima sanksi.<br>Demikian biodata ini saya buat dengan sebenarnya.</p>
<table class="sig"><tr><td style="width:55%"></td><td>Tangerang Selatan, {PRINT_DATE}<br><img src="data:image/jpeg;base64,{sig}" style="height:44px;margin:4px 0 2px"><br><b>Dr. Nur Adi Saputra, S.Hut., M.Sc.</b><br>NIP. 198001242009121002</td></tr></table>
</body></html>"""
open(os.path.join(HERE, 'build', 'brin.html'), 'w', encoding='utf-8').write(doc)
print('html written', len(doc))
