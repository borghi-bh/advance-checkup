#!/usr/bin/env python3
# Advance Checkup — service-website-v2 generator.
# Builds the complete static site (EN + AR) into this folder.
# Content/prices: approved price list 2026-12-30 (mail-in-costing.md §4).
import json, os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://advance-checkup.com"
FORM_URL = "https://forms.gle/4334N8q6N2Crk7H18"
EMAIL = "advancecheckup.bh@outlook.com"
WA_LINK = "https://wa.me/97336455224"
WA_DISP = "+973 3645 5224"
IG_URL = "https://www.instagram.com/advance_checkup"

PAGES = ["home", "srs-airbag-module-reset", "ecu-cloning", "online-file-services",
         "tuning-file-service", "toyota-files", "how-it-works", "pricing", "faq", "about", "contact"]

PP_EMAIL = "yousef93715@hotmail.com"

def pp_url(item, amount, ship=True):
    """PayPal standard payment link (amount is buyer-visible in the link — acceptable for fixed-price services)."""
    u = ("https://www.paypal.com/cgi-bin/webscr?cmd=_xclick"
         f"&business={quote(PP_EMAIL)}&item_name={quote(item)}"
         f"&amount={amount:.2f}&currency_code=USD")
    if not ship:
        u += "&no_shipping=1"
    return u

def pp_btn(lang, item, amount, ship=True):
    label = ("ادفع بـ PayPal" if lang == "ar" else "Pay with PayPal") + f" — ${amount:g}"
    return f'<a class="btn btn-pp" href="{pp_url(item, amount, ship)}" target="_blank" rel="noopener">{label}</a>'

# File-library category sections (brand sections live under these categories).
LIB_CATS = {
    "en": [("original", "Original (Stock) Files"), ("tuning", "Tuning Files"),
           ("solutions", "Solutions"), ("immobilizer", "Immobilizer")],
    "ar": [("original", "الملفات الأصلية (Stock)"), ("tuning", "ملفات التيون"),
           ("solutions", "الحلول"), ("immobilizer", "الإيموبلايزر")],
}

def lib_nav(lang, local=False):
    base = "" if local else path_of(lang, "toyota-files")
    items = "".join(f'<a class="pill" href="{base}#{k}">{v}</a>' for k, v in LIB_CATS[lang])
    title = "File library sections:" if lang == "en" else "أقسام مكتبة الملفات:"
    return f'<div class="lib-nav"><span class="lib-nav-title">{title}</span>{items}</div>'

def path_of(lang, slug):
    if slug == "home":
        return "/" if lang == "en" else "/ar/"
    return ("/" if lang == "en" else "/ar/") + slug + "/"

def file_of(lang, slug):
    p = path_of(lang, slug).strip("/")
    return os.path.join(ROOT, p, "index.html") if p else os.path.join(ROOT, "index.html")

NAV = {
    "en": [("home", "Home"), ("srs-airbag-module-reset", "SRS Reset"), ("ecu-cloning", "ECU Cloning"),
           ("online-file-services", "File Services"), ("tuning-file-service", "Tuning Files"),
           ("toyota-files", "Toyota Files"),
           ("how-it-works", "How It Works"), ("pricing", "Pricing"), ("faq", "FAQ"),
           ("about", "About"), ("contact", "Contact")],
    "ar": [("home", "الرئيسية"), ("srs-airbag-module-reset", "تصفير SRS"), ("ecu-cloning", "استنساخ ECU"),
           ("online-file-services", "خدمات الملفات"), ("tuning-file-service", "ملفات التيون"),
           ("toyota-files", "ملفات تويوتا"),
           ("how-it-works", "كيف نعمل"), ("pricing", "الأسعار"), ("faq", "الأسئلة الشائعة"),
           ("about", "من نحن"), ("contact", "تواصل معنا")],
}
STR = {
    "en": dict(brand_sub="Car Computer Programming · Bahrain", lang_name="العربية",
               order="Start an Order", services="Services", company="Company", contact="Contact",
               hours="Sat–Thu · 09:00–21:00 (GMT+3)", address_note="Our shipping address is provided after payment — never published, for the security of customers' modules.",
               rights="Advance Checkup — Bahrain. All rights reserved.",
               foot_blurb="Worldwide mail-in SRS airbag module reset, ECU cloning & programming, online file services and hand-written tuning files — from Bahrain to the world.",
               wa_aria="Chat on WhatsApp",
               search_ph="Search models, ECUs, services…", search_title="Search the site"),
    "ar": dict(brand_sub="برمجة كمبيوترات السيارات · البحرين", lang_name="English",
               order="ابدأ طلبًا", services="الخدمات", company="الشركة", contact="تواصل معنا",
               hours="السبت–الخميس · 09:00–21:00 (GMT+3)", address_note="يُرسل عنوان الشحن بعد الدفع فقط — لا يُنشر أبدًا، حفاظًا على أمان كمبيوترات العملاء.",
               rights="أدفانس تشيك أب — البحرين. جميع الحقوق محفوظة.",
               foot_blurb="خدمة بريد عالمية: تصفير كمبيوترات الإيرباق SRS، استنساخ وبرمجة كمبيوترات ECU، خدمات ملفات أونلاين، وملفات تيون مكتوبة يدويًا — من البحرين إلى العالم.",
               wa_aria="تواصل عبر واتساب",
               search_ph="ابحث: موديل، محرك، خدمة…", search_title="ابحث في الموقع"),
}
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.3-.6.8-.8 1-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4 0-.5.2-.7l.5-.6c.1-.2.1-.4 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.1s.9 2.4 1 2.6c.1.2 1.8 2.8 4.4 3.9.6.3 1.1.4 1.5.6.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3z"/></svg>'

def header(lang, current):
    s = STR[lang]
    items = "".join(
        f'<li><a href="{path_of(lang, slug)}"{" aria-current=\"page\"" if slug == current else ""}>{label}</a></li>'
        for slug, label in NAV[lang])
    twin = "ar" if lang == "en" else "en"
    return f"""<header class="site-header"><div class="wrap header-in">
<a class="brand" href="{path_of(lang, 'home')}"><img src="/assets/img/logo.png" alt="Advance Checkup" width="46" height="46"><span class="brand-name">Advance Checkup<span class="brand-sub">{s['brand_sub']}</span></span></a>
<button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="main-nav" aria-label="Main"><ul>{items}</ul></nav>
<form class="site-search" role="search" action="{path_of(lang, 'search')}" method="get" autocomplete="off"><input type="search" name="q" placeholder="{s['search_ph']}" aria-label="{s['search_title']}"><div class="search-panel" hidden></div></form>
<div class="header-cta"><a class="lang-link" href="{path_of(twin, current)}">{s['lang_name']}</a><a class="btn btn-sm" href="{FORM_URL}" target="_blank" rel="noopener">{s['order']}</a></div>
</div></header>"""

def footer(lang):
    s = STR[lang]
    nav = dict(NAV[lang])
    svc = "".join(f'<li><a href="{path_of(lang, x)}">{nav[x]}</a></li>' for x in
                  ["srs-airbag-module-reset", "ecu-cloning", "online-file-services", "tuning-file-service", "toyota-files"])
    comp = "".join(f'<li><a href="{path_of(lang, x)}">{nav[x]}</a></li>' for x in
                   ["how-it-works", "pricing", "faq", "about", "contact"])
    return f"""<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
<div><div class="footer-brand"><img src="/assets/img/logo.png" alt="Advance Checkup" width="52" height="52"><strong>Advance Checkup</strong></div><p>{s['foot_blurb']}</p></div>
<div><h4>{s['services']}</h4><ul>{svc}</ul></div>
<div><h4>{s['company']}</h4><ul>{comp}</ul></div>
<div><h4>{s['contact']}</h4><ul>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp: {WA_DISP}</a></li>
<li><a href="{IG_URL}" target="_blank" rel="noopener">Instagram: @advance_checkup</a></li>
<li>{s['hours']}</li></ul></div>
</div>
<div class="footer-guides"><span>{"Guides & Knowledge:" if lang == "en" else "أدلة ومعرفة:"}</span>{"".join(f'<a href="{path_of(lang, g)}">{GUIDE_CRUMB[lang][g]}</a>' for g in GUIDES)}</div>
<div class="footer-bottom"><span>© 2026 {s['rights']}</span><span>{s['address_note']}</span></div>
</div></footer>
<a class="wa-float" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="{s['wa_aria']}">{WA_SVG}</a>"""

GUIDES = ["srs-crash-data-reset-guide", "ecu-cloning-guide", "how-to-read-send-ecu-file",
          "stage-1-tuning-guide", "dpf-egr-adblue-delete-guide", "toyota-lexus-calibration-files-guide"]

GUIDE_CRUMB = {
    "en": {"srs-crash-data-reset-guide": "Guide: SRS Crash Data Reset",
           "ecu-cloning-guide": "Guide: ECU Cloning Explained",
           "how-to-read-send-ecu-file": "Guide: Read & Send Your ECU File",
           "stage-1-tuning-guide": "Guide: Stage 1 Tuning Files",
           "dpf-egr-adblue-delete-guide": "Guide: DPF / EGR / AdBlue Solutions",
           "toyota-lexus-calibration-files-guide": "Guide: Toyota & Lexus Calibration Files"},
    "ar": {"srs-crash-data-reset-guide": "دليل: تصفير بيانات حوادث SRS",
           "ecu-cloning-guide": "دليل: استنساخ ECU مشروحًا",
           "how-to-read-send-ecu-file": "دليل: قراءة ملف ECU وإرساله",
           "stage-1-tuning-guide": "دليل: ملفات تيون Stage 1",
           "dpf-egr-adblue-delete-guide": "دليل: حلول DPF وEGR وAdBlue",
           "toyota-lexus-calibration-files-guide": "دليل: ملفات معايرة تويوتا ولكزس"},
}

def crumb_label(lang, slug):
    if slug in GUIDE_CRUMB[lang]:
        return GUIDE_CRUMB[lang][slug]
    return dict(NAV[lang]).get(slug, slug)

def breadcrumb_ld(lang, slug):
    home_name = "Home" if lang == "en" else "الرئيسية"
    items = [{"@type": "ListItem", "position": 1, "name": home_name, "item": BASE + path_of(lang, "home")}]
    if slug != "home":
        items.append({"@type": "ListItem", "position": 2, "name": crumb_label(lang, slug),
                      "item": BASE + path_of(lang, slug)})
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})

def page(lang, slug, title, desc, body, extra_head=""):
    path = path_of(lang, slug)
    twin = "ar" if lang == "en" else "en"
    if slug != "search":
        extra_head = breadcrumb_ld(lang, slug) + extra_head
    html = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<link rel="alternate" hreflang="en" href="{BASE}{path_of('en', slug)}">
<link rel="alternate" hreflang="ar" href="{BASE}{path_of('ar', slug)}">
<link rel="alternate" hreflang="x-default" href="{BASE}{path_of('en', slug)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Advance Checkup">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/assets/img/og-image.jpg">
<link rel="icon" href="/assets/img/logo.png">
<link rel="stylesheet" href="/assets/css/style.css">
{extra_head}</head>
<body>
{header(lang, slug)}
<main>
{body}
</main>
{footer(lang)}
<script src="/assets/js/search-index.js" defer></script>
<script src="/assets/js/main.js" defer></script>
</body>
</html>"""
    dest = file_of(lang, slug)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(html)
    return dest

def ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"

def business_ld(desc):
    """ProfessionalService (no street address — email-only contact) + WebSite with SearchAction."""
    return ld({"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup",
         "url": BASE + "/", "email": EMAIL, "description": desc, "sameAs": [IG_URL],
         "areaServed": "Worldwide", "priceRange": "$15-$219",
         "address": {"@type": "PostalAddress", "addressCountry": "BH"},
         "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"],
                                       "opens": "09:00", "closes": "21:00"},
         "contactPoint": {"@type": "ContactPoint", "email": EMAIL, "contactType": "customer support",
                          "availableLanguage": ["en", "ar"]}},
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Advance Checkup",
         "publisher": {"@id": BASE + "/#business"},
         "potentialAction": {"@type": "SearchAction",
                             "target": {"@type": "EntryPoint", "urlTemplate": BASE + "/search/?q={query}"},
                             "query-input": "required name=query"}},
    ]})

def cta_band(lang, h, p, btn=None):
    return f"""<section><div class="wrap"><div class="cta-band"><div><h2>{h}</h2><p>{p}</p></div><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">{btn or STR[lang]['order']}</a></div></div></section>"""

def steps_html(steps):
    out = ['<div class="steps">']
    for i, (h, p) in enumerate(steps, 1):
        out.append(f'<div class="step"><div class="n">{i}</div><h3>{h}</h3><p>{p}</p></div>')
    out.append('</div>')
    return "".join(out)

def zone_table(lang):
    if lang == "en":
        head = ("Destination zone", "1 unit", "2 units")
        rows = [("Bahrain (local)", "$10", "$16"),
                ("GCC (Saudi Arabia, UAE, Kuwait, Qatar, Oman)", "$20", "$28"),
                ("Middle East / Egypt / Levant", "$36", "$58"),
                ("Europe / UK", "$48", "$75"),
                ("USA / Canada", "$62", "$95"),
                ("Rest of the world", "Quoted per order", "Quoted per order")]
    else:
        head = ("المنطقة", "قطعة واحدة", "قطعتان")
        rows = [("داخل البحرين", "$10", "$16"),
                ("دول الخليج (السعودية، الإمارات، الكويت، قطر، عُمان)", "$20", "$28"),
                ("الشرق الأوسط / مصر / بلاد الشام", "$36", "$58"),
                ("أوروبا / بريطانيا", "$48", "$75"),
                ("أمريكا / كندا", "$62", "$95"),
                ("بقية العالم", "يُسعّر لكل طلب", "يُسعّر لكل طلب")]
    trs = "".join(f'<tr><td>{a}</td><td class="price-cell">{b}</td><td class="price-cell">{c}</td></tr>' for a, b, c in rows)
    return f'<div class="table-scroll"><table><thead><tr><th>{head[0]}</th><th>{head[1]}</th><th>{head[2]}</th></tr></thead><tbody>{trs}</tbody></table></div>'

# ---------------- Tuning calculator (verified data, identical EN/AR) ----------------
STAGES = {
    "en": [
        ("No power tune", 0, "", "Solutions / options only", None, 0),
        ("ECO Tuning", 59, "has", "Economy / drivability calibration", None, 0),
        ("Stage 1 — Diesel", 59, "has", "Stock hardware · Vmax + TMoff included where supported", None, 0),
        ("Stage 1 — Petrol", 79, "has", "Stock hardware · Vmax + TMoff included where supported", None, 0),
        ("Stage 2", 129, "has", "Hardware list required below · Vmax + TMoff included", None, 0),
        ("Diesel Bundle (Stage 1 + DPF + EGR)", 99, "has", "The diesel hero bundle · Vmax + TMoff included", "dpf,egr", 0),
        ("Stage 3 / Custom", 199, "has", "Big turbo, injectors, fuel system — built from your datalogs; final price quoted after diagnosis", None, 1),
    ],
    "ar": [
        ("بدون تيون", 0, "", "حلول / خيارات فقط", None, 0),
        ("ECO Tuning", 59, "has", "معايرة اقتصاد / سلاسة قيادة", None, 0),
        ("Stage 1 — ديزل", 59, "has", "قطع أصلية · Vmax + إلغاء مراقبة العزم مشمولان حيثما يدعم", None, 0),
        ("Stage 1 — بنزين", 79, "has", "قطع أصلية · Vmax + إلغاء مراقبة العزم مشمولان حيثما يدعم", None, 0),
        ("Stage 2", 129, "has", "قائمة التعديلات مطلوبة تحت · Vmax + إلغاء مراقبة العزم مشمولان", None, 0),
        ("حزمة الديزل (Stage 1 + DPF + EGR)", 99, "has", "حزمة الديزل الأساسية · Vmax + إلغاء مراقبة العزم مشمولان", "dpf,egr", 0),
        ("Stage 3 / مخصص", 199, "has", "تيربو كبير وبخاخات ونظام وقود — تُبنى من سجلات بياناتك؛ السعر النهائي بعد التشخيص", None, 1),
    ],
}
# key, EN name, EN desc, AR desc, solo, stage, flags(del/immo), section(B/C)
OPTIONS = [
    ("dtc", "DTC Off", "Selective removal, up to 5 codes — list them below · +$10 per extra 5 codes", "حذف انتقائي حتى 5 أكواد — اذكرها تحت · +$10 لكل 5 إضافية", 35, 20, "", "B"),
    ("dpf", "DPF Off ◆", "Delete — off-road / motorsport / export only", "حذف — للطرق الوعرة / رياضة السيارات / التصدير فقط", 45, 25, "del", "B"),
    ("egr", "EGR Off ◆", "Delete — off-road / motorsport / export only", "حذف — للطرق الوعرة / رياضة السيارات / التصدير فقط", 45, 25, "del", "B"),
    ("adblue", "AdBlue / SCR Off ◆", "Delete — off-road / motorsport / export only", "حذف — للطرق الوعرة / رياضة السيارات / التصدير فقط", 65, 35, "del", "B"),
    ("opf", "OPF / GPF Off ◆", "Petrol particulate filter delete — off-road / motorsport / export only", "حذف فلتر جسيمات البنزين — للطرق الوعرة / رياضة السيارات / التصدير فقط", 55, 30, "del", "B"),
    ("nox", "NOx Off ◆", "Delete — off-road / motorsport / export only", "حذف — للطرق الوعرة / رياضة السيارات / التصدير فقط", 39, 20, "del", "B"),
    ("lambda", "Lambda / O2 (Decat) Off ◆", "Delete — off-road / motorsport / export only", "حذف — للطرق الوعرة / رياضة السيارات / التصدير فقط", 39, 20, "del", "B"),
    ("immo", "Immo Off", "The use-case field below is required for this option", "حقل سبب الاستخدام تحت مطلوب مع هذا الخيار", 49, 30, "immo", "B"),
    ("vmax", "Vmax Off", "Speed limiter removal · included with any stage", "إلغاء محدد السرعة · مشمول مع أي ستيج", 35, 0, "", "B"),
    ("tmoff", "Torque Monitoring Off", "Included with any stage", "مشمول مع أي ستيج", 29, 0, "", "B"),
    ("startstop", "Start-Stop Off", "", "", 29, 15, "", "B"),
    ("swirl", "Swirl / Flaps Off", "", "", 39, 20, "", "B"),
    ("maf", "MAF Off", "", "", 45, 25, "", "B"),
    ("tva", "TVA Off", "Throttle valve actuator", "مشغّل بوابة الخانق", 39, 20, "", "B"),
    ("hotstart", "Hotstart Fix", "", "إصلاح التشغيل الساخن", 25, 15, "", "B"),
    ("sportdisplay", "Sport Display Rescale", "BMW / Mini", "BMW / Mini", 29, 15, "", "B"),
    ("coldstart", "Cold-Start Noise Off", "", "إلغاء ضجيج التشغيل البارد", 35, 20, "", "B"),
    ("cyldeact", "Cylinder Deactivation Off", "ACT / COD / AFM / MDS", "ACT / COD / AFM / MDS", 49, 30, "", "B"),
    ("pops", "Pops & Bangs", "Petrol", "بنزين", 59, 35, "", "C"),
    ("launch", "Launch Control", "", "", 59, 35, "", "C"),
    ("hardcut", "Hardcut Limiter", "Diesel", "ديزل", 49, 29, "", "C"),
]
TCUS = {
    "en": [("No TCU work", None, None, ""),
           ("TCU Full Tune", 59, 49, "DSG / ZF 8HP / DCT — shift points, shift speed, torque limiters, clutch pressure"),
           ("TCU Single Option", 35, 35, "Torque-limiter raise / launch / kickdown off")],
    "ar": [("بدون شغل قير", None, None, ""),
           ("TCU Full Tune", 59, 49, "DSG / ZF 8HP / DCT — نقاط التبديل وسرعته ومحددات العزم وضغط الكلتش"),
           ("TCU Single Option", 35, 35, "رفع محدد العزم / انطلاق / إلغاء الكيك داون")],
}

def _price_disp(lang, solo, stage):
    if lang == "en":
        return f"${solo} · " + ("incl." if stage == 0 else f"+${stage}")
    return f"${solo} · " + ("مشمول" if stage == 0 else f"+${stage}")

def calculator(lang):
    ar = lang == "ar"
    words = dict(
        included="مشمول" if ar else "included",
        none="لم تُختر أي خيارات بعد." if ar else "No options selected yet.",
        quote="من" if ar else "from",
        msg_del=("خيارات الحذف ◆ تتطلب تعليم مربع التأكيد الإلزامي قبل الإرسال." if ar else
                 "Delete options require the confirmation checkbox — please tick it to continue."),
        msg_immo=("خيار إلغاء الإيموبلايزر يتطلب كتابة سبب الاستخدام في الحقل المخصص." if ar else
                  "Immo Off requires the use-case field — please tell us what the file is for."),
        msg_empty=("اختر خيارًا واحدًا على الأقل أولًا — المجموع الحالي $0." if ar else
                   "Select at least one option first — the current total is $0."),
    )
    L = dict(
        a="أ · تيون القوة — اختر واحدًا" if ar else "A · Power Tuning — pick one",
        a_note="إلغاء Vmax ومراقبة العزم مشمولان مع Stage 1 وStage 2 وحزمة الديزل حيثما يدعم." if ar else
               "Vmax off + torque-monitoring off are included with Stage 1, Stage 2 and the Diesel Bundle, where supported.",
        b="ب · الحلول — إصلاحات وحذف" if ar else "B · Solutions — Fixes & Deletes",
        b_note="الأسعار: السعر منفردًا · السعر عند الإضافة لستيج. ◆ = خيار حذف — للطرق الوعرة / رياضة السيارات / التصدير فقط؛ التأكيد بأسفل النموذج إلزامي." if ar else
               "Prices show: solo price · price when added to a stage. ◆ = delete option — off-road / motorsport / export use only; the confirmation at the bottom of this form is mandatory.",
        c="ج · خيارات رياضة السيارات" if ar else "C · Motorsport Options",
        d="د · القير (TCU) — اختر واحدًا" if ar else "D · Gearbox (TCU) — pick one",
        d_note="ملف القير منفصل عن ملف المحرك." if ar else "The gearbox file is separate from the engine file.",
        total="المجموع التقديري:" if ar else "Estimated total:",
        start="للبدء: <strong>تشخيص ملف مدفوع $15</strong> — تحديد السوفتوير والجدوى — يُخصم كاملًا من هذا المجموع عند المتابعة. نؤكد السعر النهائي الثابت بعد التشخيص وقبل أي دفع للشغل." if ar else
              "To start: the <strong>$15 paid file diagnosis</strong> — software identification and feasibility — credited in full toward this total when you proceed. We confirm the final fixed price after diagnosis, before any job payment.",
        send="أرسل طلب التيون" if ar else "Send Tuning Request",
        pay="ادفع بـ PayPal" if ar else "Pay with PayPal",
        pay_note="زر PayPal يدفع المجموع التقديري فوق كاملًا، واسم العملية في PayPal يلخّص خياراتك — ونفس التحقق الإلزامي فوق (تأكيد الحذف / سبب استخدام الإيمو) يمر قبل الدفع تمامًا كما في زر الإرسال. تفضّل تبدأ بتشخيص $15 فقط؟ استخدم زر الإرسال فوق. وإذا أكّد التشخيص سعرًا نهائيًا أقل، يُردّ الفرق؛ وإذا تعذّر خيار على سوفتويرك، يُردّ سعره كاملًا." if ar else
                 "The PayPal button pays the full estimated total above, and the PayPal item name summarises your selected options. The same mandatory validation (deletes confirmation / immo use case) runs before payment, exactly as with the send button. Prefer to start with the $15 diagnosis only? Use the send button above. If diagnosis confirms a lower final price, the difference is refunded; an option that proves impossible on your software is refunded in full.",
        send_note="إرسال هذا الطلب يبدأ خطوة التشخيص المدفوع — نرد بالإيميل برابط دفع التشخيص $15 ونؤكد سعرك النهائي الثابت قبل أخذ أي دفع للشغل. لا ترسل أي ملف الآن: طريقة الرفع تُكشف بعد الدفع." if ar else
                  "Sending this request starts the paid diagnosis step — we reply by email with the $15 diagnosis payment link and confirm your final fixed price before any job payment is taken. Do not send any file yet: the upload route is revealed after payment.",
        f_dtc="أكواد DTC المراد حذفها (مطلوبة إذا اخترت DTC Off)" if ar else "DTC codes to remove (required if you ticked DTC Off)",
        f_hw="التعديلات المادية (مطلوبة لـ Stage 2 / Stage 3)" if ar else "Hardware modifications (required for Stage 2 / Stage 3)",
        f_immo="سبب استخدام Immo Off (مطلوب إذا اخترت Immo Off)" if ar else "Immo Off use case (required if you ticked Immo Off)",
        confirm="أؤكد أن أي خيارات حذف اخترتها هي لسيارة تُستخدم خارج الطرق العامة، أو في رياضة السيارات، أو للتصدير إلى سوق يسمح بها، وأن مسؤولية الالتزام بقانون بلدي عليّ." if ar else
                "I confirm that any delete options I ticked are for a vehicle used off public roads, in motorsport, or for export to a market where they are permitted, and I am responsible for compliance with my local law.",
    )
    out = [f'<form class="tune-form calc" data-form-url="{FORM_URL}" data-included-word="{words["included"]}" '
           f'data-none-word="{words["none"]}" data-quote-word="{words["quote"]}" data-cur-suffix="{"1" if ar else "0"}" '
           f'data-msg-del="{words["msg_del"]}" data-msg-immo="{words["msg_immo"]}" data-msg-empty="{words["msg_empty"]}" '
           f'data-pp-email="{PP_EMAIL}">']
    # stages
    out.append(f'<fieldset><legend>{L["a"]}</legend><p style="color:var(--faint);font-size:.9rem;margin-bottom:8px">{L["a_note"]}</p>')
    for i, (label, price, has, desc, bundle, quote) in enumerate(STAGES[lang]):
        attrs = f'data-price="{price}"' + (' data-hasstage="1"' if has else '') + \
                (f' data-bundle="{bundle}"' if bundle else '') + (' data-quote="1"' if quote else '') + \
                (f' data-label="{label}"' if price or quote else '')
        disp = ("from " if quote else "") + f"${price}" if price else "$0"
        if ar and price: disp = (("من " if quote else "") + f"${price}")
        out.append(f'<label class="opt"><input type="radio" class="tstage" name="tstage" {attrs} {"checked" if i == 0 else ""}>'
                   f'<span class="opt-main"><span class="opt-name">{label}</span>'
                   + (f'<span class="opt-desc">{desc}</span>' if desc else '') +
                   f'</span><span class="opt-price">{disp}</span></label>')
    out.append('</fieldset>')
    for sec, title, note in (("B", L["b"], L["b_note"]), ("C", L["c"], "")):
        out.append(f'<fieldset><legend>{title}</legend>' + (f'<p style="color:var(--faint);font-size:.9rem;margin-bottom:8px">{note}</p>' if note else ''))
        for key, name, den, dar, solo, stage, flag, s2 in OPTIONS:
            if s2 != sec: continue
            desc = dar if ar else den
            cls = "topt" + (" topt-del" if flag == "del" else "") + (" topt-immo" if flag == "immo" else "")
            out.append(f'<label class="opt"><input type="checkbox" class="{cls}" data-key="{key}" data-solo="{solo}" data-stage="{stage}" data-label="{name}">'
                       f'<span class="opt-main"><span class="opt-name">{name}</span>'
                       + (f'<span class="opt-desc">{desc}</span>' if desc else '') +
                       f'</span><span class="opt-price">{_price_disp(lang, solo, stage)}</span></label>')
        out.append('</fieldset>')
    out.append(f'<fieldset><legend>{L["d"]}</legend><p style="color:var(--faint);font-size:.9rem;margin-bottom:8px">{L["d_note"]}</p>')
    for i, (label, solo, stage, desc) in enumerate(TCUS[lang]):
        attrs = (f'data-solo="{solo}" data-stage="{stage}" data-label="{label}"' if solo else '')
        disp = f"${solo} · ${stage}" + (" w/ stage" if not ar else " مع ستيج") if solo else "$0"
        out.append(f'<label class="opt"><input type="radio" class="ttcu" name="ttcu" {attrs} {"checked" if i == 0 else ""}>'
                   f'<span class="opt-main"><span class="opt-name">{label}</span>'
                   + (f'<span class="opt-desc">{desc}</span>' if desc else '') +
                   f'</span><span class="opt-price">{disp}</span></label>')
    out.append('</fieldset>')
    out.append(f'<label class="f-label">{L["f_dtc"]}<input type="text" name="dtc_codes"></label>')
    out.append(f'<label class="f-label">{L["f_hw"]}<input type="text" name="hardware"></label>')
    out.append(f'<label class="f-label">{L["f_immo"]}<input type="text" class="timmo-case" name="immo_case"></label>')
    out.append(f'<label class="confirm-box"><input type="checkbox" class="tdel-confirm"><span>{L["confirm"]}</span></label>')
    out.append(f'<div class="calc-total" style="margin-top:18px"><div>{L["total"]} <span class="amount tune-total-amount">$0</span></div>'
               f'<div class="tune-summary-text"></div></div>')
    out.append(f'<p style="margin-top:16px">{L["start"]}</p>')
    out.append(f'<p style="margin-top:12px"><button type="button" class="btn tune-send">{L["send"]}</button></p>')
    out.append(f'<p style="font-size:.9rem">{L["send_note"]}</p>')
    out.append(f'<p style="margin-top:14px"><button type="button" class="btn btn-pp tune-pay">{L["pay"]}</button></p>')
    out.append(f'<p style="font-size:.9rem">{L["pay_note"]}</p>')
    out.append('</form>')
    return "".join(out)

