import html, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
E = html.escape
NAME = "Dr. Nur Adi Saputra, S.Hut., M.Sc."
DISPLAY = "Dr. Nur Adi Saputra, S.Hut., M.Sc."
TITLE = "Researcher, National Research and Innovation Agency (BRIN), Indonesia"
EMAIL = "nadisaputra@gmail.com"
INTEREST = [
    ("Carbon and Porous Materials", "Activated carbon, pore structure, surface engineering, adsorption, and structure-property relationships."),
    ("Energy Storage", "Supercapacitor electrodes, battery materials, electrochemistry, and energy storage devices."),
    ("Nanomaterials", "Synthesis, modification, characterization, and applications of nanomaterials for functional technologies."),
    ("Materials Engineering and Characterization", "Process development, performance analysis, materials characterization, and parameter optimization."),
]
EDU = [
    ("Doctorate (Dr.)", "IPB University"),
    ("M.Sc.", "Yeungnam University"),
    ("S.Hut. (Forestry)", "Winaya Mukti University"),
    ("Diploma", "IPB University"),
]
IDS = [
    ("Scopus Author ID", "57215010539"),
    ("ORCID", "0000-0003-1186-8529"),
    ("Google Scholar", "Dr. Nur Adi Saputra"),
    ("ResearchGate", "Nur Adi Saputra"),
    ("SciProfiles", "Adii"),
]
IDS_URL = {
    "Scopus Author ID": "https://www.scopus.com/authid/detail.uri?authorId=57215010539",
    "ORCID": "https://orcid.org/0000-0003-1186-8529",
    "Google Scholar": "https://scholar.google.com/citations?user=riwFMtcAAAAJ&hl=id",
    "ResearchGate": "https://www.researchgate.net/profile/Nur-Saputra-2",
    "SciProfiles": "https://sciprofiles.com/profile/Adii",
}
def id_link(a, b):
    return f'<a href="{IDS_URL[a]}">{E(b)}</a>'