# ---------------- EN pages ----------------
def en_home():
    org = business_ld("Worldwide mail-in SRS airbag module reset and ECU cloning & programming service, based in Bahrain.")
    body = f"""
<section class="hero"><div class="wrap hero-grid">
<div>
<span class="eyebrow">Worldwide Mail-In Service · Bahrain</span>
<h1>Ship Us Your Module.<br>We Restore It <span class="gold">— And Ship It Back.</span></h1>
<p>SRS airbag module crash-data reset and ECU cloning &amp; programming, done on professional bench equipment in Bahrain and returned to you anywhere in the world. You send your own module — you get your own module back, plug &amp; play.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">Start an Order</a><a class="btn btn-ghost" href="/pricing/">See Prices</a></div>
</div>
<div class="hero-media"><img src="/assets/img/srs-module.webp" alt="Bosch SRS airbag module on the Advance Checkup bench during a real crash-data reset" width="720" height="1280"><span class="hero-badge">Real bench work — our own workshop photos</span></div>
</div></section>

<div class="trust-strip"><div class="wrap trust-grid">
<div class="trust-item"><span class="t-num">24h</span><span class="t-lab">SRS bench turnaround</span></div>
<div class="trust-item"><span class="t-num">24–48h</span><span class="t-lab">ECU bench turnaround</span></div>
<div class="trust-item"><span class="t-num">12-month</span><span class="t-lab">Warranty on our work</span></div>
<div class="trust-item"><span class="t-num">EN · عربي</span><span class="t-lab">Support in English &amp; Arabic</span></div>
</div></div>

<section><div class="wrap">
<div class="section-head"><span class="eyebrow">What We Do</span><h2>Four services, one bench, one accountable expert</h2>
<p>This is a repair service for your own module — you are not buying a part. Message us before ordering with a photo of your module label so we can confirm support first.</p></div>
<div class="grid grid-2">
<article class="card"><div class="card-media"><img src="/assets/img/srs-bench.webp" alt="SRS airbag module connected on the bench" loading="lazy"></div>
<span class="tag">Mail-In</span><h3>SRS Airbag Module Reset</h3>
<div class="price">$54 <small>standard · MCU types $69</small></div>
<ul><li>Stored crash-event data and hard codes cleared on the bench</li><li>Your own module returned — plug &amp; play, no dealer coding needed</li><li>12-month warranty on our reset work</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/srs-airbag-module-reset/">SRS Reset Details</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/ecu-board.webp" alt="ECU circuit board during bench cloning work" loading="lazy"></div>
<span class="tag">Mail-In</span><h3>ECU Cloning &amp; Programming</h3>
<div class="price">$99 <small>standard · VIN programming $84</small></div>
<ul><li>Complete data transfer to your donor ECU — immobilizer and VIN included</li><li>No-read / fried original recovery from $159</li><li>12-month warranty on our programming work</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ecu-cloning/">ECU Cloning Details</a></div></article>
<article class="card"><span class="tag">Online · No Shipping</span><h3>Online File Services</h3>
<div class="price">$15–49 <small>from your dump file</small></div>
<ul><li>SRS file reset $25 · ECU file clone $49 · Immo-off / virgin file $39</li><li>File diagnosis $15 — credited in full toward the repair</li><li>Edited file returned by email — nothing to ship</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/online-file-services/">File Services Details</a></div></article>
<article class="card"><span class="tag">Online · Human Tuner</span><h3>Tuning File Services</h3>
<div class="price">$59+ <small>Stage 1 from $59</small></div>
<ul><li>Hand-written files — never a database bot</li><li>Stage 1 &amp; 2, TCU tunes, DTC-off and solution files</li><li>Checksum included · most files within 2 working hours</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/tuning-file-service/">Tuning Details &amp; Calculator</a></div></article>
</div></div></section>

<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">How It Works</span><h2>Payment first — because it protects your module</h2>
<p>Our shipping address is sent to you only after payment — it is never published, for the security of customers' modules.</p></div>
{steps_html([("Message Us First", "Send your vehicle year / make / model, a photo of the module label (part number) and, for ECU work, the VIN."),
             ("Feasibility Check", "We confirm: supported, not supported, or supported with conditions. No payment link is sent for an unconfirmed job."),
             ("Pay", "Pay the service price plus your zone's return shipping. Payment received is what unlocks the next step."),
             ("Address Revealed", "You immediately receive our shipping address and packing instructions, matched to your shipping method."),
             ("Ship It", "Ship the module at your cost and send us the tracking number. We confirm arrival the same day.")])}
<p style="margin-top:22px">Typical total time including both shipping legs: GCC 3–7 days · Europe 8–16 days · USA 10–24 days. <a href="/how-it-works/">Full process &amp; timelines →</a></p>
</div></section>

<section><div class="wrap"><div class="split">
<div><span class="eyebrow">File Library · By Brand</span><h2>Toyota &amp; Lexus files — covered, section by section</h2>
<p>Our file library is organized by brand, and inside each brand by section: original (stock) files, tuning files, solutions and immobilizer. The Toyota &amp; Lexus section is live — Land Cruiser, Prado, Hilux, Fortuner, Camry and the Lexus range, on Denso ECUs.</p>
<p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="/toyota-files/">Browse the Toyota &amp; Lexus Section</a></p></div>
<div>{lib_nav("en")}<p style="margin-top:12px">Send the ECU label photo or the part number — we confirm your exact file before you pay anything.</p></div>
</div></div></section>

<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">Reviews</span><h2>What customers say</h2></div>
<div class="reviews-empty"><h3>Reviews are coming — from verified orders only</h3>
<p>We have just opened this worldwide service. Rather than invent testimonials, we will publish reviews here only from real, verified orders, with the customer's permission. Our work is already public on Instagram — judge us by the bench work we post every week.</p>
<p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="{IG_URL}" target="_blank" rel="noopener">See our work on Instagram</a></p></div>
</div></section>

<section><div class="wrap">
<div class="section-head"><span class="eyebrow">Common Questions</span><h2>Before you ask</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>Why is your address not shown?</h3><p>For the security of customers' modules, our shipping address is sent to you immediately after payment, matched to your shipping method. It is never published anywhere.</p></div>
<div class="note-box"><h3>What do I write on the customs form?</h3><p>Write: "Used auto part for repair and return" and declare the module's honest used value.</p></div>
<div class="note-box"><h3>What if my module is unrepairable?</h3><p>We retain the $25 bench fee stated up front, refund the balance, and return the module at your shipping cost.</p></div>
<div class="note-box"><h3>What warranty do I get?</h3><p>12 months on our work. If the same crash codes return because of our reset, we redo the reset free — you cover shipping.</p></div>
</div>
<p style="margin-top:20px"><a href="/faq/">All questions &amp; answers →</a></p>
</div></section>
{cta_band("en", "Ready when you are", "Send your module photos and details — we confirm support and your fixed price before you pay anything.", "Start an Order")}
"""
    return page("en", "home", "Advance Checkup — Mail-In SRS Airbag Module Reset & ECU Cloning Service",
                "Ship us your SRS airbag module or ECU from anywhere in the world. Bench reset, cloning & programming in Bahrain, 12-month warranty, returned by tracked courier.",
                body, org)

def en_srs():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "SRS Airbag Module Reset Service",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "54", "priceCurrency": "USD",
                         "description": "Standard SRS airbag module crash-data reset, mail-in. MCU / chip-replacement types $69."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Mail-In Service</span>
<h1>SRS Airbag Module Reset Service</h1>
<p>Crash data stored in your SRS module? Mail it to us — we clear the crash event on the bench and ship back <strong>your own module</strong>, plug-and-play, with a 12-month warranty.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">Order SRS Reset — $54</a><a class="btn btn-ghost" href="/pricing/">Full Price List</a></div>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/srs-module.webp" alt="Bosch SRS airbag module on the bench during a crash-data reset" loading="lazy"></div>
<div><h2>What the service includes</h2>
<ul class="check-list">
<li>Full crash-event data and hard-code clear on professional bench equipment</li>
<li>Module function check before return</li>
<li>Bench turnaround: <strong>24 hours from the day your module arrives</strong> (transit time is additional)</li>
<li>Photo confirmation when your module is on our bench and when it ships back</li>
<li><strong>12-month warranty on our reset work</strong> — if the same crash codes return due to our work, we redo the reset free (you cover shipping)</li>
</ul>
<h3 style="margin-top:26px">Pricing</h3>
<p><strong style="color:var(--gold)">$54</strong> — standard reset. Modules of the "MCU" type that need chip replacement are <strong style="color:var(--gold)">$69</strong> (+$15). We confirm which type yours is from your label photo <em>before</em> you pay.</p>
<p>Hardware-issue repair (corrosion, burnt tracks, previous bad repair) is quoted after inspection; the $25 bench fee is credited if you proceed with the repair.</p>
<div class="pay-row"><div><strong>Support confirmed? Pay here:</strong><p style="font-size:.93rem">Message us first to confirm support for your module — then pay here. These buttons pay the service price; return shipping for your zone is confirmed in writing in our reply and paid with it or as instructed.</p></div><div class="pay-btns">{pp_btn("en", "SRS Airbag Module Reset — Standard (mail-in)", 54)}<br>{pp_btn("en", "SRS Airbag Module Reset — MCU type (mail-in)", 69)}</div></div>
</div></div></div></section>
<section class="section-alt"><div class="wrap">
<h2>What this service does not do</h2>
<ul class="check-list x-list">
<li>A reset clears the module's memory. It does not repair deployed airbags, fired seat-belt pretensioners, damaged impact sensors, wiring faults, or a module with burnt / water-damaged electronics.</li>
<li>If your module has hardware damage, we tell you after inspection and quote the repair separately — you may decline and pay only the $25 bench fee.</li>
</ul>
<div class="callout warn" style="margin-top:26px"><p><strong>Ship the control module ONLY.</strong> Never send an airbag, inflator, steering wheel, or seat belt — those are regulated dangerous goods (Class 9, UN3268) and will be refused and returned at the sender's cost. Pack in an anti-static bag with padding, and write on the customs form: <strong>"Used auto part for repair and return"</strong>.</p></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>Return shipping by zone</h2><p>Charged at payment. You ship your module to us at your own cost — this table is the return leg. The 1-unit price applies to SRS jobs.</p></div>
{zone_table("en")}
<p style="margin-top:18px">Typical total time including both shipping legs: GCC 3–7 days · Europe 8–16 days · USA 10–24 days.</p>
</div></section>
{cta_band("en", "Message us first — it costs nothing", "Send a photo of your module label and your vehicle year / make / model. We confirm support before you pay or ship anything.", "Start an Order")}
"""
    return page("en", "srs-airbag-module-reset", "SRS Airbag Module Reset — Crash Data Cleared by Mail | Advance Checkup",
                "Crash data stored in your SRS module? Mail it to us — we clear the crash event on the bench and ship it back, plug-and-play, from $54 with a 12-month warranty.",
                body, svc)

def en_ecu():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "ECU Cloning & Programming Service",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "99", "priceCurrency": "USD",
                         "description": "Standard ECU cloning, mail-in. VIN programming $84; no-read recovery from $159."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Mail-In Service</span>
<h1>ECU Cloning &amp; Programming Service</h1>
<p>We clone your original ECU data onto your replacement unit — immobilizer, VIN and coding carried over — and return it plug-and-play in most applications. No dealer visit.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">Order ECU Cloning — $99</a><a class="btn btn-ghost" href="/how-it-works/">How It Works</a></div>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/ecu-board.webp" alt="ECU circuit board open on the bench during cloning" loading="lazy"></div>
<div><h2>Services &amp; prices</h2>
<div class="table-scroll"><table><tbody>
<tr><td>ECU cloning — standard (original reads normally; full data transfer to your donor)</td><td class="price-cell">$99</td></tr>
<tr><td>ECU VIN programming / virginising / setup (programming without cloning)</td><td class="price-cell">$84</td></tr>
<tr><td>No-read / fried original recovery (chip-off data recovery to donor)</td><td class="price-cell">$159–219</td></tr>
<tr><td>Bench / diagnostic fee — only if a unit proves unrepairable; balance refunded</td><td class="price-cell">$25</td></tr>
<tr><td>Immobilizer / key-data bench jobs (module + key supplied)</td><td class="price-cell">from $99</td></tr>
</tbody></table></div>
<ul class="check-list" style="margin-top:20px">
<li>Complete data transfer — immobilizer and VIN included</li>
<li>Bench verification before return, with photo updates</li>
<li>Bench turnaround: <strong>24–48 hours from arrival</strong></li>
<li><strong>12-month warranty</strong> on our programming work</li>
<li>No-read recovery is quoted by case after inspection — from $159, up to $219</li>
</ul>
<div class="pay-row"><div><strong>Clone confirmed? Pay here:</strong><p style="font-size:.93rem">Message us first with both part numbers — then pay here. These buttons pay the service price; return shipping (2-unit column) is confirmed in writing in our reply. No-read recovery ($159–219) is quoted per case first — no button, by design.</p></div><div class="pay-btns">{pp_btn("en", "ECU Cloning — Standard (mail-in)", 99)}<br>{pp_btn("en", "ECU VIN Programming / Virginising", 84)}</div></div>
</div></div></div></section>
<section class="section-alt"><div class="wrap">
<h2>Honest limits</h2>
<ul class="check-list x-list">
<li>Cloning cannot repair a donor ECU with hardware faults, and cannot fix mechanical or wiring problems on the vehicle.</li>
<li>Some vehicles may still need a key relearn or adaptation after installation — we tell you for your model before you order, not after.</li>
<li>If a no-read ECU's data cannot be recovered, you pay only the $25 bench fee — the balance is refunded.</li>
</ul>
<p style="margin-top:18px">Return shipping for ECU jobs uses the <strong>2-unit</strong> column (both modules come back to you) — see the <a href="/pricing/">pricing page</a>.</p>
</div></section>
{cta_band("en", "Send both part numbers first", "Message us with the original and donor part numbers plus the VIN — we confirm the clone is possible before you pay.", "Start an Order")}
"""
    return page("en", "ecu-cloning", "ECU Cloning & Programming — Mail-In, Plug-and-Play | Advance Checkup",
                "We clone your original ECU data onto your replacement unit — immobilizer, VIN and coding carried over. Mail-in service from $99, no-read recovery available.",
                body, svc)

def en_files():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "Online ECU File Services",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "25", "priceCurrency": "USD",
                         "description": "SRS crash-data reset from your dump file, $25. ECU file clone $49, immo-off / virgin file $39, file diagnosis $15 credited."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Online · No Shipping</span>
<h1>Online File Services</h1>
<p>Already have a programmer tool and can read the dump yourself? Send us the <strong>file</strong> online instead of the module. We edit it and return it by email — digital delivery, nothing to ship, no customs, no waiting. This is a technician-to-technician service: you read the file, we work on the data, you write it back.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">Send a File Request</a></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap">{lib_nav("en")}<p style="margin-top:12px">Our file library is organized by brand and by the sections above. The <a href="/toyota-files/">Toyota &amp; Lexus section</a> is live — original files, tuning files, solutions and immobilizer coverage by model and engine.</p></div></section>
<section><div class="wrap"><div class="grid grid-2">
<article class="card"><h3>A · SRS Crash-Data Reset — From Your Dump File</h3><div class="price">$25 <small>flat — fixed before you pay</small></div>
<ul><li>You read the EEPROM / MCU dump from the SRS module with your own programmer and send us the file</li><li>We clear the stored crash-event data and hard codes from the data — the module never leaves your workshop</li><li>Edited file returned by email, ready for you to write back with your tool</li><li>Send the full, original read — not a partial read and not a previously modified file</li></ul><div class="card-foot">{pp_btn("en", "SRS File Reset — crash data cleared from your dump file", 25, ship=False)}</div></article>
<article class="card"><h3>B · ECU File Clone / Transfer</h3><div class="price">$49 <small>flat — fixed before you pay</small></div>
<ul><li>Send two files: the read from the original ECU and the read from the donor / target ECU</li><li>We transfer immobilizer, VIN and configuration data from the original file into the target file</li><li>Edited target file returned by email — you write it to the donor and fit it</li><li>Tell us both part numbers and the vehicle details with your request</li></ul><div class="card-foot">{pp_btn("en", "ECU File Clone / Transfer", 49, ship=False)}</div></article>
<article class="card"><h3>C · ECU File Diagnosis / Check</h3><div class="price">$15 <small>credited in full toward the repair</small></div>
<ul><li>Send a dump file and describe the symptom or fault codes you are chasing</li><li>We inspect the file for corruption, checksum problems and data faults, and report what we find</li><li>An honest answer if the fault is not in the file — a check is a diagnosis, not a repair</li><li>If the file can be fixed, we quote the repair separately before doing any work</li></ul><div class="card-foot">{pp_btn("en", "ECU File Diagnosis — credited toward your repair", 15, ship=False)}</div></article>
<article class="card"><h3>D · Immo-Off / Virgin File Preparation</h3><div class="price">$39 <small>flat — fixed before you pay</small></div>
<ul><li>Send the dump read from your ECU — we prepare an immo-off file, or a virgin (factory-state) file, from your own data</li><li>For module replacement, all-keys-lost recovery and bench setup work where the immobilizer data must be removed or reset</li><li>Edited file returned by email, ready for you to write back with your tool</li><li>Tell us the ECU part number and the vehicle details with your request</li></ul><div class="card-foot">{pp_btn("en", "Immo-Off / Virgin File Preparation", 39, ship=False)}</div></article>
</div></div></section>
<section style="padding:0 0 8px"><div class="wrap"><div class="note-box"><h3>Paying with the PayPal buttons</h3><p>A PayPal button pays that service's fixed price and starts your job immediately — we email you the upload route after payment. Not sure your file is supported? Send the request form first, or start with the $15 diagnosis (credited in full toward the repair).</p></div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>How the file service works</h2><p>The same payment-first protection as our mail-in service: we never ask you to send a file before your job is confirmed and paid.</p></div>
{steps_html([("Send the Request Form", "Fill in the request form with your vehicle, part number and the service you want. Do not send any file yet."),
             ("Feasibility + Quote", "We reply by email: supported or not, and the exact price. No payment is taken for an unconfirmed job."),
             ("Pay", "Pay the quoted price. Payment received is what unlocks the upload step."),
             ("Upload Your File", "We email you the upload route: reply with the dump attached (up to ~20 MB), or send a WeTransfer / Google Drive link for larger files."),
             ("Edited File Returned", "Your edited file comes back by email — same working day in most cases. Write it back, refit, and test.")])}
<div class="grid grid-2" style="margin-top:30px">
<div class="note-box"><h3>What you need before ordering</h3><ul class="check-list">
<li>A programmer / EEPROM tool that can read — and later write — your module's memory</li>
<li>The exact part number from the module label, plus vehicle year / make / model</li>
<li>Basic chip-handling or clip skills where the memory cannot be read in-circuit</li></ul>
<p style="margin-top:10px">Cannot read the file yourself? Use our <a href="/srs-airbag-module-reset/">mail-in service</a> instead — same bench, same 12-month warranty.</p></div>
<div class="note-box"><h3>Your files stay yours</h3><p>Your files are your property. We use them only for the service you ordered, work on copies (never your original in place), and delete the original and edited files from our systems <strong>30 days after delivery</strong> unless you ask us to keep them for warranty support. We never share, sell or reuse customer files.</p></div>
</div></div></section>
{cta_band("en", "Fixed price before you pay", "Every file-service price above is flat and confirmed in your quote — no surprises after you send the file.", "Send a File Request")}
"""
    return page("en", "online-file-services", "Online ECU File Services — SRS Reset, File Clone & Immo-Off from Your Dump",
                "Send us your EEPROM/flash dump — get back a reset SRS file, a cloned ECU file or an immo-off file by email. Feasibility checked before you pay, from $25.",
                body, svc)

def en_tuning():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "Tuning File Service",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "59", "priceCurrency": "USD",
                         "description": "Hand-written Stage 1 tuning file from $59. Checksum included; most files within 2 working hours, Sat–Thu 09:00–21:00 Bahrain time."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Online · Written By A Human Tuner</span>
<h1>Tuning File Service</h1>
<p>Tuning files written by a human tuner — not a database bot. Every file is built on <strong>your</strong> original read, checked by hand, and delivered checksum-corrected, ready to write. Gulf-spec cars, odd software versions, and the files the automated services reject with "no match" — that is exactly where a human earns his fee.</p>
</div></section>
<section><div class="wrap">
<div class="callout warn"><p><strong>⚖ Deletes: Off-Road / Motorsport / Export Use Only.</strong> DPF, EGR, AdBlue / SCR, OPF / GPF, NOx and lambda / O2 delete options (marked ◆ in the order form) are supplied <strong>exclusively</strong> for vehicles used off public roads, in motorsport, or for export to markets where they are permitted. Disabling emissions equipment on a road-going vehicle is unlawful in many countries, and responsibility for compliance with your local law is yours. Delete options require the confirmation checkbox in the order form — they cannot be ordered without it.</p></div>
<div class="grid grid-2" style="margin-top:30px">
<div class="note-box"><h3>Why a human, not a bot</h3><ul class="check-list">
<li>A named, accountable expert builds and verifies every file by hand — you deal with the person who made your file</li>
<li>Gulf-market calibrations, fuel and heat profiles differ from the EU files the bots are trained on — we bench these ECUs daily</li>
<li>Odd software versions the signature-matchers reject are our normal work, not a dead end</li>
<li>Support in English &amp; Arabic, in Gulf working hours, from the tuner himself</li>
<li>Combine a tune with immo, clone or SRS file work in one order — one roof, one expert</li></ul></div>
<div class="note-box"><h3>Included with every file</h3><ul class="check-list">
<li>Checksum correction — included in every file, ready to write; never a paid extra here</li>
<li>Your file checked against your original before delivery</li>
<li>Write-back notes listing every option applied, one by one</li>
<li>One revision included within 7 days of delivery — drivability adjustments on the same vehicle and file</li>
<li>Your original and delivered files kept on record, so a revision or repeat order starts from history, not from zero</li></ul></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>How the tuning service works</h2></div>
{steps_html([("Build Your File", "Tick your options in the form below — the estimated total updates live as you go. No file upload at this step."),
             ("Paid Diagnosis — $15", "We identify your software, confirm every ticked option is possible, and fix the final price. The $15 is credited in full toward your job."),
             ("Pay", "We send a PayPal payment link for the confirmed total, minus your diagnosis credit. No work starts before payment clears."),
             ("Upload Route Revealed", "After payment we email the upload route: reply with your original read attached, or send a WeTransfer / Drive link for large files."),
             ("Delivered + Revision Window", "Your file returns by email with write-back notes — standard files within 2 working hours. One revision is included within 7 days.")])}
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>Build your file — live price</h2><p>Prices are per ECU / TCU file, in USD. Reading and writing are your tool and your labour. Checksum correction is included in every file.</p></div>
<div style="margin-bottom:22px">{lib_nav("en")}<p style="margin-top:10px;font-size:.93rem">The menu below follows the same library sections: power tuning, <strong>Solutions</strong> (DPF · EGR · AdBlue · DTC Off · Vmax) and <strong>Immobilizer</strong>. Brand coverage — starting with <a href="/toyota-files/">Toyota &amp; Lexus</a> — lives in the file library.</p></div>
{calculator("en")}
<div class="grid grid-2" style="margin-top:34px">
<div class="note-box"><h3>File requirements</h3><ul class="check-list">
<li>A complete original read of YOUR ECU — .bin / .ori / .mpc / .fls / .zip. No already-tuned files; if the car was tuned before, say so and the diagnosis will sort it out</li>
<li>Tool used + read type (OBD / Bench / Boot) — any professional tool: KESS3, Autotuner, FLEX, CMD, Dimsport, PCMFlash, FoxFlash, bFlash, K-TAG…</li>
<li>Vehicle + ECU details; a photo of the ECU label is accepted and encouraged</li>
<li>Stage 2: hardware modification list · Stage 3: datalogs are required before quoting</li>
<li>Immo Off: donor / original reads as applicable, plus the use-case field in the form</li>
<li>Need checksum correction only, with no other work? $15 as a standalone service</li></ul></div>
<div class="note-box"><h3>Turnaround, revisions &amp; refunds</h3><ul class="check-list">
<li>Standard files <strong>within 2 working hours</strong> — most within 30–60 minutes. Stage 2 / Stage 3 and unusual ECUs: same working day</li>
<li>Working hours: <strong>Saturday–Thursday, 09:00–21:00 Bahrain time (GMT+3)</strong>. Orders paid outside hours are first in the queue next working morning</li>
<li>One revision included within 7 days of delivery, for drivability adjustments on the same vehicle and file</li>
<li>If our file is at fault and we cannot fix it: full refund of that job</li>
<li>An option that proves impossible on your software: that option refunded in full, the rest delivered</li>
<li>Corrupt, incomplete or already-modified original: the job converts to the $15 diagnosis outcome and the balance is refunded</li>
<li>Writing is done with your own tool at your risk — a bad write is not a bad file. We support write-back with notes and recovery guidance where the tool allows</li>
<li>E85 flex-fuel conversion: quoted per job</li></ul></div>
</div></div></section>
"""
    return page("en", "tuning-file-service", "Tuning File Service — Stage 1 & 2, TCU, DTC-Off Files by a Human Tuner",
                "Hand-written tuning files — Stage 1 from $59, Stage 2, TCU tunes and solution files. Checksum included; most files within 2 working hours.",
                body, svc)

def en_how():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">The Process</span>
<h1>How It Works</h1>
<p>Five steps: send photos first, get a fixed confirmation, pay, ship your module (our address is revealed after payment), we restore it on the bench and return it tracked.</p>
</div></section>
<section><div class="wrap">
{steps_html([("Message Us First", "Send your vehicle year / make / model, a photo of the module label (part number) and, for ECU work, the VIN — via the request form, email or WhatsApp."),
             ("Feasibility Check", "We confirm: supported, not supported, or supported with conditions. No payment link is sent for an unconfirmed job."),
             ("Pay", "Pay the service price plus your zone's return shipping by PayPal (cards accepted via PayPal). Payment received is what unlocks the next step."),
             ("Address Revealed", "You immediately receive our shipping address and packing instructions, matched to your shipping method (postal or express courier)."),
             ("Ship It", "Ship the module at your cost and send us the tracking number. We confirm arrival the same day it lands.")])}
<div class="callout" style="margin-top:28px"><p><strong>Why payment first?</strong> Two reasons, both for your protection: it keeps our address — where customers' valuable modules gather — off the public internet, and it means a module is only ever in transit for a confirmed, paid job with a fixed price. Nothing about your job changes after you pay: the price was fixed in writing before payment.</p></div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>On the bench</h2></div>
<div class="grid grid-3">
<div class="card"><h3>Arrival &amp; photos</h3><p>We confirm arrival the same day and photograph your module on our bench — you see exactly where your module is.</p></div>
<div class="card"><h3>Bench turnaround</h3><p>SRS reset: <strong>24 hours</strong> from arrival. ECU cloning / programming: <strong>24–48 hours</strong>. No-read recovery: on a quoted window. File services: within 2 working hours (Sat–Thu 09:00–21:00 Bahrain) for standard tuning files; most file-service jobs the same working day.</p></div>
<div class="card"><h3>Tracked return</h3><p>Your module returns by tracked courier, charged by zone at payment. Photo confirmation when it ships back, with the tracking number.</p></div>
</div>
<h3 style="margin-top:34px">Typical total time, door to door</h3>
<div class="table-scroll"><table><thead><tr><th>Your region</th><th>Typical total (both shipping legs + bench)</th></tr></thead><tbody>
<tr><td>GCC</td><td>3–7 days</td></tr>
<tr><td>Europe / UK</td><td>8–16 days</td></tr>
<tr><td>USA / Canada</td><td>10–24 days</td></tr>
</tbody></table></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>Packing &amp; shipping rules</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>Pack it right</h3><ul class="check-list">
<li>Anti-static bag plus padding, module only</li>
<li>Put your name, order number and return address inside the box</li>
<li>Send us the tracking number once shipped</li>
<li>Customs wording: <strong>"Used auto part for repair and return"</strong> — declare the module's honest used value</li></ul></div>
<div class="note-box"><h3>Never ship these</h3><ul class="check-list x-list">
<li>Airbags or airbag inflators / cushions</li>
<li>Seat-belt pretensioners or complete seat belts</li>
<li>Steering wheels with an airbag fitted</li>
<li>Any module still attached to a pyrotechnic part</li></ul>
<p style="margin-top:10px">Those parts are regulated dangerous goods (Class 9, UN3268). A parcel arriving with one will be refused and returned at the sender's cost. The electronic control module on its own is ordinary electronics and ships worldwide as a normal parcel.</p></div>
</div></div></section>
{cta_band("en", "Start with a photo of the label", "That one photo lets us confirm support and fix your price — before you pay or ship anything.", "Start an Order")}
"""
    return page("en", "how-it-works", "How It Works — Ship, Pay, We Restore, We Ship Back | Advance Checkup",
                "Five steps: send photos first, get a fixed quote, pay, ship your module (address revealed after payment), we restore it on the bench and return it tracked.",
                body)

def en_pricing():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Pricing</span>
<h1>Every price, published</h1>
<p>Fixed published prices — no hidden charges. Return shipping is added at payment by zone (table below). You pay inbound shipping to us at your own cost, as is standard in this trade.</p>
</div></section>
<section><div class="wrap">
<h2 style="margin-bottom:18px">Mail-in services (USD)</h2>
<div class="table-scroll"><table><thead><tr><th>Service</th><th>Details</th><th>Price</th></tr></thead><tbody>
<tr><td>SRS airbag module reset — standard</td><td>Crash data + hard codes cleared, function check</td><td class="price-cell">$54</td></tr>
<tr><td>SRS reset — MCU / chip-replacement type</td><td>Modules that need chip-level work</td><td class="price-cell">$69</td></tr>
<tr><td>SRS hardware-issue repair</td><td>Corrosion, burnt tracks, previous bad repair — quoted after inspection; bench fee credited if repaired</td><td class="price-cell">Quote</td></tr>
<tr><td>ECU cloning — standard</td><td>Original reads normally; full data transfer to your donor</td><td class="price-cell">$99</td></tr>
<tr><td>ECU VIN programming / virginising / setup</td><td>Programming without cloning</td><td class="price-cell">$84</td></tr>
<tr><td>ECU no-read / fried original recovery</td><td>Chip-off data recovery to donor — quoted by case after inspection</td><td class="price-cell">$159–219</td></tr>
<tr><td>Bench / diagnostic fee</td><td>Applies when a module proves unrepairable — balance is refunded</td><td class="price-cell">$25</td></tr>
<tr><td>Immobilizer / key-data bench jobs</td><td>Module + key supplied — priced per job</td><td class="price-cell">from $99</td></tr>
</tbody></table></div>
<h2 style="margin:38px 0 18px">Online file services (USD)</h2>
<div class="table-scroll"><table><thead><tr><th>Service</th><th>Details</th><th>Price</th></tr></thead><tbody>
<tr><td>SRS crash-data reset — from your dump file</td><td>Edited file returned by email</td><td class="price-cell">$25</td></tr>
<tr><td>ECU file clone / transfer</td><td>Immo, VIN and configuration transferred to your target file</td><td class="price-cell">$49</td></tr>
<tr><td>Immo-off / virgin file preparation</td><td>Prepared from your own dump</td><td class="price-cell">$39</td></tr>
<tr><td>ECU file diagnosis / check</td><td>Credited in full toward the repair if you proceed with us</td><td class="price-cell">$15</td></tr>
</tbody></table></div>
<h2 style="margin:38px 0 18px">Tuning files (USD)</h2>
<div class="table-scroll"><table><thead><tr><th>Service</th><th>Details</th><th>Price</th></tr></thead><tbody>
<tr><td>Stage 1 — Diesel</td><td>Stock hardware · checksum included</td><td class="price-cell">$59</td></tr>
<tr><td>Stage 1 — Petrol</td><td>Stock hardware · checksum included</td><td class="price-cell">$79</td></tr>
<tr><td>ECO Tuning</td><td>Economy / drivability calibration</td><td class="price-cell">$59</td></tr>
<tr><td>Diesel Bundle</td><td>Stage 1 + DPF Off + EGR Off</td><td class="price-cell">$99</td></tr>
<tr><td>Stage 2</td><td>Hardware list required</td><td class="price-cell">$129</td></tr>
<tr><td>Stage 3 / Custom</td><td>Built from your datalogs — quoted after diagnosis</td><td class="price-cell">from $199</td></tr>
<tr><td>TCU Full Tune</td><td>$49 when added to a stage</td><td class="price-cell">$59</td></tr>
<tr><td>Solutions &amp; options</td><td>DTC Off $35 · DPF / EGR Off $45 · AdBlue Off $65 · Immo Off $49 · Pops &amp; Bangs $59 · Launch Control $59 · Hardcut $49 — full menu in the live calculator</td><td class="price-cell"><a href="/tuning-file-service/">Calculator →</a></td></tr>
<tr><td>Paid file diagnosis</td><td>Credited in full toward your tuning job</td><td class="price-cell">$15</td></tr>
</tbody></table></div>
<div class="note-box" style="margin-top:38px"><h3>Digital files — delivery &amp; refunds</h3><p>Files in stock are delivered by instant automatic download after payment; files sourced to order are delivered by secure link within a few working hours (same working day). Digital files are non-refundable once downloaded. If a file is wrong for your ECU or arrives corrupt, we verify it against your original read and replace or repair it — the remedy is a corrected file.</p></div>
<h2 style="margin:38px 0 18px">Return shipping by zone (USD)</h2>
<p style="margin-bottom:16px">Charged at payment, by zone. The 1-unit price covers a single module (SRS and VIN jobs); the 2-unit price covers ECU cloning and recovery, where both modules come back to you. Shipping your module <strong>to us</strong> is always at your own cost — this table is the return leg only.</p>
{zone_table("en")}
</div></section>
{cta_band("en", "Your price is fixed before you pay", "Message us with your module label photo — we confirm the exact total, including your zone's return shipping, in writing.", "Start an Order")}
"""
    return page("en", "pricing", "Prices — SRS Reset, ECU Cloning, File & Tuning Services | Advance Checkup",
                "Fixed published prices: SRS reset $54, ECU cloning $99, file services from $15, tuning files from $59 — plus the return-shipping table for your zone.",
                body)