DOI_LINKS = {
    "Sustainable porous graphitic carbon from male oil palm flower biomass via catalytic graphitization for electrode supercapacitor": "https://doi.org/10.1016/j.nxmate.2026.103558",
    "Eggshell-Derived Nano-Calcium Reinforced Hydroxyapatite as a Sustainable Matrix for Slow-Release Urea Fertilizers": "https://dx.doi.org/10.30919/faf2345",
    "Hierarchical porous heteroatom-doped carbon from oil palm trunk via dual activation for supercapacitors": "https://doi.org/10.1016/j.nxener.2026.101209",
    "Nanoarchitectonics and electrochemical behavior of biomass-based activated carbon and commercial lignocellulosic material": "https://doi.org/10.1016/j.crcon.2026.100494",
    "A Review on One-Pot Multicomponent Organic Reactions Using Carbon Quantum Dots as Versatile Heterogeneous Catalyst": "https://doi.org/10.1007/s11244-025-02095-y",
    "A review on functionalized carbon nanotubes as a heterogeneous catalyst for the synthesis of one-pot multicomponent reactions": "https://doi.org/10.1016/j.jorganchem.2025.123767",
    "Superheated steam-assisted nanoarchitectonics of red calliandra-delivered activated carbon for supercapacitor application": "https://doi.org/10.1016/j.jics.2025.101894",
    "Synthesis and characterization of bamboo stem porous activated carbon/chitosan/zinc oxide (BSPAC/CS/ZnO) ternary nanocomposite for enhancement of biological activities": "https://doi.org/10.1016/j.ijbiomac.2025.141041",
    "Preparation and application of a novel supercapacitor from chemically activated red calliandra": "https://doi.org/10.1016/j.matchemphys.2024.130104",
    "The X-band microwave absorption characteristics of porous activated carbon from natural resources": "https://doi.org/10.37763/wr.1336-4561/69.3.456468",
    "The mesoporous biosilica catalyst from Andong bamboo leaf for direct-pyrolysis reaction": "https://doi.org/10.31788/RJC.2023.1618126",
    "Initial ignition time and calorific value enhancement of briquette with added pine resin": "https://doi.org/10.5658/WOOD.2023.51.3.207",
    "Preparation and application of a novel adsorbent from red calliandra hydrochar for pollutant remediation": "https://doi.org/10.1016/j.sajce.2023.08.014",
    "The effect of pyrolysis temperature stratification on the chemical compounds of wood vinegar production from hardwood, softwood, and bamboo": "https://doi.org/10.31788/RJC.2023.1558146",
    "A novel mesoporous activated carbon derived from calliandra calothyrsus via physical activation: saturation and superheated": "https://doi.org/10.3390/en15186675",
    "Quality evaluation of coconut shell activated carbon and its application as a precursor for citronellal-scented aromatic briquette": "https://doi.org/10.31788/RJC.2022.1536799",
    "Quality of microporous activated charcoal from coconut shell waste in industrial scale": "https://doi.org/10.14233/ajchem.2022.23454",
}
PUBS = [
    ("2026", "Sustainable porous graphitic carbon from male oil palm flower biomass via catalytic graphitization for electrode supercapacitor", "Next Materials"),
    ("2026", "Eggshell-Derived Nano-Calcium Reinforced Hydroxyapatite as a Sustainable Matrix for Slow-Release Urea Fertilizers", "ES Food and Agroforestry"),
    ("2026", "Hierarchical porous heteroatom-doped carbon from oil palm trunk via dual activation for supercapacitors", "Next Energy"),
    ("2026", "Nanoarchitectonics and electrochemical behavior of biomass-based activated carbon and commercial lignocellulosic material", "Carbon Resources Conversion"),
    ("2025", "A Review on One-Pot Multicomponent Organic Reactions Using Carbon Quantum Dots as Versatile Heterogeneous Catalyst", "Topics in Catalysis"),
    ("2025", "A review on functionalized carbon nanotubes as a heterogeneous catalyst for the synthesis of one-pot multicomponent reactions", "Journal of Organometallic Chemistry"),
    ("2025", "Superheated steam-assisted nanoarchitectonics of red calliandra-delivered activated carbon for supercapacitor application", "Journal of the Indian Chemical Society"),
    ("2025", "Synthesis and characterization of bamboo stem porous activated carbon/chitosan/zinc oxide (BSPAC/CS/ZnO) ternary nanocomposite for enhancement of biological activities", "International Journal of Biological Macromolecules"),
    ("2024", "Preparation and application of a novel supercapacitor from chemically activated red calliandra", "Materials Chemistry and Physics"),
    ("2024", "The X-band microwave absorption characteristics of porous activated carbon from natural resources", "Wood Research"),
    ("2023", "The mesoporous biosilica catalyst from Andong bamboo leaf for direct-pyrolysis reaction", "Rasayan Journal of Chemistry"),
    ("2023", "Initial ignition time and calorific value enhancement of briquette with added pine resin", "Journal of the Korean Wood Science and Technology"),
    ("2023", "Preparation and application of a novel adsorbent from red calliandra hydrochar for pollutant remediation", "South African Journal of Chemical Engineering"),
    ("2023", "The effect of pyrolysis temperature stratification on the chemical compounds of wood vinegar production from hardwood, softwood, and bamboo", "Rasayan Journal of Chemistry"),
    ("2022", "A novel mesoporous activated carbon derived from calliandra calothyrsus via physical activation: saturation and superheated", "Energies"),
    ("2022", "Quality evaluation of coconut shell activated carbon and its application as a precursor for citronellal-scented aromatic briquette", "Rasayan Journal of Chemistry"),
    ("2022", "Quality of microporous activated charcoal from coconut shell waste in industrial scale", "Asian Journal of Chemistry"),
]
PROJECTS = [
    ("Activated Carbon Manufacturing Using a Superheating Reactor and Product Commercialization", "FUNDING SOURCE: Indonesia Endowment Fund for Education (LPDP)"),
    ("Utilization of Post-Harvest Forest Products for Energy, Food, and Alternative Medicines from Forest Resources", "FUNDING SOURCE: State Budget (DIPA), Ministry of Environment and Forestry (MoEF)"),
    ("Application of Integrated Charcoal and Bamboo Technologies to Support Smart Tourism in the Lake Toba Area", "FUNDING SOURCE: 2019 State Budget (DIPA), Forestry Research, Development and Innovation Agency"),
    ("Implementation of Integrated Charcoal Science and Technology in the Development of Community-Based Peat Cultivation Systems", "FUNDING SOURCE: State Budget (DIPA), Ministry of Environment and Forestry (MoEF)"),
    ("Synthesis of Porous Activated Carbon from Green Precursors to Improve Supercapacitor Electrode Performance", "FUNDING SOURCE: State Budget (DIPA), Ministry of Environment and Forestry (MoEF)"),
    ("Structural Study and Utilization of Activated Carbon as an Electrode Material for Microgrid System Development", "FUNDING SOURCE: Ministry of Education, Culture, Research, and Technology (MoECRT)"),
    ("Effect of Activated Carbon Pore Structure (Red Calliandra, Coconut Shell, and Bamboo) on Supercapacitor Electrode Capacitance", "FUNDING SOURCE: ORHL"),
    ("RIIM Biology: Immobilization of Phytase Enzyme on Functionalized Activated Carbon for Hydrolysis of Phytate Phosphate Groups", "FUNDING SOURCE: National Research and Innovation Agency (BRIN)"),
    ("RIIM Competition: Smoke-Liquid- and Heteroatom-Modified Biochar Aerogel as a Growing Medium for Land Reclamation and Environmental Remediation", "FUNDING SOURCE: Indonesia Endowment Fund for Education (LPDP)"),
    ("Formulation of an Environmentally Friendly Soil Amendment Based on Oil Palm Solid Waste Biochar and Indigenous Low-Molecular-Weight Organic Acids from Pine Leaves (Pinus merkusii Jungh. & de Vriese)", "FUNDING SOURCE: Indonesia Endowment Fund for Education (LPDP)"),
    ("Synergistic Valorization of Waste Coconut Shell via Catalytic Pyrolysis: Co-Production of Biofuels and High-Performance Activated Carbon for Energy Storage (COCOPPYRO)", "FUNDING SOURCE: Indonesia Endowment Fund for Education (LPDP)"),
    ("Biomass-Based Carbon Materials for Energy Conversion and Storage — Research Collaboration Center", "FUNDING SOURCE: Indonesia Endowment Fund for Education (LPDP)"),
    ("Development of Biomass-Based Supercapacitors as a Green Energy Storage Technology", "FUNDING SOURCE: Ministry of Science and Technology"),
]
ORAL = [
    ("Effect of Citronella Oil Against the Bacteria Strains: Escherichia coli ATCC 10536, Staphylococcus aureus ATCC 6538, and Salmonella typhimurium ATCC 14028", "International Conference of Biomass and Bioenergy", "2019"),
    ("Forest Management Prospects Through Development of Non-Timber Forest Products", "The 7th Symposium of JAPAN–ASEAN Science and Technology Innovation Platform", "2019"),
    ("Strategy and Policy in Preventing Environmental Pollution and Degradation", "Innovation of Environmentally Friendly Agricultural Technology", "2019"),
    ("A Review Paper: The Potential of Biochar as a Bioconditioner and Carbon Offset", "INAFOR EXPO 2019", "2019"),
    ("Chemical Composition of Cymbopogon nardus Essential Oil", "INAFOR EXPO 2019", "2019"),
    ("Preparation and Characterization of Gigantochloa robusta Activated Carbon to Reduce COD Levels of Pharmaceutical Waste", "International Conference on Forest Products (ICFP) 2020", "2020"),
    ("Fiber Dimensions and Anatomy of Acacia mangium Wood from Two Mother Trees", "International Conference on Forest Products (ICFP) 2020", "2020"),
    ("Synthesis and Properties of Porous Materials for Sustainable Resource-Based Biosensors", "1st International Conference on Science and Technology for Sustainable Industry", "2020"),
    ("Identification of Organic Chemical Compounds in Macaranga hypoleuca Using Py-GC/MS", "The 6th International Conference of Indonesian Forestry Researchers", "2021"),
    ("Effect of Activation Parameters on the Adsorption Properties of Activated Carbon Prepared from Teak Waste", "The 2nd International Conference on Lignocellulose", "2022"),
    ("Properties of Nickel-Impregnated Activated Carbon from Mixed Wood Waste and Its Application in the Hydrocracking of Bintaro Seed Oil", "The 2nd International Conference on Lignocellulose", "2022"),
    ("Preparation, Characterization, and Iodine Adsorption Behavior of Activated Charcoal via Physical Activation", "The 14th Symposium of the Indonesian Wood Researchers Society (IWoRS 2022)", "2022"),
    ("Pore Creation in Activated Carbon Derived from Red Calliandra Using a Superheated-Vapor Agent", "The 14th Symposium of the Indonesian Wood Researchers Society (IWoRS 2022)", "2022"),
    ("Producing Commercial Lignocellulose-Derived Carbonaceous Material by Superheated Physical Activation as a Promising Supercapacitor Electrode", "The 2nd International Conference on Materials Science and Device Engineering (ICMSDE), Keynote Speaker", "2025"),
]
SCIMAGO = {
    "Fuel": "https://www.scimagojr.com/journalsearch.php?q=16313&tip=sid",
    "Materials Today Communications": "https://www.scimagojr.com/journalsearch.php?clean=0&q=21100369777&tip=sid",
    "Chemical Papers": "https://www.scimagojr.com/journalsearch.php?clean=0&q=21101016524&tip=sid",
    "SAINS TANAH Journal of Soil Science and Agroclimatology": "https://www.scimagojr.com/journalsearch.php?q=22804&tip=sid",
}
ONGOING = (
    "Metadata extraction (SIKAMPRET): Integrated Research Publication Metadata Curation System. "
    "A workflow dashboard for managing PDF records and extracting metadata. "
    "Status as of 27 November 2026: 8,242 PDF records; 4,037 processed through row; 7,560 cleared (91.7%); "
    "530 duplicates (6.4%); 145 moved (43 books, 6 theses, 11 references); 85 deleted."
)
EMAIL2 = "nura033@brin.go.id"
PATENTS = [
    ("Process for Producing Charcoal Briquettes from Coconut Shell Charcoal", "IDS000011797", "2025"),
    ("Process for Producing Charcoal Briquettes from a Combination of Coconut Shell Charcoal and Pine Resin", "IDS000011341", "2025"),
    ("Process for Producing Bamboo Charcoal", "IDS000005887", "2023"),
    ("Process for Producing Activated Charcoal Pellets", "IDS000005886", "2023"),
    ("Process for Producing Activated Carbon", "IDS000005804", "2023"),
    ("Process for Producing Activated Charcoal Capsules", "S00202002852", ""),
    ("Process and Product of Mesoporous Biosilica from Bamboo Leaves as a Silica Catalyst in the Pyrolysis of α-Cellulose", "P00202211620", ""),
    ("Process and Product of Nickel-Biochar-Based Activated Carbon as an Application in the Hydrocracking of Bintaro Seed Oil", "P00202303493", ""),
    ("Method and Equipment for Producing Activated Carbon Using Hot Steam", "P00202309687", ""),
    ("Activated Carbon from Pure Biomass Extract and Its Application as a Supercapacitor Electrode Material", "P00202309708", ""),
    ("Activated Carbon Reactor with a Drying Furnace and Activated Carbon Production Method", "P00202105176", ""),
    ("Lithium-Ion Battery with Cell-Type Configuration Using Nitrogen-Doped Carbon-Based Anode from Empty Oil Palm Fruit Bunches", "S00202407239", ""),
    ("Method for Increasing the Adsorption Capacity of Activated Carbon and Its Application in Supercapacitors", "P00202510374", ""),
    ("Method for Producing Micro-Waveguide Absorbing Materials from Activated Carbon (Terminalia catappa) Bark", "S00202604983", ""),
    ("Hybrid Solar Energy-Based Lignocellulose Material Processing and Drying Control System and Method", "S00202605042", ""),
    ("Fluidized-Bed Biomass Drying System Using Direct Hot-Air Circulation", "S00202605043", ""),
    ("Functionalization Method for Pyrolysis Charcoal Using Liquid Smoke as an Antiseptic and Disinfectant Agent", "S00202605253", ""),
]
CERT_BASE = "https://nuradisaputra.github.io/assets/certificates/"
CERT = {
    "Fuel": CERT_BASE + "fuel-review-certificate.pdf",
    "Materials Today Communications": CERT_BASE + "materials-today-communications-review-certificate.pdf",
    "Chemical Papers": CERT_BASE + "chemical-papers-review-certificate.pdf",
    "SAINS TANAH Journal of Soil Science and Agroclimatology": CERT_BASE + "sains-tanah-review-certificate.pdf",
}
REVIEW = [
    ("Fuel", "Q1 2025", "1 review, December 2026"),
    ("Materials Today Communications", "Q1 2026", "1 review, November 2026"),
    ("Chemical Papers", "Q2 2026", "1 manuscript, 11 May 2026"),
    ("SAINS TANAH Journal of Soil Science and Agroclimatology", "Q2 2025", "Reviewer contribution, 20 February 2025"),
]
BOOKS = [
    ("Integrated Charcoal Technology", "IPB Press, 2019, pp. 1-79"),
    ("Integrated Charcoal Technology: An Integrated Solution to Increase Land Productivity and Crops (book chapter)", "Edited volume, Development of Indonesia's Non-Timber Forest Products to Support the SDGs, IPB Press, 2019, pp. 223-241"),
]

import re as _re
def year_from_id(i):
    m = _re.match(r"^[PS]00(\d{4})", i)
    return m.group(1) if m else ""
PATENTS = [(t, i, y or year_from_id(i)) for t, i, y in PATENTS]

def doi_a(t):
    d = DOI_LINKS.get(t)
    return f' <a href="{d}">DOI</a>' if d else ""
def pub_li(p): return f"<li>{E(p[1])}. <em>{E(p[2])}</em> ({p[0]}).{doi_a(p[1])}</li>"

# ---------- Formal CV ----------
formal = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CV {E(DISPLAY)} (Formal)</title>
<style>a {{ color:#1d5fd1; text-decoration:underline; }} li, tr {{ break-inside:avoid; }}</style>
<style>
@page {{ size: A4; margin: 18mm 18mm 16mm; }}
body {{ font-family: "Times New Roman", Times, serif; color:#111; font-size:11pt; line-height:1.4; margin:0; }}
h1 {{ font-size:20pt; margin:0 0 2px; letter-spacing:.2px; }}
.sub {{ font-size:11pt; margin:0 0 6px; }}
.contact {{ font-size:10pt; margin-bottom:10px; }}
h2 {{ font-size:11.5pt; text-transform:uppercase; letter-spacing:.8px; border-bottom:1px solid #111; padding-bottom:2px; margin:16px 0 7px; }}
table {{ width:100%; border-collapse:collapse; font-size:10.5pt; }}
td {{ vertical-align:top; padding:2px 6px 2px 0; }}
td.k {{ width:34%; font-weight:bold; }}
ol, ul {{ margin:0; padding-left:18px; font-size:10pt; }}
li {{ margin:0 0 3px; }}
p {{ margin:0 0 6px; text-align:justify; }}
.small {{ font-size:10pt; }}
</style></head><body>
<h1>{E(DISPLAY)}</h1>
<p class="sub">{E(TITLE)}</p>
<p class="contact">Email: {E(EMAIL)} &nbsp;|&nbsp; Email: {E(EMAIL2)} &nbsp;|&nbsp; Location: Indonesia</p>

<h2>Profile</h2>
<p>Researcher in materials science with a focus on porous materials, activated carbon, and energy storage technologies. Research spans the design and development of porous carbon materials, activated carbon processing, nanomaterials, and electrochemical energy storage, with an emphasis on connecting fundamental research to practical, sustainable solutions. Open to research collaboration, academic invitations, and technology development opportunities.</p>

<h2>Education</h2>
<ol>{''.join(f'<li><strong>{E(a)}:</strong> {E(b)}</li>' for a,b in EDU)}</ol>

<h2>Current Position</h2>
<table><tr><td class="k">Researcher</td><td>National Research and Innovation Agency (BRIN), Indonesia</td></tr></table>

<h2>Research Interests</h2>
<ol>{''.join(f'<li><strong>{E(a)}.</strong> {E(b)}</li>' for a,b in INTEREST)}</ol>

<h2>Researcher Identifiers</h2>
<ol>{''.join(f'<li><strong>{E(a)}:</strong> {id_link(a,b)}</li>' for a,b in IDS)}</ol>

<h2>Selected Journal Publications (17)</h2>
<ol>{''.join(pub_li(p) for p in PUBS)}</ol>

<h2>Research Projects (13)</h2>
<ol>{''.join(f"<li>{E(t)}. <em>{E(f)}.</em></li>" for t,f in PROJECTS)}</ol>

<h2>Patents (17)</h2>
<ol>{''.join(f"<li>{E(t)}. Patent ID: {E(i)}{(' (' + y + ')') if y else ''}.</li>" for t,i,y in PATENTS)}</ol>

<h2>Books and Book Chapters</h2>
<ol>{''.join(f"<li>{E(t)}. {E(d)}.</li>" for t,d in BOOKS)}</ol>

<h2>Peer Review Activity</h2>
<ol>{''.join(f'<li><a href="{CERT[j]}">{E(j)}</a> ({q}), {E(d)}. <a href="{CERT[j]}">View certificate</a>. <a href="{SCIMAGO[j]}">View quartile on SCImagoJR</a>.</li>' for j,q,d in REVIEW)}</ol>

<h2>Oral and Conference Presentations ({len(ORAL)})</h2>
<ol>{''.join(f'<li>{E(t)}. <em>{E(e)}</em>, {y}.</li>' for t,e,y in ORAL)}</ol>

<h2>Ongoing Research and Data Workflow</h2>
<ol><li>{E(ONGOING)}</li></ol>

</body></html>"""

# ---------- Modern CV ----------
def chip(t): return f'<span class="chip">{E(t)}</span>'
def id_li(a, b): return f'<li><span class="k">{E(a)}</span><a href="{IDS_URL[a]}">{E(b)}</a></li>'
modern = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>CV {E(NAME)} (Modern)</title>
<style>
@page {{ size: A4; margin: 11mm 0; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; font-family:"DM Sans", Arial, Helvetica, sans-serif; color:#1d2b25; font-size:9.5pt; line-height:1.42; }}
a {{ color:#15614f; text-decoration:none; }}
aside a {{ color:#1d5fd1; text-decoration:underline; }}
.cert {{ font-size:8pt; }}
li, .entry {{ break-inside:avoid; page-break-inside:avoid; }}
h2 {{ break-after:avoid; }}
.hero {{ background:linear-gradient(120deg,#0b3d33 0%,#15614f 62%,#1f7a66 100%); color:#fff; padding:13mm 14mm 9mm; position:relative; border-bottom:3px solid #c9a227; }}
.hero .eyebrow {{ font-size:7.5pt; letter-spacing:2.2px; text-transform:uppercase; color:#e7c76b; margin-bottom:3px; }}
.hero h1 {{ font-size:23pt; line-height:1.1; margin:0 0 4px; font-weight:700; }}
.hero .role {{ font-size:9.5pt; color:#cdeee0; }}
.hero .contact {{ margin-top:9px; display:flex; flex-wrap:wrap; gap:6px 16px; font-size:8.5pt; color:#e8f5ef; }}
.hero .contact span b {{ color:#e7c76b; font-weight:600; margin-right:4px; }}
.cols {{ display:grid; grid-template-columns:61mm 1fr; }}
body {{ background:linear-gradient(to right,#eef7f2 0,#eef7f2 61mm,#ffffff 61mm); }}
aside {{ padding:0 7mm 0 12mm; }}
main {{ padding:0 12mm 0 10mm; }}
aside h3 {{ font-size:7.8pt; letter-spacing:1.6px; text-transform:uppercase; color:#0b3d33; margin:0 0 6px; padding-bottom:3px; border-bottom:1px solid #c9a227; }}
aside section {{ margin-bottom:12px; }}
aside ul {{ list-style:none; margin:0; padding:0; }}
aside ol {{ margin:0; padding-left:15px; }}
aside li {{ margin:0 0 6px; font-size:8.8pt; }}
aside .k {{ display:block; font-size:6.8pt; letter-spacing:.9px; text-transform:uppercase; color:#4f7a68; }}
.chip {{ display:inline-block; background:#fff; color:#0b3d33; border:1px solid #9fd0ba; font-size:7.6pt; padding:2px 7px; margin:0 4px 5px 0; border-radius:10px; }}
main h2 {{ font-size:10.5pt; letter-spacing:1.3px; text-transform:uppercase; color:#15614f; margin:0 0 7px; padding-left:8px; border-left:4px solid #c9a227; line-height:1.2; }}
main section {{ margin-bottom:13px; }}
main p {{ margin:0 0 6px; }}
.stats {{ display:grid; grid-template-columns:repeat(4,1fr); gap:6px; margin-top:8px; }}
.stat {{ background:#0b3d33; color:#fff; padding:7px 6px; text-align:center; border-bottom:2px solid #c9a227; }}
.stat b {{ display:block; font-size:15pt; color:#e7c76b; line-height:1.1; }}
.stat span {{ font-size:6.8pt; letter-spacing:.6px; text-transform:uppercase; color:#cdeee0; }}
ol.pub {{ margin:0; padding-left:18px; }}
ol.pub li {{ margin:0 0 4px; font-size:8.6pt; }}
ol.pub li::marker {{ color:#c9a227; font-weight:700; }}
ol.pub em {{ color:#4f6b5d; }}
.entry {{ margin:0 0 7px; padding-left:9px; border-left:2px solid #9fd0ba; }}
.entry .t {{ font-weight:700; color:#0b3d33; font-size:9pt; }}
.entry .m {{ font-size:8.2pt; color:#56695f; }}
.muted {{ font-size:8pt; color:#56695f; }}
</style></head><body>
<div class="hero">
  <div class="eyebrow">Curriculum Vitae</div>
  <h1>{E(DISPLAY)}</h1>
  <div class="role">Researcher, National Research and Innovation Agency (BRIN), Indonesia</div>
  <div class="contact">
    <span><b>Email</b>{E(EMAIL)}</span>
    <span><b>Email</b>{E(EMAIL2)}</span>
    <span><b>Location</b>Indonesia</span>
    <span><b>Field</b>Materials Science and Energy</span>
  </div>
</div>
<div class="cols">
<aside>
  <section><h3>Researcher IDs</h3><ol>{''.join(id_li(a,b) for a,b in IDS)}</ol></section>
  <section><h3>Education</h3><ol>{''.join(f'<li><span class="k">{E(a)}</span>{E(b)}</li>' for a,b in EDU)}</ol></section>
  <section><h3>Research Areas</h3><div>{''.join(chip(a) for a,_ in INTEREST)}</div></section>
  <section><h3>Peer Review</h3><ol>{''.join(f'<li><span class="k">{q}</span><a href="{CERT[j]}">{E(j)}</a><br><a class="cert" href="{CERT[j]}">View certificate ↗</a> · <a class="cert" href="{SCIMAGO[j]}">View quartile ↗</a></li>' for j,q,_ in REVIEW)}</ol></section>
</aside>
<main>
  <section><h2>Profile</h2>
    <p>Researcher in materials science focused on porous carbon materials, activated carbon processing, and electrochemical energy storage. Works on connecting fundamental research to practical solutions for a sustainable future, from biomass-derived materials to supercapacitor electrodes and biochar-based applications.</p>
    <div class="stats">
      <div class="stat"><b>{len(PUBS)}</b><span>Articles</span></div>
      <div class="stat"><b>{len(PROJECTS)}</b><span>Projects</span></div>
      <div class="stat"><b>{len(PATENTS)}</b><span>Patents</span></div>
      <div class="stat"><b>{len(BOOKS)}</b><span>Books</span></div>
    </div>
  </section>
  <section><h2>Publications</h2>
    <ol class="pub">{''.join(f"<li>{E(p[1])}. <em>{E(p[2])}</em> ({p[0]}).{doi_a(p[1])}</li>" for p in PUBS)}</ol>
    
  </section>
  <section><h2>Patents</h2>
    <ol class="pub">{''.join(f"<li>{E(t)} <em>({E(i)})</em></li>" for t,i,_ in PATENTS)}</ol>
    <p class="muted">Total: {len(PATENTS)} patent records.</p>
  </section>
  <section><h2>Research Projects</h2>
    {''.join(f'<div class="entry"><div class="t">{E(t)}</div><div class="m">{E(f)}</div></div>' for t,f in PROJECTS)}
  </section>
  <section><h2>Oral Presentations ({len(ORAL)})</h2>
    <ol class="pub">{''.join(f"<li>{E(t)}. <em>{E(e)}</em>, {y}.</li>" for t,e,y in ORAL)}</ol>
  </section>
  <section><h2>Ongoing Research</h2>
    <p>{E(ONGOING)}</p>
  </section>
  <section><h2>Books</h2>
    {''.join(f'<div class="entry"><div class="t">{E(t)}</div><div class="m">{E(d)}</div></div>' for t,d in BOOKS)}
  </section>
</main>
</div></body></html>"""

open(os.path.join(HERE,'build','cv_formal.html'),'w',encoding='utf-8').write(formal)
open(os.path.join(HERE,'build','cv_modern.html'),'w',encoding='utf-8').write(modern)
print('written')