FAQS_EN = [
    ("Why is your address not shown on this page?",
     "For the security of customers' modules, our shipping address is sent to you immediately after payment, matched to your shipping method (postal or express courier). It is never published anywhere."),
    ("What do I write on the customs form?",
     "Write: \"Used auto part for repair and return\" and declare the module's honest used value. Single repair modules declared under BHD 100 in value generally clear Bahrain customs without duty or VAT. On the return leg, check your own country's rule for goods returning after repair."),
    ("Who pays for shipping?",
     "You pay shipping both ways, which is the standard in this trade: inbound at your own cost with any carrier you choose, and return shipping charged at payment by zone (see the pricing page). Trade customers may instead provide a prepaid return label or courier account number."),
    ("What if my module turns out to be unrepairable?",
     "We retain the $25 bench fee stated up front, refund the balance, and return the module at your shipping cost. If a no-read ECU's data cannot be recovered, the same rule applies — you pay only the bench fee."),
    ("What warranty do I get?",
     "12 months on our work. If the same crash codes return because of our reset, we redo the reset free — you cover shipping. Programming work carries the same 12-month warranty on the programming itself."),
    ("How should I pack the module?",
     "Anti-static bag plus padding, module only (never airbags, inflators, pretensioners or steering wheels — regulated dangerous goods). Put your name, order number and return address inside the box, and send us the tracking number once shipped."),
    ("Do you support my car?",
     "Support depends on the exact module, not just the car brand. Send us a photo of the module label and your vehicle details before ordering — we confirm support before you pay or ship anything."),
    ("Can you work from a file instead of the physical module?",
     "Yes — see our Online File Services. If you have a programmer tool and can read the EEPROM/MCU dump yourself, you send us the file after payment and we return the edited file by email, usually the same working day. No shipping, no customs. If you cannot read the file, the mail-in service is the right route."),
    ("How long does everything take?",
     "Bench time: SRS reset 24 hours from arrival; ECU cloning 24–48 hours; tuning files within 2 working hours (Sat–Thu 09:00–21:00 Bahrain time). Transit is additional: typical totals are GCC 3–7 days, Europe 8–16 days, USA 10–24 days including both shipping legs."),
    ("How do I pay?",
     "By PayPal — cards are accepted through PayPal. We send the payment link only after your job is confirmed and the price fixed in writing. No file is requested, and no module should be shipped, before payment."),
    ("What happens to my files afterwards?",
     "Your files are your property. We use them only for the service you ordered, and we delete the original and edited files from our systems 30 days after delivery unless you ask us to keep them for warranty support. We never share or reuse customer files."),
    ("Can I talk to you in Arabic?",
     "Yes — support in English and Arabic, from the same person who does the work. Email, WhatsApp and the request form all work in both languages; the Arabic version of this site is one tap away at the top of every page."),
    ("Are digital files refundable?",
     "No — digital files are non-refundable once downloaded; a downloaded file cannot be returned. If the file you received is wrong for your ECU or arrives corrupt, send us your own original read: we verify it against the file we supplied and replace or repair the file until it matches your ECU. The remedy for a wrong or corrupt file is a corrected file, not a refund."),
]

def faq_html(items):
    return "".join(f'<div class="faq-item"><details><summary>{q}</summary><div class="faq-body"><p>{a}</p></div></details></div>' for q, a in items)

def en_faq():
    schema = ld({"@context": "https://schema.org", "@type": "FAQPage",
                 "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS_EN]})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">FAQ</span>
<h1>Frequently Asked Questions</h1>
<p>Straight answers on turnaround, shipping, warranty, what to send (module only — never inflators), and how payment-first protects you.</p>
</div></section>
<section style="padding-top:26px"><div class="wrap" style="max-width:860px">
{faq_html(FAQS_EN)}
</div></section>
{cta_band("en", "Question not answered here?", "Message us — the person who answers is the person who does the work.", "Contact Us")}
"""
    return page("en", "faq", "FAQ — SRS Reset, ECU Cloning & File Services | Advance Checkup",
                "Answers on turnaround, shipping zones, warranty, what to send (module only — never inflators), and how payment-first protects you.",
                body, schema)

def en_about():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">About</span>
<h1>Advance Checkup — Bahrain</h1>
<p>Car computer programming specialists: ECU work, SRS airbag systems, and immobilizer &amp; key programming — the electronic heart of the modern car, serviced on a professional bench.</p>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/work-isuzu.webp" alt="Advance Checkup at work on a vehicle in Bahrain" loading="lazy"></div>
<div>
<h2>What we do</h2>
<p>Advance Checkup is a Bahrain-based car-computer programming practice. The work is electronic, precise and bench-based: reading, repairing, cloning and programming the modules that run today's cars — engine ECUs, SRS airbag modules, immobilizer and key data.</p>
<p style="margin-top:12px">The worldwide mail-in and online file services on this site are the same bench, the same tools and the same hands that serve workshops and car owners across Bahrain — opened to customers anywhere in the world. You deal directly with the person who does your work, in English or Arabic.</p>
<h3 style="margin-top:24px">Our specialisms</h3>
<ul class="check-list">
<li>ECU cloning, programming and data recovery</li>
<li>SRS airbag module crash-data reset</li>
<li>Immobilizer &amp; key programming</li>
<li>Online file services and hand-written tuning files for workshops and tuners</li>
</ul>
<h3 style="margin-top:24px">How we work</h3>
<ul class="check-list">
<li>Feasibility confirmed before payment — never after</li>
<li>Fixed prices, published on this site</li>
<li>Photo updates while your module is on our bench</li>
<li>12-month warranty on our reset and programming work</li>
<li>Your files and data are yours — deleted 30 days after delivery</li>
</ul>
<p style="margin-top:18px">Follow the daily bench work on Instagram: <a href="{IG_URL}" target="_blank" rel="noopener">@advance_checkup</a>.</p>
</div></div></div></section>
{cta_band("en", "Put our bench to work", "Send your module details — we confirm support and price before anything is paid or shipped.", "Start an Order")}
"""
    return page("en", "about", "About — Advance Checkup, Bahrain Car Computer Programming Specialists",
                "Bahrain car-computer programming specialists: ECU cloning, SRS reset, immobilizer & key programming — now serving customers worldwide by mail and online.",
                body)

def en_contact():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Contact</span>
<h1>Start an Order</h1>
<p>Send your module photos and details for a feasibility check and a fixed price. All enquiries: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
<section style="padding-top:30px"><div class="wrap"><div class="grid grid-3">
<article class="card"><h3>Request Form</h3><p>The fastest route: the form asks for exactly what we need — vehicle, part number, service wanted. We reply by email with your confirmation and fixed price.</p><div class="card-foot"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">Open the Request Form</a></div></article>
<article class="card"><h3>Email</h3><p>Write to us directly, in English or Arabic. Include a photo of the module label whenever you can — it speeds up your confirmation.</p><div class="card-foot"><a class="btn btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a></div></article>
<article class="card"><h3>WhatsApp</h3><p>Message the workshop on WhatsApp during working hours for quick questions about support and shipping.</p><div class="card-foot"><a class="btn btn-wa" href="{WA_LINK}" target="_blank" rel="noopener">{WA_DISP}</a></div></article>
</div>
<div class="grid grid-2" style="margin-top:24px">
<div class="note-box"><h3>Working hours</h3><p>Saturday–Thursday, 09:00–21:00 Bahrain time (GMT+3). Orders and messages received outside hours are first in the queue the next working morning.</p></div>
<div class="note-box"><h3>Before you write</h3><ul class="check-list">
<li>Vehicle year / make / model</li>
<li>A photo of the module label (part number)</li>
<li>For ECU work: the VIN, and the donor part number if you have it</li>
<li>Do not send any file, and do not ship any module, before your job is confirmed and paid</li>
</ul></div>
</div></div></section>
"""
    return page("en", "contact", "Start an Order — Advance Checkup",
                "Send your module photos and details for a free feasibility check and fixed quote. All enquiries: advancecheckup.bh@outlook.com.",
                body)

# ---------------- AR pages ----------------
def ar_home():
    org = business_ld("خدمة بريد عالمية لتصفير كمبيوترات الإيرباق SRS واستنساخ وبرمجة كمبيوترات ECU من البحرين.")
    body = f"""
<section class="hero"><div class="wrap hero-grid">
<div>
<span class="eyebrow">خدمة بريد عالمية · البحرين</span>
<h1>اشحن لنا كمبيوترك.<br>نصلّحه <span class="gold">— ونرجّعه لك.</span></h1>
<p>تصفير بيانات الحوادث لكمبيوترات الإيرباق SRS واستنساخ وبرمجة كمبيوترات السيارات ECU على أجهزة طاولة عمل احترافية في البحرين، ويرجع لك أينما كنت في العالم. ترسل كمبيوترك أنت — ويرجع لك نفس كمبيوترك، تركّب ويشتغل مباشرة.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">ابدأ طلبًا</a><a class="btn btn-ghost" href="/ar/pricing/">شاهد الأسعار</a></div>
</div>
<div class="hero-media"><img src="/assets/img/srs-module.webp" alt="كمبيوتر إيرباق Bosch على طاولة العمل أثناء تصفير بيانات الحادث" width="720" height="1280"><span class="hero-badge">شغل حقيقي من طاولة عملنا — صور ورشتنا نفسها</span></div>
</div></section>

<div class="trust-strip"><div class="wrap trust-grid">
<div class="trust-item"><span class="t-num">24 ساعة</span><span class="t-lab">تنفيذ تصفير SRS على الطاولة</span></div>
<div class="trust-item"><span class="t-num">24–48 ساعة</span><span class="t-lab">تنفيذ شغل ECU على الطاولة</span></div>
<div class="trust-item"><span class="t-num">12 شهرًا</span><span class="t-lab">ضمان على عملنا</span></div>
<div class="trust-item"><span class="t-num">عربي · EN</span><span class="t-lab">دعم بالعربية والإنجليزية</span></div>
</div></div>

<section><div class="wrap">
<div class="section-head"><span class="eyebrow">وش نسوي</span><h2>أربع خدمات، طاولة عمل وحدة، وخبير واحد مسؤول</h2>
<p>هذه خدمة إصلاح لقطعتك أنت — وليست بيع قطعة. راسلنا قبل الطلب بصورة ملصق الكمبيوتر عشان نؤكد الدعم أولًا.</p></div>
<div class="grid grid-2">
<article class="card"><div class="card-media"><img src="/assets/img/srs-bench.webp" alt="كمبيوتر إيرباق موصّل على طاولة العمل" loading="lazy"></div>
<span class="tag">بالبريد</span><h3>تصفير كمبيوتر الإيرباق SRS</h3>
<div class="price">$54 <small>قياسي · أنواع MCU بسعر $69</small></div>
<ul><li>مسح كامل لبيانات الحادث والأعطال المسجلة على طاولة العمل</li><li>يعود إليك نفس كمبيوترك — تركّب ويشتغل مباشرة دون برمجة عند الوكيل</li><li>ضمان 12 شهرًا على عملنا في إعادة الضبط</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/srs-airbag-module-reset/">تفاصيل تصفير SRS</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/ecu-board.webp" alt="لوحة كمبيوتر ECU أثناء شغل الاستنساخ على الطاولة" loading="lazy"></div>
<span class="tag">بالبريد</span><h3>استنساخ وبرمجة كمبيوترات ECU</h3>
<div class="price">$99 <small>قياسي · برمجة VIN بسعر $84</small></div>
<ul><li>نقل البيانات كاملة إلى الكمبيوتر البديل — بما فيها الإيموبلايزر ورقم الشاصي</li><li>استرجاع كمبيوتر لا يقرأ / محترق يبدأ من $159</li><li>ضمان 12 شهرًا على عملنا في البرمجة</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/ecu-cloning/">تفاصيل استنساخ ECU</a></div></article>
<article class="card"><span class="tag">أونلاين · بدون شحن</span><h3>خدمات الملفات أونلاين</h3>
<div class="price">$15–49 <small>من ملف الذاكرة عندك</small></div>
<ul><li>تصفير SRS من ملف $25 · استنساخ ملف ECU بسعر $49 · إلغاء إيمو / Virgin بسعر $39</li><li>فحص ملف $15 — تُخصم كاملة من سعر الإصلاح</li><li>يرجع الملف المعدّل بالإيميل — بدون أي شحن</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/online-file-services/">تفاصيل خدمات الملفات</a></div></article>
<article class="card"><span class="tag">أونلاين · تيونر بشري</span><h3>خدمات ملفات التيون</h3>
<div class="price">$59+ <small>Stage 1 يبدأ من $59</small></div>
<ul><li>ملفات مكتوبة يدويًا — مو بوت قواعد بيانات</li><li>Stage 1 و2، تيون قير TCU، حذف DTC وحلول</li><li>المجموع الاختباري مشمول · أغلب الملفات خلال ساعتَي عمل</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/tuning-file-service/">تفاصيل التيون والحاسبة</a></div></article>
</div></div></section>

<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">كيف نعمل</span><h2>الدفع أولًا — لأنه يحمي كمبيوترك</h2>
<p>عنوان الشحن يُرسل لك بعد الدفع فقط — لا يُنشر أبدًا، حفاظًا على أمان كمبيوترات العملاء.</p></div>
{steps_html([("راسلنا أولًا", "أرسل نوع السيارة وموديلها وسنتها، وصورة ملصق الكمبيوتر (رقم القطعة)، ورقم الشاصي لشغل الكمبيوترات."),
             ("فحص الجدوى", "نؤكد لك: مدعوم، أو غير مدعوم، أو مدعوم بشروط. لا نرسل رابط دفع لشغل غير مؤكد."),
             ("ادفع", "ادفع سعر الخدمة + شحن الإرجاع لمنطقتك. وصول الدفع هو ما يفتح الخطوة التالية."),
             ("يصلك العنوان", "يصلك عنوان الشحن وتعليمات التغليف فورًا، حسب وسيلة شحنك (بريد أو شركة شحن سريع)."),
             ("اشحن القطعة", "اشحن على حسابك وأرسل لنا رقم التتبع. نؤكد الاستلام في نفس اليوم.")])}
<p style="margin-top:22px">المدة الكلية المعتادة شاملة الشحن بالاتجاهين: الخليج 3–7 أيام · أوروبا 8–16 يومًا · أمريكا 10–24 يومًا. <a href="/ar/how-it-works/">العملية كاملة والمدد ←</a></p>
</div></section>

<section><div class="wrap"><div class="split">
<div><span class="eyebrow">مكتبة الملفات · حسب الشركة</span><h2>ملفات تويوتا ولكزس — تغطية قسمًا بقسم</h2>
<p>مكتبة الملفات عندنا منظمة حسب الشركة، وداخل كل شركة حسب القسم: ملفات أصلية (Stock)، ملفات تيون، حلول، وإيموبلايزر. قسم تويوتا ولكزس شغال — لاند كروزر وبرادو وهايلكس وفورتشنر وكامري وموديلات لكزس، على كمبيوترات Denso.</p>
<p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="/ar/toyota-files/">تصفح قسم تويوتا ولكزس</a></p></div>
<div>{lib_nav("ar")}<p style="margin-top:12px">أرسل صورة ملصق الكمبيوتر أو رقم القطعة — نؤكد ملفك الدقيق قبل ما تدفع أي شيء.</p></div>
</div></div></section>

<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">آراء العملاء</span><h2>وش يقول عملاؤنا</h2></div>
<div class="reviews-empty"><h3>الآراء جاية — من طلبات موثقة فقط</h3>
<p>فتحنا هالخدمة العالمية من قريب. وبدل ما نخترع آراء، بننشر هنا آراء من طلبات حقيقية موثقة فقط وبإذن أصحابها. شغلنا منشور أصلًا على إنستغرام — احكم علينا من شغل الطاولة اللي ننشره كل أسبوع.</p>
<p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="{IG_URL}" target="_blank" rel="noopener">شاهد شغلنا على إنستغرام</a></p></div>
</div></section>

<section><div class="wrap">
<div class="section-head"><span class="eyebrow">أسئلة متكررة</span><h2>قبل ما تسأل</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>ليش عنوانكم مو ظاهر؟</h3><p>حفاظًا على أمان كمبيوترات العملاء، يُرسل عنوان الشحن لك فورًا بعد الدفع وحسب وسيلة شحنك. لا يُنشر في أي مكان.</p></div>
<div class="note-box"><h3>وش أكتب في نموذج الجمارك؟</h3><p>اكتب: "Used auto part for repair and return" وصرّح بالقيمة الحقيقية المستعملة للكمبيوتر.</p></div>
<div class="note-box"><h3>وش يصير إذا طلعت القطعة غير قابلة للإصلاح؟</h3><p>نحتفظ برسم الفحص $25 المعلن من البداية، ونرد لك الباقي، ونرجّع القطعة على حساب شحنك.</p></div>
<div class="note-box"><h3>وش الضمان اللي أحصل عليه؟</h3><p>12 شهرًا على عملنا. إذا رجعت نفس أكواد الحادث بسبب تصفيرنا، نعيد التصفير مجانًا — والشحن عليك.</p></div>
</div>
<p style="margin-top:20px"><a href="/ar/faq/">كل الأسئلة والأجوبة ←</a></p>
</div></section>
{cta_band("ar", "جاهز متى ما كنت جاهز", "أرسل صور كمبيوترك وبياناته — نؤكد الدعم وسعرك الثابت قبل ما تدفع أي شيء.", "ابدأ طلبًا")}
"""
    return page("ar", "home", "أدفانس تشيك أب — خدمة بريد عالمية لتصفير كمبيوتر الإيرباق واستنساخ كمبيوترات السيارات",
                "اشحن لنا كمبيوتر الإيرباق SRS أو كمبيوتر ECU من أي مكان في العالم. تصفير واستنساخ وبرمجة على طاولة عمل في البحرين، ضمان 12 شهرًا، وإرجاع بشحن متتبَّع.",
                body, org)

def ar_srs():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "خدمة تصفير كمبيوتر الإيرباق SRS",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "54", "priceCurrency": "USD",
                         "description": "تصفير قياسي لبيانات حادث كمبيوتر SRS بالبريد. أنواع MCU / تبديل الشريحة $69."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">خدمة بالبريد</span>
<h1>تصفير كمبيوتر الإيرباق SRS</h1>
<p>بيانات حادث مخزنة في كمبيوتر الإيرباق؟ اشحنه لنا — نمسح بيانات الحادث على طاولة العمل ونرجّع لك <strong>نفس كمبيوترك</strong>، تركّب ويشتغل مباشرة، مع ضمان 12 شهرًا.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">اطلب تصفير SRS — $54</a><a class="btn btn-ghost" href="/ar/pricing/">قائمة الأسعار كاملة</a></div>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/srs-module.webp" alt="كمبيوتر إيرباق Bosch على طاولة العمل أثناء تصفير بيانات الحادث" loading="lazy"></div>
<div><h2>وش تشمل الخدمة</h2>
<ul class="check-list">
<li>مسح كامل لبيانات الحادث والأعطال المسجلة على أجهزة طاولة عمل احترافية</li>
<li>فحص عمل الكمبيوتر قبل الإرجاع</li>
<li>التنفيذ على الطاولة: <strong>خلال 24 ساعة من وصول الكمبيوتر</strong> (مدة الشحن إضافية)</li>
<li>صورة تأكيد عند استلام الكمبيوتر على طاولتنا وعند شحنه راجعًا</li>
<li><strong>ضمان 12 شهرًا على عملنا في إعادة الضبط</strong> — إذا رجعت نفس أكواد الحادث بسبب عملنا، نعيد التصفير مجانًا (الشحن عليك)</li>
</ul>
<h3 style="margin-top:26px">السعر</h3>
<p><strong style="color:var(--gold)">$54</strong> — تصفير قياسي. الكمبيوترات من نوع MCU التي تحتاج شغلًا على الشريحة بسعر <strong style="color:var(--gold)">$69</strong> (+$15). نؤكد نوع كمبيوترك من صورة الملصق <em>قبل</em> ما تدفع.</p>
<p>إصلاح العطل المادي (تآكل أو حرق أو إصلاح سابق خاطئ) يُسعّر بعد الفحص، ورسم الفحص $25 يُخصم إذا أكملت الإصلاح عندنا.</p>
<div class="pay-row"><div><strong>تأكد الدعم؟ ادفع هنا:</strong><p style="font-size:.93rem">راسلنا أولًا لتأكيد دعم كمبيوترك — ثم ادفع هنا. هذه الأزرار تدفع سعر الخدمة؛ وشحن الإرجاع لمنطقتك يُؤكَّد كتابةً في ردّنا ويُدفع معه أو حسب التعليمات.</p></div><div class="pay-btns">{pp_btn("ar", "SRS Airbag Module Reset — Standard (mail-in)", 54)}<br>{pp_btn("ar", "SRS Airbag Module Reset — MCU type (mail-in)", 69)}</div></div>
</div></div></div></section>
<section class="section-alt"><div class="wrap">
<h2>وش ما تسويه هالخدمة</h2>
<ul class="check-list x-list">
<li>التصفير يمسح ذاكرة الكمبيوتر — ما يصلّح إيرباق منفجر، ولا شدّاد حزام محترق، ولا حساسات صدمة تالفة، ولا أعطال أسلاك، ولا كمبيوتر محترق إلكترونيًا أو متضرر بالماء.</li>
<li>إذا كان بكمبيوترك ضرر مادي، نخبرك بعد الفحص ونسعّر الإصلاح منفصلًا — ولك ترفض وتدفع رسم الفحص $25 فقط.</li>
</ul>
<div class="callout warn" style="margin-top:26px"><p><strong>اشحن كمبيوتر التحكم فقط.</strong> لا ترسل أبدًا إيرباق أو منفاخ أو عجلة قيادة أو حزام أمان — هذي مواد خطرة منظمة (Class 9, UN3268) وتُرفض وتُرجع على حساب المرسل. غلّف بكيس مضاد للكهرباء الساكنة مع حشوة، واكتب في نموذج الجمارك: <strong>"Used auto part for repair and return"</strong>.</p></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>شحن الإرجاع حسب المنطقة</h2><p>يُحتسب عند الدفع. شحن كمبيوترك إلينا دائمًا على حسابك — هذا الجدول لشحن الإرجاع فقط، وسعر القطعة الواحدة ينطبق على شغل SRS.</p></div>
{zone_table("ar")}
<p style="margin-top:18px">المدة الكلية المعتادة شاملة الشحن بالاتجاهين: الخليج 3–7 أيام · أوروبا 8–16 يومًا · أمريكا 10–24 يومًا.</p>
</div></section>
{cta_band("ar", "راسلنا أولًا — بدون أي التزام", "أرسل صورة ملصق الكمبيوتر وسنة سيارتك ونوعها وموديلها. نؤكد الدعم قبل ما تدفع أو تشحن أي شيء.", "ابدأ طلبًا")}
"""
    return page("ar", "srs-airbag-module-reset", "تصفير كمبيوتر الإيرباق SRS — مسح بيانات الحوادث بالبريد | أدفانس تشيك أب",
                "بيانات حادث مخزنة في كمبيوتر SRS؟ اشحنه لنا — نمسح بيانات الحادث على طاولة العمل ونرجّعه لك يركّب ويشتغل مباشرة، من $54 مع ضمان 12 شهرًا.",
                body, svc)

def ar_ecu():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "خدمة استنساخ وبرمجة كمبيوترات ECU",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "99", "priceCurrency": "USD",
                         "description": "استنساخ ECU قياسي بالبريد. برمجة VIN بسعر $84؛ استرجاع لا-قراءة من $159."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">خدمة بالبريد</span>
<h1>استنساخ وبرمجة كمبيوترات ECU</h1>
<p>نستنسخ بيانات كمبيوترك الأصلي كاملة إلى الكمبيوتر البديل — الإيموبلايزر ورقم الشاصي والبرمجة تنتقل معها — ويرجع لك يركّب ويشتغل في أغلب السيارات. بدون زيارة وكيل.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">اطلب استنساخ ECU — $99</a><a class="btn btn-ghost" href="/ar/how-it-works/">كيف نعمل</a></div>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/ecu-board.webp" alt="لوحة كمبيوتر ECU مفتوحة على طاولة العمل أثناء الاستنساخ" loading="lazy"></div>
<div><h2>الخدمات والأسعار</h2>
<div class="table-scroll"><table><tbody>
<tr><td>استنساخ ECU — قياسي (الأصلي يُقرأ طبيعيًا؛ نقل كامل للبيانات إلى البديل)</td><td class="price-cell">$99</td></tr>
<tr><td>برمجة VIN / تجهيز Virgin / إعداد (برمجة دون استنساخ)</td><td class="price-cell">$84</td></tr>
<tr><td>استرجاع أصلي لا يقرأ / محترق (استرجاع البيانات من الشريحة إلى البديل)</td><td class="price-cell">$159–219</td></tr>
<tr><td>رسم الفحص — فقط إذا ثبت أن القطعة غير قابلة للإصلاح؛ ويُرد الباقي</td><td class="price-cell">$25</td></tr>
<tr><td>شغل إيموبلايزر / بيانات مفاتيح على الطاولة (الكمبيوتر + المفتاح)</td><td class="price-cell">من $99</td></tr>
</tbody></table></div>
<ul class="check-list" style="margin-top:20px">
<li>نقل البيانات كاملة — بما فيها الإيموبلايزر ورقم الشاصي</li>
<li>فحص على طاولة العمل قبل الإرجاع مع صور تأكيد</li>
<li>التنفيذ على الطاولة: <strong>خلال 24–48 ساعة من الوصول</strong></li>
<li><strong>ضمان 12 شهرًا</strong> على عملنا في البرمجة</li>
<li>استرجاع اللا-قراءة يُسعّر حسب الحالة بعد الفحص — من $159 حتى $219</li>
</ul>
<div class="pay-row"><div><strong>تأكد الاستنساخ؟ ادفع هنا:</strong><p style="font-size:.93rem">راسلنا أولًا برقمي القطعتين — ثم ادفع هنا. هذه الأزرار تدفع سعر الخدمة؛ وشحن الإرجاع (عمود القطعتين) يُؤكَّد كتابةً في ردّنا. استرجاع اللا-قراءة ($159–219) يُسعّر حسب الحالة أولًا — بدون زر، عمدًا.</p></div><div class="pay-btns">{pp_btn("ar", "ECU Cloning — Standard (mail-in)", 99)}<br>{pp_btn("ar", "ECU VIN Programming / Virginising", 84)}</div></div>
</div></div></div></section>
<section class="section-alt"><div class="wrap">
<h2>حدود صريحة</h2>
<ul class="check-list x-list">
<li>الاستنساخ ما يصلّح كمبيوتر بديل فيه عطل مادي، ولا يصلّح مشاكل ميكانيكية أو أسلاك في السيارة.</li>
<li>بعض السيارات قد تحتاج إعادة تعلّم مفتاح أو تكييف بعد التركيب — نخبرك لموديلك قبل ما تطلب، مو بعد.</li>
<li>إذا تعذّر استرجاع بيانات كمبيوتر لا يقرأ، تدفع رسم الفحص $25 فقط — والباقي يُرد لك.</li>
</ul>
<p style="margin-top:18px">شحن الإرجاع لشغل ECU يستخدم عمود <strong>القطعتين</strong> (الكمبيوتران يرجعان لك معًا) — شاهده في <a href="/ar/pricing/">صفحة الأسعار</a>.</p>
</div></section>
{cta_band("ar", "أرسل رقمي القطعتين أولًا", "راسلنا برقم القطعة الأصلي والبديل ورقم الشاصي — نؤكد إمكانية الاستنساخ قبل ما تدفع.", "ابدأ طلبًا")}
"""
    return page("ar", "ecu-cloning", "استنساخ وبرمجة كمبيوترات ECU — بالبريد، يركّب ويشتغل | أدفانس تشيك أب",
                "نستنسخ بيانات كمبيوترك الأصلي إلى الكمبيوتر البديل — الإيموبلايزر ورقم الشاصي والبرمجة تنتقل معها. خدمة بريد من $99، واسترجاع اللا-قراءة متوفر.",
                body, svc)

def ar_files():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "خدمات ملفات ECU أونلاين",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "25", "priceCurrency": "USD",
                         "description": "تصفير SRS من ملف الذاكرة $25. استنساخ ملف ECU بسعر $49، إلغاء إيمو / Virgin بسعر $39، فحص ملف $15 يُخصم."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">أونلاين · بدون شحن</span>
<h1>خدمات الملفات أونلاين</h1>
<p>عندك جهاز برمجة وتقدر تقرأ ملف الذاكرة بنفسك؟ أرسل لنا <strong>الملف</strong> أونلاين بدل القطعة. نعدّل عليه ونرجّعه لك بالإيميل — تسليم رقمي، بدون شحن وبدون جمارك وبدون انتظار. هذه خدمة من فني إلى فني: أنت تقرأ الملف، ونحن نشتغل على البيانات، وأنت تكتب الملف راجعًا بجهازك.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">أرسل طلب ملف</a></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap">{lib_nav("ar")}<p style="margin-top:12px">مكتبة الملفات عندنا منظمة حسب الشركة وحسب الأقسام فوق. قسم <a href="/ar/toyota-files/">تويوتا ولكزس</a> شغال — ملفات أصلية وملفات تيون وحلول وإيموبلايزر حسب الموديل والمحرك.</p></div></section>
<section><div class="wrap"><div class="grid grid-2">
<article class="card"><h3>أ · تصفير بيانات الحادث SRS — من ملف الذاكرة</h3><div class="price">$25 <small>سعر ثابت — مؤكَّد قبل أن تدفع</small></div>
<ul><li>تقرأ ملف ذاكرة (EEPROM / MCU) كمبيوتر الإيرباق بجهازك وترسل لنا الملف</li><li>نمسح بيانات الحادث والأعطال المسجلة من البيانات — والكمبيوتر ما يغادر ورشتك أبدًا</li><li>يرجع لك الملف المعدّل بالإيميل، جاهزًا لتكتبه بجهازك</li><li>أرسل القراءة الأصلية الكاملة — لا قراءة جزئية ولا ملفًا سبق تعديله</li></ul><div class="card-foot">{pp_btn("ar", "SRS File Reset — crash data cleared from your dump file", 25, ship=False)}</div></article>
<article class="card"><h3>ب · استنساخ / نقل ملف ECU</h3><div class="price">$49 <small>سعر ثابت — مؤكَّد قبل أن تدفع</small></div>
<ul><li>أرسل ملفين: قراءة الكمبيوتر الأصلي وقراءة الكمبيوتر البديل / الهدف</li><li>ننقل بيانات الإيموبلايزر ورقم الشاصي والإعدادات من الملف الأصلي إلى ملف الهدف</li><li>يرجع لك ملف الهدف المعدّل بالإيميل — تكتبه على البديل وتركّبه</li><li>اذكر رقمي القطعتين وبيانات السيارة مع طلبك</li></ul><div class="card-foot">{pp_btn("ar", "ECU File Clone / Transfer", 49, ship=False)}</div></article>
<article class="card"><h3>ج · فحص / تشخيص ملف ECU</h3><div class="price">$15 <small>تُخصم كاملة من سعر الإصلاح</small></div>
<ul><li>أرسل ملف ذاكرة واشرح العطل أو أكواد الأعطال التي تلاحقها</li><li>نفحص الملف بحثًا عن تلف أو مشاكل في المجموع الاختباري (Checksum) أو أعطال في البيانات، ونبلّغك بالنتيجة</li><li>إجابة صريحة إذا لم يكن العطل في الملف — الفحص تشخيص وليس إصلاحًا</li><li>إذا أمكن إصلاح الملف، نسعّر الإصلاح منفصلًا قبل أي شغل</li></ul><div class="card-foot">{pp_btn("ar", "ECU File Diagnosis — credited toward your repair", 15, ship=False)}</div></article>
<article class="card"><h3>د · إلغاء إيموبلايزر / تجهيز ملف Virgin</h3><div class="price">$39 <small>سعر ثابت — مؤكَّد قبل أن تدفع</small></div>
<ul><li>أرسل قراءة كمبيوترك — نجهّز لك من بياناتك ملف إلغاء إيموبلايزر أو ملف Virgin (حالة المصنع)</li><li>لتبديل الكمبيوترات واسترجاع حالات فقدان كل المفاتيح وشغل التجهيز على طاولة العمل، حيث يجب حذف بيانات الإيموبلايزر أو إعادة ضبطها</li><li>يرجع لك الملف المعدّل بالإيميل، جاهزًا لتكتبه بجهازك</li><li>اذكر رقم قطعة الكمبيوتر وبيانات السيارة مع طلبك</li></ul><div class="card-foot">{pp_btn("ar", "Immo-Off / Virgin File Preparation", 39, ship=False)}</div></article>
</div></div></section>
<section style="padding:0 0 8px"><div class="wrap"><div class="note-box"><h3>الدفع بأزرار PayPal</h3><p>زر PayPal يدفع السعر الثابت لتلك الخدمة ويبدأ شغلك فورًا — ونرسل لك طريقة الرفع بالإيميل بعد الدفع. مو متأكد أن ملفك مدعوم؟ أرسل نموذج الطلب أولًا، أو ابدأ بفحص $15 (يُخصم كاملًا من سعر الإصلاح).</p></div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>كيف تمشي خدمة الملفات؟</h2><p>نفس حماية الدفع-أولًا في خدمة البريد: ما نطلب منك ترسل أي ملف قبل ما يتأكد شغلك ويندفع.</p></div>
{steps_html([("عبّئ نموذج الطلب", "عبّئ نموذج الطلب ببيانات السيارة ورقم القطعة والخدمة المطلوبة. لا ترسل أي ملف الآن."),
             ("الجدوى + عرض السعر", "نرد عليك بالإيميل: مدعوم أو لا، والسعر الدقيق. لا دفع على شغل غير مؤكد."),
             ("ادفع", "ادفع السعر المعروض. وصول الدفع هو ما يفتح خطوة الرفع."),
             ("ارفع ملفك", "نرسل لك بالإيميل طريقة الرفع: ردّ بالمرفق (لين ~20 MB)، أو أرسل رابط WeTransfer / Google Drive للملفات الكبيرة."),
             ("يرجع الملف المعدّل", "يصلك ملفك المعدّل بالإيميل — غالبًا في نفس يوم العمل. اكتبه راجعًا وركّب وجرّب.")])}
<div class="grid grid-2" style="margin-top:30px">
<div class="note-box"><h3>ما الذي تحتاجه قبل الطلب؟</h3><ul class="check-list">
<li>جهاز برمجة / قراءة ذواكر يستطيع قراءة ذاكرة كمبيوترك — وكتابتها لاحقًا</li>
<li>رقم القطعة الدقيق من ملصق الكمبيوتر، وسنة السيارة ونوعها وموديلها</li>
<li>مهارة أساسية في التعامل مع الشرائح أو المشابك إذا تعذّرت القراءة داخل الدائرة</li></ul>
<p style="margin-top:10px">ما تقدر تقرأ الملف بنفسك؟ استخدم <a href="/ar/srs-airbag-module-reset/">خدمة البريد</a> — نفس طاولة العمل ونفس ضمان 12 شهرًا.</p></div>
<div class="note-box"><h3>ملفاتك تبقى ملكك</h3><p>ملفاتك ملكك: نستخدمها فقط للخدمة التي طلبتها، ونشتغل على نسخ (ما نعدّل أصلك أبدًا)، ونحذف الملف الأصلي والمعدّل من أنظمتنا بعد <strong>30 يومًا من التسليم</strong> ما لم تطلب إبقاءها لدعم الضمان. لا نشارك ملفات العملاء ولا نبيعها ولا نعيد استخدامها أبدًا.</p></div>
</div></div></section>
{cta_band("ar", "سعر ثابت قبل ما تدفع", "كل أسعار خدمات الملفات فوق ثابتة وتتأكد في عرض سعرك — بدون مفاجآت بعد ما ترسل الملف.", "أرسل طلب ملف")}
"""
    return page("ar", "online-file-services", "خدمات ملفات ECU أونلاين — تصفير SRS واستنساخ ملف وإلغاء إيمو من ملفك",
                "أرسل لنا ملف EEPROM/الفلاش — ويرجع لك ملف SRS مصفّر أو ملف ECU مستنسخ أو ملف إلغاء إيمو بالإيميل. الجدوى تُفحص قبل الدفع، من $25.",
                body, svc)

def ar_tuning():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "خدمة ملفات التيون",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": "59", "priceCurrency": "USD",
                         "description": "ملفات تيون مكتوبة يدويًا — Stage 1 من $59. المجموع الاختباري مشمول؛ أغلب الملفات خلال ساعتَي عمل، السبت–الخميس 09:00–21:00 بتوقيت البحرين."}})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">أونلاين · يكتبها تيونر بشري</span>
<h1>خدمة ملفات التيون</h1>
<p>ملفات تيون يكتبها تيونر بشري — مو بوت قواعد بيانات. كل ملف يُبنى على قراءتك الأصلية <strong>أنت</strong>، ويُفحص يدويًا، ويُسلّم مصحح المجموع الاختباري وجاهزًا للكتابة. سيارات الخليج، وإصدارات السوفتوير الغريبة، والملفات اللي ترفضها الخدمات الآلية بـ"لا يوجد تطابق" — هذا بالضبط وين يثبت الإنسان قيمته.</p>
</div></section>
<section><div class="wrap">
<div class="callout warn"><p><strong>⚖ الحذف: للطرق الوعرة / رياضة السيارات / التصدير فقط.</strong> خيارات حذف DPF وEGR وAdBlue / SCR وOPF / GPF وNOx ولامدا / O2 (المميزة بـ◆ في نموذج الطلب) تُقدَّم <strong>حصرًا</strong> لسيارات تُستخدم خارج الطرق العامة، أو في رياضة السيارات، أو للتصدير إلى أسواق تسمح بها. تعطيل معدات الانبعاثات على سيارة تسير على الطرق العامة غير قانوني في دول كثيرة، ومسؤولية الالتزام بقانون بلدك عليك. خيارات الحذف تتطلب مربع التأكيد في نموذج الطلب — ما تنطلب بدونه.</p></div>
<div class="grid grid-2" style="margin-top:30px">
<div class="note-box"><h3>ليش إنسان ومو بوت؟</h3><ul class="check-list">
<li>خبير معروف ومسؤول يبني ملفك ويفحصه يدويًا — تتعامل مع الشخص اللي سوّى ملفك نفسه</li>
<li>معايرات سوق الخليج وملامح الوقود والحرارة تختلف عن ملفات أوروبا اللي تدرّبت عليها البوتات — ونحن نشتغل على هالكمبيوترات يوميًا</li>
<li>إصدارات السوفتوير الغريبة اللي ترفضها مطابقات التوقيع هي شغلنا الطبيعي، مو طريق مسدود</li>
<li>دعم بالعربية والإنجليزية، في ساعات عمل الخليج، من التيونر نفسه</li>
<li>اجمع تيون مع إيمو أو استنساخ أو ملف SRS في طلب واحد — سقف واحد وخبير واحد</li></ul></div>
<div class="note-box"><h3>مشمول مع كل ملف</h3><ul class="check-list">
<li>تصحيح المجموع الاختباري (Checksum) — مشمول في كل ملف وجاهز للكتابة؛ ما هو إضافة مدفوعة عندنا أبدًا</li>
<li>فحص ملفك مقابل أصلك قبل التسليم</li>
<li>ملاحظات كتابة تسرد كل خيار طُبق، واحدًا واحدًا</li>
<li>مراجعة وحدة مشمولة خلال 7 أيام من التسليم — تعديلات سلاسة قيادة على نفس السيارة والملف</li>
<li>ملفاتك الأصلية والمُسلّمة محفوظة بسجلنا، فأي مراجعة أو طلب مكرر يبدأ من تاريخك، مو من الصفر</li></ul></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>كيف تمشي خدمة التيون؟</h2></div>
{steps_html([("ابنِ ملفك", "علّم خياراتك في النموذج تحت — والمجموع التقديري يتحدث مباشرة وأنت تختار. بدون رفع ملف في هالخطوة."),
             ("تشخيص مدفوع — $15", "نحدد سوفتويرك، ونؤكد إمكانية كل خيار علّمته، ونثبّت السعر النهائي. الـ$15 تُخصم كاملة من شغلك."),
             ("ادفع", "نرسل لك رابط دفع PayPal للمجموع المؤكد، ناقص رصيد تشخيصك. ما يبدأ أي شغل قبل ما يصفى الدفع."),
             ("تُكشف طريقة الرفع", "بعد الدفع نرسل لك بالإيميل طريقة الرفع: ردّ بقراءتك الأصلية مرفقة، أو أرسل رابط WeTransfer / Drive للملفات الكبيرة."),
             ("التسليم + نافذة المراجعة", "يرجع ملفك بالإيميل مع ملاحظات الكتابة — الملفات القياسية خلال ساعتَي عمل. مراجعة وحدة مشمولة خلال 7 أيام.")])}
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>ابنِ ملفك — سعر مباشر</h2><p>الأسعار لكل ملف ECU / TCU بالدولار. القراءة والكتابة جهازك وشغلك. تصحيح المجموع الاختباري مشمول في كل ملف.</p></div>
<div style="margin-bottom:22px">{lib_nav("ar")}<p style="margin-top:10px;font-size:.93rem">القائمة تحت تتبع نفس أقسام المكتبة: تيون القوة، و<strong>الحلول</strong> (DPF · EGR · AdBlue · حذف DTC · Vmax) و<strong>الإيموبلايزر</strong>. تغطية الشركات — بدءًا بـ<a href="/ar/toyota-files/">تويوتا ولكزس</a> — في مكتبة الملفات.</p></div>
{calculator("ar")}
<div class="grid grid-2" style="margin-top:34px">
<div class="note-box"><h3>متطلبات الملف</h3><ul class="check-list">
<li>قراءة أصلية كاملة لكمبيوترك أنت — .bin / .ori / .mpc / .fls / .zip. بدون ملفات معدّلة مسبقًا؛ إذا كانت السيارة معدّلة من قبل قول لنا والتشخيص يرتبها</li>
<li>الجهاز المستخدم + نوع القراءة (OBD / Bench / Boot) — أي جهاز احترافي: KESS3، Autotuner، FLEX، CMD، Dimsport، PCMFlash، FoxFlash، bFlash، K-TAG…</li>
<li>بيانات السيارة والكمبيوتر؛ وصورة ملصق الكمبيوتر مقبولة ومشجَّعة</li>
<li>Stage 2: قائمة التعديلات المادية · Stage 3: سجلات بيانات (Datalogs) مطلوبة قبل التسعير</li>
<li>Immo Off: قراءات البديل / الأصلي حسب الحالة، مع حقل سبب الاستخدام في النموذج</li>
<li>تحتاج تصحيح مجموع اختباري فقط بدون أي شغل ثاني؟ $15 كخدمة مستقلة</li></ul></div>
<div class="note-box"><h3>المدة والمراجعات والاسترجاع</h3><ul class="check-list">
<li>الملفات القياسية <strong>خلال ساعتَي عمل</strong> — وأغلبها خلال 30–60 دقيقة. Stage 2 / Stage 3 والكمبيوترات غير المعتادة: نفس يوم العمل</li>
<li>ساعات العمل: <strong>السبت–الخميس، 09:00–21:00 بتوقيت البحرين (GMT+3)</strong>. الطلبات المدفوعة خارج الساعات أول الطابور صباح يوم العمل التالي</li>
<li>مراجعة وحدة مشمولة خلال 7 أيام من التسليم، لتعديلات سلاسة القيادة على نفس السيارة والملف</li>
<li>إذا كان ملفنا هو الغلطان وما قدرنا نصلّحه: استرجاع كامل لقيمة هالشغل</li>
<li>خيار ثبتت استحالته على سوفتويرك: يُسترجع كاملًا، والباقي يُسلّم</li>
<li>أصل تالف أو ناقص أو معدّل مسبقًا: يتحول الشغل لنتيجة التشخيص $15 ويُرد الباقي</li>
<li>الكتابة تتم بجهازك وعلى مسؤوليتك — الكتابة الخاطئة ليست ملفًا خاطئًا. ندعم الكتابة الراجعة بالملاحظات وإرشادات الاسترجاع حيثما يسمح الجهاز</li>
<li>تحويل وقود E85 المرن: يُسعّر لكل شغل</li></ul></div>
</div></div></section>
"""
    return page("ar", "tuning-file-service", "خدمة ملفات التيون — Stage 1 و2 وTCU وحذف DTC بقلم تيونر بشري",
                "ملفات تيون مكتوبة يدويًا — Stage 1 من $59، وStage 2، وتيون قير وملفات حلول. المجموع الاختباري مشمول، نافذة مراجعة 7 أيام، أغلب الملفات خلال ساعتَي عمل.",
                body, svc)

def ar_how():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">العملية</span>
<h1>كيف نعمل</h1>
<p>خمس خطوات: أرسل الصور أولًا، خذ تأكيدًا ثابتًا، ادفع، اشحن كمبيوترك (عنواننا يُكشف بعد الدفع)، نصلّحه على الطاولة ونرجّعه لك بشحن متتبَّع.</p>
</div></section>
<section><div class="wrap">
{steps_html([("راسلنا أولًا", "أرسل سنة سيارتك ونوعها وموديلها، وصورة ملصق الكمبيوتر (رقم القطعة)، ورقم الشاصي لشغل ECU — عبر نموذج الطلب أو الإيميل أو واتساب."),
             ("فحص الجدوى", "نؤكد لك: مدعوم، أو غير مدعوم، أو مدعوم بشروط. لا نرسل رابط دفع لشغل غير مؤكد."),
             ("ادفع", "ادفع سعر الخدمة + شحن الإرجاع لمنطقتك عبر PayPal (البطاقات مقبولة عبر PayPal). وصول الدفع هو ما يفتح الخطوة التالية."),
             ("يُكشف العنوان", "يصلك فورًا عنوان الشحن وتعليمات التغليف، حسب وسيلة شحنك (بريد أو شركة شحن سريع)."),
             ("اشحن القطعة", "اشحن الكمبيوتر على حسابك وأرسل لنا رقم التتبع. نؤكد الاستلام في نفس يوم وصوله.")])}
<div class="callout" style="margin-top:28px"><p><strong>ليش الدفع أولًا؟</strong> لسببين، وكلاهما لحمايتك: يبقي عنواننا — اللي تتجمع عنده كمبيوترات عملاء قيّمة — بعيدًا عن الإنترنت العام، ويعني أن الكمبيوتر ما يتحرك إلا لشغل مؤكد ومدفوع بسعر ثابت. ما يتغير أي شيء في شغلك بعد ما تدفع: السعر تثبّت كتابةً قبل الدفع.</p></div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>على طاولة العمل</h2></div>
<div class="grid grid-3">
<div class="card"><h3>الوصول والصور</h3><p>نؤكد الوصول في نفس اليوم ونصوّر كمبيوترك على طاولتنا — تشوف بالضبط وين كمبيوترك.</p></div>
<div class="card"><h3>مدة التنفيذ على الطاولة</h3><p>تصفير SRS: <strong>24 ساعة</strong> من الوصول. استنساخ / برمجة ECU: <strong>24–48 ساعة</strong>. استرجاع اللا-قراءة: بنافذة مسعّرة. خدمات الملفات: خلال ساعتَي عمل (السبت–الخميس 09:00–21:00 البحرين) للملفات القياسية؛ وأغلب شغل الملفات في نفس يوم العمل.</p></div>
<div class="card"><h3>إرجاع متتبَّع</h3><p>يرجع كمبيوترك بشركة شحن متتبَّعة، يُحتسب حسب المنطقة عند الدفع. صورة تأكيد عند الشحن الراجع مع رقم التتبع.</p></div>
</div>
<h3 style="margin-top:34px">المدة الكلية المعتادة، من الباب للباب</h3>
<div class="table-scroll"><table><thead><tr><th>منطقتك</th><th>المدة الكلية المعتادة (الشحن بالاتجاهين + الطاولة)</th></tr></thead><tbody>
<tr><td>دول الخليج</td><td>3–7 أيام</td></tr>
<tr><td>أوروبا / بريطانيا</td><td>8–16 يومًا</td></tr>
<tr><td>أمريكا / كندا</td><td>10–24 يومًا</td></tr>
</tbody></table></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>قواعد التغليف والشحن</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>غلّفها صح</h3><ul class="check-list">
<li>كيس مضاد للكهرباء الساكنة مع حشوة، الكمبيوتر فقط</li>
<li>حط اسمك ورقم طلبك وعنوان إرجاعك داخل الصندوق</li>
<li>أرسل لنا رقم التتبع بعد الشحن</li>
<li>صياغة الجمارك: <strong>"Used auto part for repair and return"</strong> — وصرّح بالقيمة المستعملة الصادقة للكمبيوتر</li></ul></div>
<div class="note-box"><h3>لا تشحن هذي أبدًا</h3><ul class="check-list x-list">
<li>إيرباقات أو منفاخات / وسائد إيرباق</li>
<li>شدّادات أحزمة أو أحزمة أمان كاملة</li>
<li>عجلات قيادة مركّب عليها إيرباق</li>
<li>أي كمبيوتر ما زال مركّبًا على قطعة نارية</li></ul>
<p style="margin-top:10px">هذي القطع مواد خطرة منظمة (Class 9, UN3268). أي طرد يصل وفيه وحدة منها يُرفض ويُرجع على حساب المرسل. أما كمبيوتر التحكم الإلكتروني لوحده فهو إلكترونيات عادية ويُشحن للعالم كله كطرد عادي.</p></div>
</div></div></section>
{cta_band("ar", "ابدأ بصورة الملصق", "هالصورة الوحدة تخلينا نؤكد الدعم ونثبّت سعرك — قبل ما تدفع أو تشحن أي شيء.", "ابدأ طلبًا")}
"""
    return page("ar", "how-it-works", "كيف نعمل — اشحن، ادفع، نصلّح، نرجّع لك | أدفانس تشيك أب",
                "خمس خطوات: أرسل الصور أولًا، خذ سعرًا ثابتًا، ادفع، اشحن كمبيوترك (العنوان يُكشف بعد الدفع)، نصلّحه على الطاولة ونرجّعه لك متتبَّعًا.",
                body)

def ar_pricing():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">الأسعار</span>
<h1>كل الأسعار، منشورة</h1>
<p>أسعار ثابتة منشورة — بدون رسوم خفية. شحن الإرجاع يُضاف عند الدفع حسب المنطقة (الجدول تحت). شحن كمبيوترك إلينا على حسابك، مثل ما هو معتاد في هالشغل.</p>
</div></section>
<section><div class="wrap">
<h2 style="margin-bottom:18px">خدمات البريد (دولار)</h2>
<div class="table-scroll"><table><thead><tr><th>الخدمة</th><th>التفاصيل</th><th>السعر</th></tr></thead><tbody>
<tr><td>تصفير كمبيوتر إيرباق SRS — قياسي</td><td>مسح بيانات الحادث والأعطال + فحص العمل</td><td class="price-cell">$54</td></tr>
<tr><td>تصفير SRS — نوع MCU / تبديل الشريحة</td><td>كمبيوترات تحتاج شغلًا على الشريحة</td><td class="price-cell">$69</td></tr>
<tr><td>إصلاح عطل مادي في وحدة SRS</td><td>تآكل أو حرق أو إصلاح سابق خاطئ — يُسعّر بعد الفحص، ورسم الفحص يُخصم عند الإصلاح</td><td class="price-cell">تسعير</td></tr>
<tr><td>استنساخ ECU — قياسي</td><td>الأصلي يُقرأ طبيعيًا؛ نقل كامل للبيانات إلى البديل</td><td class="price-cell">$99</td></tr>
<tr><td>برمجة VIN / تجهيز Virgin / إعداد ECU</td><td>برمجة دون استنساخ</td><td class="price-cell">$84</td></tr>
<tr><td>استرجاع كمبيوتر لا يقرأ / محترق</td><td>استرجاع البيانات من الشريحة إلى البديل — يُسعّر حسب الحالة بعد الفحص</td><td class="price-cell">$159–219</td></tr>
<tr><td>رسم الفحص (Bench Fee)</td><td>يُحتسب إذا ثبت أن القطعة غير قابلة للإصلاح — ويُرد الباقي</td><td class="price-cell">$25</td></tr>
<tr><td>شغل إيموبلايزر / بيانات مفاتيح على الطاولة</td><td>الكمبيوتر + المفتاح — يُسعّر لكل شغل</td><td class="price-cell">من $99</td></tr>
</tbody></table></div>
<h2 style="margin:38px 0 18px">خدمات الملفات أونلاين (دولار)</h2>
<div class="table-scroll"><table><thead><tr><th>الخدمة</th><th>التفاصيل</th><th>السعر</th></tr></thead><tbody>
<tr><td>تصفير بيانات حادث SRS — من ملف ذاكرتك</td><td>يرجع الملف المعدّل بالإيميل</td><td class="price-cell">$25</td></tr>
<tr><td>استنساخ / نقل ملف ECU</td><td>نقل الإيمو ورقم الشاصي والإعدادات إلى ملف هدفك</td><td class="price-cell">$49</td></tr>
<tr><td>إلغاء إيموبلايزر / تجهيز ملف Virgin</td><td>يُجهّز من ملفك أنت</td><td class="price-cell">$39</td></tr>
<tr><td>فحص / تشخيص ملف ECU</td><td>تُخصم كاملة من سعر الإصلاح إذا أكملت عندنا</td><td class="price-cell">$15</td></tr>
</tbody></table></div>
<h2 style="margin:38px 0 18px">ملفات التيون (دولار)</h2>
<div class="table-scroll"><table><thead><tr><th>الخدمة</th><th>التفاصيل</th><th>السعر</th></tr></thead><tbody>
<tr><td>Stage 1 — ديزل</td><td>قطع أصلية · المجموع الاختباري مشمول</td><td class="price-cell">$59</td></tr>
<tr><td>Stage 1 — بنزين</td><td>قطع أصلية · المجموع الاختباري مشمول</td><td class="price-cell">$79</td></tr>
<tr><td>ECO Tuning</td><td>معايرة اقتصاد / سلاسة قيادة</td><td class="price-cell">$59</td></tr>
<tr><td>حزمة الديزل</td><td>Stage 1 + حذف DPF + حذف EGR</td><td class="price-cell">$99</td></tr>
<tr><td>Stage 2</td><td>قائمة التعديلات مطلوبة</td><td class="price-cell">$129</td></tr>
<tr><td>Stage 3 / مخصص</td><td>يُبنى من سجلات بياناتك — يُسعّر بعد التشخيص</td><td class="price-cell">من $199</td></tr>
<tr><td>TCU Full Tune</td><td>$49 عند إضافته لستيج</td><td class="price-cell">$59</td></tr>
<tr><td>حلول وخيارات</td><td>حذف DTC بسعر $35 · حذف DPF / EGR بسعر $45 · حذف AdBlue بسعر $65 · إلغاء إيمو $49 · Pops &amp; Bangs بسعر $59 · Launch Control بسعر $59 · Hardcut بسعر $49 — القائمة كاملة في الحاسبة المباشرة</td><td class="price-cell"><a href="/ar/tuning-file-service/">الحاسبة ←</a></td></tr>
<tr><td>تشخيص ملف مدفوع</td><td>يُخصم كاملًا من شغل التيون عندك</td><td class="price-cell">$15</td></tr>
</tbody></table></div>
<div class="note-box" style="margin-top:38px"><h3>الملفات الرقمية — التسليم والاسترجاع</h3><p>الملفات المتوفرة تُسلَّم بتنزيل فوري وتلقائي بعد الدفع؛ والملفات اللي تُجهَّز حسب الطلب تُسلَّم برابط آمن خلال ساعات عمل قليلة (بنفس يوم العمل). الملفات الرقمية لا تُسترجع بعد التنزيل. وإذا كان الملف غير مطابق لكمبيوترك أو وصل تالفًا، نتحقق منه مقابل قراءتك الأصلية ونستبدله أو نصلّحه — الحل هو ملف مصحّح.</p></div>
<h2 style="margin:38px 0 18px">شحن الإرجاع حسب المنطقة (دولار)</h2>
<p style="margin-bottom:16px">يُحتسب عند الدفع حسب المنطقة. سعر القطعة الواحدة يغطي كمبيوترًا واحدًا (شغل SRS وVIN)، وسعر القطعتين يغطي استنساخ ECU والاسترجاع حيث يرجع لك الكمبيوتران معًا. شحن قطعتك <strong>إلينا</strong> دائمًا على حسابك — هذا الجدول لشحن الإرجاع فقط.</p>
{zone_table("ar")}
</div></section>
{cta_band("ar", "سعرك ثابت قبل ما تدفع", "راسلنا بصورة ملصق كمبيوترك — نؤكد المجموع الدقيق، شاملًا شحن إرجاع منطقتك، كتابةً.", "ابدأ طلبًا")}
"""
    return page("ar", "pricing", "الأسعار — تصفير SRS واستنساخ ECU وخدمات الملفات والتيون | أدفانس تشيك أب",
                "أسعار ثابتة منشورة: تصفير SRS بسعر $54، استنساخ ECU بسعر $99، خدمات ملفات من $15، ملفات تيون من $59 — مع جدول شحن الإرجاع لمنطقتك.",
                body)

FAQS_AR = [
    ("ليش عنوانكم مو ظاهر في هالصفحة؟",
     "حفاظًا على أمان كمبيوترات العملاء، يُرسل عنوان الشحن لك فورًا بعد الدفع، وحسب وسيلة شحنك (بريد أو شركة شحن سريع). لا يُنشر في أي مكان."),
    ("وش أكتب في نموذج الجمارك؟",
     "اكتب: \"Used auto part for repair and return\" وصرّح بالقيمة المستعملة الصادقة للكمبيوتر. الكمبيوترات المفردة للإصلاح المصرّح عنها بقيمة أقل من 100 دينار بحريني تمر جمارك البحرين عادة بدون رسوم أو ضريبة قيمة مضافة. وفي رحلة الرجعة، راجع قاعدة بلدك للبضائع الراجعة بعد الإصلاح."),
    ("من يدفع الشحن؟",
     "أنت تدفع الشحن بالاتجاهين، وهو المعتاد في هالشغل: الإرسال إلينا على حسابك وبأي شركة تختارها، وشحن الإرجاع يُحتسب عند الدفع حسب المنطقة (شاهد صفحة الأسعار). عملاء التجارة يقدرون بدلًا من ذلك يوفرون بوليصة إرجاع مدفوعة مسبقًا أو رقم حساب شركة شحن."),
    ("وش يصير إذا طلع كمبيوتري غير قابل للإصلاح؟",
     "نحتفظ برسم الفحص $25 المعلن من البداية، ونرد لك الباقي، ونرجّع الكمبيوتر على حساب شحنك. وإذا تعذّر استرجاع بيانات كمبيوتر لا يقرأ، تنطبق نفس القاعدة — تدفع رسم الفحص فقط."),
    ("وش الضمان اللي أحصل عليه؟",
     "12 شهرًا على عملنا. إذا رجعت نفس أكواد الحادث بسبب تصفيرنا، نعيد التصفير مجانًا — والشحن عليك. وشغل البرمجة يحمل نفس ضمان الـ12 شهرًا على البرمجة نفسها."),
    ("كيف أغلّف الكمبيوتر؟",
     "كيس مضاد للكهرباء الساكنة مع حشوة، الكمبيوتر فقط (لا إيرباقات ولا منفاخات ولا شدّادات ولا عجلات قيادة أبدًا — مواد خطرة منظمة). حط اسمك ورقم طلبك وعنوان إرجاعك داخل الصندوق، وأرسل لنا رقم التتبع بعد الشحن."),
    ("هل تدعمون سيارتي؟",
     "الدعم يعتمد على الكمبيوتر نفسه بالضبط، مو بس ماركة السيارة. أرسل لنا صورة ملصق الكمبيوتر وبيانات سيارتك قبل الطلب — نؤكد الدعم قبل ما تدفع أو تشحن أي شيء."),
    ("تقدرون تشتغلون من ملف بدل القطعة نفسها؟",
     "إيه — شاهد خدمات الملفات أونلاين. إذا عندك جهاز برمجة وتقدر تقرأ ملف ذاكرة EEPROM/MCU بنفسك، ترسل لنا الملف بعد الدفع ونرجّع لك الملف المعدّل بالإيميل، غالبًا في نفس يوم العمل. بدون شحن وبدون جمارك. وإذا ما تقدر تقرأ الملف، خدمة البريد هي الطريق الصح."),
    ("كم تاخذ العملية كلها؟",
     "زمن الطاولة: تصفير SRS خلال 24 ساعة من الوصول؛ استنساخ ECU خلال 24–48 ساعة؛ ملفات التيون خلال ساعتَي عمل (السبت–الخميس 09:00–21:00 بتوقيت البحرين). الشحن إضافي: المدد الكلية المعتادة الخليج 3–7 أيام، أوروبا 8–16 يومًا، أمريكا 10–24 يومًا شاملة الشحن بالاتجاهين."),
    ("كيف أدفع؟",
     "عبر PayPal — والبطاقات مقبولة عبر PayPal. نرسل رابط الدفع فقط بعد ما يتأكد شغلك ويتثبّت السعر كتابةً. ما يُطلب أي ملف، ولا يُشحن أي كمبيوتر، قبل الدفع."),
    ("وش يصير لملفاتي بعدين؟",
     "ملفاتك ملكك. نستخدمها فقط للخدمة اللي طلبتها، ونحذف الملف الأصلي والمعدّل من أنظمتنا بعد 30 يومًا من التسليم ما لم تطلب إبقاءها لدعم الضمان. لا نشارك ملفات العملاء ولا نعيد استخدامها أبدًا."),
    ("أقدر أكلمكم بالإنجليزية؟",
     "إيه — دعم بالإنجليزية والعربية، من نفس الشخص اللي يسوي الشغل. الإيميل وواتساب ونموذج الطلب كلها تشتغل باللغتين؛ والنسخة الإنجليزية من هالموقع على بُعد ضغطة وحدة من أعلى كل صفحة."),
    ("هل الملفات الرقمية قابلة للاسترجاع؟",
     "لا — الملفات الرقمية لا تُسترجع بعد التنزيل؛ الملف المنزّل لا يمكن إرجاعه. وإذا كان الملف اللي وصلك غير مطابق لكمبيوترك أو وصل تالفًا، أرسل لنا قراءتك الأصلية: نتحقق منها مقابل الملف اللي أرسلناه ونستبدل الملف أو نصلّحه لين يطابق كمبيوترك. الحل لملف خاطئ أو تالف هو ملف مصحّح، مو استرجاع مبلغ."),
]

def ar_faq():
    schema = ld({"@context": "https://schema.org", "@type": "FAQPage",
                 "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS_AR]})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">الأسئلة الشائعة</span>
<h1>الأسئلة الشائعة</h1>
<p>إجابات صريحة عن المدد والشحن والضمان ووش ترسل (الكمبيوتر فقط — لا منفاخات أبدًا)، وكيف الدفع-أولًا يحميك.</p>
</div></section>
<section style="padding-top:26px"><div class="wrap" style="max-width:860px">
{faq_html(FAQS_AR)}
</div></section>
{cta_band("ar", "سؤالك مو مجاوب هنا؟", "راسلنا — اللي يرد عليك هو اللي يسوي الشغل نفسه.", "تواصل معنا")}
"""
    return page("ar", "faq", "الأسئلة الشائعة — تصفير SRS واستنساخ ECU وخدمات الملفات | أدفانس تشيك أب",
                "إجابات عن المدد ومناطق الشحن والضمان ووش ترسل (الكمبيوتر فقط — لا منفاخات أبدًا)، وكيف الدفع-أولًا يحميك.",
                body, schema)

def ar_about():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">من نحن</span>
<h1>أدفانس تشيك أب — البحرين</h1>
<p>متخصصون في برمجة كمبيوترات السيارات: شغل ECU وأنظمة إيرباق SRS وبرمجة الإيموبلايزر والمفاتيح — القلب الإلكتروني للسيارة الحديثة، يُخدم على طاولة عمل احترافية.</p>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/work-isuzu.webp" alt="أدفانس تشيك أب أثناء العمل على سيارة في البحرين" loading="lazy"></div>
<div>
<h2>وش نسوي</h2>
<p>«أدفانس تشيك أب» ممارسة برمجة كمبيوترات سيارات مقرها البحرين. الشغل إلكتروني ودقيق وعلى الطاولة: قراءة وإصلاح واستنساخ وبرمجة الكمبيوترات اللي تشغّل سيارات اليوم — كمبيوترات المحرك ECU، وكمبيوترات إيرباق SRS، وبيانات الإيموبلايزر والمفاتيح.</p>
<p style="margin-top:12px">خدمات البريد العالمية وخدمات الملفات أونلاين في هالموقع هي نفس الطاولة ونفس الأجهزة ونفس الأيدي اللي تخدم الورش وأصحاب السيارات في البحرين — مفتوحة لعملاء أي مكان في العالم. تتعامل مباشرة مع الشخص اللي يسوي شغلك، بالعربية أو الإنجليزية.</p>
<h3 style="margin-top:24px">تخصصاتنا</h3>
<ul class="check-list">
<li>استنساخ وبرمجة واسترجاع بيانات كمبيوترات ECU</li>
<li>تصفير بيانات حوادث كمبيوترات إيرباق SRS</li>
<li>برمجة الإيموبلايزر والمفاتيح</li>
<li>خدمات ملفات أونلاين وملفات تيون مكتوبة يدويًا للورش والتيونرز</li>
</ul>
<h3 style="margin-top:24px">طريقة شغلنا</h3>
<ul class="check-list">
<li>الجدوى تتأكد قبل الدفع — أبدًا مو بعده</li>
<li>أسعار ثابتة منشورة في هالموقع</li>
<li>صور تحديث وكمبيوترك على طاولتنا</li>
<li>ضمان 12 شهرًا على شغل التصفير والبرمجة</li>
<li>ملفاتك وبياناتك ملكك — تُحذف بعد 30 يومًا من التسليم</li>
</ul>
<p style="margin-top:18px">تابع شغل الطاولة اليومي على إنستغرام: <a href="{IG_URL}" target="_blank" rel="noopener">@advance_checkup</a>.</p>
</div></div></div></section>
{cta_band("ar", "شغّل طاولتنا لصالحك", "أرسل بيانات كمبيوترك — نؤكد الدعم والسعر قبل ما يندفع أو ينشحن أي شيء.", "ابدأ طلبًا")}
"""
    return page("ar", "about", "من نحن — أدفانس تشيك أب، متخصصو برمجة كمبيوترات السيارات في البحرين",
                "«أدفانس تشيك أب» متخصصو برمجة كمبيوترات سيارات في البحرين: استنساخ ECU، تصفير إيرباق SRS، برمجة إيموبلايزر ومفاتيح — نخدم عملاء العالم بالبريد وأونلاين.",
                body)

def ar_contact():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">تواصل معنا</span>
<h1>ابدأ طلبًا</h1>
<p>أرسل صور كمبيوترك وبياناته لفحص الجدوى وسعر ثابت. كل الاستفسارات: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
<section style="padding-top:30px"><div class="wrap"><div class="grid grid-3">
<article class="card"><h3>نموذج الطلب</h3><p>أسرع طريق: النموذج يطلب بالضبط اللي نحتاجه — السيارة ورقم القطعة والخدمة المطلوبة. نرد بالإيميل بتأكيدك وسعرك الثابت.</p><div class="card-foot"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">افتح نموذج الطلب</a></div></article>
<article class="card"><h3>الإيميل</h3><p>اكتب لنا مباشرة، بالعربية أو الإنجليزية. ضمّن صورة ملصق الكمبيوتر متى ما قدرت — تسرّع تأكيدك.</p><div class="card-foot"><a class="btn btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a></div></article>
<article class="card"><h3>واتساب</h3><p>راسل الورشة على واتساب في ساعات العمل لأسئلة سريعة عن الدعم والشحن.</p><div class="card-foot"><a class="btn btn-wa" href="{WA_LINK}" target="_blank" rel="noopener">{WA_DISP}</a></div></article>
</div>
<div class="grid grid-2" style="margin-top:24px">
<div class="note-box"><h3>ساعات العمل</h3><p>السبت–الخميس، 09:00–21:00 بتوقيت البحرين (GMT+3). الطلبات والرسائل الواردة خارج الساعات أول الطابور صباح يوم العمل التالي.</p></div>
<div class="note-box"><h3>قبل ما تكتب</h3><ul class="check-list">
<li>سنة السيارة / نوعها / موديلها</li>
<li>صورة ملصق الكمبيوتر (رقم القطعة)</li>
<li>لشغل ECU: رقم الشاصي، ورقم قطعة البديل إذا عندك</li>
<li>لا ترسل أي ملف، ولا تشحن أي كمبيوتر، قبل ما يتأكد شغلك ويندفع</li>
</ul></div>
</div></div></section>
"""
    return page("ar", "contact", "ابدأ طلبًا — أدفانس تشيك أب",
                "أرسل صور كمبيوترك وبياناته لفحص الجدوى وسعر ثابت. كل الاستفسارات: advancecheckup.bh@outlook.com.",
                body)

# ---------------- Toyota & Lexus library (v2.1) ----------------
# Coverage data — framed as coverage, confirmed per exact part number. No invented part numbers.
TOYOTA_MODELS = [
    # name_en, name_ar, years, engines, diesel?
    ("Land Cruiser 300 (LC300)", "لاند كروزر 300", "2021–", "F33A-FTV 3.3 V6 diesel · V35A-FTS 3.5 V6 petrol", True),
    ("Land Cruiser 200 (LC200)", "لاند كروزر 200", "2008–2021", "1VD-FTV 4.5 V8 diesel · 1GR-FE 4.0 · V8 petrol (by part number)", True),
    ("Land Cruiser Prado", "لاند كروزر برادو", "2009–", "1GD-FTV 2.8 · 2GD-FTV 2.4 · 1KD-FTV 3.0 · 1GR-FE 4.0 · 2TR-FE 2.7", True),
    ("Hilux", "هايلكس", "2005–", "1GD-FTV 2.8 · 2GD-FTV 2.4 · 1KD-FTV 3.0 · 2KD-FTV 2.5 · 2TR-FE 2.7 · 1GR-FE 4.0", True),
    ("Fortuner", "فورتشنر", "2005–", "1GD-FTV 2.8 · 2GD-FTV 2.4 · 1KD-FTV 3.0 · 1GR-FE 4.0 · 2TR-FE 2.7", True),
    ("Camry", "كامري", "2012–", "2GR-FKS 3.5 V6 · 2.5 petrol / hybrid (by part number)", False),
    ("Corolla", "كورولا", "2013–", "1NR-FE 1.3 · 2ZR-FE 1.8", False),
    ("RAV4", "راف فور", "2013–", "Petrol & hybrid variants (by part number)", False),
    ("Tacoma (US)", "تاكوما (أمريكي)", "2005–", "2GR-FKS 3.5 · 2TR-FE 2.7", False),
    ("Tundra (US)", "تندرا (أمريكي)", "2007–", "V35A-FTS 3.5 (i-FORCE) · V8 (by part number)", False),
    ("Lexus LX / LX600", "لكزس LX / LX600", "2008–", "V35A-FTS 3.5 · 1VD-FTV 4.5 diesel (LX450d)", True),
    ("Lexus GX", "لكزس GX", "2010–", "1GR-FE 4.0 (GX400) · V35A-FTS 3.5 (GX550)", False),
    ("Lexus ES", "لكزس ES", "2013–", "2GR-FKS / FXS 3.5", False),
    ("Lexus IS", "لكزس IS", "2013–", "2GR-FKS 3.5 · 2.0 turbo (by part number)", False),
    ("Lexus RX", "لكزس RX", "2009–", "2GR-FKS / FXS 3.5 · hybrid (by part number)", False),
]

# Store catalog — drives the product cards AND the search index AND assets/js/catalog.js.
# Seed = clearly-marked COVERAGE entries: partNumber is null (confirmed from the customer's ECU label);
# price = the standard original-file service price. Real inventory later = data entry in this list only.
TOYOTA_PRODUCTS = [
    # id, model_en, model_ar, engine, ecu, partNumber (None = coverage seed, confirmed by ECU label), type, price
    ("ty-hilux-1gd-ori", "Hilux", "هايلكس", "1GD-FTV 2.8 D-4D", "Denso", None, "Original (Stock)", 49),
    ("ty-hilux-2gd-ori", "Hilux", "هايلكس", "2GD-FTV 2.4 D-4D", "Denso", None, "Original (Stock)", 49),
    ("ty-prado-1gd-ori", "Land Cruiser Prado", "لاند كروزر برادو", "1GD-FTV 2.8 D-4D", "Denso", None, "Original (Stock)", 49),
    ("ty-lc300-f33a-ori", "Land Cruiser 300", "لاند كروزر 300", "F33A-FTV 3.3 V6 Diesel", "Denso", None, "Original (Stock)", 49),
    ("ty-lc200-1vd-ori", "Land Cruiser 200", "لاند كروزر 200", "1VD-FTV 4.5 V8 Diesel", "Denso", None, "Original (Stock)", 49),
    ("ty-fortuner-1gd-ori", "Fortuner", "فورتشنر", "1GD-FTV 2.8 D-4D", "Denso", None, "Original (Stock)", 49),
    ("ty-camry-2gr-ori", "Camry", "كامري", "2GR-FKS 3.5 V6", "Denso", None, "Original (Stock)", 49),
    ("ty-corolla-2zr-ori", "Corolla", "كورولا", "2ZR-FE 1.8", "Denso", None, "Original (Stock)", 49),
    ("ty-lx600-v35a-ori", "Lexus LX600", "لكزس LX600", "V35A-FTS 3.5 V6", "Denso", None, "Original (Stock)", 49),
    ("ty-gx-1gr-ori", "Lexus GX", "لكزس GX", "1GR-FE 4.0 V6", "Denso", None, "Original (Stock)", 49),
    ("ty-tacoma-2gr-ori", "Tacoma (US)", "تاكوما (أمريكي)", "2GR-FKS 3.5 V6", "Denso", None, "Original (Stock)", 49),
    ("ty-rx-2gr-ori", "Lexus RX", "لكزس RX", "2GR-FKS / FXS 3.5 V6", "Denso", None, "Original (Stock)", 49),
]

def _model_tags(lang, diesel):
    if lang == "en":
        tags = ["Original file", "Stage 1", "DTC Off", "Immo"]
        tags.insert(3, "DPF · EGR · AdBlue" if diesel else "Vmax")
    else:
        tags = ["ملف أصلي", "ستيج 1", "حذف DTC", "إيمو"]
        tags.insert(3, "DPF · EGR · AdBlue" if diesel else "Vmax")
    return "".join(f'<span class="tag">{t}</span>' for t in tags)

def _model_cards(lang):
    out = []
    for name_en, name_ar, years, engines, diesel in TOYOTA_MODELS:
        name = name_ar if lang == "ar" else name_en
        cta = "اطلب هذا الملف" if lang == "ar" else "Request This File"
        yrs = "الموديلات" if lang == "ar" else "Years"
        out.append(f'<article class="card model-card"><div class="model-head"><h3>{name}</h3><span class="tag">{yrs} {years}</span></div>'
                   f'<p class="model-engines">{engines}</p><div class="model-tags">{_model_tags(lang, diesel)}</div>'
                   f'<div class="card-foot"><a class="btn btn-ghost btn-sm" href="{FORM_URL}" target="_blank" rel="noopener">{cta}</a></div></article>')
    return "".join(out)

def _product_cards(lang):
    out = []
    for pid, m_en, m_ar, engine, ecu, part, ftype, price in TOYOTA_PRODUCTS:
        model = m_ar if lang == "ar" else m_en
        if part:
            title = (f"ملف معايرة: {part}" if lang == "ar" else f"Calibration File: {part}")
        else:
            title = (f"ملف معايرة — {model} · {engine}" if lang == "ar" else f"Calibration File — {model} · {engine}")
        if lang == "en":
            rows = [("Model", model), ("Engine", engine), ("ECU family", ecu),
                    ("Part number", part or "Confirmed from your ECU label"), ("File type", ftype)]
            buy, ref = "Buy & Download", f"Ref: {m_en} · {engine} · {ftype} — mention this reference in the form."
            note = "Coverage entry — we confirm the exact file for your part number before payment."
        else:
            rows = [("الموديل", model), ("المحرك", engine), ("عائلة الكمبيوتر", ecu),
                    ("رقم القطعة", part or "يُؤكَّد من ملصق كمبيوترك"), ("نوع الملف", "أصلي (Stock)")]
            buy, ref = "اشترِ ونزّل", f"المرجع: {m_en} · {engine} · Original — اذكر هذا المرجع في النموذج."
            note = "إدخال تغطية — نؤكد الملف الدقيق لرقم قطعتك قبل الدفع."
        specs = "".join(f'<li><span>{k}</span><strong>{v}</strong></li>' for k, v in rows)
        out.append(f'<article class="card product-card"><span class="tag">{"تغطية" if lang == "ar" else "Coverage"} · {ftype}</span>'
                   f'<h3>{title}</h3><ul class="spec-list">{specs}</ul>'
                   f'<div class="price">${price}</div>'
                   f'<div class="card-foot"><a class="btn buy-btn" href="{FORM_URL}" target="_blank" rel="noopener" data-buy data-product="{pid}">{buy}</a>'
                   f'<p class="buy-note">{ref}<br>{note}</p>'
                   f'<p class="buy-policy">{"تنزيل فوري — الملفات الرقمية لا تُسترجع بعد التنزيل." if lang == "ar" else "Instant download — digital files are non-refundable after download."}</p></div></article>')
    return "".join(out)

def _how_buying(lang):
    if lang == "en":
        items = [("1 · Pay with PayPal", "Checkout is PayPal — pay by card or balance. The file price is fixed on the product card; nothing is charged before you confirm."),
                 ("2 · Secure download delivery", "Files in stock download instantly and automatically after payment. Files sourced to order are prepared for your exact software and delivered by secure link within a few working hours — the same working day. Links are valid for 48 hours, with a limited number of downloads, tied to your order."),
                 ("3 · If the file doesn't match", "Digital files are non-refundable once downloaded — so the remedy is a corrected file, not a refund. Send us your own original read: we verify it against the file we sent, and replace or repair the file until it matches your ECU. Support comes from the person who prepared it.")]
        h = "How buying works"
    else:
        items = [("١ · ادفع بـ PayPal", "الدفع عبر PayPal — ببطاقتك أو رصيدك. سعر الملف ثابت على بطاقة المنتج؛ وما ينخصم شيء قبل تأكيدك."),
                 ("٢ · تسليم برابط تنزيل آمن", "الملفات المتوفرة بالمخزون تُنزَّل فوريًا وتلقائيًا بعد الدفع. والملفات اللي تُجهَّز حسب الطلب تُحضَّر على سوفتويرك الدقيق وتُسلَّم برابط آمن خلال ساعات عمل قليلة — بنفس يوم العمل. الروابط صالحة 48 ساعة وبعدد تنزيلات محدود ومربوطة بطلبك."),
                 ("٣ · إذا ما طابق الملف", "الملفات الرقمية لا تُسترجع بعد التنزيل — فالحل هو ملف مصحّح، مو استرجاع مبلغ. أرسل لنا قراءتك الأصلية: نتحقق منها مقابل الملف اللي أرسلناه، ونستبدل الملف أو نصلّحه لين يطابق كمبيوترك. الدعم من الشخص اللي جهّز ملفك نفسه.")]
        h = "كيف تمشي عملية الشراء"
    cards = "".join(f'<div class="note-box"><h3>{t}</h3><p>{p}</p></div>' for t, p in items)
    return f'<div class="section-head"><h2>{h}</h2></div><div class="grid grid-3">{cards}</div>'

def products_ld(lang):
    items = []
    for i, (pid, m_en, m_ar, engine, ecu, part, ftype, price) in enumerate(TOYOTA_PRODUCTS, 1):
        model = m_ar if lang == "ar" else m_en
        name = (f"Calibration File: {part}" if part else
                (f"ملف معايرة — {model} · {engine}" if lang == "ar" else f"Calibration File — {model} · {engine}"))
        items.append({"@type": "ListItem", "position": i,
                      "item": {"@type": "Product", "name": name,
                               "category": "ECU calibration file",
                               "description": f"{model} · {engine} · {ecu}" + (f" · Part number {part}" if part else ""),
                               "offers": {"@type": "Offer", "price": str(price), "priceCurrency": "USD",
                                          "availability": "https://schema.org/InStock",
                                          "url": BASE + path_of(lang, "toyota-files"),
                                          "seller": {"@id": BASE + "/#business"}}}})
    return ld({"@context": "https://schema.org", "@type": "ItemList", "name": "Toyota & Lexus original (stock) files",
               "itemListElement": items})

def en_toyota():
    svc = products_ld("en") + ld({"@context": "https://schema.org", "@type": "Service", "name": "Toyota & Lexus File Library — Original & Tuning Files",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "description": "Original (stock) files, tuning files, solutions and immobilizer coverage for Toyota & Lexus Denso ECUs — confirmed by part number."})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">File Library · Toyota &amp; Lexus</span>
<h1>Toyota &amp; Lexus File Library</h1>
<p>Original (stock) files and tuning files for Toyota and Lexus — organized by model, engine and section. Toyota runs on <strong>Denso</strong> ECUs, and that is our home ground: we bench these units daily. Coverage below means <strong>files are available for these models and ECUs</strong> — your exact file is confirmed by part number before you pay: send the ECU label photo or the part number with your request.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">Request a Toyota File</a><a class="btn btn-ghost" href="#shop">Buy Original Files</a></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap">
<div class="section-head"><h2>Library by brand</h2><p>The file library is organized by brand sections. Toyota &amp; Lexus is live; further brand sections are added as they are catalogued — ask us about yours.</p></div>
<div class="grid grid-2">
<article class="card"><span class="tag">Live</span><h3>Toyota &amp; Lexus</h3><p>Original files, tuning files, solutions and immobilizer — the section you are reading now.</p><div class="card-foot"><a class="btn btn-ghost btn-sm" href="#models">Browse Coverage</a></div></article>
<article class="card"><span class="tag">Coming as catalogued</span><h3>More brands</h3><p>New brand sections join the library as their coverage is verified and catalogued. If your brand is not listed yet, send a request — coverage grows by demand.</p><div class="card-foot"><a class="btn btn-ghost btn-sm" href="{FORM_URL}" target="_blank" rel="noopener">Ask About Your Brand</a></div></article>
</div>
<div style="margin-top:26px">{lib_nav("en", local=True)}<div class="lib-nav" style="margin-top:10px"><a class="pill" href="#models">Coverage by Model</a><a class="pill" href="#shop">Buy &amp; Download</a><a class="pill" href="#how-buying">How Buying Works</a></div></div>
</div></section>
<section id="models"><div class="wrap">
<div class="section-head"><span class="eyebrow">Coverage</span><h2>Models &amp; engines covered</h2><p>Per model: original file, Stage 1 tuning, solutions and immobilizer services as tagged. Every job starts with a part-number confirmation — Denso part numbers look like <strong>89661-…</strong> on the ECU label.</p></div>
<div class="grid grid-3">{_model_cards("en")}</div>
<div class="callout" style="margin-top:26px"><p><strong>Find your exact file:</strong> photograph the ECU label (or copy the part number, e.g. 89661-xxxxx) and send it with your request. We match the file to your exact software — never to the model badge alone. Model not listed? Send the part number anyway; coverage is wider than this page.</p></div>
</div></section>
<section class="section-alt" id="shop"><div class="wrap">
<div class="section-head"><span class="eyebrow">Store · Original Files</span><h2>Buy original (stock) files</h2><p>Sellable stock files, sold on this site with PayPal and secure expiring download links. The cards below are coverage entries at the standard original-file price — your exact file is confirmed by part number before payment, and delivered for your ECU's software version.</p></div>
<div class="grid grid-3">{_product_cards("en")}</div>
</div></section>
<section id="how-buying"><div class="wrap">{_how_buying("en")}
<div class="note-box" style="margin-top:22px"><h3>Checkout status — honest note</h3><p>The instant-download checkout is being switched on. Until it is live, a Buy button opens our request form with the product pre-referenced: you pay by PayPal on our confirmation and receive your secure download link by email. No fake checkout — the button never pretends a payment happened here.</p></div>
</div></section>
<section class="section-alt" id="original"><div class="wrap">
<div class="section-head"><span class="eyebrow">Section · Original Files</span><h2>Original (stock) files</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>What a stock file is for</h3><ul class="check-list">
<li>Returning a tuned ECU to factory calibration</li>
<li>A clean base before a fresh tune — or a known-good reference for diagnosis</li>
<li>ECU replacement where the donor must start from the correct factory software</li>
<li>Recovering from a bad flash with the correct original data</li></ul></div>
<div class="note-box"><h3>Prices — the file-service rates</h3><ul class="check-list">
<li>Original file supply: <strong>$49</strong> (the product cards above)</li>
<li>Not sure which file your ECU needs? File diagnosis <strong>$15</strong> — credited in full toward the job</li>
<li>Need the data transferred instead? ECU file clone / transfer <strong>$49</strong></li></ul>
<div class="pay-btns" style="margin-top:14px">{pp_btn("en", "Toyota/Lexus — ECU File Diagnosis (credited toward your job)", 15, ship=False)}{pp_btn("en", "Toyota/Lexus — ECU File Clone / Transfer", 49, ship=False)}</div></div>
</div></div></section>
<section id="tuning"><div class="wrap">
<div class="section-head"><span class="eyebrow">Section · Tuning Files</span><h2>Tuning files for Toyota &amp; Lexus</h2><p>Hand-written on your original read — the same tuner, the same prices as our tuning service. Diesel D-4D engines (1GD / 2GD / 1KD / 2KD) are the Gulf workhorses and our most-requested Toyota work.</p></div>
<div class="table-scroll"><table><thead><tr><th>Service</th><th>Details</th><th>Price</th></tr></thead><tbody>
<tr><td>Stage 1 — Diesel (D-4D)</td><td>Stock hardware · checksum included</td><td class="price-cell">$59</td></tr>
<tr><td>Stage 1 — Petrol</td><td>Stock hardware · checksum included</td><td class="price-cell">$79</td></tr>
<tr><td>Diesel Bundle</td><td>Stage 1 + DPF Off + EGR Off</td><td class="price-cell">$99</td></tr>
<tr><td>Stage 2</td><td>Hardware list required</td><td class="price-cell">$129</td></tr>
<tr><td>Stage 3 / Custom</td><td>Built from your datalogs — quoted after diagnosis</td><td class="price-cell">from $199</td></tr>
<tr><td>TCU tuning</td><td>Automatic gearbox files where supported</td><td class="price-cell">$59</td></tr>
</tbody></table></div>
<p style="margin-top:18px"><a class="btn btn-ghost btn-sm" href="/tuning-file-service/">Open the Live Calculator</a></p>
</div></section>
<section class="section-alt" id="solutions"><div class="wrap">
<div class="section-head"><span class="eyebrow">Section · Solutions</span><h2>Solutions — DPF, EGR, AdBlue, DTC, Vmax</h2></div>
<div class="callout warn"><p><strong>⚖ Deletes: Off-Road / Motorsport / Export Use Only.</strong> DPF, EGR, AdBlue / SCR and lambda delete options are supplied exclusively for vehicles used off public roads, in motorsport, or for export to markets where they are permitted. Disabling emissions equipment on a road-going vehicle is unlawful in many countries; responsibility for compliance with your local law is yours, and the order form's confirmation checkbox is mandatory for delete options.</p></div>
<div class="table-scroll" style="margin-top:22px"><table><thead><tr><th>Solution</th><th>Typical Toyota / Lexus use</th><th>Price</th></tr></thead><tbody>
<tr><td>DPF Off ◆</td><td>D-4D diesels — Hilux, Prado, Fortuner, Land Cruiser</td><td class="price-cell">$45</td></tr>
<tr><td>EGR Off ◆</td><td>D-4D diesels</td><td class="price-cell">$45</td></tr>
<tr><td>AdBlue / SCR Off ◆</td><td>Later D-4D with SCR</td><td class="price-cell">$65</td></tr>
<tr><td>DTC Off</td><td>Selective removal, up to 5 codes</td><td class="price-cell">$35</td></tr>
<tr><td>Vmax Off</td><td>Speed limiter removal · included with any stage</td><td class="price-cell">$35</td></tr>
</tbody></table></div>
<p style="margin-top:16px">Added to a stage, solution prices drop (DPF/EGR +$25, AdBlue +$35, DTC +$20) — the <a href="/tuning-file-service/">live calculator</a> applies them automatically.</p>
</div></section>
<section id="immobilizer"><div class="wrap">
<div class="section-head"><span class="eyebrow">Section · Immobilizer</span><h2>Immobilizer — Toyota &amp; Lexus</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>From your file</h3><ul class="check-list">
<li>Immo-off / virgin file preparation from your own dump — <strong>$39</strong></li>
<li>For ECU replacement, all-keys-lost recovery and bench setup</li>
<li>The use case is required with every immo-off order</li></ul>
<div class="pay-btns" style="margin-top:14px">{pp_btn("en", "Toyota/Lexus — Immo-Off / Virgin File Preparation", 39, ship=False)}</div></div>
<div class="note-box"><h3>On the bench (mail-in)</h3><ul class="check-list">
<li>Immobilizer / key-data bench jobs with module + key supplied — from <strong>$99</strong></li>
<li>Full ECU cloning carries immobilizer data over automatically</li></ul>
<p style="margin-top:12px"><a class="btn btn-ghost btn-sm" href="/ecu-cloning/">ECU Cloning &amp; Bench Work</a></p></div>
</div></div></section>
{cta_band("en", "Send the part number — we confirm your file", "A photo of the Denso ECU label is enough. We confirm the exact file and the fixed price before you pay.", "Request a Toyota File")}
"""
    return page("en", "toyota-files", "Toyota & Lexus Files — Stock & Tuning Files, Denso ECUs | Advance Checkup",
                "Original (stock) and tuning files, solutions and immobilizer coverage for Toyota & Lexus Denso ECUs — Land Cruiser, Hilux, Prado, Camry. Matched by part number.",
                body, svc)

def ar_toyota():
    svc = products_ld("ar") + ld({"@context": "https://schema.org", "@type": "Service", "name": "مكتبة ملفات تويوتا ولكزس — ملفات أصلية وتيون",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "description": "ملفات أصلية (Stock) وملفات تيون وحلول وإيموبلايزر لكمبيوترات Denso في تويوتا ولكزس — تُؤكَّد برقم القطعة."})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">مكتبة الملفات · تويوتا ولكزس</span>
<h1>مكتبة ملفات تويوتا ولكزس</h1>
<p>ملفات أصلية (Stock) وملفات تيون لتويوتا ولكزس — منظمة حسب الموديل والمحرك والقسم. تويوتا تشتغل على كمبيوترات <strong>Denso</strong>، وهذا ملعبنا: نشتغل على هالوحدات على الطاولة كل يوم. التغطية تحت تعني <strong>الملفات متوفرة لهالموديلات والكمبيوترات</strong> — وملفك الدقيق يُؤكَّد برقم القطعة قبل ما تدفع: أرسل صورة ملصق الكمبيوتر أو رقم القطعة مع طلبك.</p>
<div class="hero-actions"><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">اطلب ملف تويوتا</a><a class="btn btn-ghost" href="#shop">اشترِ الملفات الأصلية</a></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap">
<div class="section-head"><h2>المكتبة حسب الشركة</h2><p>مكتبة الملفات منظمة بأقسام حسب الشركة. قسم تويوتا ولكزس شغال؛ وأقسام شركات ثانية تنضاف كل ما اكتمل فهرستها — اسألنا عن شركتك.</p></div>
<div class="grid grid-2">
<article class="card"><span class="tag">شغال</span><h3>تويوتا ولكزس</h3><p>ملفات أصلية وملفات تيون وحلول وإيموبلايزر — القسم اللي تقراه الحين.</p><div class="card-foot"><a class="btn btn-ghost btn-sm" href="#models">تصفح التغطية</a></div></article>
<article class="card"><span class="tag">تُضاف عند الفهرسة</span><h3>شركات ثانية</h3><p>أقسام الشركات الجديدة تنضم للمكتبة كل ما تُتحقق تغطيتها وتُفهرس. إذا شركتك مو مذكورة بعد، أرسل طلب — التغطية تكبر حسب الطلب.</p><div class="card-foot"><a class="btn btn-ghost btn-sm" href="{FORM_URL}" target="_blank" rel="noopener">اسأل عن شركتك</a></div></article>
</div>
<div style="margin-top:26px">{lib_nav("ar", local=True)}<div class="lib-nav" style="margin-top:10px"><a class="pill" href="#models">التغطية حسب الموديل</a><a class="pill" href="#shop">الشراء والتنزيل</a><a class="pill" href="#how-buying">كيف تمشي عملية الشراء</a></div></div>
</div></section>
<section id="models"><div class="wrap">
<div class="section-head"><span class="eyebrow">التغطية</span><h2>الموديلات والمحركات المغطاة</h2><p>لكل موديل: ملف أصلي وتيون ستيج 1 وحلول وإيموبلايزر حسب الوسوم. كل شغل يبدأ بتأكيد رقم القطعة — أرقام قطع Denso شكلها <strong>89661-…</strong> على ملصق الكمبيوتر.</p></div>
<div class="grid grid-3">{_model_cards("ar")}</div>
<div class="callout" style="margin-top:26px"><p><strong>لقِّ ملفك الدقيق:</strong> صوّر ملصق الكمبيوتر (أو انسخ رقم القطعة، مثال 89661-xxxxx) وأرسله مع طلبك. نطابق الملف مع سوفتويرك الدقيق — مو مع اسم الموديل بس. موديلك مو مذكور؟ أرسل رقم القطعة على أي حال؛ التغطية أوسع من هالصفحة.</p></div>
</div></section>
<section class="section-alt" id="shop"><div class="wrap">
<div class="section-head"><span class="eyebrow">المتجر · الملفات الأصلية</span><h2>اشترِ الملفات الأصلية (Stock)</h2><p>ملفات أصلية قابلة للبيع، تنباع على موقعنا بـPayPal وروابط تنزيل آمنة منتهية الصلاحية. البطاقات تحت إدخالات تغطية بسعر الملف الأصلي القياسي — وملفك الدقيق يُؤكَّد برقم القطعة قبل الدفع، ويُسلَّم على نسخة سوفتوير كمبيوترك.</p></div>
<div class="grid grid-3">{_product_cards("ar")}</div>
</div></section>
<section id="how-buying"><div class="wrap">{_how_buying("ar")}
<div class="note-box" style="margin-top:22px"><h3>حالة الدفع الفوري — ملاحظة صريحة</h3><p>دفع التنزيل الفوري قيد التشغيل. لين يشتغل، زر الشراء يفتح نموذج الطلب والمنتج مُشار له بالمرجع: تدفع بـPayPal عند تأكيدنا ويصلك رابط التنزيل الآمن بالإيميل. بدون دفع وهمي — الزر ما يدّعي أبدًا أن دفعة تمت هنا.</p></div>
</div></section>
<section class="section-alt" id="original"><div class="wrap">
<div class="section-head"><span class="eyebrow">القسم · الملفات الأصلية</span><h2>الملفات الأصلية (Stock)</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>وش فايدة ملف أصلي؟</h3><ul class="check-list">
<li>إرجاع كمبيوتر معايَر (تيون) إلى معايرة المصنع</li>
<li>قاعدة نظيفة قبل تيون جديد — أو مرجع مضمون للتشخيص</li>
<li>تبديل كمبيوتر يحتاج البديل يبدأ من سوفتوير المصنع الصحيح</li>
<li>الاسترجاع من فلاش خاطئ بالبيانات الأصلية الصحيحة</li></ul></div>
<div class="note-box"><h3>الأسعار — أسعار خدمات الملفات</h3><ul class="check-list">
<li>توريد ملف أصلي: <strong>$49</strong> (بطاقات المنتجات فوق)</li>
<li>مو متأكد أي ملف يحتاجه كمبيوترك؟ فحص ملف <strong>$15</strong> — يُخصم كاملًا من الشغل</li>
<li>تحتاج نقل البيانات بدلًا من ذلك؟ استنساخ / نقل ملف ECU بسعر <strong>$49</strong></li></ul>
<div class="pay-btns" style="margin-top:14px">{pp_btn("ar", "Toyota/Lexus — ECU File Diagnosis (credited toward your job)", 15, ship=False)}{pp_btn("ar", "Toyota/Lexus — ECU File Clone / Transfer", 49, ship=False)}</div></div>
</div></div></section>
<section id="tuning"><div class="wrap">
<div class="section-head"><span class="eyebrow">القسم · ملفات التيون</span><h2>ملفات تيون تويوتا ولكزس</h2><p>مكتوبة يدويًا على قراءتك الأصلية — نفس التيونر ونفس أسعار خدمة التيون عندنا. محركات الديزل D-4D (1GD / 2GD / 1KD / 2KD) هي عصب شغل الخليج وأكثر شغل تويوتا طلبًا عندنا.</p></div>
<div class="table-scroll"><table><thead><tr><th>الخدمة</th><th>التفاصيل</th><th>السعر</th></tr></thead><tbody>
<tr><td>ستيج 1 — ديزل (D-4D)</td><td>قطع أصلية · المجموع الاختباري مشمول</td><td class="price-cell">$59</td></tr>
<tr><td>ستيج 1 — بنزين</td><td>قطع أصلية · المجموع الاختباري مشمول</td><td class="price-cell">$79</td></tr>
<tr><td>حزمة الديزل</td><td>ستيج 1 + حذف DPF + حذف EGR</td><td class="price-cell">$99</td></tr>
<tr><td>ستيج 2</td><td>قائمة التعديلات مطلوبة</td><td class="price-cell">$129</td></tr>
<tr><td>ستيج 3 / مخصص</td><td>يُبنى من سجلات بياناتك — يُسعّر بعد التشخيص</td><td class="price-cell">من $199</td></tr>
<tr><td>تيون القير TCU</td><td>ملفات قير أوتوماتيك حيثما يدعم</td><td class="price-cell">$59</td></tr>
</tbody></table></div>
<p style="margin-top:18px"><a class="btn btn-ghost btn-sm" href="/ar/tuning-file-service/">افتح الحاسبة الحية</a></p>
</div></section>
<section class="section-alt" id="solutions"><div class="wrap">
<div class="section-head"><span class="eyebrow">القسم · الحلول</span><h2>الحلول — DPF وEGR وAdBlue وDTC وVmax</h2></div>
<div class="callout warn"><p><strong>⚖ الحذف: للطرق الوعرة / رياضة السيارات / التصدير فقط.</strong> خيارات حذف DPF وEGR وAdBlue / SCR واللامدا تُورَّد حصريًا لسيارات تُستخدم خارج الطرق العامة أو في رياضة السيارات أو للتصدير لأسواق تسمح بها. تعطيل معدات الانبعاثات على سيارة طرق غير قانوني في دول كثيرة؛ ومسؤولية الالتزام بقانون بلدك عليك، ومربع التأكيد في نموذج الطلب إلزامي لخيارات الحذف.</p></div>
<div class="table-scroll" style="margin-top:22px"><table><thead><tr><th>الحل</th><th>الاستخدام المعتاد في تويوتا / لكزس</th><th>السعر</th></tr></thead><tbody>
<tr><td>حذف DPF ◆</td><td>ديزل D-4D — هايلكس وبرادو وفورتشنر ولاند كروزر</td><td class="price-cell">$45</td></tr>
<tr><td>حذف EGR ◆</td><td>ديزل D-4D</td><td class="price-cell">$45</td></tr>
<tr><td>حذف AdBlue / SCR ◆</td><td>D-4D الأحدث مع SCR</td><td class="price-cell">$65</td></tr>
<tr><td>حذف DTC</td><td>حذف انتقائي حتى 5 أكواد</td><td class="price-cell">$35</td></tr>
<tr><td>إلغاء Vmax</td><td>إلغاء محدد السرعة · مشمول مع أي ستيج</td><td class="price-cell">$35</td></tr>
</tbody></table></div>
<p style="margin-top:16px">عند الإضافة لستيج تنخفض أسعار الحلول (DPF/EGR +$25، AdBlue +$35، DTC +$20) — <a href="/ar/tuning-file-service/">الحاسبة الحية</a> تطبّقها تلقائيًا.</p>
</div></section>
<section id="immobilizer"><div class="wrap">
<div class="section-head"><span class="eyebrow">القسم · الإيموبلايزر</span><h2>الإيموبلايزر — تويوتا ولكزس</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>من ملفك</h3><ul class="check-list">
<li>تجهيز ملف إلغاء إيمو / Virgin من قراءتك — <strong>$39</strong></li>
<li>لتبديل الكمبيوتر واسترجاع فقدان كل المفاتيح وشغل التجهيز على الطاولة</li>
<li>سبب الاستخدام مطلوب مع كل طلب إلغاء إيمو</li></ul>
<div class="pay-btns" style="margin-top:14px">{pp_btn("ar", "Toyota/Lexus — Immo-Off / Virgin File Preparation", 39, ship=False)}</div></div>
<div class="note-box"><h3>على الطاولة (بريد)</h3><ul class="check-list">
<li>شغل إيموبلايزر / بيانات مفاتيح على الطاولة مع الكمبيوتر + المفتاح — من <strong>$99</strong></li>
<li>استنساخ الكمبيوتر الكامل ينقل بيانات الإيموبلايزر تلقائيًا</li></ul>
<p style="margin-top:12px"><a class="btn btn-ghost btn-sm" href="/ar/ecu-cloning/">استنساخ ECU وشغل الطاولة</a></p></div>
</div></div></section>
{cta_band("ar", "أرسل رقم القطعة — نؤكد ملفك", "صورة ملصق كمبيوتر Denso تكفي. نؤكد الملف الدقيق والسعر الثابت قبل ما تدفع.", "اطلب ملف تويوتا")}
"""
    return page("ar", "toyota-files", "ملفات تويوتا ولكزس — ملفات أصلية وتيون لكمبيوترات Denso | أدفانس تشيك أب",
                "ملفات أصلية (Stock) وملفات تيون وحلول وإيموبلايزر لكمبيوترات Denso في تويوتا ولكزس — لاند كروزر وهايلكس وبرادو وكامري ولكزس. تُؤكَّد برقم القطعة.",
                body, svc)

# ---------------- Guides (SEO pack, 2026-12-31) ----------------
# GUIDE_CONTENT[slug][lang] = dict(title, desc, h1, intro, sections=[(h2, html)], cta=(h2, p))
GUIDE_CONTENT = {
"srs-crash-data-reset-guide": {
 "en": dict(
  title="SRS Crash Data Reset — What It Is & When You Need It | Advance Checkup",
  desc="After an accident, your SRS module stores crash data that a scan tool can't clear. What a bench crash-data reset does, when you need it, and what it costs.",
  h1="SRS Airbag Module Crash Data Reset — What It Is and When You Need It",
  intro="Your car was in an accident, the deployed parts have been replaced, the airbag light is still on — and your scan tool clears the codes only for them to come straight back. That is crash data. This guide explains what it is, why only a bench reset removes it, and how to tell whether you need one.",
  sections=[
   ("What crash data actually is",
    '''<p>The SRS (airbag) control module records every deployment event — airbags fired, pretensioners fired, severe impacts — into non-volatile memory (EEPROM or MCU flash) inside the module. This record is <strong>permanent by design</strong>: it is evidence-grade data, so it is not stored as an ordinary fault code and <strong>cannot be erased with a diagnostic scan tool</strong>. Clearing codes with a scanner only clears the temporary fault list; the stored crash record remains, the module keeps reporting it, and the airbag warning light stays on.</p>'''),
   ("Signs you need a reset — not another scan",
    '''<ul class="check-list">
<li>The airbag light stays on after all deployed components have been replaced and the wiring repaired</li>
<li>Crash-record / deployment-history codes return immediately every time they are cleared</li>
<li>A replacement module came from a donor car that had itself been in an accident</li>
<li>The module reports an internal "crash event stored" fault that no parts replacement removes</li></ul>'''),
   ("Reset vs. replacing the module",
    '''<p>A brand-new module usually needs dealer programming and coding to your car before it works — and the part itself is often the most expensive option. A used module is cheaper but carries the <strong>donor car's</strong> crash data and identity, so it frequently shows the same light for a different reason. A bench reset keeps <strong>your own module</strong> — the one your car already knows, with its original coding — and removes only the crash record. In most cases it is the cheapest of the three routes and the only one that is plug-and-play afterwards.</p>'''),
   ("What a reset does — and what it does not do",
    '''<ul class="check-list">
<li><strong>Does:</strong> clear the stored crash-event data and the resulting hard codes on professional bench equipment, then verify the module responds cleanly before it is returned</li>
<li><strong>Does not:</strong> repair deployed airbags, fired pretensioners, damaged impact sensors, wiring faults, or a module with burnt or water-damaged electronics — those are parts and hardware repairs, not data</li></ul>
<p>If your module has hardware damage, we find it on the bench, tell you, and quote the repair separately — you may decline and pay only the $25 bench fee.</p>'''),
   ("Your two routes: mail the module, or send the file",
    '''<p><strong>Mail-in reset — $54</strong> (modules of the MCU / chip type $69). You ship us the module; bench turnaround is 24 hours from arrival; your own module returns plug-and-play with a <strong>12-month warranty</strong> on the reset work.</p>
<p><strong>File reset — $25.</strong> If you have a programmer and can read the module's EEPROM/MCU dump yourself, send us the file instead: we clear the crash data from the data and return the edited file by email. Not sure which route fits? A <strong>$15 file diagnosis</strong> is credited in full toward the job.</p>'''),
   ("Safety rule: ship the module only",
    '''<div class="callout warn"><p><strong>Ship the control module ONLY.</strong> Never send an airbag, inflator, steering wheel or seat belt — those are regulated dangerous goods (Class 9, UN3268) and will be refused and returned at the sender's cost. The electronic module on its own is ordinary electronics and ships worldwide as a normal parcel.</p></div>'''),
  ],
  cta=("Get your module reset", "Send a photo of your module label — we confirm support and your fixed price before you pay or ship anything.")),
 "ar": dict(
  title="تصفير بيانات حوادث SRS — وش هو ومتى تحتاجه | أدفانس تشيك أب",
  desc="بعد الحادث، كمبيوتر SRS يخزّن بيانات حادث ما يقدر أي جهاز فحص يمسحها. وش يسوي تصفير الطاولة، ومتى تحتاجه، وكم يكلف.",
  h1="تصفير بيانات حوادث كمبيوتر الإيرباق SRS — وش هو ومتى تحتاجه",
  intro="سيارتك تعرضت لحادث، وبدّلت القطع المنفجرة، ولمبة الإيرباق لازالت مولّعة — وجهاز الفحص يمسح الأكواد وترجع فورًا. هذه هي «بيانات الحادث». هالدليل يشرح وش هي، وليش ما يزيلها إلا تصفير على طاولة العمل، وكيف تعرف إنك تحتاجه.",
  sections=[
   ("وش هي بيانات الحادث فعليًا",
    '''<p>كمبيوتر التحكم بالإيرباق (SRS) يسجّل كل حدث انفجار — إيرباقات انفتحت، شدّادات أحزمة انشدّت، صدمات قوية — في ذاكرة دائمة (EEPROM أو فلاش MCU) داخل الكمبيوتر نفسه. هالسجل <strong>دائم بقصد التصميم</strong>: بيانات بدرجة الأدلة، فما تُخزَّن ككود عطل عادي و<strong>ما تنمسح بأي جهاز فحص تشخيصي</strong>. مسح الأكواد بالماسح يمسح قائمة الأعطال المؤقتة فقط؛ وسجل الحادث المخزّن يبقى، والكمبيوتر يظل يبلّغ عنه، ولمبة الإيرباق تظل مولّعة.</p>'''),
   ("علامات إنك تحتاج تصفير — مو فحص ثاني",
    '''<ul class="check-list">
<li>لمبة الإيرباق مولّعة بعد تبديل كل القطع المنفجرة وإصلاح الأسلاك</li>
<li>أكواد سجل الحادث / الانفجار ترجع فورًا كل مرة تُمسح</li>
<li>كمبيوتر بديل جاي من سيارة متبرعة كانت هي نفسها في حادث</li>
<li>الكمبيوتر يبلّغ عن عطل داخلي «حادث مخزّن» ما يشيله أي تبديل قطع</li></ul>'''),
   ("التصفير مقابل تبديل الكمبيوتر",
    '''<p>الكمبيوتر الجديد غالبًا يحتاج برمجة وتكويد عند الوكيل قبل ما يشتغل — والقطعة نفسها غالبًا أغلى خيار. والكمبيوتر المستعمل أرخص لكنه يحمل بيانات حادث <strong>سيارة المتبرع</strong> وهويتها، فكثيرًا يولّع نفس اللمبة لسبب ثاني. أما تصفير الطاولة فيبقي <strong>كمبيوترك أنت</strong> — اللي سيارتك تعرفه أصلًا بتكويده الأصلي — ويزيل سجل الحادث فقط. في أغلب الحالات هو أرخص الطرق الثلاثة والوحيد اللي يركّب ويشتغل مباشرة بعدها.</p>'''),
   ("وش يسوي التصفير — ووش ما يسويه",
    '''<ul class="check-list">
<li><strong>يسوي:</strong> مسح بيانات الحادث المخزّنة والأكواد الصلبة الناتجة عنها على أجهزة طاولة عمل احترافية، ثم التحقق إن الكمبيوتر يستجيب نظيف قبل إرجاعه</li>
<li><strong>ما يسوي:</strong> ما يصلّح إيرباق منفجر، ولا شدّاد محترق، ولا حساسات صدمة تالفة، ولا أعطال أسلاك، ولا كمبيوتر محترق إلكترونيًا أو متضرر بالماء — هذي قطع وإصلاحات مادية، مو بيانات</li></ul>
<p>إذا كان بكمبيوترك ضرر مادي، نكتشفه على الطاولة ونخبرك ونسعّر الإصلاح منفصلًا — ولك ترفض وتدفع رسم الفحص $25 فقط.</p>'''),
   ("طريقان لك: اشحن الكمبيوتر، أو أرسل الملف",
    '''<p><strong>تصفير بالبريد — $54</strong> (كمبيوترات نوع MCU / الشريحة بسعر $69). تشحن لنا الكمبيوتر؛ والتنفيذ على الطاولة خلال 24 ساعة من الوصول؛ ويرجع لك نفس كمبيوترك يركّب ويشتغل مباشرة مع <strong>ضمان 12 شهرًا</strong> على شغل التصفير.</p>
<p><strong>تصفير من ملف — $25.</strong> إذا عندك جهاز برمجة وتقدر تقرأ ملف ذاكرة الكمبيوتر (EEPROM/MCU) بنفسك، أرسل لنا الملف بدل القطعة: نمسح بيانات الحادث من البيانات ونرجّع الملف المعدّل بالإيميل. مو متأكد أي طريق يناسبك؟ <strong>فحص ملف بـ$15</strong> يُخصم كاملًا من الشغل.</p>'''),
   ("قاعدة سلامة: اشحن الكمبيوتر وحده فقط",
    '''<div class="callout warn"><p><strong>اشحن كمبيوتر التحكم فقط.</strong> لا ترسل أبدًا إيرباق أو منفاخ أو عجلة قيادة أو حزام أمان — هذي مواد خطرة منظمة (Class 9, UN3268) وتُرفض وتُرجع على حساب المرسل. الكمبيوتر الإلكتروني وحده إلكترونيات عادية ويُشحن للعالم كله كطرد عادي.</p></div>'''),
  ],
  cta=("صفّر كمبيوترك", "أرسل صورة ملصق الكمبيوتر — نؤكد الدعم وسعرك الثابت قبل ما تدفع أو تشحن أي شيء.")),
},
"ecu-cloning-guide": {
 "en": dict(
  title="ECU Cloning Explained — Move Data to a Replacement ECU | Advance Checkup",
  desc="ECU cloning copies your original ECU's complete data — immobilizer, VIN, coding — onto a replacement unit. When it works, what it costs, and its limits.",
  h1="ECU Cloning Explained — Moving Your Data to a Replacement ECU",
  intro="Your ECU has failed, but a replacement ECU on its own will not start the car — the immobilizer data, VIN and coding live in the old unit. Cloning moves all of it. Here is exactly what gets transferred, when cloning is the right answer, and where its honest limits are.",
  sections=[
   ("What cloning transfers",
    '''<p>A clone is a complete data transfer from your original ECU to a donor (replacement) ECU of the same part number: the flash and EEPROM contents, which carry the <strong>immobilizer data, VIN, key data, coding/configuration and learned adaptations</strong>. After the transfer, the donor behaves as the original — in most applications you fit it and the car starts, with no dealer visit and no key relearn.</p>'''),
   ("When cloning is the right answer",
    '''<ul class="check-list">
<li>The original ECU is dead, water-damaged, burnt, or no longer communicates — but its memory can still be read</li>
<li>A used replacement ECU is available at a fraction of the new-part price</li>
<li>The car cannot practically go to a dealer (location, age, or dealer support ended)</li>
<li>You want the replacement to keep the car's original coding and options exactly</li></ul>'''),
   ("The donor rule: matching part number",
    '''<p>The donor must be a <strong>matching part number</strong> (hardware family) to the original. This is why we ask for label photos of <em>both</em> units before you pay or ship anything: we verify the pair can actually be cloned, and tell you plainly if it cannot. A wrong donor discovered after shipping helps nobody.</p>'''),
   ("Clone vs. brand-new ECU and dealer programming",
    '''<p>A new ECU is a blank: it needs dealer (or dealer-level) programming with the car present, plus the part cost. A clone needs only the two modules in the post. Where a working donor exists, cloning is normally the faster and cheaper route — and it preserves settings a fresh dealer setup may not restore identically.</p>'''),
   ("When the original will not read: recovery",
    '''<p>If the original ECU does not communicate at all, the data can often still be recovered by reading the memory chips directly (chip-off recovery) and transferring it to the donor — <strong>$159–219</strong>, quoted by case after inspection. If the data genuinely cannot be recovered, you pay only the <strong>$25 bench fee</strong> and the balance is refunded.</p>'''),
   ("Honest limits",
    '''<ul class="check-list x-list">
<li>Cloning cannot repair a donor ECU with hardware faults, and cannot fix mechanical or wiring problems on the vehicle</li>
<li>Some vehicles may still need a key relearn or adaptation after installation — we tell you for your model before you order, not after</li>
<li>Data destroyed beyond recovery (burnt memory, severe board damage) cannot be cloned — the bench fee rule above applies</li></ul>'''),
   ("Prices",
    '''<div class="table-scroll"><table><tbody>
<tr><td>ECU cloning — standard (original reads normally)</td><td class="price-cell">$99</td></tr>
<tr><td>ECU VIN programming / virginising / setup</td><td class="price-cell">$84</td></tr>
<tr><td>No-read / fried original recovery (chip-off)</td><td class="price-cell">$159–219</td></tr>
<tr><td>ECU file clone — from two dump files, no shipping</td><td class="price-cell">$49</td></tr>
<tr><td>Bench fee — only if a unit proves unrepairable</td><td class="price-cell">$25</td></tr>
</tbody></table></div>
<p>Bench turnaround is 24–48 hours from arrival, with a 12-month warranty on our programming work. Full detail on the <a href="/ecu-cloning/">ECU cloning service page</a>.</p>'''),
  ],
  cta=("Send both part numbers first", "Message us with the original and donor part numbers plus the VIN — we confirm the clone is possible before you pay.")),
 "ar": dict(
  title="استنساخ ECU مشروحًا — نقل بياناتك إلى كمبيوتر بديل | أدفانس تشيك أب",
  desc="استنساخ ECU ينقل بيانات كمبيوترك الأصلي كاملة — الإيموبلايزر ورقم الشاصي والتكويد — إلى وحدة بديلة. متى ينجح، وكم يكلف، ووش حدوده.",
  h1="استنساخ ECU مشروحًا — نقل بياناتك إلى كمبيوتر بديل",
  intro="كمبيوترك تعطّل، لكن الكمبيوتر البديل وحده ما راح يشغّل السيارة — بيانات الإيموبلايزر ورقم الشاصي والتكويد ساكنة في الوحدة القديمة. الاستنساخ ينقلها كلها. هنا بالضبط وش ينتقل، ومتى يكون الاستنساخ هو الجواب الصح، ووين حدوده الصريحة.",
  sections=[
   ("وش ينقل الاستنساخ",
    '''<p>الاستنساخ هو نقل كامل للبيانات من كمبيوترك الأصلي إلى كمبيوتر بديل (donor) من نفس رقم القطعة: محتويات الفلاش وEEPROM، وهي تحمل <strong>بيانات الإيموبلايزر ورقم الشاصي وبيانات المفاتيح والتكويد/الإعدادات والتعلّمات المكتسبة</strong>. بعد النقل يتصرّف البديل كالأصلي — في أغلب السيارات تركّبه وتشتغل السيارة، بدون زيارة وكيل وبدون إعادة تعلّم مفاتيح.</p>'''),
   ("متى يكون الاستنساخ هو الجواب الصح",
    '''<ul class="check-list">
<li>الكمبيوتر الأصلي ميت أو متضرر بالماء أو محترق أو ما عاد يتواصل — لكن ذاكرته لازالت تُقرأ</li>
<li>كمبيوتر بديل مستعمل متوفر بجزء بسيط من سعر الجديد</li>
<li>السيارة ما تقدر عمليًا تروح للوكيل (الموقع، أو عمر السيارة، أو دعم الوكيل انتهى)</li>
<li>تبي البديل يحتفظ بتكويد السيارة الأصلي وخياراتها بالضبط</li></ul>'''),
   ("قاعدة البديل: رقم قطعة مطابق",
    '''<p>البديل لازم يكون <strong>رقم قطعة مطابق</strong> (نفس عائلة العتاد) للأصلي. عشان جذي نطلب صور ملصق <em>الوحدتين</em> قبل ما تدفع أو تشحن أي شيء: نتحقق إن الزوج يقبل الاستنساخ فعليًا، ونقولك بصراحة إذا ما يقبل. بديل غلط يُكتشف بعد الشحن ما يفيد أحد.</p>'''),
   ("الاستنساخ مقابل كمبيوتر جديد وبرمجة الوكيل",
    '''<p>الكمبيوتر الجديد فاضي: يحتاج برمجة وكيل (أو بمستوى الوكيل) والسيارة حاضرة، زائد سعر القطعة. أما الاستنساخ فيحتاج الكمبيوترين بالبريد فقط. حيثما يوجد بديل شغال، الاستنساخ عادة أسرع وأرخص — ويحفظ إعدادات قد ما يرجّعها إعداد وكيل جديد بنفس التطابق.</p>'''),
   ("إذا الأصلي ما يقرأ: الاسترجاع",
    '''<p>إذا الكمبيوتر الأصلي ما يتواصل أبدًا، غالبًا لازالت البيانات تُسترجع بقراءة شرائح الذاكرة مباشرة (استرجاع من الشريحة) ونقلها إلى البديل — <strong>$159–219</strong>، تُسعّر حسب الحالة بعد الفحص. وإذا تعذّر استرجاع البيانات فعليًا، تدفع <strong>رسم الفحص $25</strong> فقط ويُرد لك الباقي.</p>'''),
   ("حدود صريحة",
    '''<ul class="check-list x-list">
<li>الاستنساخ ما يصلّح كمبيوتر بديل فيه عطل مادي، ولا يصلّح مشاكل ميكانيكية أو أسلاك في السيارة</li>
<li>بعض السيارات قد تحتاج إعادة تعلّم مفتاح أو تكييف بعد التركيب — نخبرك لموديلك قبل ما تطلب، مو بعد</li>
<li>بيانات تدمّرت فوق الاسترجاع (ذاكرة محترقة، ضرر لوحة شديد) ما تُستنسخ — وتنطبق قاعدة رسم الفحص فوق</li></ul>'''),
   ("الأسعار",
    '''<div class="table-scroll"><table><tbody>
<tr><td>استنساخ ECU — قياسي (الأصلي يُقرأ طبيعيًا)</td><td class="price-cell">$99</td></tr>
<tr><td>برمجة VIN / تجهيز Virgin / إعداد</td><td class="price-cell">$84</td></tr>
<tr><td>استرجاع أصلي لا يقرأ / محترق (من الشريحة)</td><td class="price-cell">$159–219</td></tr>
<tr><td>استنساخ ملف ECU — من ملفين، بدون شحن</td><td class="price-cell">$49</td></tr>
<tr><td>رسم الفحص — فقط إذا ثبت أن القطعة غير قابلة للإصلاح</td><td class="price-cell">$25</td></tr>
</tbody></table></div>
<p>التنفيذ على الطاولة خلال 24–48 ساعة من الوصول، مع ضمان 12 شهرًا على شغل البرمجة. التفاصيل الكاملة في <a href="/ar/ecu-cloning/">صفحة خدمة استنساخ ECU</a>.</p>'''),
  ],
  cta=("أرسل رقمي القطعتين أولًا", "راسلنا برقم القطعة الأصلي والبديل ورقم الشاصي — نؤكد إمكانية الاستنساخ قبل ما تدفع.")),
},
"how-to-read-send-ecu-file": {
 "en": dict(
  title="How to Read & Send Your ECU File for a File Service | Advance Checkup",
  desc="A step-by-step guide for technicians: read a complete ECU/SRS dump, package it correctly, and send it for a file service — plus the mistakes that waste a day.",
  h1="How to Read and Send Your ECU File for a File Service",
  intro="File services live or die on the read. A complete, original, correctly-labelled dump gets edited and returned the same working day; a partial or wrong file costs everyone a day of messages. This is the exact workflow we ask our own trade customers to follow.",
  sections=[
   ("What we need: a complete original read",
    '''<p>Send the <strong>full read</strong> your tool produces for the area being worked on — complete flash and/or EEPROM/MCU dump, exactly as read, from <strong>your</strong> module. Never send a partial read when a full one is available, never send a file that was already modified without saying so, and never edit the file yourself before sending: work from the untouched original and keep your own backup copy untouched too.</p>'''),
   ("Reading routes and tools",
    '''<ul class="check-list">
<li><strong>ECU files:</strong> OBD, bench or boot read with any professional tool — KESS3, Autotuner, FLEX, CMD, Dimsport, PCMFlash, FoxFlash, bFlash, K-TAG and similar. Tell us the tool and the read type (OBD / Bench / Boot) with your request</li>
<li><strong>SRS files:</strong> an EEPROM/MCU programmer read of the module's memory — send the full dump, not a screenshot of codes</li>
<li><strong>Always include:</strong> a photo of the module/ECU label (part number), vehicle year / make / model, and for clone work the second file — the read from the donor/target unit</li></ul>'''),
   ("Package it right",
    '''<ul class="check-list">
<li>Keep the original filename your tool gave the read; if you rename it, use the part number</li>
<li>Compress large reads into a single .zip and name it with the part number</li>
<li>Add a short note: vehicle, part number, tool + read type, and exactly what you want done (reset / clone / diagnosis / tune + options)</li>
<li>Do not split one read across several messages — one job, one package</li></ul>'''),
   ("How sending works here",
    '''<p>Our flow protects both sides, so files move <em>after</em> payment, never before:</p>
''' + "" + '''<div class="steps"><div class="step"><div class="n">1</div><h3>Request form</h3><p>Vehicle, part number and the service you want. Do not attach any file yet.</p></div><div class="step"><div class="n">2</div><h3>Feasibility + price</h3><p>We reply by email: supported or not, and the exact fixed price.</p></div><div class="step"><div class="n">3</div><h3>Pay</h3><p>Payment received is what unlocks the upload step.</p></div><div class="step"><div class="n">4</div><h3>Upload</h3><p>Reply to our email with the dump attached (up to ~20 MB), or send a WeTransfer / Google Drive link for larger files.</p></div><div class="step"><div class="n">5</div><h3>Edited file back</h3><p>Returned by email — same working day in most cases — with write-back notes.</p></div></div>'''),
   ("Five mistakes that waste a day",
    '''<ul class="check-list x-list">
<li>A partial read where the tool offered a full one</li>
<li>An already-tuned or already-edited file sent as if it were the original</li>
<li>The file of a different module than the label photo shows</li>
<li>A corrupt archive, or the read split across half a dozen messages</li>
<li>Writing the returned file with different tool settings than the read — a bad write is not a bad file; write back the way you read</li></ul>'''),
   ("No programmer? Use the bench instead",
    '''<p>File services are technician-to-technician: reading and writing are your tool and your labour. If you cannot read the module yourself, the <a href="/srs-airbag-module-reset/">mail-in service</a> is the same bench doing the whole job. And if you are unsure whether your file can be worked on at all, start with the <strong>$15 file diagnosis</strong> — credited in full toward the repair if you proceed.</p>'''),
  ],
  cta=("Send a file request", "Tell us the vehicle, part number and service — we confirm feasibility and the fixed price before you pay or upload anything.")),
 "ar": dict(
  title="كيف تقرأ ملف ECU وترسله لخدمة ملفات | أدفانس تشيك أب",
  desc="دليل خطوة بخطوة للفنيين: اقرأ ملف ECU/SRS كاملًا، جهّزه صح، وأرسله لخدمة ملفات — زائد الأخطاء اللي تضيّع يوم كامل.",
  h1="كيف تقرأ ملف ECU وترسله لخدمة ملفات",
  intro="خدمات الملفات تنجح أو تفشل على القراءة. ملف كامل وأصلي ومُسمّى صح يُعدَّل ويرجع بنفس يوم العمل؛ وملف ناقص أو غلط يكلّف الكل يوم رسائل. هذا هو سير العمل نفسه اللي نطلبه من عملائنا الفنيين.",
  sections=[
   ("وش نحتاج: قراءة أصلية كاملة",
    '''<p>أرسل <strong>القراءة الكاملة</strong> اللي ينتجها جهازك للمنطقة المطلوب الشغل عليها — فلاش كامل و/أو EEPROM/MCU كما قُرئ بالضبط، من كمبيوترك <strong>أنت</strong>. لا ترسل قراءة جزئية إذا الكاملة متوفرة، ولا ترسل ملف سبق تعديله دون ما تقول، ولا تعدّل الملف بنفسك قبل الإرسال: اشتغل من الأصل غير الملموس واحتفظ بنسختك الاحتياطية غير ملموسة أيضًا.</p>'''),
   ("طرق القراءة والأجهزة",
    '''<ul class="check-list">
<li><strong>ملفات ECU:</strong> قراءة OBD أو طاولة أو Boot بأي جهاز احترافي — KESS3 وAutotuner وFLEX وCMD وDimsport وPCMFlash وFoxFlash وbFlash وK-TAG وأمثالها. اذكر الجهاز ونوع القراءة (OBD / طاولة / Boot) مع طلبك</li>
<li><strong>ملفات SRS:</strong> قراءة مبرمج EEPROM/MCU لذاكرة الكمبيوتر — أرسل الملف الكامل، مو لقطة شاشة للأكواد</li>
<li><strong>دائمًا أرفق:</strong> صورة ملصق الكمبيوتر (رقم القطعة)، سنة السيارة ونوعها وموديلها، ولشغل الاستنساخ الملف الثاني — قراءة الوحدة البديلة/الهدف</li></ul>'''),
   ("جهّزه صح",
    '''<ul class="check-list">
<li>خلِّ اسم الملف الأصلي اللي عطاك إياه الجهاز؛ وإذا غيّرته، استخدم رقم القطعة</li>
<li>اضغط القراءات الكبيرة في ملف .zip واحد وسمِّه برقم القطعة</li>
<li>أضف ملاحظة قصيرة: السيارة، رقم القطعة، الجهاز + نوع القراءة، ووش تبي بالضبط (تصفير / استنساخ / فحص / تيون + الخيارات)</li>
<li>لا تقسّم قراءة وحدة على عدة رسائل — شغل واحد، حزمة وحدة</li></ul>'''),
   ("كيف يمشي الإرسال عندنا",
    '''<p>سيرنا يحمي الطرفين، فالملفات تتحرك <em>بعد</em> الدفع، أبدًا مو قبله:</p>
<div class="steps"><div class="step"><div class="n">1</div><h3>نموذج الطلب</h3><p>السيارة ورقم القطعة والخدمة المطلوبة. لا ترفق أي ملف بعد.</p></div><div class="step"><div class="n">2</div><h3>الجدوى + السعر</h3><p>نرد بالإيميل: مدعوم أو لا، والسعر الثابت الدقيق.</p></div><div class="step"><div class="n">3</div><h3>ادفع</h3><p>وصول الدفع هو ما يفتح خطوة الرفع.</p></div><div class="step"><div class="n">4</div><h3>ارفع</h3><p>رد على إيميلنا والملف مرفق (لحد ~20 MB)، أو أرسل رابط WeTransfer / Google Drive للملفات الأكبر.</p></div><div class="step"><div class="n">5</div><h3>الملف المعدّل يرجع</h3><p>يرجع بالإيميل — بنفس يوم العمل في أغلب الحالات — مع ملاحظات الكتابة.</p></div></div>'''),
   ("خمسة أخطاء تضيّع يوم كامل",
    '''<ul class="check-list x-list">
<li>قراءة جزئية والجهاز عارض قراءة كاملة</li>
<li>ملف سبق تيونه أو تعديله يُرسل كأنه الأصلي</li>
<li>ملف كمبيوتر مختلف عن اللي بملصقه بالصورة</li>
<li>أرشيف تالف، أو القراءة مقسمة على ست رسائل</li>
<li>كتابة الملف الراجع بإعدادات جهاز مختلفة عن القراءة — الكتابة الخاطئة مو ملف خاطئ؛ اكتب بنفس طريقة القراءة</li></ul>'''),
   ("ما عندك جهاز قراءة؟ استخدم الطاولة بدلًا",
    '''<p>خدمات الملفات من فني إلى فني: القراءة والكتابة جهازك وشغلك. إذا ما تقدر تقرأ الكمبيوتر بنفسك، <a href="/ar/srs-airbag-module-reset/">خدمة البريد</a> هي نفس الطاولة تسوي الشغل كله. وإذا مو متأكد إن ملفك يقبل الشغل أصلًا، ابدأ بـ<strong>فحص ملف $15</strong> — يُخصم كاملًا من الإصلاح إذا أكملت.</p>'''),
  ],
  cta=("أرسل طلب ملف", "اذكر السيارة ورقم القطعة والخدمة — نؤكد الجدوى والسعر الثابت قبل ما تدفع أو ترفع أي شيء.")),
},
"stage-1-tuning-guide": {
 "en": dict(
  title="Stage 1 Tuning Files — Realistic Gains, Diesel vs Petrol | Advance Checkup",
  desc="What a Stage 1 file can honestly deliver on stock hardware: typical gains for turbo diesels and petrols, what it can't do, prerequisites, and prices.",
  h1="Stage 1 Tuning Files — Realistic Gains, Diesel vs Petrol",
  intro="Stage 1 is the most requested — and most exaggerated — product in tuning. This guide gives the honest version: what a software-only tune on stock hardware typically delivers on diesels and petrols, what limits it, and what your engine needs before any file goes near it.",
  sections=[
   ("What Stage 1 means",
    '''<p>Stage 1 is a <strong>software-only</strong> calibration change: boost, fuelling, injection timing, torque limits and related maps are optimised within the margins the factory left in the hardware. No parts are changed. Because nothing physical is altered, Stage 1 is also fully reversible — your original file restores the car exactly.</p>'''),
   ("Realistic gains — the honest ranges",
    '''<p>Any tuner who quotes you an exact figure for your car without seeing it is guessing. What experience supports, on a healthy engine, is a range:</p>
<ul class="check-list">
<li><strong>Turbo diesel:</strong> the biggest responder — typically <strong>+15–25% power and +20–30% torque</strong>, felt mostly as low- and mid-range pull. This is why the D-4D Toyotas and European diesels dominate Stage 1 work</li>
<li><strong>Turbo petrol:</strong> typically <strong>+10–20%</strong> on both, depending on how much headroom the factory left</li>
<li><strong>Naturally aspirated petrol:</strong> small — often <strong>+3–8%</strong>, mostly throttle response and drivability rather than outright power. Anyone promising 30% from an NA engine is selling you a story</li></ul>
<p>Where your engine lands inside its range depends on its condition, fuel quality and the factory calibration it started from — which is why every job here starts with a diagnosis of <em>your</em> original file, not a generic promise.</p>'''),
   ("Diesel vs petrol — what actually changes",
    '''<p>On a diesel, the tune is mostly a <strong>torque</strong> story: more fuel and boost low down, stronger towing and overtaking pull, often with better part-throttle economy when driven gently (the ECO calibration is built specifically for that). On a turbo petrol it is a balance of boost, fuelling and knock margins — Gulf heat and fuel quality matter, and a file written for cool-climate fuel is the wrong file here. On both, the gearbox (TCU) file is separate: raising engine torque without addressing TCU torque limiters leaves part of the gain on the table.</p>'''),
   ("Prerequisites — before any file",
    '''<ul class="check-list">
<li>A healthy engine: serviced, no unresolved fault codes, no known boost leaks or tired injectors</li>
<li>A complete original read of YOUR ECU (see our <a href="/how-to-read-send-ecu-file/">file-reading guide</a>)</li>
<li>Stage 2 additionally needs the hardware list (downpipe, intercooler, intake…); Stage 3 is built from your datalogs and quoted after diagnosis</li></ul>
<p>A tune cannot fix a mechanical fault — it will usually make a sick engine's symptoms more obvious, not less. Faults first, file second.</p>'''),
   ("What is included, and prices",
    '''<ul class="check-list">
<li>Checksum correction included in every file — ready to write, never a paid extra</li>
<li>Write-back notes listing every option applied</li>
<li>One revision included within 7 days of delivery, for drivability adjustments on the same vehicle and file</li>
<li>Most standard files delivered within 2 working hours (Sat–Thu 09:00–21:00 Bahrain time)</li></ul>
<div class="table-scroll"><table><tbody>
<tr><td>Stage 1 — Diesel</td><td class="price-cell">$59</td></tr>
<tr><td>Stage 1 — Petrol</td><td class="price-cell">$79</td></tr>
<tr><td>ECO Tuning (economy / drivability)</td><td class="price-cell">$59</td></tr>
<tr><td>Diesel Bundle (Stage 1 + DPF Off + EGR Off)</td><td class="price-cell">$99</td></tr>
<tr><td>Stage 2 (hardware list required)</td><td class="price-cell">$129</td></tr>
<tr><td>Paid file diagnosis — credited in full toward the job</td><td class="price-cell">$15</td></tr>
</tbody></table></div>
<p>Build your exact file in the <a href="/tuning-file-service/">live calculator</a>.</p>'''),
  ],
  cta=("Start with a $15 diagnosis", "We identify your software, confirm what is realistic on your engine, and fix the final price — the $15 is credited in full toward your file.")),
 "ar": dict(
  title="ملفات تيون Stage 1 — مكاسب واقعية، ديزل مقابل بنزين | أدفانس تشيك أب",
  desc="وش يقدر ملف Stage 1 يسلّم بصدق على قطع أصلية: مكاسب معتادة لديزل التيربو والبنزين، ووش ما يقدر يسويه، والمتطلبات، والأسعار.",
  h1="ملفات تيون Stage 1 — مكاسب واقعية، ديزل مقابل بنزين",
  intro="Stage 1 هو أكثر منتج مطلوب — وأكثر منتج مُبالغ فيه — في عالم التيون. هالدليل يعطيك النسخة الصادقة: وش يسلّمه تيون برمجي فقط على قطع أصلية عادةً في الديزل والبنزين، ووش يحدّه، ووش يحتاجه محركك قبل ما يقرب منه أي ملف.",
  sections=[
   ("وش يعني Stage 1",
    '''<p>Stage 1 هو تغيير معايرة <strong>برمجي فقط</strong>: البوست والوقود وتوقيت الحقن ومحددات العزم والخرائط المرتبطة تُحسَّن ضمن الهوامش اللي تركها المصنع في العتاد. ما تتغيّر أي قطعة. ولأن ما في شيء مادي يتغيّر، Stage 1 قابل للعكس كليًا — ملفك الأصلي يرجّع السيارة كما كانت بالضبط.</p>'''),
   ("مكاسب واقعية — النطاقات الصادقة",
    '''<p>أي تيونر يعطيك رقمًا دقيقًا لسيارتك بدون ما يشوفها قاعد يخمّن. اللي تدعمه الخبرة، على محرك سليم، هو نطاق:</p>
<ul class="check-list">
<li><strong>ديزل تيربو:</strong> أكبر مستجيب — عادة <strong>+15–25% قوة و+20–30% عزم</strong>، تنحس أغلبها سحبًا في المدى المنخفض والمتوسط. عشان جذي تويوتا D-4D والديزل الأوروبي يهيمنون على شغل Stage 1</li>
<li><strong>بنزين تيربو:</strong> عادة <strong>+10–20%</strong> في الاثنين، حسب كم هامش تركه المصنع</li>
<li><strong>بنزين تنفس طبيعي:</strong> بسيط — غالبًا <strong>+3–8%</strong>، وأغلبه استجابة دعسة وسلاسة قيادة أكثر من قوة صريحة. أي واحد يوعدك بـ30% من محرك تنفس طبيعي يبيعك قصة</li></ul>
<p>وين يقع محركك داخل نطاقه يعتمد على حالته وجودة الوقود ومعايرة المصنع اللي بدأ منها — وعشان جذي كل شغل هنا يبدأ بتشخيص ملفك الأصلي <em>أنت</em>، مو بوعد عام.</p>'''),
   ("ديزل مقابل بنزين — وش يتغيّر فعليًا",
    '''<p>في الديزل، التيون أغلبه قصة <strong>عزم</strong>: وقود وبوست أكثر في الأسفل، سحب أقوى للقطر والتجاوز، وغالبًا اقتصاد أفضل عند الدعسة الخفيفة عند القيادة بهدوء (ومعايرة ECO مبنية خصيصًا لهذا). في بنزين التيربو هو توازن بوست ووقود وهوامش طرق (knock) — حرارة الخليج وجودة وقوده تفرق، وملف مكتوب لوقود مناخ بارد هو ملف غلط هنا. وفي الاثنين، ملف القير (TCU) منفصل: رفع عزم المحرك بدون معالجة محددات عزم القير يترك جزءًا من المكسب على الطاولة.</p>'''),
   ("متطلبات — قبل أي ملف",
    '''<ul class="check-list">
<li>محرك سليم: مصان، بدون أكواد أعطال غير محلولة، وبدون تسريبات بوست معروفة أو بخاخات تعبانة</li>
<li>قراءة أصلية كاملة لكمبيوترك أنت (شاهد <a href="/ar/how-to-read-send-ecu-file/">دليل قراءة الملفات</a>)</li>
<li>Stage 2 يحتاج إضافة قائمة التعديلات (داون بايب، إنتركولر، إنتاك…)؛ وStage 3 يُبنى من سجلات بياناتك ويُسعّر بعد التشخيص</li></ul>
<p>التيون ما يصلّح عطلًا ميكانيكيًا — عادة يبرز أعراض المحرك المريض أكثر، مو أقل. الأعطال أولًا، والملف ثانيًا.</p>'''),
   ("وش مشمول، والأسعار",
    '''<ul class="check-list">
<li>تصحيح المجموع الاختباري (Checksum) مشمول في كل ملف — جاهز للكتابة، أبدًا مو إضافة مدفوعة</li>
<li>ملاحظات كتابة تسرد كل خيار طُبّق</li>
<li>مراجعة وحدة مشمولة خلال 7 أيام من التسليم، لتعديلات سلاسة القيادة على نفس السيارة والملف</li>
<li>أغلب الملفات القياسية تُسلَّم خلال ساعتَي عمل (السبت–الخميس 09:00–21:00 بتوقيت البحرين)</li></ul>
<div class="table-scroll"><table><tbody>
<tr><td>Stage 1 — ديزل</td><td class="price-cell">$59</td></tr>
<tr><td>Stage 1 — بنزين</td><td class="price-cell">$79</td></tr>
<tr><td>تيون ECO (اقتصاد / سلاسة قيادة)</td><td class="price-cell">$59</td></tr>
<tr><td>حزمة الديزل (Stage 1 + حذف DPF + حذف EGR)</td><td class="price-cell">$99</td></tr>
<tr><td>Stage 2 (قائمة التعديلات مطلوبة)</td><td class="price-cell">$129</td></tr>
<tr><td>تشخيص ملف مدفوع — يُخصم كاملًا من الشغل</td><td class="price-cell">$15</td></tr>
</tbody></table></div>
<p>ابنِ ملفك الدقيق في <a href="/ar/tuning-file-service/">الحاسبة الحية</a>.</p>'''),
  ],
  cta=("ابدأ بتشخيص $15", "نحدّد سوفتويرك، ونؤكد وش الواقعي على محركك، ونثبّت السعر النهائي — والـ$15 تُخصم كاملة من ملفك.")),
},
"dpf-egr-adblue-delete-guide": {
 "en": dict(
  title="DPF / EGR / AdBlue Delete Files — Off-Road & Export Use | Advance Checkup",
  desc="How DPF, EGR and AdBlue delete files work, why the systems fail, the legal position — off-road, motorsport and export use only — and prices.",
  h1="DPF, EGR and AdBlue Solutions — Off-Road and Export Use Explained",
  intro="DPF, EGR and AdBlue/SCR faults are among the most expensive recurring problems on modern diesels. Delete files exist for a specific, legitimate set of uses — and a hard legal line around the rest. This guide explains both, plainly, before any prices.",
  sections=[
   ("The three systems, in one paragraph each",
    '''<p><strong>DPF (diesel particulate filter)</strong> traps soot in the exhaust and periodically burns it off ("regeneration") using extra fuel and high temperatures. Short trips and city driving interrupt regeneration until the filter blocks.</p>
<p><strong>EGR (exhaust gas recirculation)</strong> routes exhaust gas back into the intake to lower NOx — and steadily coats the intake, valves and the EGR valve itself in carbon until it sticks or fails.</p>
<p><strong>AdBlue / SCR</strong> doses urea into the exhaust to convert NOx; its pumps, injectors and NOx sensors are expensive, and a system fault typically triggers a countdown to a no-start "limp" condition.</p>'''),
   ("Why owners ask for delete files",
    '''<ul class="check-list">
<li>Competition, agricultural and off-road vehicles that never use public roads</li>
<li>Vehicles exported to markets where ultra-low-sulphur diesel or AdBlue supply is unavailable, so the systems cannot function as designed</li>
<li>Repeated DPF blockages or SCR sensor failures on working vehicles where the legal-use case above applies</li></ul>
<p>If none of those describes your vehicle, the honest answer is to repair the system, not delete it — and we will tell you so.</p>'''),
   ("What an 'off' file does",
    '''<p>A delete file is a calibration change: the ECU's strategies for the system — regeneration, EGR control, SCR dosing and their monitoring and fault logic — are disabled in software, so the engine runs correctly with the hardware removed or inactive. The physical side (removing or gutting the hardware) is workshop work on your side; the file is written for a vehicle in that state and for the uses described on this page. A delete file is always built on <strong>your original read</strong>, with checksum correction included.</p>'''),
   ("⚖ The legal position — read this first",
    '''<div class="callout warn"><p><strong>Off-road / motorsport / export use only.</strong> Delete options are supplied <strong>exclusively</strong> for vehicles used off public roads, in motorsport, or for export to markets where they are permitted. Disabling emissions equipment on a road-going vehicle is unlawful in many countries and can fail inspections, void warranties and create liability — responsibility for compliance with your local law is yours. For that reason, delete options on this site <strong>cannot be ordered without the customer's explicit confirmation</strong> of that use in the order form. No confirmation, no file.</p></div>'''),
   ("Prices",
    '''<div class="table-scroll"><table><tbody>
<tr><td>DPF Off ◆</td><td class="price-cell">$45</td></tr>
<tr><td>EGR Off ◆</td><td class="price-cell">$45</td></tr>
<tr><td>AdBlue / SCR Off ◆</td><td class="price-cell">$65</td></tr>
<tr><td>DTC Off (selective, up to 5 codes)</td><td class="price-cell">$35</td></tr>
<tr><td>Diesel Bundle (Stage 1 + DPF Off + EGR Off)</td><td class="price-cell">$99</td></tr>
</tbody></table></div>
<p>Added to a stage tune, delete prices drop (DPF/EGR +$25, AdBlue +$35) — the <a href="/tuning-file-service/">live calculator</a> applies them automatically and enforces the confirmation before anything is sent.</p>'''),
  ],
  cta=("Confirm the use, then we build the file", "Start with the calculator or a $15 diagnosis — delete options require your off-road / motorsport / export confirmation in the form.")),
 "ar": dict(
  title="ملفات حذف DPF وEGR وAdBlue — للطرق الوعرة والتصدير | أدفانس تشيك أب",
  desc="كيف تشتغل ملفات حذف DPF وEGR وAdBlue، وليش تتعطل الأنظمة، والموقف القانوني — للطرق الوعرة ورياضة السيارات والتصدير فقط — والأسعار.",
  h1="حلول DPF وEGR وAdBlue — للطرق الوعرة والتصدير، مشروحة",
  intro="أعطال DPF وEGR وAdBlue/SCR من أغلى المشاكل المتكررة في الديزل الحديث. ملفات الحذف موجودة لمجموعة استخدامات محددة ومشروعة — وخط قانوني صارم حول الباقي. هالدليل يشرح الاثنين بصراحة، قبل أي أسعار.",
  sections=[
   ("الأنظمة الثلاثة، كل واحد بفقرة",
    '''<p><strong>DPF (فلتر جسيمات الديزل)</strong> يحبس السخام في العادم ويحرقه دوريًا («التجديد») بوقود إضافي وحرارة عالية. الرحلات القصيرة وقيادة المدينة تقطع التجديد لين ينسد الفلتر.</p>
<p><strong>EGR (إعادة تدوير غاز العادم)</strong> يرجّع غاز العادم إلى السحب لخفض NOx — ويغلّف السحب والصمامات وصمام EGR نفسه بالكربون بثبات لين يعلق أو يتعطل.</p>
<p><strong>AdBlue / SCR</strong> يحقن اليوريا في العادم لتحويل NOx؛ مضخاته وحاقناته وحساسات NOx غالية، وعطل في النظام عادة يفعّل عدّاد تنازلي لوضع «العجز» ومنع التشغيل.</p>'''),
   ("ليش يطلب الملاك ملفات الحذف",
    '''<ul class="check-list">
<li>سيارات منافسات وزراعية وطرق وعرة ما تستخدم الطرق العامة أبدًا</li>
<li>سيارات تُصدَّر لأسواق ما يتوفر فيها ديزل منخفض الكبريت جدًا أو إمداد AdBlue، فالأنظمة ما تقدر تشتغل كما صُممت</li>
<li>انسدادات DPF متكررة أو أعطال حساسات SCR في سيارات شغل تنطبق عليها حالة الاستخدام القانوني فوق</li></ul>
<p>إذا ولا وحدة من هذي تصف سيارتك، الجواب الصادق هو إصلاح النظام، مو حذفه — وبنقولك جذي.</p>'''),
   ("وش يسوي ملف «الحذف»",
    '''<p>ملف الحذف تغيير معايرة: استراتيجيات الكمبيوتر للنظام — التجديد وتحكم EGR وجرعات SCR ومنطق مراقبتها وأعطالها — تُعطَّل برمجيًا، فالمحرك يشتغل صح والعتاد مزال أو غير نشط. الجانب المادي (إزالة أو تفريغ العتاد) شغل ورشة من جهتك؛ والملف يُكتب لسيارة بهالحالة وللاستخدامات الموصوفة بهالصفحة. وملف الحذف يُبنى دائمًا على <strong>قراءتك الأصلية</strong>، مع تصحيح المجموع الاختباري مشمولًا.</p>'''),
   ("⚖ الموقف القانوني — اقرأ هذا أولًا",
    '''<div class="callout warn"><p><strong>للطرق الوعرة / رياضة السيارات / التصدير فقط.</strong> خيارات الحذف تُورَّد <strong>حصريًا</strong> لسيارات تُستخدم خارج الطرق العامة، أو في رياضة السيارات، أو للتصدير لأسواق تسمح بها. تعطيل معدات الانبعاثات على سيارة طرق غير قانوني في دول كثيرة وقد يُسقط الفحص ويُلغي الضمانات ويخلق مسؤولية — ومسؤولية الالتزام بقانون بلدك عليك. ولهالسبب، خيارات الحذف في هالموقع <strong>ما تُطلب بدون تأكيد صريح من العميل</strong> على ذلك الاستخدام في نموذج الطلب. بدون تأكيد، بدون ملف.</p></div>'''),
   ("الأسعار",
    '''<div class="table-scroll"><table><tbody>
<tr><td>حذف DPF ◆</td><td class="price-cell">$45</td></tr>
<tr><td>حذف EGR ◆</td><td class="price-cell">$45</td></tr>
<tr><td>حذف AdBlue / SCR ◆</td><td class="price-cell">$65</td></tr>
<tr><td>حذف DTC (انتقائي، حتى 5 أكواد)</td><td class="price-cell">$35</td></tr>
<tr><td>حزمة الديزل (Stage 1 + حذف DPF + حذف EGR)</td><td class="price-cell">$99</td></tr>
</tbody></table></div>
<p>عند الإضافة لتيون ستيج تنخفض أسعار الحذف (DPF/EGR +$25، AdBlue +$35) — <a href="/ar/tuning-file-service/">الحاسبة الحية</a> تطبّقها تلقائيًا وتفرض التأكيد قبل إرسال أي شيء.</p>'''),
  ],
  cta=("أكّد الاستخدام، وبعدها نبني الملف", "ابدأ بالحاسبة أو بتشخيص $15 — خيارات الحذف تتطلب تأكيدك على استخدام الطرق الوعرة / رياضة السيارات / التصدير في النموذج.")),
},
"toyota-lexus-calibration-files-guide": {
 "en": dict(
  title="Toyota & Lexus Calibration Files — How Part Numbers Work | Advance Checkup",
  desc="Toyota Denso ECUs carry two numbers that matter: the 89661- hardware part number and the 89663- calibration ID. How to read them and match the right file.",
  h1="Toyota & Lexus Calibration Files — How Part Numbers Work (89661 / 89663)",
  intro="Order a Toyota file by model name alone and you will eventually get the wrong one: a single model and engine can carry dozens of calibrations. The two numbers that actually identify your file are on the ECU and readable by scan tool — here is how they work.",
  sections=[
   ("Two numbers, two different jobs",
    '''<ul class="check-list">
<li><strong>89661-xxxxx</strong> — the ECU <strong>hardware part number</strong>, printed on the Denso ECU label. It identifies the physical unit: its board, processor and connector layout</li>
<li><strong>89663-xxxxx</strong> — the <strong>calibration ID</strong>: the software version loaded into that hardware. Calibration files are named by it — a product titled "Calibration File: 89663-0CR00" is the stock software for that exact calibration</li></ul>
<p>Same hardware, many possible calibrations. Same model badge, many possible hardware units. The calibration ID is the number a file is matched by.</p>'''),
   ("Why the calibration ID matters more than the model badge",
    '''<p>Toyota issues different calibrations for the same engine by model year, market (Gulf, Europe, Japan, North America), emissions specification and running production changes. Fitting a file from the wrong calibration can mean a no-start, warning lights, or functions that silently misbehave. Matching by calibration ID — never by badge alone — is what makes a stock file a safe revert, a clean tuning base, or the correct starting point for a replacement ECU.</p>'''),
   ("How to find your numbers",
    '''<ul class="check-list">
<li><strong>ECU label photo:</strong> the 89661- hardware number is printed on the Denso label — one photo in your request is enough for us to identify the unit</li>
<li><strong>Scan tool:</strong> most professional tools report the current calibration ID (89663-…) in the ECU identification screen — send a screenshot or the number itself</li>
<li><strong>Not sure?</strong> Send the label photo and the vehicle details; a <strong>$15 file diagnosis</strong> identifies the software and is credited in full toward the job</li></ul>'''),
   ("What a stock calibration file is for",
    '''<ul class="check-list">
<li>Returning a tuned ECU to exact factory calibration</li>
<li>A clean, known-good base before a fresh tune — or a reference for diagnosis</li>
<li>Starting a replacement ECU from the correct factory software</li>
<li>Recovering from a bad flash with the correct original data</li></ul>
<p>Our <a href="/toyota-files/">Toyota & Lexus library</a> covers the Denso families across Land Cruiser, Prado, Hilux, Fortuner, Camry, Corolla, RAV4, Tacoma, Tundra and the Lexus LX / GX / ES / IS / RX range — diesels (1GD / 2GD / 1KD / 2KD, 1VD) and petrols (1GR, 2GR, 2TR, V35A and more).</p>'''),
   ("Prices",
    '''<div class="table-scroll"><table><tbody>
<tr><td>Original (stock) calibration file supply</td><td class="price-cell">$49</td></tr>
<tr><td>File diagnosis — identify your software, credited in full</td><td class="price-cell">$15</td></tr>
<tr><td>ECU file clone / transfer between your two reads</td><td class="price-cell">$49</td></tr>
<tr><td>Stage 1 tuning on your calibration — Diesel</td><td class="price-cell">$59</td></tr>
<tr><td>Immo-off / virgin file preparation</td><td class="price-cell">$39</td></tr>
</tbody></table></div>
<p>Digital files are non-refundable once downloaded — so the remedy for a wrong or corrupt file is a corrected file, verified against your own read. That is exactly why the part-number confirmation happens <em>before</em> payment, not after.</p>'''),
  ],
  cta=("Send the part number — we confirm your file", "A photo of the Denso ECU label is enough. We confirm the exact calibration and the fixed price before you pay.")),
 "ar": dict(
  title="ملفات معايرة تويوتا ولكزس — كيف تشتغل أرقام القطع | أدفانس تشيك أب",
  desc="كمبيوترات Denso في تويوتا تحمل رقمين مهمين: رقم قطعة العتاد 89661- ورقم المعايرة 89663-. كيف تقراهما وتطابق الملف الصحيح.",
  h1="ملفات معايرة تويوتا ولكزس — كيف تشتغل أرقام القطع (89661 / 89663)",
  intro="اطلب ملف تويوتا باسم الموديل وحده وستحصل عاجلًا على ملف غلط: الموديل والمحرك الواحد قد يحمل عشرات المعايرات. الرقمان اللي يحدّدان ملفك فعليًا موجودان على الكمبيوتر ويُقرآن بجهاز الفحص — وهنا كيف يشتغلان.",
  sections=[
   ("رقمان، وظيفتان مختلفتان",
    '''<ul class="check-list">
<li><strong>89661-xxxxx</strong> — <strong>رقم قطعة عتاد</strong> الكمبيوتر، مطبوع على ملصق كمبيوتر Denso. يحدّد الوحدة المادية: لوحتها ومعالجها وتخطيط موصّلاتها</li>
<li><strong>89663-xxxxx</strong> — <strong>رقم المعايرة</strong>: نسخة السوفتوير المحمّلة في ذلك العتاد. وملفات المعايرة تُسمّى به — منتج بعنوان «ملف معايرة: 89663-0CR00» هو سوفتوير المصنع لتلك المعايرة بالضبط</li></ul>
<p>نفس العتاد، معايرات ممكنة كثيرة. ونفس شعار الموديل، وحدات عتاد ممكنة كثيرة. رقم المعايرة هو الرقم اللي يُطابَق به الملف.</p>'''),
   ("ليش رقم المعايرة أهم من شعار الموديل",
    '''<p>تويوتا تصدر معايرات مختلفة لنفس المحرك حسب سنة الموديل والسوق (الخليج، أوروبا، اليابان، أمريكا الشمالية) ومواصفة الانبعاثات وتغيّرات الإنتاج الجارية. تركيب ملف من معايرة غلط قد يعني عدم تشغيل، أو لمبات تحذير، أو وظائف تتصرّف خطأ بصمت. المطابقة برقم المعايرة — أبدًا مو بالشعار وحده — هي ما يجعل الملف الأصلي إرجاعًا آمنًا، وقاعدة تيون نظيفة، أو نقطة بداية صحيحة لكمبيوتر بديل.</p>'''),
   ("كيف تلقى أرقامك",
    '''<ul class="check-list">
<li><strong>صورة ملصق الكمبيوتر:</strong> رقم العتاد 89661- مطبوع على ملصق Denso — صورة وحدة في طلبك تكفينا لتحديد الوحدة</li>
<li><strong>جهاز الفحص:</strong> أغلب الأجهزة الاحترافية تعرض رقم المعايرة الحالي (89663-…) في شاشة تعريف الكمبيوتر — أرسل لقطة أو الرقم نفسه</li>
<li><strong>مو متأكد؟</strong> أرسل صورة الملصق وبيانات السيارة؛ و<strong>فحص ملف بـ$15</strong> يحدّد السوفتوير ويُخصم كاملًا من الشغل</li></ul>'''),
   ("وش فايدة ملف معايرة أصلي",
    '''<ul class="check-list">
<li>إرجاع كمبيوتر معايَر (تيون) إلى معايرة المصنع الدقيقة</li>
<li>قاعدة نظيفة ومضمونة قبل تيون جديد — أو مرجع للتشخيص</li>
<li>بدء كمبيوتر بديل من سوفتوير المصنع الصحيح</li>
<li>الاسترجاع من فلاش خاطئ بالبيانات الأصلية الصحيحة</li></ul>
<p><a href="/ar/toyota-files/">مكتبة تويوتا ولكزس</a> عندنا تغطي عائلات Denso عبر لاند كروزر وبرادو وهايلكس وفورتشنر وكامري وكورولا وراف4 وتاكوما وتندرا وموديلات لكزس LX / GX / ES / IS / RX — ديزل (1GD / 2GD / 1KD / 2KD و1VD) وبنزين (1GR و2GR و2TR وV35A وغيرها).</p>'''),
   ("الأسعار",
    '''<div class="table-scroll"><table><tbody>
<tr><td>توريد ملف معايرة أصلي (Stock)</td><td class="price-cell">$49</td></tr>
<tr><td>فحص ملف — تحديد سوفتويرك، يُخصم كاملًا</td><td class="price-cell">$15</td></tr>
<tr><td>استنساخ / نقل ملف ECU بين قراءتيك</td><td class="price-cell">$49</td></tr>
<tr><td>تيون Stage 1 على معايرتك — ديزل</td><td class="price-cell">$59</td></tr>
<tr><td>تجهيز ملف إلغاء إيمو / Virgin</td><td class="price-cell">$39</td></tr>
</tbody></table></div>
<p>الملفات الرقمية لا تُسترجع بعد التنزيل — فالحل لملف غلط أو تالف هو ملف مصحّح، يُتحقق منه مقابل قراءتك أنت. وعشان جذي بالضبط تأكيد رقم القطعة يصير <em>قبل</em> الدفع، مو بعده.</p>'''),
  ],
  cta=("أرسل رقم القطعة — نؤكد ملفك", "صورة ملصق كمبيوتر Denso تكفي. نؤكد المعايرة الدقيقة والسعر الثابت قبل ما تدفع.")),
},
}

def guide_page(lang, slug):
    g = GUIDE_CONTENT[slug][lang]
    secs = []
    for i, (h, html) in enumerate(g["sections"]):
        cls = ' class="section-alt"' if i % 2 == 1 else ""
        secs.append(f'<section{cls}><div class="wrap" style="max-width:900px"><h2 style="margin-bottom:16px">{h}</h2>{html}</div></section>')
    article = ld({"@context": "https://schema.org", "@type": "Article", "headline": g["h1"],
                  "description": g["desc"], "inLanguage": lang,
                  "author": {"@id": BASE + "/#business"}, "publisher": {"@id": BASE + "/#business"},
                  "mainEntityOfPage": BASE + path_of(lang, slug)})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{"Guide" if lang == "en" else "دليل"}</span>
<h1>{g["h1"]}</h1>
<p>{g["intro"]}</p>
</div></section>
{"".join(secs)}
{cta_band(lang, g["cta"][0], g["cta"][1])}
"""
    return page(lang, slug, g["title"], g["desc"], body, article)

# ---------------- Search pages (v2.1, noindex, not in sitemap) ----------------
def en_search():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Search</span>
<h1>Search the Site</h1>
<p>Search models, engines, ECU families, part numbers, services and answers — try “Hilux”, “1GD”, “DPF”, “SRS” or a Denso part number.</p>
<form class="search-form-lg" role="search" action="/search/" method="get"><input type="search" name="q" class="search-page-input" placeholder="Search models, services, files…" aria-label="Search the site"><button class="btn" type="submit">Search</button></form>
</div></section>
<section style="padding-top:28px"><div class="wrap"><div id="search-results" class="search-results"></div></div></section>
"""
    return page("en", "search", "Search — Advance Checkup", "Search Advance Checkup: models, engines, services and file library.",
                body, '<meta name="robots" content="noindex">\n')

def ar_search():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">البحث</span>
<h1>ابحث في الموقع</h1>
<p>ابحث عن الموديلات والمحركات وعائلات الكمبيوترات وأرقام القطع والخدمات والإجابات — جرّب «هايلكس» أو “1GD” أو “DPF” أو «تصفير» أو رقم قطعة Denso.</p>
<form class="search-form-lg" role="search" action="/ar/search/" method="get"><input type="search" name="q" class="search-page-input" placeholder="ابحث: موديل، محرك، خدمة…" aria-label="ابحث في الموقع"><button class="btn" type="submit">ابحث</button></form>
</div></section>
<section style="padding-top:28px"><div class="wrap"><div id="search-results" class="search-results"></div></div></section>
"""
    return page("ar", "search", "البحث — أدفانس تشيك أب", "ابحث في أدفانس تشيك أب: موديلات ومحركات وخدمات ومكتبة ملفات.",
                body, '<meta name="robots" content="noindex">\n')

# ---------------- Search index + store catalog (v2.1) ----------------
def build_search_assets():
    E = []
    def add(u, ten, tar, sen, sar, k):
        E.append({"u": u, "en": {"t": ten, "s": sen}, "ar": {"t": tar, "s": sar}, "k": k})
    MI = ("Mail-In Services", "خدمات البريد"); FS = ("File Services", "خدمات الملفات")
    TF = ("Tuning Files", "ملفات التيون"); SOL = ("Solutions", "الحلول"); IMM = ("Immobilizer", "الإيموبلايزر")
    TYT = ("Toyota & Lexus", "تويوتا ولكزس")
    for slug, ten, tar, kw in [
        ("home", "Advance Checkup — Home", "أدفانس تشيك أب — الرئيسية", "mail-in srs ecu tuning files worldwide خدمة بريد تصفير استنساخ"),
        ("srs-airbag-module-reset", "SRS Airbag Module Reset", "تصفير كمبيوتر الإيرباق SRS", "srs airbag crash data reset module تصفير ايرباق وسائد بيانات حادث"),
        ("ecu-cloning", "ECU Cloning & Programming", "استنساخ وبرمجة كمبيوترات ECU", "ecu cloning clone vin programming virgin recovery immo كمبيوتر استنساخ برمجة شاصي"),
        ("online-file-services", "Online File Services", "خدمات الملفات أونلاين", "file dump eeprom flash mcu online send file ملف ذاكرة قراءة اونلاين"),
        ("tuning-file-service", "Tuning File Service & Calculator", "خدمة ملفات التيون والحاسبة", "tuning stage tcu dtc dpf egr adblue calculator تيون تعديل حاسبة قير"),
        ("toyota-files", "Toyota & Lexus File Library", "مكتبة ملفات تويوتا ولكزس", "toyota lexus denso original stock files تويوتا لكزس دينسو ملفات اصلية"),
        ("how-it-works", "How It Works", "كيف نعمل", "how it works process payment shipping address خطوات دفع شحن عنوان"),
        ("pricing", "Pricing — All Prices", "الأسعار — كل الأسعار", "prices price list cost shipping zones اسعار سعر تكلفة مناطق"),
        ("faq", "FAQ", "الأسئلة الشائعة", "faq questions answers اسئلة اجوبة شائعة"),
        ("about", "About Advance Checkup", "من نحن", "about bahrain workshop من نحن البحرين ورشة"),
        ("contact", "Contact / Start an Order", "تواصل معنا / ابدأ طلبًا", "contact email whatsapp order تواصل ايميل واتساب طلب"),
    ]:
        u = "/{L}" if slug == "home" else f"/{{L}}{slug}/"
        add(u, ten, tar, "Pages", "الصفحات", kw)
    # Mail-in services
    add("/{L}srs-airbag-module-reset/", "SRS Reset — Standard $54", "تصفير SRS — قياسي $54", *MI, "srs reset standard 54 crash تصفير قياسي")
    add("/{L}srs-airbag-module-reset/", "SRS Reset — MCU type $69", "تصفير SRS — نوع MCU بسعر $69", *MI, "srs mcu chip 69 تصفير شريحة")
    add("/{L}ecu-cloning/", "ECU Cloning — Standard $99", "استنساخ ECU — قياسي $99", *MI, "ecu clone cloning 99 donor استنساخ بديل")
    add("/{L}ecu-cloning/", "ECU VIN Programming $84", "برمجة VIN للكمبيوتر $84", *MI, "vin programming virgin 84 شاصي برمجة")
    add("/{L}ecu-cloning/", "No-Read ECU Recovery $159–219", "استرجاع كمبيوتر لا يقرأ $159–219", *MI, "no-read fried recovery chip-off استرجاع لا يقرأ محترق")
    add("/{L}ecu-cloning/", "Bench / Diagnostic Fee $25", "رسم فحص الطاولة $25", *MI, "bench fee diagnostic 25 فحص رسم")
    # Online file services
    add("/{L}online-file-services/", "SRS File Reset — from your dump $25", "تصفير SRS من ملف الذاكرة $25", *FS, "srs file reset dump 25 تصفير ملف ذاكرة")
    add("/{L}online-file-services/", "ECU File Clone / Transfer $49", "استنساخ / نقل ملف ECU بسعر $49", *FS, "ecu file clone transfer 49 استنساخ ملف نقل")
    add("/{L}online-file-services/", "Immo-Off / Virgin File $39", "ملف إلغاء إيمو / Virgin بسعر $39", *FS, "immo off virgin file 39 الغاء ايموبلايزر فيرجن")
    add("/{L}online-file-services/", "ECU File Diagnosis $15 (credited)", "فحص ملف ECU بسعر $15 (يُخصم)", *FS, "file diagnosis check 15 credited فحص تشخيص ملف يخصم")
    # Tuning stages + TCU
    for (label, price, *_), (label_ar, *_a) in zip(STAGES["en"], STAGES["ar"]):
        if price:
            add("/{L}tuning-file-service/", f"{label} — ${price}", f"{label_ar} — ${price}", *TF,
                f"tuning {label.lower()} stage power تيون ستيج قوة")
    for (label, solo, *_), (label_ar, *_a) in zip(TCUS["en"], TCUS["ar"]):
        if solo:
            add("/{L}tuning-file-service/", f"{label} — ${solo}", f"{label_ar} — ${solo}", *TF,
                f"tcu gearbox {label.lower()} قير اوتوماتيك")
    # Tuning options — sectioned: deletes/fixes = Solutions, immo = Immobilizer, motorsport = Tuning Files
    for key, name, den, dar, solo, stage, flag, sec in OPTIONS:
        s = IMM if flag == "immo" else (SOL if sec == "B" else TF)
        add("/{L}tuning-file-service/", f"{name} — ${solo}", f"{name} — ${solo}", *s,
            f"{name.lower()} {den.lower()} solution delete off حل حذف الغاء")
    add("/{L}tuning-file-service/", "Paid File Diagnosis $15 (credited)", "تشخيص ملف مدفوع $15 (يُخصم)", *TF,
        "diagnosis 15 diagnosis tuning تشخيص تيون يخصم")
    # Toyota categories
    add("/{L}toyota-files/#original", "Original (Stock) Files — Toyota & Lexus", "الملفات الأصلية (Stock) — تويوتا ولكزس", f"{TYT[0]} · Original Files", f"{TYT[1]} · الملفات الأصلية",
        "original stock factory file revert تويوتا اصلي ستوك مصنع")
    add("/{L}toyota-files/#tuning", "Tuning Files — Toyota & Lexus", "ملفات التيون — تويوتا ولكزس", f"{TYT[0]} · Tuning Files", f"{TYT[1]} · ملفات التيون",
        "toyota tuning stage 1 diesel d-4d تيون تويوتا ديزل")
    add("/{L}toyota-files/#solutions", "Solutions — Toyota & Lexus (DPF · EGR · AdBlue · DTC · Vmax)", "الحلول — تويوتا ولكزس (DPF · EGR · AdBlue · DTC · Vmax)", f"{TYT[0]} · Solutions", f"{TYT[1]} · الحلول",
        "toyota dpf egr adblue dtc vmax delete solutions حذف حلول تويوتا")
    add("/{L}toyota-files/#immobilizer", "Immobilizer — Toyota & Lexus", "الإيموبلايزر — تويوتا ولكزس", f"{TYT[0]} · Immobilizer", f"{TYT[1]} · الإيموبلايزر",
        "toyota immo off virgin keys immobilizer ايمو مفاتيح تويوتا")
    # Toyota models
    for name_en, name_ar, years, engines, diesel in TOYOTA_MODELS:
        add("/{L}toyota-files/#models", f"{name_en} — file coverage", f"{name_ar} — تغطية الملفات",
            f"{TYT[0]} · Coverage", f"{TYT[1]} · التغطية",
            f"toyota lexus denso {name_en.lower()} {name_ar} {engines.lower()} موديل محرك")
    # Engines
    for code in ["1GD-FTV", "2GD-FTV", "1KD-FTV", "2KD-FTV", "1GR-FE", "2GR-FKS", "2GR-FXS", "2TR-FE",
                 "1NR-FE", "2ZR-FE", "1VD-FTV", "V35A-FTS", "F33A-FTV"]:
        add("/{L}toyota-files/#models", f"Engine {code} — Toyota / Lexus coverage", f"محرك {code} — تغطية تويوتا / لكزس",
            f"{TYT[0]} · Engines", f"{TYT[1]} · المحركات", f"{code.lower()} {code.replace('-', '').lower()} engine diesel محرك ديزل")
    add("/{L}toyota-files/#models", "Denso ECU part numbers — 89661-…", "أرقام قطع كمبيوترات Denso — ‏89661-…",
        f"{TYT[0]} · ECU", f"{TYT[1]} · الكمبيوترات", "denso part number 89661 89663 896610cr00 calibration id ecu label دينسو رقم قطعة ملصق كمبيوتر معايرة")
    # Store products
    for pid, m_en, m_ar, engine, ecu, part, ftype, price in TOYOTA_PRODUCTS:
        add("/{L}toyota-files/#shop",
            f"Calibration File: {part} — {m_en} {engine} ${price}" if part else f"Calibration File — {m_en} {engine} (Original Stock) ${price}",
            f"ملف معايرة: {part} — {m_ar} {engine} بسعر ${price}" if part else f"ملف معايرة — {m_ar} {engine} (أصلي) بسعر ${price}",
            f"{TYT[0]} · Store", f"{TYT[1]} · المتجر",
            f"buy download original stock calibration file {pid} {m_en.lower()} {m_ar} {engine.lower()} {part or ''} {(part or '').replace('-', '')} شراء تنزيل ملف اصلي معايرة رقم قطعة")
    # FAQ entries
    for (q_en, _a), (q_ar, _b) in zip(FAQS_EN, FAQS_AR):
        add("/{L}faq/", q_en, q_ar, "FAQ", "الأسئلة الشائعة", f"{q_en} {q_ar}")
    # Guides (SEO pack)
    for gslug in GUIDES:
        gen, gar = GUIDE_CONTENT[gslug]["en"], GUIDE_CONTENT[gslug]["ar"]
        add(f"/{{L}}{gslug}/", gen["h1"], gar["h1"], "Guides", "الأدلة",
            f"guide how to explained {gen['h1'].lower()} {gar['h1']} دليل شرح كيف")
    js_dir = os.path.join(ROOT, "assets", "js")
    os.makedirs(js_dir, exist_ok=True)
    with open(os.path.join(js_dir, "search-index.js"), "w", encoding="utf-8") as f:
        f.write("/* Advance Checkup — generated search index (build.py). Entries carry a section label; URLs use {L} = '' (EN) or 'ar/' (AR). */\n")
        f.write("window.AC_INDEX = " + json.dumps(E, ensure_ascii=False) + ";\n")
    catalog = [{"id": pid, "brand": "Lexus" if m_en.startswith("Lexus") else "Toyota",
                "model": m_en, "modelAr": m_ar, "engine": engine, "ecu": ecu,
                "partNumber": part, "type": ftype, "price": price}
               for pid, m_en, m_ar, engine, ecu, part, ftype, price in TOYOTA_PRODUCTS]
    with open(os.path.join(js_dir, "catalog.js"), "w", encoding="utf-8") as f:
        f.write("/* Advance Checkup — store catalog (generated by build.py from TOYOTA_PRODUCTS).\n"
                "   Seed rows are COVERAGE entries: partNumber is null until real inventory is entered.\n"
                "   Adding products later = data entry in this array only. */\n")
        f.write("window.AC_CATALOG = " + json.dumps(catalog, ensure_ascii=False) + ";\n")
    return len(E), len(catalog)

# ---------------- extras + main ----------------
def build_extras():
    urls = []
    for lang in ("en", "ar"):
        for slug in PAGES:
            urls.append(BASE + path_of(lang, slug))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for lang in ("en", "ar"):
        for slug in PAGES:
            loc = BASE + path_of(lang, slug)
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, slug)}"/>' for l in ("en", "ar"))
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", slug)}"/>'
            pr = "1.0" if slug == "home" else ("0.9" if slug in ("srs-airbag-module-reset", "ecu-cloning", "tuning-file-service", "toyota-files") else "0.7")
            sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>{pr}</priority></url>")
    for lang in ("en", "ar"):
        for slug in GUIDES:
            loc = BASE + path_of(lang, slug)
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, slug)}"/>' for l in ("en", "ar"))
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", slug)}"/>'
            sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>0.6</priority></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm))
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: https://advance-checkup.com/sitemap.xml\n")
    n_idx, n_cat = build_search_assets()
    print(f"Search index: {n_idx} entries · Catalog: {n_cat} products")
    with open(os.path.join(ROOT, "CNAME"), "w", encoding="utf-8") as f:
        f.write("advance-checkup.com\n")
    body404 = f"""
<section class="page-hero"><div class="wrap" style="text-align:center;padding:60px 0">
<h1>404 — Page Not Found · الصفحة غير موجودة</h1>
<p style="margin:14px auto;max-width:52ch">That page moved or never existed. The services live here:</p>
<p><a class="btn" href="/">Homepage</a> <a class="btn btn-ghost" href="/ar/">الرئيسية</a></p>
</div></section>"""
    html404 = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page Not Found — Advance Checkup</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/img/logo.png">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
{header("en", "")}
<main>{body404}</main>
{footer("en")}
<script src="/assets/js/search-index.js" defer></script>
<script src="/assets/js/main.js" defer></script>
</body>
</html>"""
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html404)

if __name__ == "__main__":
    built = []
    for fn in (en_home, en_srs, en_ecu, en_files, en_tuning, en_toyota, en_how, en_pricing, en_faq, en_about, en_contact, en_search,
               ar_home, ar_srs, ar_ecu, ar_files, ar_tuning, ar_toyota, ar_how, ar_pricing, ar_faq, ar_about, ar_contact, ar_search):
        built.append(fn())
    for lang in ("en", "ar"):
        for gslug in GUIDES:
            built.append(guide_page(lang, gslug))
    build_extras()
    print(f"Built {len(built)} pages + sitemap.xml + robots.txt + CNAME + 404.html + search-index.js + catalog.js")
