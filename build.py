#!/usr/bin/env python3
# Advance Checkup — service-website-v2 generator.
# Builds the complete static site (EN + AR) into this folder.
# Content/prices: approved price list 2026-12-30 (mail-in-costing.md §4).
import json, os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://advance-checkup.com"
# Native request form endpoint (Cloud Function in the advance-checkup-store project).
# The old Google Form was removed 2026-12-31 — requests now land in our own backend.
REQUEST_FN = "https://us-central1-advance-checkup-store.cloudfunctions.net/submitRequest"
EMAIL = "advancecheckup.bh@outlook.com"
WA_LINK = "https://wa.me/97336455224"
WA_DISP = "+973 3645 5224"
IG_URL = "https://www.instagram.com/advance_checkup"
FB_URL = "https://www.facebook.com/61566708419192"  # FB Page "Advancecheckup" (profile id from published-post links)
TT_URL = "https://www.tiktok.com/@advance_checkup"
# YouTube: dedicated Advance Checkup channel does not exist yet (created later with
# Yousef's Google sign-in). Set YT_URL to the channel URL the moment it exists —
# this single constant wires every YouTube icon/link on the site.
YT_URL = "https://www.youtube.com/@advance_checkup"

PAGES = ["home", "srs-airbag-module-reset", "ecu-cloning", "online-file-services",
         "tuning-file-service", "toyota-files", "store", "tutorials", "dodge-jeep-pcm-unlock", "our-work",
         "how-it-works", "pricing", "faq", "about", "contact"]

# Core pages also translated into the extra languages in i18n_core.py (es/fr/de/ru/tr/pt).
CORE_SLUGS = ["home", "srs-airbag-module-reset", "ecu-cloning", "online-file-services",
              "tuning-file-service", "toyota-files", "our-work", "how-it-works",
              "pricing", "faq", "contact"]
# Sections that exist in English only. For these slugs there is no Arabic
# page: the Arabic nav entry and homepage tile link to the English page,
# the language menu falls back to that language's home, hreflang/sitemap
# list the English URL only, and search results link to the English page.
# Currently EMPTY: Tutorials was EN-only for a few hours on 2027-01-01,
# then Yousef reversed the ruling the same day — «تعليم» has a full Arabic
# page again and behaves like every other bilingual section.
EN_ONLY_SLUGS = set()
try:
    from i18n_core import CORE as I18N_CORE
except Exception:
    I18N_CORE = {}
try:
    from i18n_full import FULL as I18N_FULL, GUIDES_XL, LIB_CATS_XL, STUB_XL, HEX_XL, HEX_CAP_XL
except Exception:
    I18N_FULL, GUIDES_XL, LIB_CATS_XL, STUB_XL, HEX_XL, HEX_CAP_XL = {}, {}, {}, {}, {}, {}
EXTRA_LANGS = [l for l in ("es", "fr", "de", "ru", "tr", "pt") if l in I18N_CORE]
ALL_LANGS = ["en", "ar"] + EXTRA_LANGS
LANG_NAMES = {"en": "English", "ar": "العربية", "es": "Español", "fr": "Français",
              "de": "Deutsch", "ru": "Русский", "tr": "Türkçe", "pt": "Português"}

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
    cats = LIB_CATS.get(lang) or LIB_CATS_XL.get(lang) or LIB_CATS["en"]
    items = "".join(f'<a class="pill" href="{base}#{k}">{v}</a>' for k, v in cats)
    title = {"en": "File library sections:", "ar": "أقسام مكتبة الملفات:"}.get(lang, "File library sections:")
    return f'<div class="lib-nav"><span class="lib-nav-title">{title}</span>{items}</div>'

def path_of(lang, slug):
    pre = "/" if lang == "en" else f"/{lang}/"
    if slug == "home":
        return pre
    return pre + slug + "/"

def file_of(lang, slug):
    p = path_of(lang, slug).strip("/")
    return os.path.join(ROOT, p, "index.html") if p else os.path.join(ROOT, "index.html")

def nav_path(lang, slug):
    """Link target for a nav/tile entry: EN-only sections always link to
    the English page, whatever language the visitor is browsing in."""
    if slug in EN_ONLY_SLUGS:
        return path_of("en", slug)
    return path_of(lang, slug)

def nav_for(lang):
    if lang in NAV:
        return NAV[lang]
    d = dict(I18N_CORE.get(lang, {}).get("nav", {}))
    d.update(I18N_FULL.get(lang, {}).get("nav", {}))
    base = NAV["en"]
    return [(slug, d.get(slug, label)) for slug, label in base]

NAV = {
    "en": [("home", "Home"), ("srs-airbag-module-reset", "SRS Reset"), ("ecu-cloning", "ECU Cloning"),
           ("online-file-services", "File Services"), ("tuning-file-service", "Tuning Files"),
           ("toyota-files", "Toyota Files"), ("store", "Store"), ("tutorials", "Tutorials"), ("dodge-jeep-pcm-unlock", "ECU Unlock"),
           ("our-work", "Our Work"),
           ("how-it-works", "How It Works"), ("pricing", "Pricing"), ("faq", "FAQ"),
           ("about", "About"), ("contact", "Contact")],
    "ar": [("home", "الرئيسية"), ("srs-airbag-module-reset", "تصفير SRS"), ("ecu-cloning", "استنساخ ECU"),
           ("online-file-services", "خدمات الملفات"), ("tuning-file-service", "ملفات التيون"),
           ("toyota-files", "ملفات تويوتا"), ("store", "المتجر"), ("tutorials", "تعليم"), ("dodge-jeep-pcm-unlock", "فتح قفل PCM"),
           ("our-work", "شغلنا"),
           ("how-it-works", "كيف نعمل"), ("pricing", "الأسعار"), ("faq", "الأسئلة الشائعة"),
           ("about", "من نحن"), ("contact", "تواصل معنا")],
}

# ---- Inline SVG icon set (stroke style, gold via currentColor) ----
ICON_PATHS = {
    "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10v9.5h13V10"/><path d="M9.5 19.5v-5h5v5"/>',
    "srs": '<circle cx="12" cy="8" r="3.2"/><path d="M12 11.2v3"/><path d="M6.5 20c.6-3.4 2.8-5 5.5-5s4.9 1.6 5.5 5"/><circle cx="18.6" cy="9.5" r="3.4"/>',
    "ecu": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="10" y="10" width="4" height="4"/><path d="M9 6V3.5M15 6V3.5M9 20.5V18M15 20.5V18M6 9H3.5M6 15H3.5M20.5 9H18M20.5 15H18"/>',
    "file": '<path d="M6 3.5h8L19 8.5v12H6z"/><path d="M13.5 3.5v5.5H19"/><path d="M9 13.5l-1.8 2L9 17.5M15 13.5l1.8 2L15 17.5"/>',
    "tuning": '<path d="M4 14.5a8.5 8.5 0 1 1 16 0"/><path d="M12 14.5 15.8 8"/><circle cx="12" cy="14.5" r="1.6"/><path d="M4 19.5h16"/>',
    "toyota": '<path d="M4 16.5v-4L6.2 7h11.6L20 12.5v4"/><path d="M4 16.5h16"/><circle cx="7.5" cy="17.8" r="1.7"/><circle cx="16.5" cy="17.8" r="1.7"/><path d="M9.2 17.8h5.6"/>',
    "unlock": '<rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8 10.5V7.8a4 4 0 0 1 7.8-1.2"/><circle cx="12" cy="15.2" r="1.7"/><path d="M12 16.6v1.6"/>',
    "work": '<path d="M14.5 6.2a4.2 4.2 0 0 1 5.6-4L17.5 4.7l1 2.6 2.5-2.6a4.2 4.2 0 0 1-5.5 5.4L8 17.6a2.1 2.1 0 0 1-3-3l6.5-6.5a4.2 4.2 0 0 0 3-1.9z"/>',
    "process": '<circle cx="5.5" cy="6" r="2.2"/><circle cx="5.5" cy="18" r="2.2"/><circle cx="18.5" cy="12" r="2.2"/><path d="M7.5 7.2 16.5 11M7.5 16.8 16.5 13"/>',
    "pricing": '<path d="M4 4h7.2L20 12.8a2 2 0 0 1 0 2.9l-4.3 4.3a2 2 0 0 1-2.9 0L4 11.2z"/><circle cx="8.2" cy="8.2" r="1.6"/>',
    "faq": '<circle cx="12" cy="12" r="8.8"/><path d="M9.6 9.3A2.6 2.6 0 1 1 12 12.4v1.1"/><circle cx="12" cy="16.8" r=".4" fill="currentColor"/>',
    "about": '<circle cx="12" cy="8.2" r="3.4"/><path d="M5 20c.8-3.8 3.6-5.6 7-5.6s6.2 1.8 7 5.6"/>',
    "contact": '<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "request": '<path d="M5 4.5h11L19.5 8v11.5h-14z"/><path d="M15.5 4.5V8H19"/><path d="M8.5 12.5h7M8.5 16h5"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-3.8-3.8"/>',
    "globe": '<circle cx="12" cy="12" r="8.8"/><path d="M3.2 12h17.6M12 3.2c2.4 2.4 3.6 5.3 3.6 8.8s-1.2 6.4-3.6 8.8c-2.4-2.4-3.6-5.3-3.6-8.8S9.6 5.6 12 3.2z"/>',
    "check": '<path d="m4.5 12.5 5 5 10-11"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "clock": '<circle cx="12" cy="12" r="8.8"/><path d="M12 7.5V12l3 2"/>',
    "truck": '<path d="M3 7h11v9H3zM14 10h4l3 3.2V16h-7"/><circle cx="7" cy="17.8" r="1.8"/><circle cx="17" cy="17.8" r="1.8"/>',
    "shield": '<path d="M12 3.5 5 6v5.5c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6z"/><path d="m9 11.8 2.2 2.2 3.8-4"/>',
    "key": '<circle cx="8" cy="15.5" r="4.5"/><path d="m11.2 12.3 8.3-8.3M16.5 6l2.5 2.5M13.8 8.7l2.2 2.2"/>',
    "download": '<path d="M12 4v10.5M7.5 10.5 12 15l4.5-4.5"/><path d="M4.5 19.5h15"/>',
    "send": '<path d="M20.5 3.5 11 13M20.5 3.5 14 20.5l-3-7.5-7.5-3z"/>',
    "phone": '<path d="M6.8 3.8 9 3.5l1.8 4-1.7 1.7a12 12 0 0 0 5.8 5.8l1.7-1.7 4 1.8-.3 2.2c-.1.8-.9 1.4-1.7 1.3C10.5 17.7 6.3 13.5 5.4 5.5c-.1-.8.5-1.6 1.4-1.7z"/>',
    "star": '<path d="m12 4 2.3 4.9 5.3.6-3.9 3.6 1 5.3L12 15.8l-4.7 2.6 1-5.3L4.4 9.5l5.3-.6z"/>',
    "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5 16 12l-6 3.5z" fill="currentColor" stroke="none"/>',
    "camera": '<rect x="3.5" y="7" width="17" height="12.5" rx="2"/><circle cx="12" cy="13.2" r="3.4"/><path d="M8.5 7 10 4.5h4L15.5 7"/>',
    "box": '<path d="m12 3.5 8 4.3v8.4l-8 4.3-8-4.3V7.8z"/><path d="M4 7.8 12 12l8-4.2M12 12v8.5"/>',
    "chev": '<path d="m6 9.5 6 6 6-6"/>',
    "arrow": '<path d="M4.5 12h15M14 6.5l5.5 5.5-5.5 5.5"/>',
    "user": '<circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-3.8 3.6-5.6 7-5.6s6.2 1.8 7 5.6"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/>',
    "basket": '<path d="M4.8 9.5h14.4l-1.2 8.6a2.4 2.4 0 0 1-2.4 2.1H8.4a2.4 2.4 0 0 1-2.4-2.1L4.8 9.5z"/><path d="M8.2 9.5 12 3.8l3.8 5.7"/><path d="M9.6 13v3.6M14.4 13v3.6"/>',
}
NAV_ICONS = {"home": "home", "srs-airbag-module-reset": "srs", "ecu-cloning": "ecu",
             "online-file-services": "file", "tuning-file-service": "tuning",
             "toyota-files": "toyota", "store": "box", "tutorials": "play", "dodge-jeep-pcm-unlock": "unlock", "our-work": "work",
             "how-it-works": "process", "pricing": "pricing", "faq": "faq",
             "about": "about", "contact": "contact"}

def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{ICON_PATHS[name]}</svg>')

SOCIAL_PATHS = {
    "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor" stroke="none"/>',
    "facebook": '<path d="M14.5 21v-7h2.4l.6-3h-3V9.1c0-.9.4-1.6 1.7-1.6H17.6V4.8c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4V11H8.5v3h2.7v7"/>',
    "tiktok": '<path d="M15.5 4v10.3a3.9 3.9 0 1 1-3.4-3.87"/><path d="M15.5 4c.4 2.3 1.9 3.9 4.3 4.2"/>',
    "youtube": '<rect x="3" y="6" width="18" height="12.5" rx="3.5"/><path d="M10.3 9.6 15.3 12.2l-5 2.6z" fill="currentColor" stroke="none"/>',
}

def social_links(lang, cls="social-row"):
    yt_href = YT_URL if YT_URL else "#"
    yt_attrs = ' target="_blank" rel="noopener"' if YT_URL else ' data-yt-slot="pending" aria-disabled="true"'
    items = [
        ("instagram", IG_URL, "Instagram — @advance_checkup", True),
        ("facebook", FB_URL, "Facebook — Advancecheckup", True),
        ("tiktok", TT_URL, "TikTok — @advance_checkup", True),
        ("youtube", yt_href, "YouTube", bool(YT_URL)),
    ]
    out = [f'<div class="{cls}">']
    for name, href, label, live in items:
        attrs = ' target="_blank" rel="noopener"' if live else yt_attrs
        svg = (f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
               f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
               f'{SOCIAL_PATHS[name]}</svg>')
        out.append(f'<a class="soc" href="{href}"{attrs} aria-label="{label}" title="{label}">{svg}</a>')
    out.append("</div>")
    return "".join(out)
STR = {
    "en": dict(brand_sub="Car Computer Programming", lang_name="العربية",
               order="Start an Order", services="Services", company="Company", contact="Contact",
               hours="Sat–Thu · 09:00–21:00 (GMT+3)", address_note="Our shipping address is provided after payment — never published, for the security of customers' modules.",
               rights="Advance Checkup. All rights reserved.",
               foot_blurb="Worldwide mail-in SRS airbag module reset, ECU cloning & programming, PCM unlock, online file services and hand-written tuning files — shipped to and from anywhere in the world.",
               wa_aria="Chat on WhatsApp", more_lang="More languages",
               topbar="Worldwide mail-in & online file services — customers in every country",
               search_ph="Search models, ECUs, services…", search_title="Search the site"),
    "ar": dict(brand_sub="برمجة كمبيوترات السيارات", lang_name="English",
               order="ابدأ طلبًا", services="الخدمات", company="الشركة", contact="تواصل معنا",
               hours="السبت–الخميس · 09:00–21:00 (GMT+3)", address_note="يُرسل عنوان الشحن بعد الدفع فقط — لا يُنشر أبدًا، حفاظًا على أمان كمبيوترات العملاء.",
               rights="أدفانس تشيك أب. جميع الحقوق محفوظة.",
               foot_blurb="خدمة بريد عالمية: تصفير كمبيوترات الإيرباق SRS، استنساخ وبرمجة كمبيوترات ECU، فتح قفل PCM، خدمات ملفات أونلاين، وملفات تيون مكتوبة يدويًا — شحن من وإلى أي مكان في العالم.",
               wa_aria="تواصل عبر واتساب", more_lang="لغات أخرى",
               topbar="خدمة بريد وملفات أونلاين عالمية — عملاء في كل بلد",
               search_ph="ابحث: موديل، محرك، خدمة…", search_title="ابحث في الموقع"),
}

def str_for(lang):
    if lang in STR:
        return STR[lang]
    ui = I18N_CORE.get(lang, {}).get("ui", {})
    d = dict(STR["en"])
    d.update({k: ui[k] for k in ("order", "services", "company", "contact", "hours",
                                 "address_note", "rights", "foot_blurb", "more_lang") if k in ui})
    return d

# Native request-form strings, all languages (modal lives in footer of every page).
MODAL = {
 "en": dict(title="Send a Request", sub="Tell us what you need — we reply by email with confirmation and a fixed price before you pay anything.",
   name="Full name", email="Email address", phone="Phone / WhatsApp (optional)",
   vehicle="Vehicle — year / make / model", service="Service or file requested",
   msg="Details / message", send="Send Request", sending="Sending…",
   ok_h="Request received", ok_p="Your request reference is", ok_p2="Keep it for your records — we reply to your email, usually within one working day (Sat–Thu 09:00–21:00 GMT+3).",
   err="Something went wrong sending your request. Please email us directly at",
   req="This field is required", bad_email="Please enter a valid email address", close="Close",
   photo_note="Tip: a photo of the module label (part number) speeds up your confirmation — attach it to our reply email."),
 "ar": dict(title="أرسل طلبًا", sub="اذكر اللي تحتاجه — نرد عليك بالإيميل بالتأكيد والسعر الثابت قبل ما تدفع أي شيء.",
   name="الاسم الكامل", email="البريد الإلكتروني", phone="الهاتف / واتساب (اختياري)",
   vehicle="السيارة — السنة / الشركة / الموديل", service="الخدمة أو الملف المطلوب",
   msg="التفاصيل / الرسالة", send="أرسل الطلب", sending="جارٍ الإرسال…",
   ok_h="وصل طلبك", ok_p="رقم مرجع طلبك هو", ok_p2="احتفظ فيه — نرد على إيميلك، غالبًا خلال يوم عمل واحد (السبت–الخميس 09:00–21:00 GMT+3).",
   err="صار خطأ أثناء إرسال طلبك. راسلنا مباشرة على",
   req="هذا الحقل مطلوب", bad_email="أدخل بريدًا إلكترونيًا صحيحًا", close="إغلاق",
   photo_note="نصيحة: صورة ملصق الكمبيوتر (رقم القطعة) تسرّع تأكيدك — أرفقها في ردّنا بالإيميل."),
 "es": dict(title="Enviar una solicitud", sub="Cuéntanos qué necesitas — te respondemos por correo con la confirmación y un precio fijo antes de que pagues nada.",
   name="Nombre completo", email="Correo electrónico", phone="Teléfono / WhatsApp (opcional)",
   vehicle="Vehículo — año / marca / modelo", service="Servicio o archivo solicitado",
   msg="Detalles / mensaje", send="Enviar solicitud", sending="Enviando…",
   ok_h="Solicitud recibida", ok_p="Tu referencia de solicitud es", ok_p2="Guárdala — respondemos a tu correo, normalmente en un día laborable (sáb–jue 09:00–21:00 GMT+3).",
   err="Algo salió mal al enviar tu solicitud. Escríbenos directamente a",
   req="Este campo es obligatorio", bad_email="Introduce un correo válido", close="Cerrar",
   photo_note="Consejo: una foto de la etiqueta del módulo (número de pieza) acelera tu confirmación — adjúntala a nuestro correo de respuesta."),
 "fr": dict(title="Envoyer une demande", sub="Dites-nous ce qu'il vous faut — nous répondons par e-mail avec la confirmation et un prix fixe avant tout paiement.",
   name="Nom complet", email="Adresse e-mail", phone="Téléphone / WhatsApp (optionnel)",
   vehicle="Véhicule — année / marque / modèle", service="Service ou fichier demandé",
   msg="Détails / message", send="Envoyer la demande", sending="Envoi…",
   ok_h="Demande reçue", ok_p="Votre référence de demande est", ok_p2="Conservez-la — nous répondons à votre e-mail, généralement sous un jour ouvré (sam–jeu 09:00–21:00 GMT+3).",
   err="Une erreur est survenue lors de l'envoi. Écrivez-nous directement à",
   req="Ce champ est requis", bad_email="Veuillez saisir un e-mail valide", close="Fermer",
   photo_note="Astuce : une photo de l'étiquette du module (référence) accélère votre confirmation — joignez-la à notre e-mail de réponse."),
 "de": dict(title="Anfrage senden", sub="Sagen Sie uns, was Sie brauchen — wir antworten per E-Mail mit Bestätigung und Festpreis, bevor Sie irgendetwas bezahlen.",
   name="Vollständiger Name", email="E-Mail-Adresse", phone="Telefon / WhatsApp (optional)",
   vehicle="Fahrzeug — Baujahr / Marke / Modell", service="Gewünschte Leistung oder Datei",
   msg="Details / Nachricht", send="Anfrage senden", sending="Senden…",
   ok_h="Anfrage erhalten", ok_p="Ihre Anfragenummer lautet", ok_p2="Bitte aufbewahren — wir antworten auf Ihre E-Mail, meist innerhalb eines Werktages (Sa–Do 09:00–21:00 GMT+3).",
   err="Beim Senden ist etwas schiefgelaufen. Schreiben Sie uns direkt an",
   req="Dieses Feld ist erforderlich", bad_email="Bitte geben Sie eine gültige E-Mail-Adresse ein", close="Schließen",
   photo_note="Tipp: Ein Foto des Moduletiketts (Teilenummer) beschleunigt Ihre Bestätigung — hängen Sie es an unsere Antwort-E-Mail an."),
 "ru": dict(title="Отправить запрос", sub="Расскажите, что вам нужно, — мы ответим по электронной почте с подтверждением и фиксированной ценой до любой оплаты.",
   name="Полное имя", email="Электронная почта", phone="Телефон / WhatsApp (необязательно)",
   vehicle="Автомобиль — год / марка / модель", service="Нужная услуга или файл",
   msg="Детали / сообщение", send="Отправить запрос", sending="Отправка…",
   ok_h="Запрос получен", ok_p="Номер вашего запроса", ok_p2="Сохраните его — мы ответим на вашу почту, обычно в течение одного рабочего дня (сб–чт 09:00–21:00 GMT+3).",
   err="При отправке произошла ошибка. Напишите нам напрямую:",
   req="Это поле обязательно", bad_email="Введите корректный адрес электронной почты", close="Закрыть",
   photo_note="Совет: фото наклейки модуля (номер детали) ускорит подтверждение — прикрепите его к нашему ответному письму."),
 "tr": dict(title="Talep Gönder", sub="İhtiyacınızı yazın — herhangi bir ödeme yapmadan önce e-posta ile onay ve sabit fiyat gönderelim.",
   name="Ad Soyad", email="E-posta adresi", phone="Telefon / WhatsApp (isteğe bağlı)",
   vehicle="Araç — yıl / marka / model", service="İstenen hizmet veya dosya",
   msg="Detaylar / mesaj", send="Talebi Gönder", sending="Gönderiliyor…",
   ok_h="Talebiniz alındı", ok_p="Talep referans numaranız", ok_p2="Saklayın — e-postanıza genellikle bir iş günü içinde yanıt veririz (Cmt–Per 09:00–21:00 GMT+3).",
   err="Talebiniz gönderilirken bir hata oluştu. Bize doğrudan yazın:",
   req="Bu alan zorunludur", bad_email="Geçerli bir e-posta adresi girin", close="Kapat",
   photo_note="İpucu: modül etiketinin (parça numarası) fotoğrafı onayınızı hızlandırır — yanıt e-postamıza ekleyin."),
 "pt": dict(title="Enviar um pedido", sub="Diga-nos o que precisa — respondemos por e-mail com a confirmação e um preço fixo antes de pagar qualquer coisa.",
   name="Nome completo", email="Endereço de e-mail", phone="Telefone / WhatsApp (opcional)",
   vehicle="Veículo — ano / marca / modelo", service="Serviço ou ficheiro pretendido",
   msg="Detalhes / mensagem", send="Enviar pedido", sending="A enviar…",
   ok_h="Pedido recebido", ok_p="A sua referência de pedido é", ok_p2="Guarde-a — respondemos ao seu e-mail, normalmente num dia útil (sáb–qui 09:00–21:00 GMT+3).",
   err="Algo correu mal ao enviar o seu pedido. Escreva-nos diretamente para",
   req="Este campo é obrigatório", bad_email="Introduza um e-mail válido", close="Fechar",
   photo_note="Dica: uma foto da etiqueta do módulo (número de peça) acelera a sua confirmação — anexe-a ao nosso e-mail de resposta."),
}
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.3-.6.8-.8 1-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4 0-.5.2-.7l.5-.6c.1-.2.1-.4 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.1s.9 2.4 1 2.6c.1.2 1.8 2.8 4.4 3.9.6.3 1.1.4 1.5.6.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3z"/></svg>'

def lang_menu(lang, current):
    """'More languages' dropdown. Links to the same page in every language that has it;
    extra languages exist for CORE_SLUGS only (guides/about fall back to that language's home)."""
    s = str_for(lang)
    links = []
    for l in ALL_LANGS:
        if l == lang:
            continue
        if current in EN_ONLY_SLUGS and l != "en":
            href = path_of(l, "home")
        elif current and (current in PAGES or current in GUIDES or current in ("search", "account") or "/" in current):
            href = path_of(l, current)
        else:
            href = path_of(l, "home")
        links.append(f'<a href="{href}" lang="{l}">{LANG_NAMES[l]}</a>')
    cur = LANG_NAMES[lang]
    code = {"en": "EN", "ar": "AR", "es": "ES", "fr": "FR", "de": "DE",
            "ru": "RU", "tr": "TR", "pt": "PT"}.get(lang, lang.upper())
    return (f'<div class="lang-menu"><button class="lang-btn lang-btn-compact" type="button" aria-haspopup="true" '
            f'aria-expanded="false" aria-label="{s["more_lang"]}" title="{s["more_lang"]}">{icon("globe")}'
            f'<span class="lang-code">{code}</span>{icon("chev", "ic ic-sm")}</button>'
            f'<div class="lang-pop" hidden><span class="lang-cur">{cur}</span>{"".join(links)}</div></div>')

def header(lang, current):
    s = str_for(lang)
    nav = nav_for(lang)
    items = "".join(
        f'<li><a href="{nav_path(lang, slug)}"{" aria-current=\"page\"" if slug == current else ""}>{icon(NAV_ICONS[slug])}<span>{label}</span></a></li>'
        for slug, label in nav)
    search = ""
    if True:
        search = (f'<form class="site-search" role="search" action="{path_of(lang, "search")}" method="get" '
                  f'autocomplete="off"><input type="search" name="q" placeholder="{s["search_ph"]}" '
                  f'aria-label="{s["search_title"]}"><div class="search-panel" hidden></div></form>')
    return f"""<div class="topbar"><div class="wrap topbar-in"><span class="topbar-msg">{icon("globe")}{s['topbar']}</span>{social_links(lang, "social-row topbar-social")}</div></div>
<header class="site-header"><div class="wrap header-in">
<a class="brand" href="{path_of(lang, 'home')}"><img src="/assets/img/logo.png" alt="Advance Checkup" width="116" height="116"><span class="brand-name">Advance Checkup<span class="brand-sub">{s['brand_sub']}</span></span></a>
<button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="main-nav" aria-label="Main"><ul>{items}</ul></nav>
{search}
<div class="header-cta">{lang_menu(lang, current)}<a class="icon-btn" href="{path_of(lang, 'account')}" data-ac-account-link aria-label="{"حسابي" if lang == "ar" else "My Account"}" title="{"حسابي" if lang == "ar" else "My Account"}">{icon("user")}</a><button class="icon-btn ac-cart-btn" type="button" data-ac-cart-open aria-label="{"السلة" if lang == "ar" else "Cart"}" title="{"السلة" if lang == "ar" else "Cart"}">{icon("basket")}<span class="ac-cart-count" data-ac-cart-count style="display:none">0</span></button><button class="btn btn-sm js-request" type="button">{icon("request")}{s['order']}</button></div>
</div></header>"""

# Homepage site-map strip (2027-01-01 redesign; moved directly under the header
# by Yousef 09:19 and expanded to a visual site map by Yousef 09:20): the top-
# demand destinations as compact icon tiles in demand order — Toyota Files,
# Stock ECU Files, Software, SRS Reset, Tuning Files, ECU Unlock, ECU Cloning,
# Tutorials, Home — plus one «More» tile whose expandable panel holds every remaining
# section, so the top stays clean and nothing becomes unreachable. On small
# screens the Home tile folds into the More panel (logo still links home), so
# the strip stays at 4 tidy rows of 2. The Store exists in EN/AR only, so in
# the extra languages the Stock/Software tiles link to the English store (same
# as the header behaviour); any tile slug without a page in the current
# language (e.g. ECU Unlock in the extra languages) falls back to English too.
TILE_TEXT = {
    "en": dict(stock="Stock ECU Files", software="Software", more="More",
               head=("Shop by Section", "The main branches — everything else lives under «More»")),
    "ar": dict(stock="ملفات ECU الأصلية", software="البرامج", more="المزيد",
               head=("تصفح حسب القسم", "الفروع الرئيسية — وكل شيء ثاني تحت «المزيد»")),
    "es": dict(stock="Archivos ECU originales", software="Software", more="Más",
               head=("Comprar por sección", "")),
    "fr": dict(stock="Fichiers ECU d'origine", software="Logiciels", more="Plus",
               head=("Parcourir par section", "")),
    "de": dict(stock="Originale ECU-Dateien", software="Software", more="Mehr",
               head=("Nach Bereich stöbern", "")),
    "ru": dict(stock="Оригинальные файлы ECU", software="Программы", more="Ещё",
               head=("Разделы магазина", "")),
    "tr": dict(stock="Orijinal ECU Dosyaları", software="Yazılım", more="Daha Fazla",
               head=("Bölüme göre göz at", "")),
    "pt": dict(stock="Ficheiros ECU originais", software="Software", more="Mais",
               head=("Comprar por secção", "")),
}

def section_tiles(lang):
    nav_list = nav_for(lang)
    nav = dict(nav_list)
    en_nav = dict(NAV["en"])
    t = TILE_TEXT.get(lang, TILE_TEXT["en"])
    store_lang = lang

    def href_for(slug):
        return nav_path(lang, slug) if slug in nav else path_of("en", slug)

    def ltile(slug, label=None, ic=None, extra=""):
        return (f'<a class="tile{extra}" href="{href_for(slug)}">'
                f'{icon(ic or NAV_ICONS[slug], "ic tile-ic")}'
                f'<span class="tile-t">{label or nav.get(slug) or en_nav.get(slug, slug)}</span></a>')

    tiles = [
        ltile("toyota-files"),
        (f'<a class="tile" href="{path_of(store_lang, "store")}">'
         f'{icon("ecu", "ic tile-ic")}<span class="tile-t">{t["stock"]}</span></a>'),
        (f'<a class="tile" href="{path_of(store_lang, "store")}#files">'
         f'{icon("file", "ic tile-ic")}<span class="tile-t">{t["software"]}</span></a>'),
        ltile("srs-airbag-module-reset"),
        ltile("tuning-file-service"),
        ltile("dodge-jeep-pcm-unlock"),
        ltile("ecu-cloning"),
        ltile("tutorials"),
        ltile("home", extra=" tile-mob-hide"),
    ]
    tiles.append(
        f'<button class="tile tile-more" type="button" aria-expanded="false" '
        f'aria-controls="ac-more-panel">{icon("grid", "ic tile-ic")}'
        f'<span class="tile-t">{t["more"]}</span>{icon("chev", "ic tile-more-chev")}</button>')
    tile_slugs = {"toyota-files", "store", "srs-airbag-module-reset",
                  "tuning-file-service", "dodge-jeep-pcm-unlock", "ecu-cloning", "tutorials"}
    more_links = [
        f'<a class="more-link more-link-mob" href="{path_of(lang, "home")}">'
        f'{icon(NAV_ICONS["home"])}<span>{nav.get("home", "Home")}</span></a>']
    for slug, label in nav_list:
        if slug in tile_slugs or slug == "home":
            continue
        more_links.append(
            f'<a class="more-link" href="{nav_path(lang, slug)}">{icon(NAV_ICONS[slug])}<span>{label}</span></a>')
    eyebrow, h2 = t["head"]
    head = (f'<div class="section-head tiles-head"><span class="eyebrow">{eyebrow}</span>'
            + (f'<h2>{h2}</h2>' if h2 else '') + '</div>')
    return (f'<section class="tiles-sec"><div class="wrap">{head}'
            f'<div class="tile-grid">{"".join(tiles)}</div>'
            f'<div class="more-panel" id="ac-more-panel" hidden>{"".join(more_links)}</div>'
            f'</div></section>')

def request_modal(lang):
    m = MODAL[lang]
    return f"""<div class="modal-overlay" id="ac-request" hidden>
<div class="modal" role="dialog" aria-modal="true" aria-labelledby="ac-req-title">
<button class="modal-x" type="button" data-close aria-label="{m['close']}">{icon("x")}</button>
<div class="modal-body">
<h3 id="ac-req-title">{icon("request")}{m['title']}</h3>
<p class="modal-sub">{m['sub']}</p>
<form class="req-form" novalidate>
<label class="f-label">{m['name']} *<input type="text" name="name" autocomplete="name" required></label>
<label class="f-label">{m['email']} *<input type="email" name="email" autocomplete="email" required></label>
<label class="f-label">{m['phone']}<input type="tel" name="phone" autocomplete="tel"></label>
<label class="f-label">{m['vehicle']} *<input type="text" name="vehicle" required></label>
<label class="f-label">{m['service']} *<input type="text" name="service" class="req-service" required></label>
<label class="f-label">{m['msg']}<textarea name="message" rows="3"></textarea></label>
<input type="text" name="website" class="hp-field" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="req-note">{m['photo_note']}</p>
<p class="req-error" hidden></p>
<button class="btn req-submit" type="submit">{icon("send")}{m['send']}</button>
</form>
<div class="req-success" hidden>
<div class="req-ok-icon">{icon("check")}</div>
<h3>{m['ok_h']}</h3>
<p>{m['ok_p']}</p>
<p class="req-ref"></p>
<p>{m['ok_p2']}</p>
<button class="btn btn-ghost" type="button" data-close>{m['close']}</button>
</div>
</div>
</div>
</div>
<script>window.AC_REQ = {{url: "{REQUEST_FN}", lang: "{lang}", sending: "{m['sending']}", send: "{m['send']}",
req: "{m['req']}", badEmail: "{m['bad_email']}", err: "{m['err']}", email: "{EMAIL}"}};</script>"""

def footer(lang):
    s = str_for(lang)
    nav = dict(nav_for(lang))
    svc_slugs = ["srs-airbag-module-reset", "ecu-cloning", "online-file-services", "tuning-file-service", "toyota-files"]
    if "dodge-jeep-pcm-unlock" in nav:
        svc_slugs.append("dodge-jeep-pcm-unlock")
    svc = "".join(f'<li><a href="{path_of(lang, x)}">{icon(NAV_ICONS[x])}{nav[x]}</a></li>' for x in svc_slugs)
    comp = "".join(f'<li><a href="{path_of(lang, x)}">{icon(NAV_ICONS[x])}{nav[x]}</a></li>' for x in
                   ["our-work", "how-it-works", "pricing", "faq", "about", "contact"] if x in nav)
    guides = ""
    if lang in GUIDE_CRUMB:
        guides = (f'<div class="footer-guides"><span>{"Guides & Knowledge:" if lang == "en" else "أدلة ومعرفة:"}</span>'
                  + "".join(f'<a href="{path_of(lang, g)}">{GUIDE_CRUMB[lang][g]}</a>' for g in GUIDES) + "</div>")
    elif lang in I18N_FULL:
        guides = (f'<div class="footer-guides"><span>{I18N_FULL[lang]["ui"]["guide_eyebrow"]}:</span>'
                  + "".join(f'<a href="{path_of(lang, g)}">{GUIDES_XL[g][lang]["h1"]}</a>' for g in GUIDES) + "</div>")
    credits = ('<div class="footer-credits">Photos: dyno test cell © Marek Ślusarczyk (CC BY 3.0) · '
               'Land Cruiser 300 © TTTNIS (CC0) · Hilux © RL GNZLZ (CC BY-SA 2.0) · '
               'Camry &amp; Charger © Alexander-93 (CC BY-SA 4.0) · Lexus RX &amp; Wrangler © Ethan Llamas (CC BY-SA 4.0) · '
               'Challenger © Ermell (CC BY-SA 4.0) · Grand Cherokee © Damian B Oh (CC BY-SA 4.0) · Deployed airbags © dpc (CC BY-SA 3.0) — via Wikimedia Commons; others Pexels.</div>'
               '<div class="footer-credits">Car model photos (file listings): Avalon, Highlander, RAV4 &amp; Tacoma © Kevauto · '
               'Corolla &amp; Camry © Alexander-93 · 86 © Vauxford · FJ Cruiser © Elise240SX · Fortuner © Ahadika9054 · '
               'HiAce &amp; Tundra © User3204 · Prado &amp; Lexus GS © Dinkun Chen · Sequoia © SsmIntrigue · Yaris © Benespit · '
               'Lexus IS © A. Bailey (CC BY-SA 3.0) · C-HR © Harvey Bold (CC0) · Land Cruiser 200 © Throwawayacc222 (CC0) · '
               'Prius © TTTNIS (CC0) — CC BY-SA 4.0 unless noted, via Wikimedia Commons.</div>')
    cart_title = "سلة المشتريات" if lang == "ar" else "Your Cart"
    cart_total = "المجموع" if lang == "ar" else "Total"
    cart_ui = f"""
<div class="ac-cart-overlay" data-ac-cart-overlay hidden></div>
<aside class="ac-cart" data-ac-cart hidden aria-label="{cart_title}">
<div class="ac-cart-head"><h3>{cart_title}</h3><button class="modal-x" type="button" data-ac-cart-close aria-label="Close">✕</button></div>
<div class="ac-cart-items" data-ac-cart-items></div>
<div class="ac-cart-foot"><div class="ac-cart-total"><span>{cart_total}</span><strong data-ac-cart-total>$0.00</strong></div>
<div data-ac-cart-checkout></div><div data-ac-cart-confirm></div>
<p class="buy-note" data-ac-cart-note></p></div>
</aside>
<script src="/assets/js/cart.js" defer></script>
<script type="module" src="/assets/js/account.js"></script>"""
    return f"""<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
<div><div class="footer-brand"><img src="/assets/img/logo.png" alt="Advance Checkup" width="64" height="64"><strong>Advance Checkup</strong></div><p>{s['foot_blurb']}</p>{social_links(lang)}</div>
<div><h4>{s['services']}</h4><ul class="foot-nav">{svc}</ul></div>
<div><h4>{s['company']}</h4><ul class="foot-nav">{comp}</ul></div>
<div><h4>{s['contact']}</h4><ul>
<li>{icon("contact")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{icon("phone")}<a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp: {WA_DISP}</a></li>
<li>{icon("camera")}<a href="{IG_URL}" target="_blank" rel="noopener">Instagram: @advance_checkup</a></li>
<li>{icon("clock")}<span>{s['hours']}</span></li></ul></div>
</div>
{guides}
<div class="footer-bottom"><span>© 2026 {s['rights']}</span><span>{s['address_note']}</span></div>
{credits}
</div></footer>
{request_modal(lang)}
{cart_ui}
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

def _cat_crumb(lang, slug):
    """Display name for a toyota-files category slug (TOYOTA_CATEGORIES
    is defined with the stock section below; resolved at call time)."""
    parts = slug.split("/")
    if len(parts) >= 2 and parts[0] == "toyota-files":
        for cat in TOYOTA_CATEGORIES:
            if cat[0] == parts[1]:
                return cat[3] if lang == "ar" else cat[2]
    return None

def crumb_label(lang, slug):
    if lang in GUIDE_CRUMB and slug in GUIDE_CRUMB[lang]:
        return GUIDE_CRUMB[lang][slug]
    if lang in I18N_FULL and slug in GUIDES_XL:
        return GUIDES_XL[slug][lang]["h1"]
    if "/page/" in slug:
        base, _, num = slug.partition("/page/")
        base_label = _cat_crumb(lang, base) or dict(nav_for(lang)).get(base, base)
        return f"{base_label} — {'صفحة' if lang == 'ar' else 'Page'} {num}"
    return _cat_crumb(lang, slug) or dict(nav_for(lang)).get(slug, slug)

def breadcrumb_ld(lang, slug):
    home_name = {"en": "Home", "ar": "الرئيسية"}.get(lang) or dict(nav_for(lang)).get("home", "Home")
    items = [{"@type": "ListItem", "position": 1, "name": home_name, "item": BASE + path_of(lang, "home")}]
    if slug != "home":
        items.append({"@type": "ListItem", "position": 2, "name": crumb_label(lang, slug),
                      "item": BASE + path_of(lang, slug)})
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})

def langs_for(slug):
    if slug in EN_ONLY_SLUGS:
        return ["en"]
    return ALL_LANGS

def page(lang, slug, title, desc, body, extra_head=""):
    path = path_of(lang, slug)
    if slug != "search":
        extra_head = breadcrumb_ld(lang, slug) + extra_head
    alternates = "".join(
        f'<link rel="alternate" hreflang="{l}" href="{BASE}{path_of(l, slug)}">\n' for l in langs_for(slug))
    alternates += f'<link rel="alternate" hreflang="x-default" href="{BASE}{path_of("en", slug)}">'
    scripts = '<script src="/assets/js/search-index.js" defer></script>\n'
    html = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
{alternates}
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
{scripts}<script src="/assets/js/main.js" defer></script>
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
         "url": BASE + "/", "email": EMAIL, "description": desc, "sameAs": [IG_URL, FB_URL, TT_URL] + ([YT_URL] if YT_URL else []),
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

def cta_band(lang, h, p, btn=None, service=None):
    svc_attr = f' data-service="{service}"' if service else ""
    return f"""<section><div class="wrap"><div class="cta-band"><div><h2>{h}</h2><p>{p}</p></div><button class="btn js-request" type="button"{svc_attr}>{icon("send")}{btn or str_for(lang)['order']}</button></div></div></section>"""

def req_btn(lang, label, service, cls="btn"):
    return f'<button class="{cls} js-request" type="button" data-service="{service}">{label}</button>'

def _smooth_path(pts):
    """Catmull-Rom → cubic Bézier SVG path through pts [(x,y),...]."""
    if len(pts) < 3:
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d

def dyno_svg(lang):
    """Hand-drawn dynamometer chart: stock vs Stage 1 (illustrative 2.0 turbo-diesel).
    Left axis power (hp), right axis torque (Nm), x = engine speed (rpm)."""
    ar = lang == "ar"
    W, H = 760, 430
    x0, x1, y0, y1 = 64, 692, 36, 372  # plot area: left, right, top, bottom
    rpm_min, rpm_max = 1000, 5000
    hp_max, nm_max = 240, 520
    def X(rpm): return x0 + (rpm - rpm_min) / (rpm_max - rpm_min) * (x1 - x0)
    def Yhp(v): return y1 - v / hp_max * (y1 - y0)
    def Ynm(v): return y1 - v / nm_max * (y1 - y0)
    rpms = [1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000]
    hp_stock = [38, 74, 108, 132, 148, 158, 163, 160, 148]
    hp_tuned = [44, 92, 138, 168, 188, 200, 204, 198, 182]
    nm_stock = [265, 345, 385, 398, 392, 372, 340, 298, 252]
    nm_tuned = [305, 425, 478, 492, 486, 462, 420, 368, 310]
    grid = []
    for v in (0, 60, 120, 180, 240):
        y = Yhp(v)
        grid.append(f'<line x1="{x0}" y1="{y:.0f}" x2="{x1}" y2="{y:.0f}" class="dg-grid"/>'
                    f'<text x="{x0 - 8}" y="{y + 4:.0f}" class="dg-lab dg-end">{v}</text>')
    for v in (0, 130, 260, 390, 520):
        y = Ynm(v)
        grid.append(f'<text x="{x1 + 8}" y="{y + 4:.0f}" class="dg-lab">{v}</text>')
    for r in rpms:
        grid.append(f'<text x="{X(r):.0f}" y="{y1 + 22}" class="dg-lab dg-mid">{r}</text>')
    def curve(vals, Y, cls):
        return f'<path d="{_smooth_path([(X(r), Y(v)) for r, v in zip(rpms, vals)])}" class="{cls}"/>'
    pk_hp = (X(4000), Yhp(204)); pk_nm = (X(2500), Ynm(492))
    L = dict(power="Power (hp)" if not ar else "القوة (حصان)", torque="Torque (Nm)" if not ar else "العزم (نيوتن·م)",
             rpm="Engine speed (rpm)" if not ar else "سرعة المحرك (دورة/دقيقة)",
             stock="Stock" if not ar else "أصلي", tuned="Stage 1" if not ar else "ستيج 1",
             note=("Illustrative curves — 2.0 turbo-diesel, stock vs our Stage 1 file: 163 → 204 hp, 398 → 492 Nm. "
                   "Your engine's real gains are confirmed from your own file at the $15 diagnosis."
                   if not ar else
                   "منحنيات توضيحية — ديزل تيربو 2.0، الأصلي مقابل ملف Stage 1 عندنا: 163 ← 204 حصان، 398 ← 492 نيوتن·م. "
                   "مكاسب محركك الحقيقية تتأكد من ملفك أنت عند تشخيص الـ$15."))
    return f"""<figure class="dyno">
<svg viewBox="0 0 {W} {H}" role="img" aria-label="Dyno chart — stock vs Stage 1 power and torque curves">
<rect x="0" y="0" width="{W}" height="{H}" class="dg-bg"/>
{"".join(grid)}
<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" class="dg-axis"/><line x1="{x1}" y1="{y0}" x2="{x1}" y2="{y1}" class="dg-axis"/>
<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" class="dg-axis"/>
{curve(nm_stock, Ynm, "dg-curve dg-nm-stock")}{curve(nm_tuned, Ynm, "dg-curve dg-nm")}
{curve(hp_stock, Yhp, "dg-curve dg-hp-stock")}{curve(hp_tuned, Yhp, "dg-curve dg-hp")}
<circle cx="{pk_hp[0]:.0f}" cy="{pk_hp[1]:.0f}" r="4.5" class="dg-dot"/>
<circle cx="{pk_nm[0]:.0f}" cy="{pk_nm[1]:.0f}" r="4.5" class="dg-dot"/>
<text x="{pk_hp[0] - 8:.0f}" y="{pk_hp[1] - 12:.0f}" class="dg-peak dg-end">204 hp</text>
<text x="{pk_nm[0]:.0f}" y="{pk_nm[1] - 12:.0f}" class="dg-peak dg-mid">492 Nm</text>
<g class="dg-legend" transform="translate({x0 + 14}, {y0 + 8})">
<rect x="-8" y="-6" width="252" height="66" class="dg-leg-bg"/>
<line x1="0" y1="6" x2="26" y2="6" class="dg-curve dg-hp"/><text x="34" y="10" class="dg-lab">{L['power']} — {L['tuned']}</text>
<line x1="0" y1="24" x2="26" y2="24" class="dg-curve dg-hp-stock"/><text x="34" y="28" class="dg-lab">{L['power']} — {L['stock']}</text>
<line x1="0" y1="42" x2="26" y2="42" class="dg-curve dg-nm"/><text x="34" y="46" class="dg-lab">{L['torque']} — {L['tuned']}</text>
</g>
<text x="{(x0 + x1) // 2}" y="{H - 6}" class="dg-lab dg-mid">{L['rpm']}</text>
<text x="18" y="{(y0 + y1) // 2}" class="dg-lab dg-mid" transform="rotate(-90 18 {(y0 + y1) // 2})">hp</text>
<text x="{W - 14}" y="{(y0 + y1) // 2}" class="dg-lab dg-mid" transform="rotate(90 {W - 14} {(y0 + y1) // 2})">Nm</text>
</svg>
<figcaption>{L['note']}</figcaption>
</figure>"""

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
    out = [f'<form class="tune-form calc" data-request="1" data-included-word="{words["included"]}" '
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
    org = business_ld("Worldwide mail-in SRS airbag module reset, ECU cloning & programming and PCM unlock service — customers in every country.")
    body = f"""
{section_tiles("en")}

<section class="hero"><div class="wrap hero-grid">
<div>
<span class="eyebrow">Worldwide Mail-In Service</span>
<h1>Ship Us Your Module.<br>We Restore It <span class="gold">— And Ship It Back.</span></h1>
<p>SRS airbag module crash-data reset and ECU cloning &amp; programming, done on professional bench equipment and returned to you anywhere in the world. You send your own module — you get your own module back, plug &amp; play.</p>
<div class="hero-actions"><button class="btn js-request" type="button">Start an Order</button><a class="btn btn-ghost" href="/pricing/">See Prices</a></div>
</div>
<div class="hero-media hero-duo">
<figure class="duo-main"><img src="/assets/img/hero-car.webp" alt="Modern luxury sedan — the cars whose computers we program" width="1920" height="1080"></figure>
<figure class="duo-side"><img src="/assets/img/ecu-board.webp" alt="Open car computer (ECU) on the bench in boot mode, circuit board exposed during programming" width="720" height="1280"><span class="hero-badge">Real bench work — our own workshop photo</span></figure>
</div>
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
<article class="card"><div class="card-media"><img src="/assets/img/svc-files.webp" alt="Laptop running ECU software for an online file service job" loading="lazy"></div><span class="tag">Online · No Shipping</span><h3>Online File Services</h3>
<div class="price">$15–49 <small>from your dump file</small></div>
<ul><li>SRS file reset $25 · ECU file clone $49 · Immo-off / virgin file $39</li><li>File diagnosis $15 — credited in full toward the repair</li><li>Edited file returned by email — nothing to ship</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/online-file-services/">File Services Details</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/svc-tuning.webp" alt="Car on dynamometer rollers during tuning work" loading="lazy"></div><span class="tag">Online · Human Tuner</span><h3>Tuning File Services</h3>
<div class="price">$59+ <small>Stage 1 from $59</small></div>
<ul><li>Hand-written files — never a database bot</li><li>Stage 1 &amp; 2, TCU tunes, DTC-off and solution files</li><li>Checksum included · most files within 2 working hours</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/tuning-file-service/">Tuning Details &amp; Calculator</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/engine-bay.webp" alt="Performance engine bay — Dodge and Jeep PCM unlock work" loading="lazy"></div><span class="tag">Mail-In · Dodge / Jeep / Chrysler</span><h3>PCM Unlock — Dodge, Jeep &amp; Chrysler</h3>
<div class="price">$149 <small>GPEC2 / 2A / 3 / 4</small></div>
<ul><li>2015+ Mopar PCMs are factory-locked — we remove the lock on the bench</li><li>Your own PCM, stock calibration untouched, ready for HP Tuners</li><li>Or send a full backup file — unlocked file back within 3–4 hours</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/dodge-jeep-pcm-unlock/">PCM Unlock Details</a></div></article>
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
<div class="section-head"><span class="eyebrow">Our Work</span><h2>Real modules, real bench, real results</h2>
<p>SRS modules on the bench, ECUs opened for chip-level work, keys programmed, diagnostics on the car — this is the work behind every order, photographed in our own workshop.</p></div>
<div class="gallery-grid">
<figure><img src="/assets/img/srs-bench.webp" alt="SRS module connected on the bench" loading="lazy"><figcaption>SRS reset on the bench</figcaption></figure>
<figure><img src="/assets/img/bench-programming.webp" alt="Chip-level ECU bench work" loading="lazy"><figcaption>Chip-level ECU work</figcaption></figure>
<figure><img src="/assets/img/key-programming.webp" alt="Smart key programming" loading="lazy"><figcaption>Key programming</figcaption></figure>
<figure><img src="/assets/img/diag-laptop.webp" alt="Dealer-level diagnostics on the car" loading="lazy"><figcaption>Diagnostics</figcaption></figure>
</div>
<p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="/our-work/">See Our Work — photos, videos &amp; equipment</a></p>
</div></section>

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
                "Ship us your SRS airbag module or ECU from anywhere in the world. Bench reset, cloning & programming, 12-month warranty, returned by tracked courier.",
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
<p>Crash data stored in your SRS module? Mail it to us — we clear the crash event on the bench and ship back <strong>your own module</strong>, plug-and-play, with a 12-month warranty. <strong>Every SRS / airbag module is covered — all makes and models</strong>, worked on professional-grade, dealer-level bench equipment.</p>
<div class="hero-actions"><button class="btn js-request" type="button">Order SRS Reset — $54</button><a class="btn btn-ghost" href="/pricing/">Full Price List</a></div>
</div></section>
<section class="srs-visual-sec"><div class="wrap">
<figure class="srs-visual">
<div class="srs-visual-imgs">
<img src="/assets/img/srs-module.webp" alt="SRS airbag control module on the bench" loading="lazy">
<img src="/assets/img/airbag-deployed.webp" alt="Deployed driver and passenger airbags after a crash" loading="lazy">
</div>
<figcaption><strong>Module + airbag + crash data cleared.</strong> The airbags did their job once — the crash record they left inside the module is what we remove, so the system is ready to protect again.</figcaption>
</figure>
{hex_panel("en", "srs")}
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/srs-module.webp" alt="Bosch SRS airbag module on the bench during a crash-data reset" loading="lazy"></div>
<div><h2>What the service includes</h2>
<ul class="check-list">
<li>Full crash-event data and hard-code clear on professional-grade bench equipment</li>
<li><strong>All SRS modules covered</strong> — every make and model, including MCU / chip-level types; if it is an airbag control module, we work on it</li>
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
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/car-dashboard.webp" alt="Instrument cluster with the airbag warning light on — the light a crash-data reset clears" loading="lazy"></div>
<div><h2>The light stays on for a reason</h2>
<p>After a deployment, the crash record sits in the module's memory — no scan tool can clear it, and replacing sensors or belts will not switch the airbag light off. The record itself has to come out of the module's data, on the bench, at chip level where needed. That is the whole job — and it is why the module, not the car, travels.</p>
<p style="margin-top:12px">We read the module with professional programmers, clear the stored crash event from the data itself, and verify the module answers clean before it ships back. Your coding, your VIN, your configuration — untouched.</p></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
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
<div class="hero-actions"><button class="btn js-request" type="button">Order ECU Cloning — $99</button><a class="btn btn-ghost" href="/how-it-works/">How It Works</a></div>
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
<section><div class="wrap"><div class="split">
<div><h2>Chip-level work, done on the bench</h2>
<p>A clone is only as good as the read. We open the unit, read the flash and EEPROM at chip level where the processor demands it, and transfer the complete data set — immobilizer, VIN, coding and adaptations — to your donor. Both units are verified on the bench before anything ships back: the donor must answer diagnostics as the original did.</p>
<p style="margin-top:12px">Water-damaged or burnt original? The same bench does chip-off recovery — the memory comes off the board, is read directly, and its data lands on your replacement.</p></div>
<div><img class="rounded" src="/assets/img/bench-programming.webp" alt="Chip-level bench programming work on an ECU circuit board" loading="lazy"></div>
</div></div></section>
{hex_panel("en", "ecu")}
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
<div class="hero-actions"><button class="btn js-request" type="button">Send a File Request</button></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap"><div class="split" style="margin-bottom:30px">
<div><img class="rounded" src="/assets/img/svc-files.webp" alt="Laptop running ECU logging software — the file-service side of the bench" loading="lazy"></div>
<div><h2>Your tool reads it. Our bench fixes the data.</h2>
<p>File services split the job in two: the reading and writing happen on <strong>your</strong> programmer, in your workshop — the data work happens here. Crash records removed from SRS dumps, immobilizer and VIN data moved between ECU files, checksums corrected: the same bench discipline as our mail-in work, without a parcel crossing a single border.</p>
{hex_panel("en", "file")}
<p style="margin-top:12px">Send the full original read, exactly as your tool produced it. We work on a copy, and the edited file comes back with notes on what changed.</p></div>
</div>{lib_nav("en")}<p style="margin-top:12px">Our file library is organized by brand and by the sections above. The <a href="/toyota-files/">Toyota &amp; Lexus section</a> is live — original files, tuning files, solutions and immobilizer coverage by model and engine.</p></div></section>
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
<section><div class="wrap"><div class="split">
<div><h2>What a Stage 1 actually looks like</h2>
<p>Power and torque curves from a chassis dynamometer — the stock calibration against a hand-written Stage 1 file on the same engine. The gain that matters is not the peak number; it is the torque filling in from 1,500 rpm, where the car actually drives.</p>
<p style="margin-top:12px">Every file we write is built on your original read and checked against it map by map. If your software version cannot take an option safely, the diagnosis says so before you pay for it — and that option is refunded, not forced.</p></div>
<div><img class="rounded" src="/assets/img/svc-tuning.webp" alt="Car strapped on chassis dynamometer rollers in a test cell" loading="lazy"></div>
</div>
{dyno_svg("en")}
</div></section>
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
     "Yes — support in English and Arabic, from the same person who does the work. Email, WhatsApp and the request form all work in both languages; the Arabic version of this site is in the “More languages” menu at the top of every page."),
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
<h1>Advance Checkup</h1>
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
    return page("en", "about", "About — Advance Checkup, Car Computer Programming Specialists",
                "Car-computer programming specialists: ECU cloning, SRS reset, PCM unlock, immobilizer & key programming — serving customers worldwide by mail and online.",
                body)

def en_contact():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Contact</span>
<h1>Start an Order</h1>
<p>Send your module photos and details for a feasibility check and a fixed price. All enquiries: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
<section style="padding-top:30px"><div class="wrap"><div class="grid grid-3">
<article class="card"><h3>Request Form</h3><p>The fastest route: the form asks for exactly what we need — vehicle, part number, service wanted. We reply by email with your confirmation and fixed price.</p><div class="card-foot"><button class="btn js-request" type="button">Open the Request Form</button></div></article>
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
    org = business_ld("خدمة بريد عالمية لتصفير كمبيوترات الإيرباق SRS واستنساخ وبرمجة كمبيوترات ECU وفتح قفل PCM — عملاء في كل بلد.")
    body = f"""
{section_tiles("ar")}

<section class="hero"><div class="wrap hero-grid">
<div>
<span class="eyebrow">خدمة بريد عالمية</span>
<h1>اشحن لنا كمبيوترك.<br>نصلّحه <span class="gold">— ونرجّعه لك.</span></h1>
<p>تصفير بيانات الحوادث لكمبيوترات الإيرباق SRS واستنساخ وبرمجة كمبيوترات السيارات ECU على أجهزة طاولة عمل احترافية، ويرجع لك أينما كنت في العالم. ترسل كمبيوترك أنت — ويرجع لك نفس كمبيوترك، تركّب ويشتغل مباشرة.</p>
<div class="hero-actions"><button class="btn js-request" type="button">ابدأ طلبًا</button><a class="btn btn-ghost" href="/ar/pricing/">شاهد الأسعار</a></div>
</div>
<div class="hero-media hero-duo">
<figure class="duo-main"><img src="/assets/img/hero-car.webp" alt="سيارة حديثة فاخرة — سيارات نبرمج كمبيوتراتها" width="1920" height="1080"></figure>
<figure class="duo-side"><img src="/assets/img/ecu-board.webp" alt="كمبيوتر سيارة مفتوح على طاولة العمل بوضع البوت — اللوحة الإلكترونية ظاهرة أثناء البرمجة" width="720" height="1280"><span class="hero-badge">شغل حقيقي من طاولة عملنا — صورة ورشتنا نفسها</span></figure>
</div>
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
<article class="card"><div class="card-media"><img src="/assets/img/svc-files.webp" alt="لابتوب يعرض برنامج ECU أثناء شغل ملفات أونلاين" loading="lazy"></div><span class="tag">أونلاين · بدون شحن</span><h3>خدمات الملفات أونلاين</h3>
<div class="price">$15–49 <small>من ملف الذاكرة عندك</small></div>
<ul><li>تصفير SRS من ملف $25 · استنساخ ملف ECU بسعر $49 · إلغاء إيمو / Virgin بسعر $39</li><li>فحص ملف $15 — تُخصم كاملة من سعر الإصلاح</li><li>يرجع الملف المعدّل بالإيميل — بدون أي شحن</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/online-file-services/">تفاصيل خدمات الملفات</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/svc-tuning.webp" alt="سيارة على جهاز داينو أثناء شغل التيون" loading="lazy"></div><span class="tag">أونلاين · تيونر بشري</span><h3>خدمات ملفات التيون</h3>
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
<div class="section-head"><span class="eyebrow">شغلنا</span><h2>كمبيوترات حقيقية، طاولة حقيقية، نتائج حقيقية</h2>
<p>كمبيوترات إيرباق على الطاولة، وحدات ECU مفتوحة لعمل على مستوى الشريحة، برمجة مفاتيح، وتشخيص على السيارة — هذا هو الشغل خلف كل طلب، مصوَّر في ورشتنا نفسها.</p></div>
<div class="gallery-grid">
<figure><img src="/assets/img/srs-bench.webp" alt="كمبيوتر إيرباق موصول على طاولة العمل" loading="lazy"><figcaption>تصفير SRS على الطاولة</figcaption></figure>
<figure><img src="/assets/img/bench-programming.webp" alt="عمل على شريحة كمبيوتر ECU" loading="lazy"><figcaption>عمل ECU على مستوى الشريحة</figcaption></figure>
<figure><img src="/assets/img/key-programming.webp" alt="برمجة مفتاح ذكي" loading="lazy"><figcaption>برمجة مفاتيح</figcaption></figure>
<figure><img src="/assets/img/diag-laptop.webp" alt="تشخيص بمستوى الوكالة على السيارة" loading="lazy"><figcaption>تشخيص</figcaption></figure>
</div>
<p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="/ar/our-work/">شاهد شغلنا — صور وفيديو ومعدّات</a></p>
</div></section>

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
                "اشحن لنا كمبيوتر الإيرباق SRS أو كمبيوتر ECU من أي مكان في العالم. تصفير واستنساخ وبرمجة على طاولة عمل احترافية، ضمان 12 شهرًا، وإرجاع بشحن متتبَّع.",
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
<p>بيانات حادث مخزنة في كمبيوتر الإيرباق؟ اشحنه لنا — نمسح بيانات الحادث على طاولة العمل ونرجّع لك <strong>نفس كمبيوترك</strong>، تركّب ويشتغل مباشرة، مع ضمان 12 شهرًا. <strong>كل كمبيوترات الإيرباق SRS مشمولة — كل الشركات والموديلات</strong>، والشغل على أجهزة طاولة احترافية بمستوى الوكالات.</p>
<div class="hero-actions"><button class="btn js-request" type="button">اطلب تصفير SRS — $54</button><a class="btn btn-ghost" href="/ar/pricing/">قائمة الأسعار كاملة</a></div>
</div></section>
<section class="srs-visual-sec"><div class="wrap">
<figure class="srs-visual">
<div class="srs-visual-imgs">
<img src="/assets/img/srs-module.webp" alt="كمبيوتر إيرباق SRS على طاولة العمل" loading="lazy">
<img src="/assets/img/airbag-deployed.webp" alt="وسائد هوائية منفوخة بعد حادث" loading="lazy">
</div>
<figcaption><strong>الكمبيوتر + الوسادة + مسح بيانات الحادث.</strong> الوسائد أدّت عملها مرة — وسجلّ الحادث الذي تركته داخل الكمبيوتر هو ما نمسحه، ليعود النظام جاهزًا للحماية من جديد.</figcaption>
</figure>
{hex_panel("ar", "srs")}
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/srs-module.webp" alt="كمبيوتر إيرباق Bosch على طاولة العمل أثناء تصفير بيانات الحادث" loading="lazy"></div>
<div><h2>وش تشمل الخدمة</h2>
<ul class="check-list">
<li>مسح كامل لبيانات الحادث والأعطال المسجلة على أجهزة طاولة عمل احترافية</li>
<li><strong>كل كمبيوترات SRS مشمولة</strong> — كل الشركات والموديلات، بما فيها أنواع MCU والشغل على الشريحة؛ أي كمبيوتر تحكم إيرباق نشتغل عليه</li>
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
<div class="hero-actions"><button class="btn js-request" type="button">اطلب استنساخ ECU — $99</button><a class="btn btn-ghost" href="/ar/how-it-works/">كيف نعمل</a></div>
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
<div class="hero-actions"><button class="btn js-request" type="button">أرسل طلب ملف</button></div>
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
<section><div class="wrap">
<div class="section-head"><h2>وش شكله Stage 1 فعليًا؟</h2><p>منحنيات قوة وعزم من جهاز داينو — معايرة المصنع مقابل ملف Stage 1 مكتوب يدويًا على نفس المحرك. المكسب المهم مو الرقم الأقصى؛ هو العزم اللي يمتلئ من 1,500 دورة، وين السيارة تمشي فعليًا.</p></div>
{dyno_svg("ar")}
</div></section>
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
     "إيه — دعم بالإنجليزية والعربية، من نفس الشخص اللي يسوي الشغل. الإيميل وواتساب ونموذج الطلب كلها تشتغل باللغتين؛ والنسخة الإنجليزية من هالموقع موجودة في قائمة «لغات أخرى» أعلى كل صفحة."),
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
<h1>أدفانس تشيك أب</h1>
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
<article class="card"><h3>نموذج الطلب</h3><p>أسرع طريق: النموذج يطلب بالضبط اللي نحتاجه — السيارة ورقم القطعة والخدمة المطلوبة. نرد بالإيميل بتأكيدك وسعرك الثابت.</p><div class="card-foot"><button class="btn js-request" type="button">افتح نموذج الطلب</button></div></article>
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

# Stocked products — real inventory exported from Firestore catalogPublic by
# the export cycle (store-build/tools/export-catalog.js -> stock_products.json).
# These carry part numbers and LIVE PayPal checkout mounts (checkout.js);
# TOYOTA_PRODUCTS above remains coverage-only (request flow).
try:
    with open(os.path.join(ROOT, "stock_products.json"), encoding="utf-8") as _sf:
        STOCK_PRODUCTS = json.load(_sf)
except Exception:
    STOCK_PRODUCTS = []

CHECKOUT_SCRIPT = '<script src="/assets/js/checkout.js" defer></script>\n'

def _mb(b):
    if b is None:
        return ""
    return f"{b / (1024 * 1024):.2f} MB"

# Per-model photos for stocked listings (Yousef's standing spec: every
# file listing carries its car's model photo, labelled by file type;
# unclassifiable -> brand badge + the file number beside it). Sources +
# licenses: assets/img/STOCK-MANIFEST.md ("per-model photos" section).
MODEL_PHOTOS = {
    "86": "model-86", "Avalon": "model-avalon", "C-HR": "model-chr",
    "Camry": "toyota-camry", "Corolla": "model-corolla",
    "FJ Cruiser": "model-fj", "Fortuner": "model-fortuner",
    "Hiace": "model-hiace", "Highlander": "model-highlander",
    "Hilux": "toyota-hilux", "Land Cruiser": "toyota-lc",
    "Land Cruiser 200": "model-lc200", "Land Cruiser Prado": "model-prado",
    "Prius": "model-prius", "RAV4": "model-rav4", "Sequoia": "model-sequoia",
    "Tacoma": "model-tacoma", "Tundra": "model-tundra", "Yaris": "model-yaris",
    "GS": "model-lexus-gs", "IS": "model-lexus-is",
}

def _model_key(p):
    m = (p.get("model") or "").strip()
    for pre in ("Lexus ", "Toyota "):
        if m.startswith(pre):
            m = m[len(pre):]
    return m

def _product_photo(p):
    """(image basename, model key or None). Falls back to the brand
    badge when the model has no verified photo."""
    key = _model_key(p)
    if key in MODEL_PHOTOS:
        return MODEL_PHOTOS[key], key
    return ("badge-lexus" if p.get("brand") == "Lexus" else "badge-toyota"), None

# Card thumbnails (perf budget): listing cards display photos at ~400 CSS px,
# so cards use 640w thumbs generated by make_thumbs.py into assets/img/thumbs/
# (dims.json = {basename: [w, h]}). Product pages keep the full-size photo.
# Missing thumb -> falls back to the full-size image, so a new model photo
# can never break a build; run make_thumbs.py after adding model photos.
try:
    with open(os.path.join(ROOT, "assets", "img", "thumbs", "dims.json"), encoding="utf-8") as _tf:
        THUMB_DIMS = json.load(_tf)
except Exception:
    THUMB_DIMS = {}

def _card_img(img):
    """(src basename path, width, height) for card-sized use of a photo."""
    d = THUMB_DIMS.get(img)
    if d:
        return f"thumbs/{img}", d[0], d[1]
    return img, None, None

def _file_label(lang, p):
    if "Stock" in (p.get("type") or ""):
        return "Stock File" if lang == "en" else "ملف أصلي · Stock File"
    return "Calibration File" if lang == "en" else "ملف معايرة · Calibration File"

def _add_cart_btn(lang, p, title):
    label = "أضف إلى السلة" if lang == "ar" else "Add to Cart"
    return (f'<button class="btn btn-ghost btn-sm ac-add-cart" type="button" data-ac-add-cart '
            f'data-product="{p["id"]}" data-title="{title}" data-price="{p["price"]:g}">{label}</button>')

def _stock_specs(lang, p):
    if lang == "en":
        rows = [("Brand", p["brand"]), ("Model", p["model"] or "By part number"),
                ("Years", p["years"] or "—"), ("Engine", p["engine"] or "—"),
                ("ECU family", p["ecu"] or "Denso"), ("Part number", p["partNumber"]),
                ("File type", p["type"]), ("Format", p["format"]),
                ("Size (compressed)", _mb(p["sizeCompressed"])),
                ("Size (uncompressed)", _mb(p["sizeUncompressed"]))]
    else:
        rows = [("الشركة", p["brand"]), ("الموديل", p["model"] or "برقم القطعة"),
                ("الموديلات", p["years"] or "—"), ("المحرك", p["engine"] or "—"),
                ("عائلة الكمبيوتر", p["ecu"] or "Denso"), ("رقم القطعة", p["partNumber"]),
                ("نوع الملف", "أصلي (Stock)"), ("الصيغة", p["format"]),
                ("الحجم (مضغوط)", _mb(p["sizeCompressed"])),
                ("الحجم (قبل الضغط)", _mb(p["sizeUncompressed"]))]
    icons = {"Brand": "toyota", "الشركة": "toyota", "Model": "toyota", "الموديل": "toyota",
             "Engine": "tuning", "المحرك": "tuning", "ECU family": "ecu", "عائلة الكمبيوتر": "ecu",
             "Part number": "pricing", "رقم القطعة": "pricing", "File type": "file", "نوع الملف": "file"}
    return "".join(f'<li><span>{icon(icons.get(k, "file"), "ic ic-sm")}{k}</span><strong>{v}</strong></li>' for k, v in rows)

def _stock_card(lang, p):
    pn = p["partNumber"]
    url = path_of(lang, f"toyota-files/{pn.lower()}")
    title = (f"ملف معايرة: {pn}" if lang == "ar" else f"Calibration File: {pn}")
    tag = "متوفر · تنزيل فوري" if lang == "ar" else "In Stock · Instant Download"
    details = "التفاصيل الكاملة والدفع" if lang == "ar" else "Full details & checkout"
    policy = ("تنزيل فوري بعد الدفع بـPayPal — الملفات الرقمية لا تُسترجع بعد التنزيل."
              if lang == "ar" else
              "Instant download after PayPal payment — digital files are non-refundable after download.")
    price = p["price"]
    price_s = f"${price:g}"
    img, _mk = _product_photo(p)
    alt = f'{p["brand"]} {p["model"] or p["brand"]}'
    src, w, h = _card_img(img)
    dims = f' width="{w}" height="{h}"' if w else ""
    media = (f'<div class="card-media product-media"><img src="/assets/img/{src}.webp" '
             f'alt="{alt}" loading="lazy"{dims}><span class="file-chip">{_file_label(lang, p)}</span></div>')
    return (f'<article class="card product-card">{media}<span class="tag">{tag}</span>'
            f'<h3>{title}</h3><ul class="spec-list">{_stock_specs(lang, p)}</ul>'
            f'<div class="price">{price_s}</div>'
            f'<div class="card-foot"><div class="ac-buy" data-ac-buy data-product="{p["id"]}"></div>'
            f'<div data-ac-confirm></div>'
            f'<p class="buy-note">{_add_cart_btn(lang, p, title)} <a href="{url}">{details}</a></p>'
            f'<p class="buy-policy">{policy}</p></div></article>')

def _stock_cards(lang, products=None):
    if products is None:
        products = STOCK_PRODUCTS
    if lang in I18N_FULL:
        return _xl_stock_cards(lang, products)
    return "".join(_stock_card(lang, p) for p in products)

# ---------------- Stock listing pagination ----------------
# Perf budget (owner red line, 2026-12-31): a listing page's initial HTML
# stays <= ~250 KB. The full in-stock grid is therefore split into static
# pages linked in sequence (page 1 lives on the listing page itself);
# every product keeps its own page and every card stays crawlable HTML.
STOCK_PAGE_SIZES = {"store": 34, "toyota-files": 29}

def _stock_page_count(base):
    size = STOCK_PAGE_SIZES[base]
    return (len(STOCK_PRODUCTS) + size - 1) // size

def _stock_slice(base, n):
    size = STOCK_PAGE_SIZES[base]
    return STOCK_PRODUCTS[(n - 1) * size: n * size]

def _listing_url(lang, base, n):
    return path_of(lang, base if n == 1 else f"{base}/page/{n}")

def _pagination_nav(lang, base, current, total):
    if total <= 1:
        return ""
    if lang in I18N_FULL:
        prev_l, next_l = I18N_FULL[lang]["ui"]["prev"], I18N_FULL[lang]["ui"]["next"]
    else:
        prev_l = "السابق" if lang == "ar" else "← Previous"
        next_l = "التالي" if lang == "ar" else "Next →"
    parts = []
    if current > 1:
        parts.append(f'<a class="pill" href="{_listing_url(lang, base, current - 1)}">{prev_l}</a>')
    for n in range(1, total + 1):
        if n == current:
            parts.append(f'<span class="pill" style="background:var(--gold);color:#111;font-weight:700" aria-current="page">{n}</span>')
        else:
            parts.append(f'<a class="pill" href="{_listing_url(lang, base, n)}">{n}</a>')
    if current < total:
        parts.append(f'<a class="pill" href="{_listing_url(lang, base, current + 1)}">{next_l}</a>')
    label = I18N_FULL[lang]["ui"]["pages_label"] if lang in I18N_FULL else ("صفحات القائمة" if lang == "ar" else "Catalogue pages")
    return (f'<nav class="lib-nav" style="justify-content:center;margin-top:28px" aria-label="{label}">'
            + "".join(parts) + "</nav>")

def _pagination_head(lang, base, current, total):
    out = ""
    if current > 1:
        out += f'<link rel="prev" href="{BASE}{_listing_url(lang, base, current - 1)}">\n'
    if current < total:
        out += f'<link rel="next" href="{BASE}{_listing_url(lang, base, current + 1)}">\n'
    return out

def _stock_first_page(lang, base):
    """(cards_html, nav_html, head_html) for page 1 of a stock listing."""
    total = _stock_page_count(base)
    return (_stock_cards(lang, _stock_slice(base, 1)),
            _pagination_nav(lang, base, 1, total),
            _pagination_head(lang, base, 1, total))

_LISTING_META = {
    ("store", "en"): (
        "Store — Calibration Files In Stock, Page {n} | Advance Checkup",
        "Original (stock) calibration files in stock at Advance Checkup — page {n} of {t}. Pay with PayPal and download instantly by secure link.",
        "Store", "Store — in-stock files, page {n} of {t}",
        "Every file verified and listed by part number. Pay with PayPal on the card and the secure download link (7 days, 3 downloads) is yours immediately.",
        "← Back to the store"),
    ("store", "ar"): (
        "المتجر — ملفات المعايرة المتوفرة، صفحة {n} | أدفانس تشيك أب",
        "ملفات معايرة أصلية (Stock) متوفرة عند أدفانس تشيك أب — صفحة {n} من {t}. ادفع بـPayPal ونزّل فورًا برابط آمن.",
        "المتجر", "المتجر — الملفات المتوفرة، صفحة {n} من {t}",
        "كل ملف متحقق منه ومذكور برقم القطعة. ادفع بـPayPal من البطاقة ورابط التنزيل الآمن (٧ أيام، 3 تنزيلات) يصير عندك فورًا.",
        "→ الرجوع للمتجر"),
    ("toyota-files", "en"): (
        "Toyota & Lexus Files — In Stock by Part Number, Page {n} | Advance Checkup",
        "Verified original Toyota & Lexus files in stock at Advance Checkup — page {n} of {t}. Pay with PayPal and download instantly by secure link.",
        "File Library · Toyota & Lexus", "In stock — page {n} of {t}",
        "Verified original files from our own library, listed one by one by part number. Each card is the exact file: pay with PayPal and download instantly.",
        "← Back to the file library"),
    ("toyota-files", "ar"): (
        "ملفات تويوتا ولكزس — المتوفر برقم القطعة، صفحة {n} | أدفانس تشيك أب",
        "ملفات تويوتا ولكزس أصلية ومتحقق منها ومتوفرة عند أدفانس تشيك أب — صفحة {n} من {t}. ادفع بـPayPal ونزّل فورًا برابط آمن.",
        "مكتبة الملفات · تويوتا ولكزس", "متوفر — صفحة {n} من {t}",
        "ملفات أصلية متحقق منها من مكتبتنا، مذكورة وحدة وحدة برقم القطعة. كل بطاقة هي الملف الدقيق نفسه: ادفع بـPayPal ونزّل فورًا.",
        "→ الرجوع لمكتبة الملفات"),
}

for _xl_lang, _xl_d in I18N_FULL.items():
    _LISTING_META[("store", _xl_lang)] = tuple(_xl_d["ui"]["list_store"])

def _listing_page(lang, base, n):
    total = _stock_page_count(base)
    title, desc, eyebrow, h1, intro, back = (s.format(n=n, t=total)
                                             for s in _LISTING_META[(base, lang)])
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{eyebrow}</span>
<h1>{h1}</h1>
<p>{intro}</p>
<div class="hero-actions"><a class="btn btn-ghost" href="{_listing_url(lang, base, 1)}">{back}</a></div>
</div></section>
<section><div class="wrap">
<div class="grid grid-3">{_stock_cards(lang, _stock_slice(base, n))}</div>
{_pagination_nav(lang, base, n, total)}
</div></section>
"""
    return page(lang, f"{base}/page/{n}", title, desc, body,
                _pagination_head(lang, base, n, total) + CHECKOUT_SCRIPT)

def build_stock_pagination():
    # Remove stale pagination dirs first: if the page size ever changes,
    # pages from a previous build must not survive into the deploy tree.
    import shutil
    for base in ("store", "toyota-files"):
        for lang in ALL_LANGS:
            parts = [p for p in path_of(lang, base).split("/") if p]
            d = os.path.join(ROOT, *parts, "page")
            if os.path.isdir(d):
                shutil.rmtree(d)
    dests = []
    # Only /store/ keeps the flat pagination. The toyota-files flat run
    # was replaced by classified model categories (2027-01-01, owner's
    # order); its old /page/N/ URLs are regenerated as redirect stubs by
    # build_toyota_redirect_stubs() — the rmtree above clears the way.
    for base in ("store",):
        total = _stock_page_count(base)
        for lang in ALL_LANGS:
            for n in range(2, total + 1):
                dests.append(_listing_page(lang, base, n))
    return dests

# ---------------- Toyota file categories (2027-01-01) ----------------
# Owner's order: /toyota-files/ becomes a classified category index and
# every model gets its own page carrying the SAME rich direct-buy cards
# as /store/ (_stock_card — photo, part-number title, price, PayPal buy
# mount, Add to Cart). The old flat, unclassified 13-page run is
# replaced; its /page/N/ URLs survive as redirect stubs to the index.
# Classification is by model: the inventory's engine field is empty for
# 353 of 361 files, so engine-level grouping is not supported by the
# data (the engine still shows on each card where it is known).
# Category pages paginate at CAT_PAGE_SIZE so every listing page stays
# under the ~250 KB budget (owner's red line).
CAT_PAGE_SIZE = 24

TOYOTA_CATEGORIES = [
    # slug, model keys (matched via _model_key), EN name, AR name
    ("camry", ["Camry"], "Camry", "كامري"),
    ("rav4", ["RAV4"], "RAV4", "راف 4"),
    ("tundra", ["Tundra"], "Tundra", "تندرا"),
    ("corolla", ["Corolla"], "Corolla", "كورولا"),
    ("86", ["86"], "Toyota 86", "تويوتا 86"),
    ("sequoia", ["Sequoia"], "Sequoia", "سيكويا"),
    ("land-cruiser", ["Land Cruiser", "Land Cruiser 200"], "Land Cruiser", "لاند كروزر"),
    ("highlander", ["Highlander"], "Highlander", "هايلاندر"),
    ("prado", ["Land Cruiser Prado"], "Land Cruiser Prado", "لاند كروزر برادو"),
    ("avalon", ["Avalon"], "Avalon", "أفالون"),
    ("fj-cruiser", ["FJ Cruiser"], "FJ Cruiser", "إف جي كروزر"),
    ("tacoma", ["Tacoma"], "Tacoma", "تاكوما"),
    ("hilux", ["Hilux"], "Hilux", "هايلكس"),
    ("yaris", ["Yaris"], "Yaris", "ياريس"),
    ("prius", ["Prius"], "Prius", "بريوس"),
    ("hiace", ["Hiace"], "Hiace", "هايس"),
    ("fortuner", ["Fortuner"], "Fortuner", "فورتشنر"),
    ("lexus-gs", ["GS"], "Lexus GS", "لكزس GS"),
    ("lexus-is", ["IS"], "Lexus IS", "لكزس IS"),
    ("chr", ["C-HR"], "C-HR", "سي-إتش آر"),
    ("other-models", [], "Other Models — by Part Number", "موديلات أخرى — برقم القطعة"),
]

_CAT_GROUPS = None

def _cat_groups():
    """slug -> [products sorted by part number]. Every stocked product
    lands in exactly one category; an unlisted model falls back to
    'other-models' so nothing is ever dropped from the classification."""
    global _CAT_GROUPS
    if _CAT_GROUPS is None:
        by_key = {}
        for slug, keys, _en, _ar in TOYOTA_CATEGORIES:
            for k in keys:
                by_key[k] = slug
        groups = {slug: [] for slug, _k, _e, _a in TOYOTA_CATEGORIES}
        for p in STOCK_PRODUCTS:
            groups[by_key.get(_model_key(p), "other-models")].append(p)
        for slug in groups:
            groups[slug].sort(key=lambda p: p["partNumber"])
        _CAT_GROUPS = groups
    return _CAT_GROUPS

def _cat_for(p):
    """The TOYOTA_CATEGORIES tuple a product belongs to."""
    groups = _cat_groups()
    for cat in TOYOTA_CATEGORIES:
        if p in groups[cat[0]]:
            return cat
    return TOYOTA_CATEGORIES[-1]

def _cat_name(lang, cat):
    return cat[3] if lang == "ar" else cat[2]

def _cat_url(lang, slug, n=1):
    base = f"toyota-files/{slug}"
    return path_of(lang, base if n == 1 else f"{base}/page/{n}")

def _cat_page_count(products):
    return max(1, (len(products) + CAT_PAGE_SIZE - 1) // CAT_PAGE_SIZE)

def _cat_photo(cat, products):
    if products:
        return _product_photo(products[0])[0]
    return "badge-toyota"

def _cat_pagination_nav(lang, slug, current, total):
    if total <= 1:
        return ""
    if lang in I18N_FULL:
        prev_l, next_l = I18N_FULL[lang]["ui"]["prev"], I18N_FULL[lang]["ui"]["next"]
    else:
        prev_l = "السابق" if lang == "ar" else "← Previous"
        next_l = "التالي" if lang == "ar" else "Next →"
    parts = []
    if current > 1:
        parts.append(f'<a class="pill" href="{_cat_url(lang, slug, current - 1)}">{prev_l}</a>')
    for n in range(1, total + 1):
        if n == current:
            parts.append(f'<span class="pill" style="background:var(--gold);color:#111;font-weight:700" aria-current="page">{n}</span>')
        else:
            parts.append(f'<a class="pill" href="{_cat_url(lang, slug, n)}">{n}</a>')
    if current < total:
        parts.append(f'<a class="pill" href="{_cat_url(lang, slug, current + 1)}">{next_l}</a>')
    label = I18N_FULL[lang]["ui"]["pages_label"] if lang in I18N_FULL else ("صفحات القائمة" if lang == "ar" else "Catalogue pages")
    return (f'<nav class="lib-nav" style="justify-content:center;margin-top:28px" aria-label="{label}">'
            + "".join(parts) + "</nav>")

def _cat_pagination_head(lang, slug, current, total):
    out = ""
    if current > 1:
        out += f'<link rel="prev" href="{BASE}{_cat_url(lang, slug, current - 1)}">\n'
    if current < total:
        out += f'<link rel="next" href="{BASE}{_cat_url(lang, slug, current + 1)}">\n'
    return out

def _category_ld(lang, cat, products):
    items = [{"@type": "ListItem", "position": i,
              "item": {"@type": "Product", "name": f"Calibration File: {p['partNumber']}",
                       "image": [f"{BASE}/assets/img/{_product_photo(p)[0]}.webp"],
                       "url": BASE + path_of(lang, f"toyota-files/{p['partNumber'].lower()}"),
                       "offers": {"@type": "Offer", "price": str(int(p["price"]) if float(p["price"]).is_integer() else p["price"]),
                                  "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                                  "priceValidUntil": _price_valid_until()}}}
             for i, p in enumerate(products, 1)]
    return ld({"@context": "https://schema.org", "@type": "ItemList",
               "name": f"{_cat_name(lang, cat)} — original (stock) calibration files",
               "itemListElement": items})

def _category_tiles(lang):
    if lang in I18N_FULL:
        return _xl_category_tiles(lang)
    groups = _cat_groups()
    out = []
    for cat in TOYOTA_CATEGORIES:
        slug = cat[0]
        prods = groups[slug]
        if not prods:
            continue
        name = _cat_name(lang, cat)
        img = _cat_photo(cat, prods)
        src, w, h = _card_img(img)
        dims = f' width="{w}" height="{h}"' if w else ""
        count = len(prods)
        low = min(p["price"] for p in prods)
        if lang == "en":
            tag = f"{count} in stock"
            line = f"Original (stock) files · Denso ECU · from ${low:g}"
            cta = "Browse &amp; Buy"
        else:
            tag = f"{count} متوفر"
            line = f"ملفات أصلية (Stock) · كمبيوتر Denso · من ${low:g}"
            cta = "تصفح واشترِ"
        out.append(f'<article class="card model-card"><div class="card-media"><img src="/assets/img/{src}.webp" '
                   f'alt="{name}" loading="lazy"{dims}></div>'
                   f'<div class="model-head"><h3>{icon("toyota")}{name}</h3><span class="tag">{tag}</span></div>'
                   f'<p class="model-engines">{line}</p>'
                   f'<div class="card-foot"><a class="btn btn-ghost btn-sm" href="{_cat_url(lang, slug)}">{cta}</a></div></article>')
    return "".join(out)

def _category_section(lang):
    if lang in I18N_FULL:
        return _xl_category_section(lang)
    tiles = _category_tiles(lang)
    if lang == "en":
        eyebrow, h2 = "Store · Files by Model", "Shop original files by model"
        intro = ("Every file in stock, classified by model — pick your model and buy the exact file by "
                 "part number. Each card is the file itself: verified, priced, and delivered by instant "
                 "secure download after PayPal payment (link valid 7 days, 3 downloads).")
        callout = ("<strong>Find your exact file:</strong> photograph the ECU label (or copy the part number, "
                   "e.g. 89661-xxxxx) and send it with your request. We match the file to your exact software — "
                   "never to the model badge alone. Model not listed? Send the part number anyway; coverage is "
                   "wider than this page.")
    else:
        eyebrow, h2 = "المتجر · الملفات حسب الموديل", "اشترِ الملفات الأصلية حسب الموديل"
        intro = ("كل ملف متوفر، مصنّف حسب الموديل — اختر موديلك واشترِ الملف الدقيق برقم القطعة. كل بطاقة هي "
                 "الملف نفسه: متحقق منه ومُسعّر، ويُسلَّم بتنزيل آمن فوري بعد الدفع بـPayPal (الرابط صالح ٧ أيام، 3 تنزيلات).")
        callout = ("<strong>لقِّ ملفك الدقيق:</strong> صوّر ملصق الكمبيوتر (أو انسخ رقم القطعة، مثال 89661-xxxxx) "
                   "وأرسله مع طلبك. نطابق الملف مع سوفتويرك الدقيق — مو مع اسم الموديل بس. موديلك مو مذكور؟ أرسل "
                   "رقم القطعة على أي حال؛ التغطية أوسع من هالصفحة.")
    return f"""
<section class="section-alt" id="shop"><div class="wrap">
<div class="section-head" id="models"><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2><p>{intro}</p></div>
<div class="grid grid-3">{tiles}</div>
<div class="callout" style="margin-top:26px"><p>{callout}</p></div>
</div></section>
"""

def _category_page(lang, cat, n=1):
    slug = cat[0]
    prods = _cat_groups()[slug]
    total = _cat_page_count(prods)
    chunk = prods[(n - 1) * CAT_PAGE_SIZE: n * CAT_PAGE_SIZE]
    name = _cat_name(lang, cat)
    count = len(prods)
    img = _cat_photo(cat, prods)
    cards = _stock_cards(lang, chunk)
    nav = _cat_pagination_nav(lang, slug, n, total)
    back = path_of(lang, "toyota-files")
    if lang == "en":
        title = (f"{name} Original (Stock) Files — Buy by Part Number | Advance Checkup" if n == 1
                 else f"{name} Original Files — Page {n} of {total} | Advance Checkup")
        desc = (f"{count} verified original Toyota & Lexus calibration files for {name} in stock at Advance Checkup. "
                f"Buy by part number with PayPal — instant secure download (7 days, 3 downloads).")
        eyebrow = "File Library · Toyota &amp; Lexus · By Model"
        h1 = f"{name} — original files in stock" + (f" · page {n} of {total}" if total > 1 else "")
        intro = (f"<strong>{count}</strong> verified original (stock) calibration files for <strong>{name}</strong>, "
                 f"classified one by one by part number. Every card is the exact file — pay with PayPal on the card "
                 f"and the secure download link (7 days, 3 downloads) is yours immediately.")
        caption = f"{name} · {count} files in stock"
        back_l = "← All Models"
        miss_h = "Part number not listed?"
        miss_p = (f"Coverage is wider than one page — send the part number (a photo of the Denso ECU label is best) "
                  f"and we confirm your exact {name} file before you pay.")
        miss_b = f"Request a {name} File"
    else:
        title = (f"ملفات {name} الأصلية (Stock) — اشترِ برقم القطعة | أدفانس تشيك أب" if n == 1
                 else f"ملفات {name} الأصلية — صفحة {n} من {total} | أدفانس تشيك أب")
        desc = (f"{count} ملف معايرة أصلي متحقق منه لـ{name} من تويوتا ولكزس متوفر عند أدفانس تشيك أب. "
                f"اشترِ برقم القطعة بـPayPal — تنزيل آمن فوري (٧ أيام، 3 تنزيلات).")
        eyebrow = "مكتبة الملفات · تويوتا ولكزس · حسب الموديل"
        h1 = f"{name} — ملفات أصلية متوفرة" + (f" · صفحة {n} من {total}" if total > 1 else "")
        intro = (f"<strong>{count}</strong> ملف معايرة أصلي (Stock) متحقق منه لـ<strong>{name}</strong>، مصنّفة وحدة "
                 f"وحدة برقم القطعة. كل بطاقة هي الملف الدقيق نفسه — ادفع بـPayPal من البطاقة ورابط التنزيل الآمن "
                 f"(٧ أيام، 3 تنزيلات) يصير عندك فورًا.")
        caption = f"{name} · {count} ملف متوفر"
        back_l = "→ كل الموديلات"
        miss_h = "رقم قطعتك مو مذكور؟"
        miss_p = ("التغطية أوسع من صفحة وحدة — أرسل رقم القطعة (صورة ملصق كمبيوتر Denso أفضل شيء) "
                  f"ونؤكد ملف {name} الدقيق قبل ما تدفع.")
        miss_b = f"اطلب ملف {name}"
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{eyebrow}</span>
<h1>{h1}</h1>
<p>{intro}</p>
<figure class="product-photo"><img src="/assets/img/{img}.webp" alt="{name}"><figcaption><span class="file-chip">{_file_label(lang, prods[0])}</span> {caption}</figcaption></figure>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">{back_l}</a></div>
</div></section>
<section><div class="wrap">
<div class="grid grid-3">{cards}</div>
{nav}
<div class="note-box" style="margin-top:26px"><h3>{miss_h}</h3><p>{miss_p}</p>
<p style="margin-top:12px"><button class="btn btn-ghost btn-sm js-request" type="button" data-service="Toyota file — {_cat_name('en', cat)}">{miss_b}</button></p></div>
</div></section>
"""
    head = _cat_pagination_head(lang, slug, n, total)
    if n == 1:
        head += _category_ld(lang, cat, prods)
    return page(lang, f"toyota-files/{slug}" if n == 1 else f"toyota-files/{slug}/page/{n}",
                title, desc, body, head + CHECKOUT_SCRIPT)

def build_category_pages():
    dests = []
    for cat in TOYOTA_CATEGORIES:
        prods = _cat_groups()[cat[0]]
        if not prods:
            continue
        for lang in ALL_LANGS:
            for n in range(1, _cat_page_count(prods) + 1):
                dests.append(_xl_category_page(lang, cat, n) if lang in I18N_FULL else _category_page(lang, cat, n))
    return dests

def build_toyota_redirect_stubs():
    """The retired flat /toyota-files/page/N/ URLs (live since the
    2026-12-31 pagination deploy) become noindex redirect stubs to the
    category index, so no inbound link or bookmark ever 404s."""
    dests = []
    old_total = _stock_page_count("toyota-files")
    for lang in ALL_LANGS:
        target = path_of(lang, "toyota-files")
        for n in range(2, old_total + 1):
            html = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{(STUB_XL[lang][0] if lang in STUB_XL else ('نُقلت الصفحة' if lang == 'ar' else 'Page Moved'))} — Advance Checkup</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body>
<p>{(STUB_XL[lang][1] if lang in STUB_XL else ('انتقلت مكتبة الملفات إلى أقسام حسب الموديل:' if lang == 'ar' else 'The file library moved to model categories:'))} <a href="{target}">Toyota &amp; Lexus Files</a></p>
</body>
</html>"""
            dest = file_of(lang, f"toyota-files/page/{n}")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as f:
                f.write(html)
            dests.append(dest)
    return dests

def _price_valid_until():
    """Merchant-listing hygiene (GSC fix 2027-01-02): offers carry a
    priceValidUntil one year past the build date."""
    import datetime as _dt
    return (_dt.date.today() + _dt.timedelta(days=365)).isoformat()


def _product_ld(lang, pn, group):
    url = BASE + path_of(lang, f"toyota-files/{pn.lower()}")
    offers = [{"@type": "Offer", "price": str(int(p["price"]) if float(p["price"]).is_integer() else p["price"]),
               "priceCurrency": "USD", "availability": "https://schema.org/InStock",
               "priceValidUntil": _price_valid_until(),
               "url": url, "seller": {"@id": BASE + "/#business"}} for p in group]
    p0 = group[0]
    veh = " · ".join(x for x in [p0["brand"], p0["model"], p0["years"], p0["engine"]] if x)
    return ld({"@context": "https://schema.org", "@type": "Product",
               "name": f"Calibration File: {pn}", "category": "ECU calibration file",
               "image": [f"{BASE}/assets/img/{_product_photo(p0)[0]}.webp"],
               "description": f"{veh} · {p0['ecu'] or 'Denso'} ECU · Part number {pn} · Original (stock) file, instant secure download.",
               "brand": {"@type": "Brand", "name": p0["brand"]},
               "mpn": pn,
               "offers": offers[0] if len(offers) == 1 else offers})

def product_page(lang, pn, group):
    slug = f"toyota-files/{pn.lower()}"
    p0 = group[0]
    img, _mk = _product_photo(p0)
    _cat = _cat_for(p0)
    back = _cat_url(lang, _cat[0])
    back_label = (f"ملفات {_cat[3]} الأخرى" if lang == "ar" else f"More {_cat[2]} Files")
    buys = ""
    for p in group:
        buys += (f'<article class="card product-card"><h3>{("ملف معايرة: " if lang == "ar" else "Calibration File: ")}{pn}</h3>'
                 f'<ul class="spec-list">{_stock_specs(lang, p)}</ul>'
                 f'<div class="price">${p["price"]:g}</div>'
                 f'<div class="card-foot"><div class="ac-buy" data-ac-buy data-product="{p["id"]}"></div>'
                 f'<div data-ac-confirm></div></div></article>')
    if lang == "en":
        title = f"Calibration File: {pn} — {p0['brand']} {p0['model']} Original File | Advance Checkup"
        desc = (f"Buy the original (stock) calibration file {pn} for {p0['brand']} {p0['model']} "
                f"({p0['ecu'] or 'Denso'} ECU). Pay with PayPal and download instantly over a secure, expiring link.")
        body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Toyota &amp; Lexus File Library · In Stock</span>
<h1>Calibration File: {pn}</h1>
<p>Original (stock) file for <strong>{p0['brand']} {p0['model']}</strong> — {p0['ecu'] or 'Denso'} ECU, part number <strong>{pn}</strong>. This exact file is in stock: pay with PayPal and the secure download starts immediately — no waiting, no request form.</p>
<figure class="product-photo"><img src="/assets/img/{img}.webp" alt="{p0['brand']} {p0['model']}"><figcaption><span class="file-chip">{_file_label(lang, p0)}</span> {p0['brand']} {p0['model']} · Part {pn}</figcaption></figure>
<div class="trust-badges"><span class="badge">✓ In Stock — available now</span><span class="badge">✓ Tested &amp; Verified</span><span class="badge">✓ Instant download after payment</span></div>
<div class="hero-buy"><div class="price price-lg">${p0['price']:g}</div><div class="ac-buy" data-ac-buy data-product="{p0['id']}"></div><div data-ac-confirm></div><p class="buy-note">{_add_cart_btn(lang, p0, f"Calibration File: {pn}")}</p></div>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">{back_label}</a></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>Buy &amp; download</h2><p>Price is fixed. Checkout is PayPal (card or balance); the amount is set on our server from the catalog — the button never carries a price.</p></div>
<div class="grid grid-3">{buys}</div>
<div class="grid grid-2" style="margin-top:26px">
<div class="note-box"><h3>How delivery works</h3><ul class="check-list">
<li>Payment confirmed → your download link appears on this page instantly</li>
<li>Link valid for <strong>7 days</strong>, up to <strong>3 downloads</strong>, tied to your order</li>
<li>File delivered exactly as listed: {p0['format']} · {_mb(p0['sizeCompressed'])} compressed · {_mb(p0['sizeUncompressed'])} uncompressed</li>
<li>Digital files are <strong>non-refundable after download</strong> — if the file does not match your ECU, send us your own original read: we verify it and replace or repair the file</li>
</ul></div>
<div class="note-box"><h3>Lost your link?</h3><p>Recover it with your PayPal order ID and the payer email:</p>
<form data-ac-recover style="margin-top:12px">
<p><label>PayPal order ID<br><input name="orderId" required style="width:100%"></label></p>
<p><label>Payer email<br><input name="email" type="email" required style="width:100%"></label></p>
<p><button class="btn btn-ghost btn-sm" type="submit">Recover my download link</button></p>
<div data-ac-recover-out></div>
</form></div>
</div>
</div></section>
"""
    else:
        title = f"ملف معايرة: {pn} — {p0['brand']} {p0['model']} ملف أصلي | أدفانس تشيك أب"
        desc = (f"اشترِ ملف المعايرة الأصلي {pn} لـ{p0['brand']} {p0['model']} "
                f"(كمبيوتر {p0['ecu'] or 'Denso'}). ادفع بـPayPal ونزّل فورًا برابط آمن منتهي الصلاحية.")
        body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">مكتبة ملفات تويوتا ولكزس · متوفر</span>
<h1>ملف معايرة: {pn}</h1>
<p>ملف أصلي (Stock) لـ<strong>{p0['brand']} {p0['model']}</strong> — كمبيوتر {p0['ecu'] or 'Denso'}، رقم القطعة <strong>{pn}</strong>. هالملف بالضبط متوفر عندنا: ادفع بـPayPal ويبدأ التنزيل الآمن فورًا — بدون انتظار وبدون نموذج طلب.</p>
<figure class="product-photo"><img src="/assets/img/{img}.webp" alt="{p0['brand']} {p0['model']}"><figcaption><span class="file-chip">{_file_label(lang, p0)}</span> {p0['brand']} {p0['model']} · رقم القطعة {pn}</figcaption></figure>
<div class="trust-badges"><span class="badge">✓ متوفر الآن — جاهز للتنزيل</span><span class="badge">✓ ملف مجرّب ومتحقق منه</span><span class="badge">✓ تنزيل فوري بعد الدفع</span></div>
<div class="hero-buy"><div class="price price-lg">${p0['price']:g}</div><div class="ac-buy" data-ac-buy data-product="{p0['id']}"></div><div data-ac-confirm></div><p class="buy-note">{_add_cart_btn(lang, p0, f"ملف معايرة: {pn}")}</p></div>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">{back_label}</a></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>اشترِ ونزّل</h2><p>السعر ثابت. الدفع عبر PayPal (بطاقة أو رصيد)؛ والمبلغ يُضبط من خادمنا من الكتالوج — الزر ما يحمل أي سعر.</p></div>
<div class="grid grid-3">{buys}</div>
<div class="grid grid-2" style="margin-top:26px">
<div class="note-box"><h3>كيف يمشي التسليم</h3><ul class="check-list">
<li>يتأكد الدفع → يظهر رابط تنزيلك في هالصفحة فورًا</li>
<li>الرابط صالح <strong>٧ أيام</strong> ولغاية <strong>3 تنزيلات</strong> ومربوط بطلبك</li>
<li>الملف يُسلَّم مثل ما هو مذكور بالضبط: {p0['format']} · {_mb(p0['sizeCompressed'])} مضغوط · {_mb(p0['sizeUncompressed'])} قبل الضغط</li>
<li>الملفات الرقمية <strong>لا تُسترجع بعد التنزيل</strong> — وإذا لم يطابق الملف كمبيوترك، أرسل قراءتك الأصلية: نتحقق ونستبدل الملف أو نصلّحه</li>
</ul></div>
<div class="note-box"><h3>أضعت رابطك؟</h3><p>استرجعه برقم طلب PayPal وبريد الدافع:</p>
<form data-ac-recover style="margin-top:12px">
<p><label>رقم طلب PayPal<br><input name="orderId" required style="width:100%"></label></p>
<p><label>بريد الدافع<br><input name="email" type="email" required style="width:100%"></label></p>
<p><button class="btn btn-ghost btn-sm" type="submit">استرجع رابط التنزيل</button></p>
<div data-ac-recover-out></div>
</form></div>
</div>
</div></section>
"""
    return page(lang, slug, title, desc, body, _product_ld(lang, pn, group) + CHECKOUT_SCRIPT)

def build_product_pages():
    groups = {}
    for p in STOCK_PRODUCTS:
        groups.setdefault(p["partNumber"], []).append(p)
    dests = []
    for pn, group in groups.items():
        for lang in ALL_LANGS:
            dests.append(_xl_product_page(lang, pn, group) if lang in I18N_FULL else product_page(lang, pn, group))
    return dests

# ---------------- Tutorial bundles (store products) ----------------
# Recorded video tutorial sets, sold exactly like the file-store
# products: one-time purchase per bundle, PayPal checkout, secure
# download. NO subscription (Yousef's ruling, 2027-01-01).
#
# THIS TABLE IS THE SINGLE PLACE bundle data/prices live on the site
# side. Yousef hands over the actual video sets; each set becomes ONE
# row here and the landing-page cards, the per-bundle product page,
# the sitemap and the search index all generate from the table.
# Before a bundle can actually be bought, the same id + price must
# also exist in the backend catalog (Firestore — createOrder reads
# prices server-side) and its video files must sit in the private
# bucket under that id, exactly like a stock file.
#
# Empty table = the /tutorials/ landing page shows its "library being
# prepared" state and NO bundle ships. The commented row below is the
# schema only — never uncomment it with invented data.
TUTORIAL_BUNDLES = [
    # {"id": "tut-<unique-id>", "slug": "<url-slug>",
    #  "title": "<EN title>", "titleAr": "<AR title>",
    #  "summary": "<EN one-line contents summary>",
    #  "summaryAr": "<AR one-line contents summary>",
    #  "contents": ["<EN contents line>", ...],
    #  "contentsAr": ["<AR contents line>", ...],
    #  "price": 0, "format": "MP4", "sizeBytes": 0},
]

def _tutorial_card(lang, b):
    url = path_of(lang, f"tutorials/{b['slug']}")
    title = b["titleAr"] if lang == "ar" else b["title"]
    summary = b["summaryAr"] if lang == "ar" else b["summary"]
    contents = b["contentsAr"] if lang == "ar" else b["contents"]
    tag = "حزمة فيديو · تنزيل" if lang == "ar" else "Video Bundle · Download"
    details = "المحتويات الكاملة والدفع" if lang == "ar" else "Full contents & checkout"
    policy = ("تنزيل آمن بعد الدفع بـPayPal — المنتجات الرقمية لا تُسترجع بعد التنزيل."
              if lang == "ar" else
              "Secure download after PayPal payment — digital products are non-refundable after download.")
    items = "".join(f"<li>{c}</li>" for c in contents)
    return (f'<article class="card product-card"><span class="tag">{tag}</span>'
            f'<h3>{title}</h3><p>{summary}</p><ul class="check-list">{items}</ul>'
            f'<div class="price">${b["price"]:g}</div>'
            f'<div class="card-foot"><div class="ac-buy" data-ac-buy data-product="{b["id"]}"></div>'
            f'<div data-ac-confirm></div>'
            f'<p class="buy-note">{_add_cart_btn(lang, b, title)} <a href="{url}">{details}</a></p>'
            f'<p class="buy-policy">{policy}</p></div></article>')

def _tutorial_cards(lang):
    return "".join(_tutorial_card(lang, b) for b in TUTORIAL_BUNDLES)

def _tutorial_ld(lang, b):
    return ld({"@context": "https://schema.org", "@type": "Product",
               "name": b["title"], "category": "Recorded video tutorial bundle",
               "description": b["summary"],
               "brand": {"@type": "Brand", "name": "Advance Checkup"},
               "offers": {"@type": "Offer", "price": f"{b['price']:.2f}", "priceCurrency": "USD",
                          "availability": "https://schema.org/InStock",
                          "url": BASE + path_of("en", f"tutorials/{b['slug']}")}})

def tutorial_page(lang, b):
    slug = f"tutorials/{b['slug']}"
    back = path_of(lang, "tutorials")
    title_t = b["titleAr"] if lang == "ar" else b["title"]
    summary = b["summaryAr"] if lang == "ar" else b["summary"]
    contents = b["contentsAr"] if lang == "ar" else b["contents"]
    items = "".join(f"<li>{c}</li>" for c in contents)
    size_bit = f" · {_mb(b['sizeBytes'])}" if b.get("sizeBytes") else ""
    if lang == "en":
        title = f"{b['title']} — Video Tutorial Bundle | Advance Checkup"
        desc = (f"Buy the recorded video tutorial bundle “{b['title']}”: {b['summary']} "
                f"One-time PayPal payment, secure download — yours to keep, no subscription.")
        body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Tutorials · Video Bundle</span>
<h1>{title_t}</h1>
<p>{summary}</p>
<div class="trust-badges"><span class="badge">✓ Complete recorded set</span><span class="badge">✓ One-time payment — no subscription</span><span class="badge">✓ Secure download after payment</span></div>
<div class="hero-buy"><div class="price price-lg">${b['price']:g}</div><div class="ac-buy" data-ac-buy data-product="{b['id']}"></div><div data-ac-confirm></div><p class="buy-note">{_add_cart_btn(lang, b, title_t)}</p></div>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">All tutorial bundles</a></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>What's inside</h2><p>The complete contents of this bundle — listed in full before you pay.</p></div>
<ul class="check-list">{items}</ul>
<div class="grid grid-2" style="margin-top:26px">
<div class="note-box"><h3>How delivery works</h3><ul class="check-list">
<li>Payment confirmed → your download link appears on this page instantly</li>
<li>Link valid for <strong>7 days</strong>, up to <strong>3 downloads</strong>, tied to your order</li>
<li>Bundle delivered exactly as listed: {b['format']} video{size_bit}</li>
<li>Digital products are <strong>non-refundable after download</strong> — if a file arrives corrupt, tell us and we replace it</li>
</ul></div>
<div class="note-box"><h3>Lost your link?</h3><p>Recover it with your PayPal order ID and the payer email:</p>
<form data-ac-recover style="margin-top:12px">
<p><label>PayPal order ID<br><input name="orderId" required style="width:100%"></label></p>
<p><label>Payer email<br><input name="email" type="email" required style="width:100%"></label></p>
<p><button class="btn btn-ghost btn-sm" type="submit">Recover my download link</button></p>
<div data-ac-recover-out></div>
</form></div>
</div>
</div></section>
"""
    else:
        title = f"{b['titleAr']} — حزمة شروحات فيديو | أدفانس تشيك أب"
        desc = (f"اشترِ حزمة الشروحات المسجلة «{b['titleAr']}»: {b['summaryAr']} "
                f"دفعة وحدة بـPayPal وتنزيل آمن — تبقى عندك، بدون اشتراك.")
        body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">تعليم · حزمة فيديو</span>
<h1>{title_t}</h1>
<p>{summary}</p>
<div class="trust-badges"><span class="badge">✓ مجموعة مسجلة كاملة</span><span class="badge">✓ دفعة وحدة — بدون اشتراك</span><span class="badge">✓ تنزيل آمن بعد الدفع</span></div>
<div class="hero-buy"><div class="price price-lg">${b['price']:g}</div><div class="ac-buy" data-ac-buy data-product="{b['id']}"></div><div data-ac-confirm></div><p class="buy-note">{_add_cart_btn(lang, b, title_t)}</p></div>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">كل حزم التعليم</a></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>شنو داخلها</h2><p>محتويات هالحزمة كاملة — مذكورة بالكامل قبل ما تدفع.</p></div>
<ul class="check-list">{items}</ul>
<div class="grid grid-2" style="margin-top:26px">
<div class="note-box"><h3>كيف يمشي التسليم</h3><ul class="check-list">
<li>يتأكد الدفع → يظهر رابط تنزيلك في هالصفحة فورًا</li>
<li>الرابط صالح <strong>٧ أيام</strong> ولغاية <strong>3 تنزيلات</strong> ومربوط بطلبك</li>
<li>الحزمة تُسلَّم مثل ما هي مذكورة بالضبط: فيديو {b['format']}{size_bit}</li>
<li>المنتجات الرقمية <strong>لا تُسترجع بعد التنزيل</strong> — وإذا وصل ملف تالف، قول لنا ونستبدله</li>
</ul></div>
<div class="note-box"><h3>أضعت رابطك؟</h3><p>استرجعه برقم طلب PayPal وبريد الدافع:</p>
<form data-ac-recover style="margin-top:12px">
<p><label>رقم طلب PayPal<br><input name="orderId" required style="width:100%"></label></p>
<p><label>بريد الدافع<br><input name="email" type="email" required style="width:100%"></label></p>
<p><button class="btn btn-ghost btn-sm" type="submit">استرجع رابط التنزيل</button></p>
<div data-ac-recover-out></div>
</form></div>
</div>
</div></section>
"""
    return page(lang, slug, title, desc, body, _tutorial_ld(lang, b) + CHECKOUT_SCRIPT)

def build_tutorial_pages():
    # Bundle pages generate in both languages, like every other store
    # product page: /tutorials/<slug>/ and /ar/tutorials/<slug>/.
    dests = []
    for b in TUTORIAL_BUNDLES:
        for lang in ALL_LANGS:
            dests.append(_xl_tutorial_page(lang, b) if lang in I18N_FULL else tutorial_page(lang, b))
    return dests

def account_page(lang):
    """Optional customer account (2026-12-31). The page shell is
    static; account.js renders sign-in / registration / profile /
    orders into #ac-account-root. Guest checkout never needs it."""
    if lang == "en":
        title = "My Account — Orders & Downloads | Advance Checkup"
        desc = ("Your Advance Checkup account (optional): sign in or register to keep your "
                "file orders and download links in one place. Guest checkout always works too.")
        body = """
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Customer Account · Optional</span>
<h1>My Account</h1>
<p>An account is a convenience, never a requirement: it links your orders to you, so your download links live here — valid <strong>7 days</strong>, up to <strong>3 downloads</strong> each. Checking out as a guest works exactly the same, with the link on screen and a copy by email.</p>
</div></section>
<section><div class="wrap">
<div id="ac-account-root"><p>Loading…</p></div>
<noscript><p>Enable JavaScript to use the account page — or simply check out as a guest; no account is required to buy.</p></noscript>
</div></section>
"""
    elif lang == "ar":
        title = "حسابي — الطلبات والتنزيلات | أدفانس تشيك أب"
        desc = ("حسابك في Advance Checkup (اختياري): سجّل دخولك أو أنشئ حسابًا لجمع طلبات ملفاتك "
                "وروابط تنزيلك في مكان واحد. والدفع كضيف يعمل دائمًا أيضًا.")
        body = """
<section class="page-hero"><div class="wrap">
<span class="eyebrow">حساب العميل · اختياري</span>
<h1>حسابي</h1>
<p>الحساب راحة إضافية، مو شرط أبدًا: يربط طلباتك فيك، فتعيش روابط تنزيلك هنا — صالحة <strong>٧ أيام</strong> ولغاية <strong>3 تنزيلات</strong> لكل رابط. والدفع كضيف يمشي بنفس الطريقة تمامًا، مع الرابط على الشاشة ونسخة بالإيميل.</p>
</div></section>
<section><div class="wrap">
<div id="ac-account-root"><p>جارٍ التحميل…</p></div>
<noscript><p>فعّل JavaScript لاستخدام صفحة الحساب — أو ادفع كضيف ببساطة؛ الحساب غير مطلوب للشراء.</p></noscript>
</div></section>
"""
    else:
        a = I18N_FULL[lang]["account"]
        title = a["title"]
        desc = a["desc"]
        body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{a["eyebrow"]}</span>
<h1>{a["h1"]}</h1>
<p>{a["intro"]}</p>
</div></section>
<section><div class="wrap">
<div id="ac-account-root"><p>{a["loading"]}</p></div>
<noscript><p>{a["noscript"]}</p></noscript>
</div></section>
"""
    return page(lang, "account", title, desc, body)

def en_account():
    return account_page("en")

def ar_account():
    return account_page("ar")

def _model_tags(lang, diesel):
    if lang == "en":
        tags = ["Original file", "Stage 1", "DTC Off", "Immo"]
        tags.insert(3, "DPF · EGR · AdBlue" if diesel else "Vmax")
    else:
        tags = ["ملف أصلي", "ستيج 1", "حذف DTC", "إيمو"]
        tags.insert(3, "DPF · EGR · AdBlue" if diesel else "Vmax")
    return "".join(f'<span class="tag">{t}</span>' for t in tags)

MODEL_IMGS = {"Land Cruiser 300 (LC300)": "toyota-lc", "Hilux": "toyota-hilux", "Camry": "toyota-camry"}

def _model_cards(lang):
    out = []
    for name_en, name_ar, years, engines, diesel in TOYOTA_MODELS:
        name = name_ar if lang == "ar" else name_en
        cta = "اطلب هذا الملف" if lang == "ar" else "Request This File"
        yrs = "الموديلات" if lang == "ar" else "Years"
        img = MODEL_IMGS.get(name_en) or ("lexus" if name_en.startswith("Lexus") else None)
        src, w, h = _card_img(img) if img else (None, None, None)
        dims = f' width="{w}" height="{h}"' if w else ""
        media = (f'<div class="card-media"><img src="/assets/img/{src}.webp" alt="{name_en}" loading="lazy"{dims}></div>'
                 if img else "")
        svc_name = f"Toyota file — {name_en} ({engines})"
        out.append(f'<article class="card model-card">{media}<div class="model-head"><h3>{icon("toyota")}{name}</h3><span class="tag">{yrs} {years}</span></div>'
                   f'<p class="model-engines">{engines}</p><div class="model-tags">{_model_tags(lang, diesel)}</div>'
                   f'<div class="card-foot"><button class="btn btn-ghost btn-sm js-request" type="button" data-service="{svc_name}">{cta}</button></div></article>')
    return "".join(out)

def _product_cards(lang):
    if lang in I18N_FULL:
        return _xl_product_cards(lang)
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
        spec_icons = {"Model": "toyota", "الموديل": "toyota", "Engine": "tuning", "المحرك": "tuning",
                      "ECU family": "ecu", "عائلة الكمبيوتر": "ecu", "Part number": "pricing",
                      "رقم القطعة": "pricing", "File type": "file", "نوع الملف": "file"}
        specs = "".join(f'<li><span>{icon(spec_icons.get(k, "file"), "ic ic-sm")}{k}</span><strong>{v}</strong></li>' for k, v in rows)
        svc_name = f"Calibration File — {m_en} · {engine} (Ref {pid})"
        out.append(f'<article class="card product-card"><span class="tag">{"تغطية" if lang == "ar" else "Coverage"} · {ftype}</span>'
                   f'<h3>{title}</h3><ul class="spec-list">{specs}</ul>'
                   f'<div class="price">${price}</div>'
                   f'<div class="card-foot"><button class="btn buy-btn js-request" type="button" data-service="{svc_name}" data-product="{pid}">{buy}</button>'
                   f'<p class="buy-note">{ref}<br>{note}</p>'
                   f'<p class="buy-policy">{"تنزيل فوري — الملفات الرقمية لا تُسترجع بعد التنزيل." if lang == "ar" else "Instant download — digital files are non-refundable after download."}</p></div></article>')
    return "".join(out)

def _how_buying(lang):
    if lang in I18N_FULL:
        return _xl_how_buying(lang)
    if lang == "en":
        items = [("1 · Pay with PayPal", "Checkout is PayPal — pay by card or balance. The file price is fixed on the product card; nothing is charged before you confirm."),
                 ("2 · Secure download delivery", "Files in stock download instantly and automatically after payment. Files sourced to order are prepared for your exact software and delivered by secure link within a few working hours — the same working day. Links are valid for 7 days, with a limited number of downloads, tied to your order."),
                 ("3 · If the file doesn't match", "Digital files are non-refundable once downloaded — so the remedy is a corrected file, not a refund. Send us your own original read: we verify it against the file we sent, and replace or repair the file until it matches your ECU. Support comes from the person who prepared it.")]
        h = "How buying works"
    else:
        items = [("١ · ادفع بـ PayPal", "الدفع عبر PayPal — ببطاقتك أو رصيدك. سعر الملف ثابت على بطاقة المنتج؛ وما ينخصم شيء قبل تأكيدك."),
                 ("٢ · تسليم برابط تنزيل آمن", "الملفات المتوفرة بالمخزون تُنزَّل فوريًا وتلقائيًا بعد الدفع. والملفات اللي تُجهَّز حسب الطلب تُحضَّر على سوفتويرك الدقيق وتُسلَّم برابط آمن خلال ساعات عمل قليلة — بنفس يوم العمل. الروابط صالحة ٧ أيام وبعدد تنزيلات محدود ومربوطة بطلبك."),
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
        _img = MODEL_IMGS.get(m_en) or ("lexus" if m_en.startswith("Lexus") else None)
        _img_url = (f"{BASE}/assets/img/{_img}.webp" if _img else
                    f"{BASE}/assets/img/badge-{'lexus' if m_en.startswith('Lexus') else 'toyota'}.webp")
        items.append({"@type": "ListItem", "position": i,
                      "item": {"@type": "Product", "name": name,
                               "image": [_img_url],
                               "category": "ECU calibration file",
                               "description": f"{model} · {engine} · {ecu}" + (f" · Part number {part}" if part else ""),
                               "offers": {"@type": "Offer", "price": str(price), "priceCurrency": "USD",
                                          "availability": "https://schema.org/InStock",
                                          "priceValidUntil": _price_valid_until(),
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
<div class="hero-actions"><button class="btn js-request" type="button">Request a Toyota File</button><a class="btn btn-ghost" href="#shop">Buy Original Files</a></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap">
<div class="section-head"><h2>Library by brand</h2><p>The file library is organized by brand sections. Toyota &amp; Lexus is live; further brand sections are added as they are catalogued — ask us about yours.</p></div>
<div class="grid grid-2">
<article class="card"><span class="tag">Live</span><h3>Toyota &amp; Lexus</h3><p>Original files, tuning files, solutions and immobilizer — the section you are reading now.</p><div class="card-foot"><a class="btn btn-ghost btn-sm" href="#models">Browse Coverage</a></div></article>
<article class="card"><span class="tag">Coming as catalogued</span><h3>More brands</h3><p>New brand sections join the library as their coverage is verified and catalogued. If your brand is not listed yet, send a request — coverage grows by demand.</p><div class="card-foot"><button class="btn btn-ghost btn-sm js-request" type="button">Ask About Your Brand</button></div></article>
</div>
<div style="margin-top:26px">{lib_nav("en", local=True)}<div class="lib-nav" style="margin-top:10px"><a class="pill" href="#models">Coverage by Model</a><a class="pill" href="#shop">Buy &amp; Download</a><a class="pill" href="#how-buying">How Buying Works</a></div></div>
</div></section>
{_category_section("en")}
<section id="how-buying"><div class="wrap">{_how_buying("en")}
<div class="note-box" style="margin-top:22px"><h3>Checkout status — honest note</h3><p>Instant checkout is <strong>live</strong> for every file marked <strong>In Stock</strong>: its card takes PayPal payment right here and delivers the secure download link on the spot (7 days, 3 downloads). Coverage entries still work by request — we confirm the exact file for your part number first, then you pay. No fake checkout — a button never pretends a payment happened here.</p></div>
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
<li>Original file supply: <strong>$49</strong> (coverage entries — confirmed by part number)</li>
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
{dyno_svg("en")}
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
                body, svc + CHECKOUT_SCRIPT)

def ar_toyota():
    svc = products_ld("ar") + ld({"@context": "https://schema.org", "@type": "Service", "name": "مكتبة ملفات تويوتا ولكزس — ملفات أصلية وتيون",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "description": "ملفات أصلية (Stock) وملفات تيون وحلول وإيموبلايزر لكمبيوترات Denso في تويوتا ولكزس — تُؤكَّد برقم القطعة."})
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">مكتبة الملفات · تويوتا ولكزس</span>
<h1>مكتبة ملفات تويوتا ولكزس</h1>
<p>ملفات أصلية (Stock) وملفات تيون لتويوتا ولكزس — منظمة حسب الموديل والمحرك والقسم. تويوتا تشتغل على كمبيوترات <strong>Denso</strong>، وهذا ملعبنا: نشتغل على هالوحدات على الطاولة كل يوم. التغطية تحت تعني <strong>الملفات متوفرة لهالموديلات والكمبيوترات</strong> — وملفك الدقيق يُؤكَّد برقم القطعة قبل ما تدفع: أرسل صورة ملصق الكمبيوتر أو رقم القطعة مع طلبك.</p>
<div class="hero-actions"><button class="btn js-request" type="button">اطلب ملف تويوتا</button><a class="btn btn-ghost" href="#shop">اشترِ الملفات الأصلية</a></div>
</div></section>
<section style="padding:36px 0 0"><div class="wrap">
<div class="section-head"><h2>المكتبة حسب الشركة</h2><p>مكتبة الملفات منظمة بأقسام حسب الشركة. قسم تويوتا ولكزس شغال؛ وأقسام شركات ثانية تنضاف كل ما اكتمل فهرستها — اسألنا عن شركتك.</p></div>
<div class="grid grid-2">
<article class="card"><span class="tag">شغال</span><h3>تويوتا ولكزس</h3><p>ملفات أصلية وملفات تيون وحلول وإيموبلايزر — القسم اللي تقراه الحين.</p><div class="card-foot"><a class="btn btn-ghost btn-sm" href="#models">تصفح التغطية</a></div></article>
<article class="card"><span class="tag">تُضاف عند الفهرسة</span><h3>شركات ثانية</h3><p>أقسام الشركات الجديدة تنضم للمكتبة كل ما تُتحقق تغطيتها وتُفهرس. إذا شركتك مو مذكورة بعد، أرسل طلب — التغطية تكبر حسب الطلب.</p><div class="card-foot"><button class="btn btn-ghost btn-sm js-request" type="button">اسأل عن شركتك</button></div></article>
</div>
<div style="margin-top:26px">{lib_nav("ar", local=True)}<div class="lib-nav" style="margin-top:10px"><a class="pill" href="#models">التغطية حسب الموديل</a><a class="pill" href="#shop">الشراء والتنزيل</a><a class="pill" href="#how-buying">كيف تمشي عملية الشراء</a></div></div>
</div></section>
{_category_section("ar")}
<section id="how-buying"><div class="wrap">{_how_buying("ar")}
<div class="note-box" style="margin-top:22px"><h3>حالة الدفع الفوري — ملاحظة صريحة</h3><p>الدفع الفوري <strong>شغال</strong> لكل ملف معلَّم <strong>متوفر</strong>: بطاقته تستقبل دفع PayPal هنا ويسلّمك رابط التنزيل الآمن على طول (٧ أيام، 3 تنزيلات). وإدخالات التغطية تمشي بالطلب — نؤكد الملف الدقيق لرقم قطعتك أولًا، وبعدها تدفع. بدون دفع وهمي — الزر ما يدّعي أبدًا أن دفعة تمت هنا.</p></div>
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
<li>توريد ملف أصلي: <strong>$49</strong> (إدخالات التغطية — تُؤكَّد برقم القطعة)</li>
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
{dyno_svg("ar")}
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
                body, svc + CHECKOUT_SCRIPT)


# ---------------- HEX data panels (custom-rendered SVG, professional hex-editor look) ----------------
import random as _random

def hex_panel(lang, kind):
    """Crisp SVG hex-editor panel: offset column, 16 bytes/row, ASCII gutter,
    one highlighted region. Data is deterministic per kind (plausible tool output)."""
    ar = lang == "ar"
    conf = {
        "srs":    ("SRS_module_95640.bin", 0x02A0, "CRASH RECORD → CLEARED" if not ar else "سجل الحادث ← تم مسحه", True),
        "ecu":    ("ECU_flash_full_read.bin", 0x01C0, "VIN + IMMO — TRANSFERRED" if not ar else "الشاصي + الإيمو — تم النقل", False),
        "file":   ("89663_calibration.bin", 0x0340, "CHECKSUM — CORRECTED" if not ar else "المجموع الاختباري — تم تصحيحه", False),
        "unlock": ("GPEC2A_full_backup.bin", 0x0180, "WRITE LOCK — REMOVED" if not ar else "قفل الكتابة — تمت إزالته", False),
    }
    if lang in HEX_XL:
        _hx = HEX_XL[lang]
        conf = {k: (v[0], v[1], _hx[k], v[3]) for k, v in conf.items()}
    fname, hl_off, hl_label, ff_fill = conf[kind]
    rng = _random.Random(hash(kind) & 0xFFFF)
    rows, base = 9, 0x0100
    hl_row = (hl_off - base) // 16
    W = 760
    row_h, top = 21, 58
    H = top + rows * row_h + 30
    out = [f'<svg viewBox="0 0 {W} {H}" class="hex-svg" role="img" aria-label="Hex editor view — {fname}">']
    out.append(f'<rect x="0" y="0" width="{W}" height="{H}" class="hx-bg"/>')
    out.append(f'<circle cx="18" cy="17" r="5" class="hx-dot"/><circle cx="36" cy="17" r="5" class="hx-dot"/><circle cx="54" cy="17" r="5" class="hx-dot"/>')
    out.append(f'<text x="70" y="22" class="hx-name">{fname}</text>')
    out.append(f'<text x="{W - 14}" y="22" class="hx-size">{"حجم الملف" if ar else (HEX_XL[lang]["read"] if lang in HEX_XL else "READ")} · OK</text>')
    hdr = "OFFSET    " + "  ".join(f"{i:02X}" for i in range(16))
    out.append(f'<text x="18" y="46" class="hx-hdr">{hdr}</text>')
    for r in range(rows):
        off = base + r * 16
        y = top + r * row_h + 14
        bs = []
        for c in range(16):
            if ff_fill and r == hl_row:
                bs.append(0xFF)
            else:
                bs.append(rng.randrange(0, 256))
        hexs = "  ".join(f"{b:02X}" for b in bs)
        asc = "".join(chr(b) if 32 <= b < 127 else "·" for b in bs)
        if r == hl_row:
            out.append(f'<rect x="86" y="{y - 13}" width="472" height="18" class="hx-hl"/>')
        out.append(f'<text x="18" y="{y}" class="hx-off">{off:08X}</text>')
        out.append(f'<text x="92" y="{y}" class="hx-bytes">{hexs}</text>')
        out.append(f'<text x="572" y="{y}" class="hx-asc">{asc}</text>')
    ly = top + hl_row * row_h + 14
    out.append(f'<g transform="translate(566,{ly - 26})"><rect x="0" y="0" width="{len(hl_label) * 7.4 + 16:.0f}" height="20" class="hx-chip"/><text x="8" y="14" class="hx-chip-t">{hl_label}</text></g>')
    out.append("</svg>")
    cap = {"srs": "A real SRS EEPROM view: the stored crash record sits in its own block — after the reset it reads FF, and the module answers clean.",
           "ecu": "A full flash read on the bench. The VIN and immobilizer block is what moves, byte for byte, from your original to the donor.",
           "file": "Every file we return is checksum-corrected and verified against your original read before it leaves.",
           "unlock": "A full GPEC2A backup on the bench — the write-protection flag lives in the data. Remove it, verify it, and HP Tuners can write."}
    cap_ar = {"srs": "منظر حقيقي لذاكرة SRS: سجل الحادث المخزّن له مكانه الخاص — بعد التصفير يقرأ FF، والكمبيوتر يستجيب نظيفًا.",
              "ecu": "قراءة فلاش كاملة على الطاولة. بلوك رقم الشاصي والإيموبلايزر هو اللي ينتقل، بايت ببايت، من أصليّك إلى البديل.",
              "file": "كل ملف يرجع لك مصحح المجموع الاختباري ومتحققًا منه مقابل قراءتك الأصلية قبل ما يغادر.",
              "unlock": "نسخة احتياطية كاملة لـGPEC2A على الطاولة — علم حماية الكتابة ساكن في البيانات. نزيله ونتحقق منه، وHP Tuners يقدر يكتب."}
    return f'<figure class="hex-fig">{"".join(out)}<figcaption>{cap_ar[kind] if ar else (HEX_CAP_XL[lang][kind] if lang in HEX_CAP_XL else cap[kind])}</figcaption></figure>'

# ---------------- Equipment showcase (Our Bench) ----------------
def equipment_section(lang):
    ar = lang == "ar"
    if not ar:
        head = ('<div class="section-head"><span class="eyebrow">Our Bench · Equipment</span>'
                '<h2>The platforms your module is read and written on</h2>'
                '<p>No clone tools, no guesswork adapters. Two flagship platforms do the reading and writing on this bench — '
                'backed by dedicated EEPROM/MCU programmers and chip-level equipment for the modules no cable can reach.</p></div>')
        flex = ('<article class="card equip-card"><div class="card-media"><img src="/assets/img/flex-tool.webp" alt="Magicmotorsport FLEX and FlexBox — bench read/write platform" loading="lazy"></div>'
                '<span class="tag">Primary Bench Platform</span><h3>Magicmotorsport FLEX</h3>'
                '<div class="equip-modes"><span>OBD</span><span>BENCH</span><span>BOOT</span></div>'
                '<ul><li>ECU &amp; TCU read/write — full-backup reads for cloning and recovery</li>'
                '<li>Tricore, MPC5xx and the protected Bosch families (MDG1, EDC17, MED17)</li>'
                '<li>The platform behind our ECU cloning, unlock and recovery work</li></ul></article>')
        kess = ('<article class="card equip-card"><div class="card-media"><img src="/assets/img/kess3-tool.webp" alt="Alientech KESS3 connected to an ECU in bench mode" loading="lazy"></div>'
                '<span class="tag">Bench &amp; OBD Platform</span><h3>Alientech KESS3</h3>'
                '<div class="equip-modes"><span>OBD</span><span>BENCH</span><span>BOOT</span></div>'
                '<ul><li>3,500+ protocols across engine and gearbox control units</li>'
                '<li>Guided pinouts and connection manuals in the Alientech Suite for every job</li>'
                '<li>Fast, stable reads for tuning files and file services</li></ul></article>')
        bench = ('<article class="card equip-card"><div class="card-media"><img src="/assets/img/bench-programming.webp" alt="Chip-level soldering and programming work on a circuit board" loading="lazy"></div>'
                 '<span class="tag">Chip-Level Bench</span><h3>Programmers &amp; Chip Work</h3>'
                 '<div class="equip-modes"><span>EEPROM</span><span>MCU</span><span>CHIP-OFF</span></div>'
                 '<ul><li>Dedicated EEPROM/MCU programmers for SRS modules and immobilizer data</li>'
                 '<li>Chip-off recovery for no-read and burnt units</li>'
                 '<li>Professional diagnostics for verification before anything ships back</li></ul></article>')
    else:
        head = ('<div class="section-head"><span class="eyebrow">طاولتنا · المعدات</span>'
                '<h2>المنصات اللي يُقرأ ويُكتب عليها كمبيوترك</h2>'
                '<p>بدون أجهزة مقلّدة وبدون محولات تخمين. منصتان رائدتان تسويان القراءة والكتابة على هالطاولة — '
                'ووراهما مبرمجات EEPROM/MCU مخصصة ومعدات شغل شرائح للكمبيوترات اللي ما يوصلها أي كيبل.</p></div>')
        flex = ('<article class="card equip-card"><div class="card-media"><img src="/assets/img/flex-tool.webp" alt="جهاز Magicmotorsport FLEX وFlexBox — منصة قراءة وكتابة على الطاولة" loading="lazy"></div>'
                '<span class="tag">منصة الطاولة الأساسية</span><h3>Magicmotorsport FLEX</h3>'
                '<div class="equip-modes"><span>OBD</span><span>BENCH</span><span>BOOT</span></div>'
                '<ul><li>قراءة وكتابة ECU وTCU — قراءات نسخ كاملة للاستنساخ والاسترجاع</li>'
                '<li>Tricore وMPC5xx وعائلات Bosch المحمية (MDG1 وEDC17 وMED17)</li>'
                '<li>المنصة وراء شغل استنساخ الكمبيوترات والفتح والاسترجاع عندنا</li></ul></article>')
        kess = ('<article class="card equip-card"><div class="card-media"><img src="/assets/img/kess3-tool.webp" alt="جهاز Alientech KESS3 موصّل بكمبيوتر في وضع الطاولة" loading="lazy"></div>'
                '<span class="tag">منصة طاولة وOBD</span><h3>Alientech KESS3</h3>'
                '<div class="equip-modes"><span>OBD</span><span>BENCH</span><span>BOOT</span></div>'
                '<ul><li>أكثر من 3,500 بروتوكول لكمبيوترات المحرك والقير</li>'
                '<li>مخططات توصيل وأدلة موجّهة في Alientech Suite لكل شغل</li>'
                '<li>قراءات سريعة وثابتة لملفات التيون وخدمات الملفات</li></ul></article>')
        bench = ('<article class="card equip-card"><div class="card-media"><img src="/assets/img/bench-programming.webp" alt="شغل لحام وبرمجة على مستوى الشريحة على لوحة دائرة" loading="lazy"></div>'
                 '<span class="tag">طاولة مستوى الشريحة</span><h3>المبرمجات وشغل الشرائح</h3>'
                 '<div class="equip-modes"><span>EEPROM</span><span>MCU</span><span>CHIP-OFF</span></div>'
                 '<ul><li>مبرمجات EEPROM/MCU مخصصة لكمبيوترات SRS وبيانات الإيموبلايزر</li>'
                 '<li>استرجاع من الشريحة للوحدات اللي ما تقرأ أو المحترقة</li>'
                 '<li>أجهزة فحص احترافية للتحقق قبل ما يرجع أي شيء</li></ul></article>')
    return f'<section class="section-alt"><div class="wrap">{head}<div class="grid grid-3">{flex}{kess}{bench}</div></div></section>'

# ---------------- Dodge / Jeep / Chrysler PCM Unlock ----------------
# CONFIRMED by Yousef 2026-12-31: families GPEC2/GPEC2A/GPEC3/GPEC4 (GPEC5 NOT supported);
# platform = HP Tuners; file unlock available with a FULL BACKUP only; turnaround mail-in =
# 1 day from receipt, file unlock = 3–4 hours; Unlock + Stage 1 bundle APPROVED at $199.
# PRICES APPROVED by Yousef 2026-12-31 (the three standalone prices below + the bundle):
UNLOCK_PRICE_MAILIN = 149   # APPROVED by Yousef 2026-12-31
UNLOCK_PRICE_FILE = 99      # APPROVED by Yousef 2026-12-31
UNLOCK_PRICE_SPARE = 199    # APPROVED by Yousef 2026-12-31
UNLOCK_PRICE_BUNDLE = 199   # APPROVED by Yousef 2026-12-31 (unlock + Stage 1; bought separately $228)
# POLICY APPROVED by Yousef 2026-12-31: "no unlock, no charge" — if a PCM cannot be
# unlocked, the customer pays nothing for the unlock. Stated firmly on the page (EN + AR).
UNLOCK_SVC = "PCM Unlock — Dodge/Jeep/Chrysler"
UNLOCK_APPS = [
    ("Dodge Charger", "3.6 Pentastar · 5.7 HEMI · 6.4 / 392 Scat Pack · 6.2 Hellcat &amp; Redeye"),
    ("Dodge Challenger", "3.6 · 5.7 · 6.4 / 392 · 6.2 Hellcat, Demon &amp; Redeye"),
    ("Dodge Durango", "3.6 · 5.7 · 6.4 SRT · 6.2 Hellcat"),
    ("Chrysler 300", "3.6 · 5.7 · 6.4"),
    ("Jeep Grand Cherokee (WK2)", "3.6 · 5.7 · 6.4 SRT · 6.2 Trackhawk"),
    ("Jeep Wrangler JL &amp; Gladiator", "3.6 Pentastar — GPEC2A / GPEC4 units (check the GPEC5 note)"),
    ("Ram 1500 / 2500 / 3500", "3.6 · 5.7 HEMI gasoline applications"),
]
UNLOCK_APPS_AR = [
    ("دودج تشارجر", "3.6 بنتاستار · 5.7 هيمي · 6.4 / 392 سكات باك · 6.2 هيلكات وريدي"),
    ("دودج تشالنجر", "3.6 · 5.7 · 6.4 / 392 · 6.2 هيلكات وديمون وريدي"),
    ("دودج دورانجو", "3.6 · 5.7 · 6.4 SRT · 6.2 هيلكات"),
    ("كريسلر 300", "3.6 · 5.7 · 6.4"),
    ("جيب جراند شيروكي (WK2)", "3.6 · 5.7 · 6.4 SRT · 6.2 تراكهوك"),
    ("جيب رانجلر JL وجلاديتور", "3.6 بنتاستار — وحدات GPEC2A / GPEC4 (راجع ملاحظة GPEC5)"),
    ("رام 1500 / 2500 / 3500", "تطبيقات البنزين 3.6 و5.7 هيمي"),
]

def _unlock_faq_en():
    return [
    ("Is the unlock a tune? Will my car be faster?",
     "No. The unlock changes nothing about how the car runs — your stock calibration stays exactly as it was. It simply lets HP Tuners write to the PCM. Power comes from the tune written afterwards."),
    ("Will my car run the same when the PCM comes back?",
     "Yes. Same module, same VIN, same stock file. Refit it and the car starts and drives as it did before — it is just tunable now."),
    ("Can I send a file instead of shipping the PCM?",
     "Yes — if you have a bench tool and can read the PCM yourself. The file route needs a FULL BACKUP: the complete PCM read (flash + EEPROM) exactly as your tool produced it. A partial or OBD-only read cannot be unlocked. Send the full backup after payment and the unlocked file comes back within 3–4 hours, often faster."),
    ("How long does it take?",
     "Mail-in: your PCM is unlocked and shipped back 1 day from the day it arrives with us. File unlock: within 3–4 hours of receiving your full backup, often faster. Add shipping time each way for mail-in — return shipping is charged by zone."),
    ("Can I drive the car while the PCM is away?",
     "No — without its PCM the vehicle stays parked. If downtime is the problem, order the spare-PCM package: we clone and unlock a donor, and your original never leaves the car."),
    ("Do I need a spare PCM?",
     "Not for a standard unlock. A spare makes sense if the car is your daily driver, or if you want to keep a 100% untouched original on the shelf for dealer visits."),
    ("Which PCM do I have?",
     "Check the label on the module itself. Support is decided by the controller family on the label — GPEC2, GPEC2A, GPEC3 and GPEC4 are covered. Labels beat guesses: send us a clear photo of the label and the full part number, and we identify it free before you order."),
    ("My car is a 2022 Wrangler / Gladiator 3.6 — am I covered?",
     "Maybe — those trucks came with both supported controllers and the GPEC5. GPEC5 is NOT supported by this service. If yours is a GPEC2A or GPEC4, yes; if it is a GPEC5, we tell you straight away from the label photo, before any money moves. Check your PCM family first."),
    ("What else do I need to tune after the unlock?",
     "An HP Tuners MPVI interface plus credits for your vehicle. On 2018 and newer vehicles you also need to get past the Security Gateway Module to flash through the OBD port — an HP Tuners Smart Access Cable, an FCA 12+8 bypass cable, or an AutoAuth subscription for diagnostics. The PCM unlock and the gateway bypass solve two different locks; most 2018+ owners need both. The SGW section on this page explains it."),
    ("What about my transmission (ZF 8-speed)?",
     "The 8HP's controller is tuned through the same HP Tuners setup once the PCM is unlocked — and on 2018+ cars the Smart Access Cable is required for transmission logging and flashing. Ask us if you are planning a combined engine + gearbox tune."),
    ("Will an unlock void my warranty? Can the dealer tell?",
     "Straight answer: an unlock alone does not automatically void an entire warranty, but a manufacturer can refuse a powertrain claim it links to a modification — and modern Stellantis PCMs keep records of non-factory software even if the stock file goes back on. If your car is under factory powertrain warranty, go in with your eyes open, and keep your stock file. We don't sell “undetectable”, and you shouldn't buy it from anyone."),
    ("What if the dealer updates my PCM later?",
     "A dealer reflash writes a factory calibration over yours, so expect to write your tune again afterwards. Keep your stock file and your tune file somewhere safe — that habit saves more Mopar owners than any tool we own."),
    ("What if you can't unlock my PCM?",
     "Then you pay nothing for the unlock — that is our standing policy: no unlock, no charge. The free label check exists so this almost never happens after shipping: we confirm the controller family before you pay or ship anything. If a unit turns out not to be unlockable for a reason the label couldn't show, we tell you before any work is done, anything you paid for the unlock itself is refunded in full, and your PCM comes back to you (return shipping per the zone table)."),
    ("My PCM's connector tabs are broken. Still OK?",
     "Send a photo first. Broken locking tabs can make a bench connection unreliable; we look at the photo and tell you honestly whether your unit can be worked on before you ship it."),
    ("Do you unlock EcoDiesel, Viper or Hurricane PCMs?",
     "No. This service covers the gasoline Continental GPEC families listed above. For anything else, ask through the request form — if it is a controller we work on under another service, we will point you to it."),
    ]

def _unlock_faq_ar():
    return [
    ("هل فتح القفل يعتبر تعديلًا (Tune)؟ هل ستصبح سيارتي أسرع؟",
     "لا. الفتح لا يغيّر أي شيء في أداء السيارة — ملفك الأصلي يبقى كما هو بالضبط. كل ما يفعله هو السماح لـHP Tuners بالكتابة على الكمبيوتر. القوة تأتي من ملف التعديل الذي يُكتب بعدها."),
    ("هل ستشتغل سيارتي بنفس الطريقة عندما يرجع الكمبيوتر؟",
     "نعم. نفس الكمبيوتر، نفس رقم الشاصي، نفس الملف الأصلي. ركّبه وستشتغل السيارة وتسير كما كانت — لكنها الآن قابلة للتعديل."),
    ("هل أستطيع إرسال ملف بدل شحن الكمبيوتر؟",
     "نعم — إن كان عندك جهاز بنش وتقدر تقرأ الكمبيوتر بنفسك. طريق الملف يحتاج نسخة احتياطية كاملة (Full Backup): قراءة الكمبيوتر كاملة (فلاش + EEPROM) كما أنتجها جهازك بالضبط. القراءة الجزئية أو قراءة OBD فقط لا يمكن فتحها. أرسل النسخة الكاملة بعد الدفع ويرجع لك الملف المفتوح خلال 3–4 ساعات، وغالبًا أسرع."),
    ("كم تستغرق الخدمة؟",
     "بالبريد: يُفتح كمبيوترك ويُشحن راجعًا خلال يوم واحد من وصوله إلينا. فتح الملف: خلال 3–4 ساعات من استلام نسختك الكاملة، وغالبًا أسرع. أضف زمن الشحن ذهابًا وإيابًا للبريد — شحن الرجوع يُحتسب حسب المنطقة."),
    ("هل أستطيع قيادة السيارة أثناء غياب الكمبيوتر؟",
     "لا — بدون كمبيوترها تبقى السيارة واقفة. إن كان التوقف مشكلة، اطلب باقة الكمبيوتر الاحتياطي: نستنسخ ونفتح كمبيوترًا بديلًا، والأصلي لا يغادر السيارة أبدًا."),
    ("هل أحتاج كمبيوترًا احتياطيًا؟",
     "ليس للفتح العادي. الاحتياطي منطقي إن كانت السيارة استخدامك اليومي، أو أردت الاحتفاظ بأصلي لم يُمس على الرف لزيارات الوكالة."),
    ("ما هو كمبيوتر سيارتي بالضبط؟",
     "انظر إلى الملصق على الكمبيوتر نفسه. الدعم يتحدد بعائلة الكمبيوتر المكتوبة على الملصق — GPEC2 وGPEC2A وGPEC3 وGPEC4 مشمولة. الملصق يتفوق على التخمين: أرسل لنا صورة واضحة للملصق ورقم القطعة كاملًا، وسنحدده لك مجانًا قبل الطلب."),
    ("سيارتي رانجلر / جلاديتور 3.6 موديل 2022 — هل أنا مشمول؟",
     "ربما — هذه السيارات جاءت بكمبيوترات مدعومة وبكمبيوتر GPEC5 معًا. وGPEC5 غير مدعوم في هذه الخدمة. إن كان كمبيوترك GPEC2A أو GPEC4 فنعم؛ وإن كان GPEC5 سنخبرك فورًا من صورة الملصق، قبل أن يتحرك أي مبلغ. افحص عائلة كمبيوترك أولًا."),
    ("ماذا أحتاج أيضًا للتعديل بعد الفتح؟",
     "جهاز HP Tuners MPVI ونقاط ترخيص لسيارتك. وفي سيارات 2018 فأحدث تحتاج أيضًا تجاوز وحدة بوابة الأمان (Security Gateway) للكتابة عبر منفذ OBD — كيبل HP Tuners Smart Access أو كيبل تجاوز FCA 12+8 أو اشتراك AutoAuth للتشخيص. فتح الكمبيوتر وتجاوز البوابة قفلان مختلفان؛ أغلب ملاك 2018+ يحتاجون الاثنين. قسم بوابة الأمان في هذه الصفحة يشرحها."),
    ("ماذا عن القير (ZF ذو 8 سرعات)؟",
     "كمبيوتر القير 8HP يُضبط عبر نفس إعداد HP Tuners بعد فتح كمبيوتر المحرك — وفي سيارات 2018+ كيبل Smart Access مطلوب لتسجيل بيانات القير وكتابته. اسألنا إن كنت تخطط لتعديل المحرك والقير معًا."),
    ("هل يلغي فتح القفل ضمان الوكالة؟ وهل تستطيع الوكالة اكتشافه؟",
     "إجابة صريحة: الفتح وحده لا يلغي الضمان كاملًا تلقائيًا، لكن الشركة المصنّعة تستطيع رفض مطالبة ضمان خاصة بمنظومة الحركة تربطها بتعديل — وكمبيوترات ستيلانتس الحديثة تحتفظ بسجلات للبرمجيات غير الأصلية حتى لو أُعيد الملف الأصلي. إن كانت سيارتك تحت ضمان المصنع لمنظومة الحركة، ادخل بعينين مفتوحتين، واحتفظ بملفك الأصلي. نحن لا نبيع «فتحًا غير قابل للاكتشاف»، ولا ينبغي أن تشتريه من أي أحد."),
    ("ماذا يحدث إن حدّثت الوكالة كمبيوتري لاحقًا؟",
     "تحديث الوكالة يكتب ملفًا أصليًا فوق ملفك، فتوقّع أن تعيد كتابة ملف تعديلك بعده. احتفظ بملفك الأصلي وملف تعديلك في مكان آمن — هذه العادة تنقذ ملاك موبار أكثر من أي أداة نملكها."),
    ("ماذا إن لم تستطيعوا فتح كمبيوتري؟",
     "عندها لا تدفع شيئًا مقابل الفتح — هذه سياستنا الثابتة: لا فتح، لا رسوم. فحص الملصق المجاني موجود أصلًا حتى لا يحدث هذا بعد الشحن إلا نادرًا: نؤكد عائلة الكمبيوتر قبل أن تدفع أو تشحن أي شيء. وإن ظهر سبب يمنع الفتح لم يُظهره الملصق، نخبرك قبل بدء أي عمل؛ وأي مبلغ دفعته مقابل الفتح نفسه يُسترد كاملًا، ويرجع لك كمبيوترك (شحن الرجوع حسب جدول المناطق)."),
    ("ألسنة قفل فيش كمبيوتري مكسورة. هل ما زال مقبولًا؟",
     "أرسل صورة أولًا. الألسنة المكسورة قد تجعل توصيل البنش غير موثوق؛ ننظر إلى الصورة ونخبرك بصراحة إن كانت وحدتك تقبل الشغل قبل أن تشحنها."),
    ("هل تفتحون كمبيوترات إيكو ديزل أو فايبر أو هوريكان؟",
     "لا. هذه الخدمة تغطي عائلات GPEC البنزين من Continental المذكورة أعلاه. لأي شيء آخر اسأل عبر نموذج الطلب — إن كان كمبيوترًا نعمل عليه في خدمة أخرى، سنرشدك إليها."),
    ]

def en_unlock():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "Dodge / Jeep / Chrysler PCM Unlock Service",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": str(UNLOCK_PRICE_MAILIN), "priceCurrency": "USD",
                         "description": "Mail-in bench unlock for Continental GPEC2, GPEC2A, GPEC3 and GPEC4 PCMs — opens the PCM for HP Tuners. File unlock from a full backup also available."}})
    apps = "".join(f'<tr><td>{m}</td><td>{e}</td></tr>' for m, e in UNLOCK_APPS)
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Mail-In &amp; File Service · Dodge / Jeep / Chrysler</span>
<h1>Dodge, Jeep &amp; Chrysler PCM Unlock Service</h1>
<p><strong>Your 2015+ Mopar PCM is locked. We unlock it — you tune it.</strong> Since 2015, Dodge, Chrysler, Jeep and Ram ship with a factory-locked PCM: HP Tuners connects, reads — and refuses to write. Our bench unlock removes that lock from <strong>your own PCM</strong>, permanently, without changing your stock calibration by a single byte.</p>
<div class="hero-actions"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — mail-in unlock">Unlock My PCM — ${UNLOCK_PRICE_MAILIN}</button><button class="btn btn-ghost js-request" type="button" data-service="{UNLOCK_SVC} — free label check">Check My PCM — Free Label Check</button></div>
</div></section>
<section style="padding-top:34px"><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/gpec2a-hero.webp" alt="Continental GPEC2A PCM — the locked engine computer this service unlocks" loading="lazy"><p style="margin-top:10px;font-size:.9rem;color:var(--muted)">The unit itself: a Continental <strong>GPEC2A</strong> PCM — the locked controller under the hood of these cars, and the one this service opens. Families covered: <strong>GPEC2 · GPEC2A · GPEC3 · GPEC4</strong>.</p></div>
<div><h2>What an unlock is — and what it isn't</h2>
<p>An unlock is not a tune. It adds no power and changes nothing about how your car runs. What it does is remove the factory write-protection on the Continental GPEC controller so <strong>HP Tuners</strong> can finally read and write it like an older PCM.</p>
<p style="margin-top:12px">Think of it as the door, not the room: your tuner still builds the calibration, licenses the vehicle (HP Tuners credits are separate) and writes the file. We open the door — properly, on the bench, with your original file backed up first.</p>
<ul class="check-list" style="margin-top:16px">
<li>One-time bench unlock — done once, good for the life of the module</li>
<li>Your stock calibration stays 100% untouched — the car drives exactly as before</li>
<li>Mail-in turnaround: <strong>1 day from receipt of your PCM</strong></li>
<li>File unlock turnaround: <strong>within 3–4 hours</strong>, often faster</li>
</ul></div>
</div></div></section>
<section style="padding-top:6px"><div class="wrap">
<div class="section-head"><span class="eyebrow">Covered Models</span><h2>The cars this unlock is for</h2>
<p>If your car is one of these, its PCM is a locked Continental GPEC — and this is the service that opens it. Full coverage list with engines in the table further down.</p></div>
<div class="grid grid-4 gallery-grid">
<figure><img src="/assets/img/car-challenger.webp" alt="Dodge Challenger — covered by the PCM unlock service" loading="lazy"><figcaption>Dodge Challenger · 2015+</figcaption></figure>
<figure><img src="/assets/img/car-charger.webp" alt="Dodge Charger SRT — covered by the PCM unlock service" loading="lazy"><figcaption>Dodge Charger · 2015+</figcaption></figure>
<figure><img src="/assets/img/car-wrangler.webp" alt="Jeep Wrangler JL — covered by the PCM unlock service" loading="lazy"><figcaption>Jeep Wrangler JL · 2018+</figcaption></figure>
<figure><img src="/assets/img/car-grandcherokee.webp" alt="Jeep Grand Cherokee WK2 — covered by the PCM unlock service" loading="lazy"><figcaption>Jeep Grand Cherokee · 2015+</figcaption></figure>
</div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">Two Ways In</span><h2>Option A — mail us the PCM · Option B — send the file</h2></div>
<div class="grid grid-2">
<article class="card"><span class="tag">Option A · Mail-In</span><h3>Bench Unlock of Your PCM</h3>
<div class="price">${UNLOCK_PRICE_MAILIN}</div>
<ul><li>Ship the PCM only — we unlock it on the bench and ship it back</li><li>Unlocked and on its way back <strong>1 day from receipt</strong></li><li>Unlock verified on the bench before return shipping</li><li>Return shipping charged by zone (see pricing)</li></ul>
<div class="card-foot"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — Option A mail-in unlock">Start Option A</button></div></article>
<article class="card"><span class="tag">Option B · File Service</span><h3>Unlock From Your Full Backup</h3>
<div class="price">${UNLOCK_PRICE_FILE}</div>
<ul><li>You read the PCM with your own bench tool — nothing ships, no downtime</li><li><strong>Full backup required:</strong> the complete PCM read (flash + EEPROM), exactly as your tool produced it — a partial or OBD-only read cannot be unlocked</li><li>Unlocked file returned by email <strong>within 3–4 hours</strong>, often faster</li><li>The upload route is revealed after payment, like every file service here</li></ul>
<div class="card-foot"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — Option B file unlock (full backup)">Start Option B</button></div></article>
</div>
{hex_panel("en", "unlock")}
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">Coverage</span><h2>Supported vehicles &amp; PCMs</h2>
<p>Support is decided by the <strong>controller on the label, not the badge on the grille</strong>. Send us a clear photo of your PCM label before ordering and we confirm your exact unit — free.</p></div>
<div class="callout"><p><strong>PCM families covered:</strong> Continental <strong>GPEC2 · GPEC2A · GPEC3 · GPEC4</strong></p></div>
<div class="table-scroll" style="margin-top:22px"><table><thead><tr><th>Application (2015+)</th><th>Engines</th></tr></thead><tbody>{apps}</tbody></table></div>
<div class="callout warn" style="margin-top:22px"><p><strong>GPEC5 is NOT supported.</strong> Some Wrangler / Gladiator 3.6 trucks built from August 2021 (and most 2022+) carry a <strong>GPEC5</strong> PCM instead of a GPEC2A. The two look similar and the year won't tell you — the label will. If your unit is a GPEC5, this service cannot unlock it; send the photo first and we tell you before you pay or ship anything.</p></div>
<p style="margin-top:16px"><strong>Not covered:</strong> Dodge Viper, 3.0 EcoDiesel (different controller), 3.0 Hurricane I6. Not sure? Ask — the label check is free.</p>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>How it works</h2></div>
{steps_html([("Check", "Send a photo of your PCM label + year, model and engine through the request form. We confirm the controller family and the price. No surprises after you've pulled the module."),
             ("Order", "Pay online by PayPal. Your shipping instructions and our mailing address are sent to you after payment (never published). File-route customers get the upload route instead."),
             ("Ship the PCM only", "Battery disconnected, connectors released properly, module in an anti-static bag with real padding. No brackets, no harnesses, no keys. Broken connector locking tabs? Send a photo first."),
             ("We unlock it", "Bench unlock on your original module (Option A) or on your full backup (Option B) — stock file preserved, unlock verified before it leaves."),
             ("It comes back ready to tune", "Refit it, connect your MPVI, and HP Tuners can read and write. On 2018+ vehicles you also need the security-gateway side handled — see the SGW section below.")])}
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">2018+ Owners — Read This</span><h2>The Security Gateway Module (SGW): the second lock</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>Two locks, two different jobs</h3>
<p>From 2018, FCA vehicles add a <strong>Security Gateway Module</strong> between the OBD port and the car's networks. It is a firewall: diagnostics and flashing through the OBD port are blocked unless the tool is authorized. It is a <strong>separate lock from the PCM's write-protection</strong> — unlocking the PCM does not touch the gateway, and bypassing the gateway does not unlock the PCM. Most 2018+ owners need both handled.</p></div>
<div class="note-box"><h3>How you flash &amp; diagnose after the unlock</h3>
<ul class="check-list">
<li><strong>HP Tuners Smart Access Cable</strong> — connects behind the gateway so your MPVI talks to the car directly; the standard route for flashing</li>
<li><strong>FCA 12+8 bypass cable</strong> — the universal-cable equivalent, used with many tools</li>
<li><strong>AutoAuth</strong> — FCA's own authorization service: with a registered scan tool and an AutoAuth subscription, diagnostics work through the gateway without a bypass cable</li>
</ul>
<p style="margin-top:10px">The gateway hardware and subscriptions are yours to arrange — they stay with the car. Our job is the PCM itself.</p></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>What's included</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>Included</h3><ul class="check-list">
<li>Bench unlock of <strong>your own</strong> PCM (GPEC2 / GPEC2A / GPEC3 / GPEC4), or unlock of your full-backup file</li>
<li>Unlock verified on the bench before return</li>
<li><strong>No unlock, no charge</strong> — if your PCM cannot be unlocked, you pay nothing for the unlock</li>
<li>Your stock calibration untouched — nothing to “put back”</li>
<li>Photo confirmation of your module before and after the work</li>
<li>Worldwide mail-in — return shipping per the zone table</li></ul></div>
<div class="note-box"><h3>Not included</h3><ul class="check-list x-list">
<li>A tune / calibration file (a separate service — or the bundle below)</li>
<li>HP Tuners credits or MPVI interface</li>
<li>Smart Access / bypass cable or AutoAuth subscription</li>
<li>Shipping</li></ul></div>
</div>
<div class="callout" style="margin-top:26px"><p><strong>Unlock + Stage 1 bundle — ${UNLOCK_PRICE_BUNDLE}.</strong> The unlock (${UNLOCK_PRICE_MAILIN}) and a Stage 1 petrol file ($79) bought separately come to $228. Order them together and the pair is <strong>${UNLOCK_PRICE_BUNDLE} — you save $29</strong>: we unlock your PCM and write the Stage 1 file here, so it comes back unlocked <em>and</em> tuned. Mention “bundle” in your request.</p></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>Options &amp; prices</h2></div>
<div class="table-scroll"><table><thead><tr><th>Service</th><th>Price</th></tr></thead><tbody>
<tr><td><strong>Mail-in PCM unlock</strong> — send your PCM, get it back unlocked (1 day from receipt)</td><td class="price-cell">${UNLOCK_PRICE_MAILIN}</td></tr>
<tr><td><strong>GPEC file unlock</strong> — upload your full backup, get the unlocked file back (3–4 hours)</td><td class="price-cell">${UNLOCK_PRICE_FILE}</td></tr>
<tr><td><strong>Spare-PCM package</strong> — we clone your original onto a donor PCM and unlock the spare; your original stays untouched in the car</td><td class="price-cell">${UNLOCK_PRICE_SPARE} + your donor PCM</td></tr>
<tr><td><strong>Unlock + Stage 1 bundle</strong> — unlock plus a hand-written Stage 1 petrol file (separately $228)</td><td class="price-cell">${UNLOCK_PRICE_BUNDLE}</td></tr>
</tbody></table></div>
<p style="margin-top:16px">For comparison: HP Tuners' own send-in upgrade is $249.99, and a new unlocked replacement PCM runs $900–$1,350. Unlocking the PCM you already own is the same job for a fraction of it.</p>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>PCM unlock — questions</h2></div>
<div style="max-width:860px">{faq_html(_unlock_faq_en())}</div>
</div></section>
{cta_band("en", "Every tuned 2015+ Mopar starts with this job", "Send us the label photo — we'll tell you exactly what you have, what it costs, and how fast it comes back.", "Start My Unlock", UNLOCK_SVC)}
<p class="wrap" style="padding-bottom:56px;font-size:.9rem">Unlocking and tuning are for off-road / motorsport use where regulations require. You are responsible for the rules in your country.</p>
"""
    return page("en", "dodge-jeep-pcm-unlock", "Dodge & Jeep PCM Unlock Service — GPEC2 / GPEC2A / GPEC3 / GPEC4 Mail-In Unlock for HP Tuners | Advance Checkup",
                "Locked 2015+ Dodge, Charger, Challenger, Jeep Grand Cherokee, Wrangler or Ram PCM? Mail-in bench unlock for GPEC2, GPEC2A, GPEC3 & GPEC4 — your own PCM unlocked for HP Tuners, stock calibration untouched. Worldwide mail-in, from $149.",
                body, svc)

def ar_unlock():
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": "خدمة فتح قفل كمبيوتر دودج وجيب وكريسلر",
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": str(UNLOCK_PRICE_MAILIN), "priceCurrency": "USD",
                         "description": "فتح قفل على البنش لكمبيوترات Continental GPEC2 وGPEC2A وGPEC3 وGPEC4 — يفتح الكمبيوتر لـHP Tuners. فتح من ملف متاح بنسخة احتياطية كاملة."}})
    apps = "".join(f'<tr><td>{m}</td><td>{e}</td></tr>' for m, e in UNLOCK_APPS_AR)
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">خدمة بالبريد والملفات · دودج / جيب / كريسلر</span>
<h1>خدمة فتح قفل كمبيوتر (PCM) دودج وجيب وكريسلر</h1>
<p><strong>كمبيوتر سيارتك الموبار موديل 2015 فأحدث مقفل من المصنع. نحن نفتحه — وأنت تعدّله.</strong> منذ 2015، تخرج سيارات دودج وكريسلر وجيب ورام بكمبيوتر محرك (PCM) مقفل من المصنع: HP Tuners يتصل ويقرأ — ويرفض الكتابة. خدمتنا تفتح هذا القفل من <strong>كمبيوترك الأصلي نفسه</strong> على البنش، بشكل دائم، وبدون تغيير حرف واحد من ملفه الأصلي.</p>
<div class="hero-actions"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — mail-in unlock">افتح كمبيوتري — ${UNLOCK_PRICE_MAILIN}</button><button class="btn btn-ghost js-request" type="button" data-service="{UNLOCK_SVC} — free label check">افحص كمبيوتري مجانًا بصورة الملصق</button></div>
</div></section>
<section style="padding-top:34px"><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/gpec2a-hero.webp" alt="كمبيوتر Continental GPEC2A — كمبيوتر المحرك المقفل اللي تفتحه هذي الخدمة" loading="lazy"><p style="margin-top:10px;font-size:.9rem;color:var(--muted)">الوحدة نفسها: كمبيوتر <strong>Continental GPEC2A</strong> — الكمبيوتر المقفل تحت غطاء هذي السيارات، وهو اللي تفتحه هذي الخدمة. العائلات المشمولة: <strong>GPEC2 · GPEC2A · GPEC3 · GPEC4</strong>.</p></div>
<div><h2>ما هو فتح القفل — وما هو ليس كذلك</h2>
<p>فتح القفل ليس تعديلًا (Tune). لا يضيف قوة ولا يغيّر أي شيء في أداء السيارة. كل ما يفعله هو إزالة حماية الكتابة من كمبيوتر Continental GPEC حتى يستطيع <strong>HP Tuners</strong> أخيرًا القراءة والكتابة عليه كما في الكمبيوترات الأقدم.</p>
<p style="margin-top:12px">اعتبره الباب، لا الغرفة: معدّلك هو من يبني ملف التعديل ويرخّص السيارة (نقاط HP Tuners تُباع منفصلة) ويكتب الملف. نحن نفتح الباب — بشكل صحيح، على البنش، وبعد أخذ نسخة احتياطية من ملفك الأصلي.</p>
<ul class="check-list" style="margin-top:16px">
<li>فتح بنش لمرة واحدة — يُعمل مرة ويدوم مع الكمبيوتر</li>
<li>ملفك الأصلي يبقى كما هو 100% — السيارة تشتغل وتسير تمامًا كما كانت</li>
<li>زمن تنفيذ البريد: <strong>يوم واحد من استلام كمبيوترك</strong></li>
<li>زمن تنفيذ فتح الملف: <strong>خلال 3–4 ساعات</strong>، وغالبًا أسرع</li>
</ul></div>
</div></div></section>
<section style="padding-top:6px"><div class="wrap">
<div class="section-head"><span class="eyebrow">الموديلات المشمولة</span><h2>السيارات اللي تشملها خدمة الفتح</h2>
<p>إذا سيارتك وحدة من هذيل، فكمبيوترها هو كمبيوتر Continental GPEC المقفل — وهذي هي الخدمة اللي تفتحه. قائمة التغطية الكاملة مع المحركات في الجدول تحت.</p></div>
<div class="grid grid-4 gallery-grid">
<figure><img src="/assets/img/car-challenger.webp" alt="دودج تشالنجر — تشمله خدمة فتح الكمبيوتر" loading="lazy"><figcaption>دودج تشالنجر · 2015+</figcaption></figure>
<figure><img src="/assets/img/car-charger.webp" alt="دودج تشارجر SRT — تشمله خدمة فتح الكمبيوتر" loading="lazy"><figcaption>دودج تشارجر · 2015+</figcaption></figure>
<figure><img src="/assets/img/car-wrangler.webp" alt="جيب رانجلر JL — تشمله خدمة فتح الكمبيوتر" loading="lazy"><figcaption>جيب رانجلر JL · ‏2018+</figcaption></figure>
<figure><img src="/assets/img/car-grandcherokee.webp" alt="جيب جراند شيروكي WK2 — تشمله خدمة فتح الكمبيوتر" loading="lazy"><figcaption>جيب جراند شيروكي · 2015+</figcaption></figure>
</div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">طريقتان</span><h2>الخيار أ — أرسل الكمبيوتر بالبريد · الخيار ب — أرسل الملف</h2></div>
<div class="grid grid-2">
<article class="card"><span class="tag">الخيار أ · بالبريد</span><h3>فتح كمبيوترك على البنش</h3>
<div class="price">${UNLOCK_PRICE_MAILIN}</div>
<ul><li>اشحن الكمبيوتر فقط — نفتحه على البنش ونشحنه راجعًا</li><li>يُفتح ويُشحن راجعًا <strong>خلال يوم واحد من الاستلام</strong></li><li>التحقق من الفتح على البنش قبل شحن الرجوع</li><li>شحن الرجوع يُحتسب حسب المنطقة (شاهد الأسعار)</li></ul>
<div class="card-foot"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — Option A mail-in unlock">ابدأ الخيار أ</button></div></article>
<article class="card"><span class="tag">الخيار ب · خدمة ملفات</span><h3>الفتح من نسختك الاحتياطية الكاملة</h3>
<div class="price">${UNLOCK_PRICE_FILE}</div>
<ul><li>تقرأ الكمبيوتر بجهاز البنش عندك — بدون شحن وبدون توقف</li><li><strong>نسخة احتياطية كاملة مطلوبة:</strong> قراءة الكمبيوتر كاملة (فلاش + EEPROM) كما أنتجها جهازك بالضبط — القراءة الجزئية أو قراءة OBD فقط لا يمكن فتحها</li><li>يرجع الملف المفتوح بالإيميل <strong>خلال 3–4 ساعات</strong>، وغالبًا أسرع</li><li>طريقة الرفع تُكشف بعد الدفع، مثل كل خدمات الملفات هنا</li></ul>
<div class="card-foot"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — Option B file unlock (full backup)">ابدأ الخيار ب</button></div></article>
</div>
{hex_panel("ar", "unlock")}
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">التغطية</span><h2>السيارات والكمبيوترات المدعومة</h2>
<p>الدعم يتحدد بـ<strong>الكمبيوتر المكتوب على الملصق، لا بالشعار على الشبك</strong>. أرسل لنا صورة واضحة لملصق الكمبيوتر قبل الطلب ونؤكد لك وحدتك بالضبط — مجانًا.</p></div>
<div class="callout"><p><strong>عائلات الكمبيوتر المشمولة:</strong> Continental ‏<strong>GPEC2 · GPEC2A · GPEC3 · GPEC4</strong></p></div>
<div class="table-scroll" style="margin-top:22px"><table><thead><tr><th>التطبيق (2015 فأحدث)</th><th>المحركات</th></tr></thead><tbody>{apps}</tbody></table></div>
<div class="callout warn" style="margin-top:22px"><p><strong>GPEC5 غير مدعوم.</strong> بعض سيارات رانجلر/جلاديتور 3.6 المصنوعة من أغسطس 2021 (وأغلب موديلات 2022 فأحدث) تحمل كمبيوتر <strong>GPEC5</strong> بدل GPEC2A. الاثنان متشابهان وسنة الصنع لن تخبرك — الملصق يخبرك. إن كانت وحدتك GPEC5 فهذه الخدمة لا تستطيع فتحها؛ أرسل الصورة أولًا وسنخبرك قبل أن تدفع أو تشحن أي شيء.</p></div>
<p style="margin-top:16px"><strong>غير مشمول:</strong> دودج فايبر، 3.0 إيكو ديزل (كمبيوتر مختلف)، 3.0 هوريكان I6. غير متأكد؟ اسأل — فحص الملصق مجاني.</p>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>كيف تتم الخدمة</h2></div>
{steps_html([("الفحص", "أرسل صورة ملصق الكمبيوتر + سنة الصنع والموديل والمحرك عبر نموذج الطلب. نؤكد عائلة الكمبيوتر والسعر. لا مفاجآت بعد فك الكمبيوتر."),
             ("الطلب", "ادفع إلكترونيًا عبر PayPal. تعليمات الشحن وعنواننا البريدي تصلك بعد الدفع (لا تُنشر أبدًا). وعملاء طريق الملف تصلكم طريقة الرفع بدلًا من ذلك."),
             ("اشحن الكمبيوتر فقط", "البطارية مفصولة، الفيش تُفك بطريقتها الصحيحة، والكمبيوتر في كيس مضاد للكهرباء الساكنة مع تغليف واقٍ جيد. بدون قواعد تثبيت ولا ضفائر ولا مفاتيح. ألسنة قفل الفيش مكسورة؟ أرسل صورة أولًا."),
             ("نفتح القفل", "فتح بنش لكمبيوترك الأصلي (الخيار أ) أو لنسختك الكاملة (الخيار ب) — مع الحفاظ على ملفك الأصلي، والتحقق من الفتح قبل الشحن."),
             ("يرجع جاهزًا للتعديل", "ركّبه، وصّل جهاز MPVI، وHP Tuners سيقرأ ويكتب. في سيارات 2018 فأحدث تحتاج أيضًا معالجة جانب بوابة الأمان — راجع قسم البوابة تحت.")])}
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">ملاك 2018+ — اقرأ هذا</span><h2>وحدة بوابة الأمان (SGW): القفل الثاني</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>قفلان، شغلان مختلفان</h3>
<p>من 2018، تضيف سيارات FCA <strong>وحدة بوابة أمان</strong> بين منفذ OBD وشبكات السيارة. هي جدار حماية: التشخيص والكتابة عبر منفذ OBD محظوران ما لم يكن الجهاز مصرّحًا له. وهي <strong>قفل منفصل عن حماية كتابة الكمبيوتر</strong> — فتح الكمبيوتر لا يمس البوابة، وتجاوز البوابة لا يفتح الكمبيوتر. أغلب ملاك 2018+ يحتاجون معالجة الاثنين.</p></div>
<div class="note-box"><h3>كيف تكتب وتشخّص بعد الفتح</h3>
<ul class="check-list">
<li><strong>كيبل HP Tuners Smart Access</strong> — يتصل خلف البوابة فيتحدث جهاز MPVI مع السيارة مباشرة؛ الطريق القياسي للكتابة</li>
<li><strong>كيبل تجاوز FCA 12+8</strong> — المكافئ العام للكيبلات، يعمل مع أجهزة كثيرة</li>
<li><strong>AutoAuth</strong> — خدمة تصريح FCA نفسها: بجهاز فحص مسجّل واشتراك AutoAuth يعمل التشخيص عبر البوابة بدون كيبل تجاوز</li>
</ul>
<p style="margin-top:10px">معدات البوابة واشتراكاتها ترتيبها عليك — تبقى مع السيارة. شغلنا هو الكمبيوتر نفسه.</p></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>ماذا تشمل الخدمة</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>مشمول</h3><ul class="check-list">
<li>فتح بنش لـ<strong>كمبيوترك الأصلي</strong> (GPEC2 / GPEC2A / GPEC3 / GPEC4)، أو فتح ملف نسختك الكاملة</li>
<li>التحقق من الفتح على البنش قبل الرجوع</li>
<li><strong>لا فتح، لا رسوم</strong> — إن تعذّر فتح كمبيوترك، لا تدفع شيئًا مقابل الفتح</li>
<li>ملفك الأصلي بدون أي تغيير — لا شيء تحتاج «إرجاعه»</li>
<li>تأكيد بالصور لكمبيوترك قبل العمل وبعده</li>
<li>خدمة بالبريد لجميع دول العالم — شحن الرجوع حسب جدول المناطق</li></ul></div>
<div class="note-box"><h3>غير مشمول</h3><ul class="check-list x-list">
<li>ملف تعديل (Tune) — خدمة منفصلة، أو الباقة تحت</li>
<li>نقاط أو جهاز HP Tuners MPVI</li>
<li>كيبل Smart Access / التجاوز أو اشتراك AutoAuth</li>
<li>الشحن</li></ul></div>
</div>
<div class="callout" style="margin-top:26px"><p><strong>باقة الفتح + Stage 1 — بسعر ${UNLOCK_PRICE_BUNDLE}.</strong> الفتح (${UNLOCK_PRICE_MAILIN}) وملف Stage 1 بنزين ($79) منفصلين مجموعهما $228. اطلبهما معًا والزوج بسعر <strong>${UNLOCK_PRICE_BUNDLE} — توفر $29</strong>: نفتح كمبيوترك ونكتب ملف Stage 1 عندنا، فيرجع مفتوحًا <em>ومعدّلًا</em>. اذكر «الباقة» في طلبك.</p></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>الخيارات والأسعار</h2></div>
<div class="table-scroll"><table><thead><tr><th>الخدمة</th><th>السعر</th></tr></thead><tbody>
<tr><td><strong>فتح الكمبيوتر بالبريد</strong> — أرسل كمبيوترك ويرجع مفتوحًا (يوم واحد من الاستلام)</td><td class="price-cell">${UNLOCK_PRICE_MAILIN}</td></tr>
<tr><td><strong>فتح ملف GPEC</strong> — ارفع نسختك الاحتياطية الكاملة ويرجع لك الملف مفتوحًا (3–4 ساعات)</td><td class="price-cell">${UNLOCK_PRICE_FILE}</td></tr>
<tr><td><strong>باقة الكمبيوتر الاحتياطي</strong> — نستنسخ كمبيوترك الأصلي على كمبيوتر بديل ونفتح الاحتياطي؛ أصليّك يبقى في السيارة بدون أن يُمس</td><td class="price-cell">${UNLOCK_PRICE_SPARE} + كمبيوتر بديل من طرفك</td></tr>
<tr><td><strong>باقة الفتح + Stage 1</strong> — الفتح مع ملف Stage 1 بنزين مكتوب يدويًا (منفصلين $228)</td><td class="price-cell">${UNLOCK_PRICE_BUNDLE}</td></tr>
</tbody></table></div>
<p style="margin-top:16px">للمقارنة: خدمة الفتح الرسمية من HP Tuners نفسها 249.99 دولارًا، والكمبيوتر الجديد المفتوح الجاهز يتراوح بين 900 و1,350 دولارًا. فتح الكمبيوتر الذي تملكه أصلًا هو نفس الشغل بجزء بسيط من التكلفة.</p>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>أسئلة فتح القفل</h2></div>
<div style="max-width:860px">{faq_html(_unlock_faq_ar())}</div>
</div></section>
{cta_band("ar", "كل سيارة موبار 2015+ معدّلة بدأت من هذا الشغل", "أرسل لنا صورة الملصق — وسنخبرك بالضبط ما هو كمبيوترك، وكم يكلف، ومتى يرجع لك.", "ابدأ فتح كمبيوتري", UNLOCK_SVC)}
<p class="wrap" style="padding-bottom:56px;font-size:.9rem">الفتح والتعديل لأغراض الطرق الوعرة / رياضة السيارات حيث تشترط الأنظمة ذلك. أنت مسؤول عن قواعد بلدك.</p>
"""
    return page("ar", "dodge-jeep-pcm-unlock", "خدمة فتح كمبيوتر دودج وجيب — فتح قفل PCM ‏GPEC2 / GPEC2A / GPEC3 / GPEC4 بالبريد لـHP Tuners | Advance Checkup",
                "كمبيوتر سيارتك دودج أو تشارجر أو تشالنجر أو جيب جراند شيروكي أو رانجلر أو رام موديل 2015 فأحدث مقفل من المصنع؟ خدمة فتح قفل الكمبيوتر على البنش لعائلات GPEC2 وGPEC2A وGPEC3 وGPEC4 — كمبيوترك الأصلي نفسه يُفتح ويرجع جاهزًا لـHP Tuners، بدون لمس ملفه الأصلي. خدمة بالبريد لجميع دول العالم، ابتداءً من 149 دولارًا.",
                body, svc)

# ---------------- Our Work ----------------
WORK_VIDEOS = [
    ("work-tpms.webp", "TPMS programming — sensors relearned on the car", "برمجة حساسات الإطارات TPMS على السيارة", "https://www.instagram.com/p/DhcqM-zDoav/"),
    ("key-programming.webp", "Key programming — new keys &amp; all-keys-lost", "برمجة المفاتيح — مفاتيح جديدة وفقدان كل المفاتيح", "https://www.instagram.com/p/DhU79e5D-Yr/"),
    ("ecu-board.webp", "ECU programming — cloning work on the bench", "برمجة كمبيوترات ECU — شغل الاستنساخ على الطاولة", "https://www.instagram.com/p/Dhh0FW6DpnU/"),
    ("car-dashboard.webp", "Full system check — what a proper check covers", "فحص شامل — وش يشمله الفحص الصح", "https://www.instagram.com/p/DhnA8QyE55G/"),
]

def _video_cards(lang):
    out = []
    for img, ten, tar, url in WORK_VIDEOS:
        t = tar if lang == "ar" else ten
        watch = "شاهد على إنستغرام" if lang == "ar" else "Watch on Instagram"
        out.append(f'<a class="video-card" href="{url}" target="_blank" rel="noopener"><span class="vc-media"><img src="/assets/img/{img}" alt="{t}" loading="lazy"><span class="vc-play">{icon("play")}</span></span><span class="vc-t">{t}</span><span class="vc-s">{watch}</span></a>')
    return "".join(out)

def _trust_grid(lang):
    ar = lang == "ar"
    items = [("shield", "12-month warranty" if not ar else "ضمان 12 شهرًا", "On our reset, cloning, programming and unlock work" if not ar else "على شغل التصفير والاستنساخ والبرمجة والفتح عندنا"),
             ("check", "Bench-tested before return" if not ar else "يُفحص على الطاولة قبل الرجوع", "Every module is verified on the bench before it ships back" if not ar else "كل كمبيوتر يُتحقق منه على الطاولة قبل ما يرجع"),
             ("truck", "Worldwide shipping" if not ar else "شحن لجميع دول العالم", "Mail-in from any country, tracked return by zone" if not ar else "بريد من أي بلد، ورجوع متتبَّع حسب المنطقة"),
             ("clock", "Fast turnaround" if not ar else "تنفيذ سريع", "SRS 24h · ECU 24–48h · file unlock 3–4h" if not ar else "SRS خلال 24 ساعة · ECU خلال 24–48 ساعة · فتح ملف 3–4 ساعات")]
    return '<div class="grid grid-4">' + "".join(
        f'<div class="trust-card">{icon(ic)}<h3>{h}</h3><p>{p}</p></div>' for ic, h, p in items) + "</div>"

def en_work():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Our Work</span>
<h1>The bench, the cars, the work itself</h1>
<p>Advance Checkup is a car-computer programming practice: the electronic heart of the modern car — engine ECUs, SRS airbag modules, immobilizer and key data — read, repaired, cloned, unlocked and programmed on a professional bench. Locally we go to the customer; worldwide, the modules come to us.</p>
<div class="hero-actions"><button class="btn js-request" type="button">Start an Order</button><a class="btn btn-ghost" href="/store/">Visit the Store</a></div>
</div></section>
<section style="padding-top:34px"><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/workshop.webp" alt="Professional automotive workshop — lifts, benches and diagnostics" loading="lazy"></div>
<div><h2>Who we are</h2>
<p>One specialist bench, run by the person who does your work. No call centre, no hand-offs: the photos on this page are our jobs, the modules on our bench, the cars in our workshop. Workshops and car owners send us the electronic jobs they cannot finish — the locked PCM, the SRS module with crash data no scanner can clear, the ECU that will not read.</p>
<p style="margin-top:12px">That same bench now serves customers in every country by mail and by file. You deal directly with the expert, in English or Arabic, from the first label photo to the tracked return.</p></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">What We Do</span><h2>What we repair &amp; modify</h2></div>
<div class="grid grid-2">
<article class="card"><div class="card-media"><img src="/assets/img/srs-bench.webp" alt="SRS airbag module connected on the bench" loading="lazy"></div><h3>{icon("srs")} SRS / Airbag Modules</h3>
<ul><li>Crash-data reset for <strong>every</strong> SRS module — all makes, on professional-grade bench equipment</li><li>Chip-level EEPROM/MCU work where the job demands it</li><li>Your own module back, plug &amp; play, 12-month warranty</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/srs-airbag-module-reset/">SRS Reset Service</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/ecu-board.webp" alt="ECU circuit board open on the bench during cloning" loading="lazy"></div><h3>{icon("ecu")} ECU Cloning &amp; Programming</h3>
<ul><li>Full data transfer to your donor ECU — immobilizer, VIN and coding carried over</li><li>No-read and burnt-unit recovery at chip level</li><li>Dodge / Jeep / Chrysler PCM unlock for HP Tuners</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ecu-cloning/">ECU Cloning Service</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/key-programming.webp" alt="Smart key fob during key programming work" loading="lazy"></div><h3>{icon("key")} Immobilizer &amp; Keys</h3>
<ul><li>Key programming and all-keys-lost recovery</li><li>Immo data work on the bench — module + key jobs</li><li>Immo-off / virgin file preparation for workshops</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/online-file-services/">File Services</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/diag-laptop.webp" alt="Diagnostic tablet in use on a vehicle" loading="lazy"></div><h3>{icon("search")} Diagnostics &amp; Programming</h3>
<ul><li>Dealer-level diagnostics and module programming</li><li>TPMS, calibrations and online programming &amp; updates</li><li>Hand-written tuning files for workshops and tuners</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/tuning-file-service/">Tuning File Service</a></div></article>
</div></div></section>
{equipment_section("en")}
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">From The Bench</span><h2>Real jobs, published as they happen</h2>
<p>Our best-performing posts and reels — the same work, on the cars it was done on. Follow <a href="{IG_URL}" target="_blank" rel="noopener">@advance_checkup</a> for the weekly bench work.</p></div>
<div class="grid grid-4 video-grid">{_video_cards("en")}</div>
<div class="grid grid-4 gallery-grid" style="margin-top:22px">
<figure><img src="/assets/img/work-tpms.webp" alt="TPMS sensor work on a vehicle" loading="lazy"><figcaption>TPMS — on the car</figcaption></figure>
<figure><img src="/assets/img/work-isuzu.webp" alt="Programming work on an Isuzu" loading="lazy"><figcaption>Programming — on site</figcaption></figure>
<figure><img src="/assets/img/bench-programming.webp" alt="Chip-level bench work close-up" loading="lazy"><figcaption>Chip-level bench work</figcaption></figure>
<figure><img src="/assets/img/shipping.webp" alt="A module being packed carefully for its return journey" loading="lazy"><figcaption>Packed &amp; tracked returns</figcaption></figure>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>Why customers send us their modules</h2></div>
{_trust_grid("en")}
</div></section>
{cta_band("en", "Put our bench to work", "Send your module details — we confirm support and price before anything is paid or shipped.", "Start an Order")}
"""
    return page("en", "our-work", "Our Work — Bench Jobs, Equipment & Real Results | Advance Checkup",
                "See the real work: SRS resets, ECU cloning, PCM unlocks, key programming and diagnostics on a professional bench — with the equipment that does it.",
                body)

def ar_work():
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">شغلنا</span>
<h1>الطاولة، والسيارات، والشغل نفسه</h1>
<p>«أدفانس تشيك أب» ممارسة برمجة كمبيوترات سيارات: القلب الإلكتروني للسيارة الحديثة — كمبيوترات المحرك ECU، وكمبيوترات إيرباق SRS، وبيانات الإيموبلايزر والمفاتيح — تُقرأ وتُصلّح وتُستنسخ وتُفتح وتُبرمج على طاولة عمل احترافية. محليًا نروح للعميل؛ وعالميًا، الكمبيوترات تجينا.</p>
<div class="hero-actions"><button class="btn js-request" type="button">ابدأ طلبًا</button><a class="btn btn-ghost" href="/ar/store/">زوروا المتجر</a></div>
</div></section>
<section style="padding-top:34px"><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/workshop.webp" alt="ورشة سيارات احترافية — رافعات وطاولات وأجهزة فحص" loading="lazy"></div>
<div><h2>من نحن</h2>
<p>طاولة متخصصة وحدة، يديرها الشخص اللي يسوي شغلك نفسه. بدون مركز اتصال وبدون تسليم من يد ليد: الصور في هالصفحة شغلنا، والكمبيوترات على طاولتنا، والسيارات في ورشتنا. الورش وأصحاب السيارات يرسلون لنا الشغل الإلكتروني اللي ما يقدرون يخلصونه — كمبيوتر PCM مقفل، وكمبيوتر SRS فيه بيانات حادث ما يمسحها أي جهاز فحص، وكمبيوتر ما عاد يقرأ.</p>
<p style="margin-top:12px">نفس الطاولة تخدم اليوم عملاء كل بلد بالبريد وبالملفات. تتعامل مباشرة مع الخبير، بالعربية أو الإنجليزية، من أول صورة ملصق لين الإرجاع المتتبَّع.</p></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">وش نسوي</span><h2>وش نصلّح ونعدّل</h2></div>
<div class="grid grid-2">
<article class="card"><div class="card-media"><img src="/assets/img/srs-bench.webp" alt="كمبيوتر إيرباق موصّل على طاولة العمل" loading="lazy"></div><h3>{icon("srs")} كمبيوترات SRS / الإيرباق</h3>
<ul><li>تصفير بيانات الحوادث لـ<strong>كل</strong> كمبيوتر SRS — كل الشركات، على أجهزة طاولة احترافية</li><li>شغل شرائح EEPROM/MCU حيثما يتطلب الشغل</li><li>يرجع لك نفس كمبيوترك، يركّب ويشتغل مباشرة، ضمان 12 شهرًا</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/srs-airbag-module-reset/">خدمة تصفير SRS</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/ecu-board.webp" alt="لوحة كمبيوتر ECU مفتوحة على الطاولة أثناء الاستنساخ" loading="lazy"></div><h3>{icon("ecu")} استنساخ وبرمجة ECU</h3>
<ul><li>نقل البيانات كاملة إلى كمبيوترك البديل — الإيموبلايزر ورقم الشاصي والبرمجة تنتقل معها</li><li>استرجاع الوحدات اللي ما تقرأ أو المحترقة على مستوى الشريحة</li><li>فتح قفل PCM دودج / جيب / كريسلر لـHP Tuners</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/ecu-cloning/">خدمة استنساخ ECU</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/key-programming.webp" alt="مفتاح ذكي أثناء شغل برمجة المفاتيح" loading="lazy"></div><h3>{icon("key")} الإيموبلايزر والمفاتيح</h3>
<ul><li>برمجة مفاتيح واسترجاع حالات فقدان كل المفاتيح</li><li>شغل بيانات إيمو على الطاولة — كمبيوتر + مفتاح</li><li>تجهيز ملفات إلغاء إيمو / Virgin للورش</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/online-file-services/">خدمات الملفات</a></div></article>
<article class="card"><div class="card-media"><img src="/assets/img/diag-laptop.webp" alt="جهاز فحص يُستخدم على سيارة" loading="lazy"></div><h3>{icon("search")} الفحص والبرمجة</h3>
<ul><li>فحص وبرمجة كمبيوترات بمستوى الوكالات</li><li>TPMS ومعايرات وبرمجة وتحديثات أونلاين</li><li>ملفات تيون مكتوبة يدويًا للورش والتيونرز</li></ul>
<div class="card-foot"><a class="btn btn-ghost btn-sm" href="/ar/tuning-file-service/">خدمة ملفات التيون</a></div></article>
</div></div></section>
{equipment_section("ar")}
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">من الطاولة</span><h2>شغل حقيقي، يُنشر وقت حدوثه</h2>
<p>أفضل منشوراتنا وريلزنا أداءً — نفس الشغل، على السيارات اللي انعمل عليها. تابع <a href="{IG_URL}" target="_blank" rel="noopener">@advance_checkup</a> لشغل الطاولة الأسبوعي.</p></div>
<div class="grid grid-4 video-grid">{_video_cards("ar")}</div>
<div class="grid grid-4 gallery-grid" style="margin-top:22px">
<figure><img src="/assets/img/work-tpms.webp" alt="شغل حساسات TPMS على سيارة" loading="lazy"><figcaption>TPMS — على السيارة</figcaption></figure>
<figure><img src="/assets/img/work-isuzu.webp" alt="شغل برمجة على إيسوزو" loading="lazy"><figcaption>برمجة — في الموقع</figcaption></figure>
<figure><img src="/assets/img/bench-programming.webp" alt="شغل طاولة على مستوى الشريحة عن قرب" loading="lazy"><figcaption>شغل شرائح على الطاولة</figcaption></figure>
<figure><img src="/assets/img/shipping.webp" alt="كمبيوتر يُغلّف بعناية لرحلة رجوعه" loading="lazy"><figcaption>إرجاع مغلّف ومتتبَّع</figcaption></figure>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>ليش العملاء يرسلون لنا كمبيوتراتهم</h2></div>
{_trust_grid("ar")}
</div></section>
{cta_band("ar", "شغّل طاولتنا لصالحك", "أرسل بيانات كمبيوترك — نؤكد الدعم والسعر قبل ما يندفع أو ينشحن أي شيء.", "ابدأ طلبًا")}
"""
    return page("ar", "our-work", "شغلنا — شغل الطاولة والمعدات ونتائج حقيقية | أدفانس تشيك أب",
                "شاهد الشغل الحقيقي: تصفير SRS واستنساخ ECU وفتح أقفال PCM وبرمجة مفاتيح وفحص على طاولة احترافية — وبالمعدات اللي تسويه.",
                body)

# ---------------- Store ----------------
PARTS_CATS = [
    ("srs-module.webp", "SRS Airbag Control Modules", "كمبيوترات تحكم الإيرباق SRS",
     "Used modules, bench-tested and sold with their data state stated honestly — crash data present or cleared, your choice.",
     "كمبيوترات مستعملة، مفحوصة على الطاولة وتُباع وحالة بياناتها مذكورة بصراحة — بيانات الحادث موجودة أو مصفّرة، اختيارك.",
     "Part request — SRS airbag control module"),
    ("ecu-board.webp", "Engine ECUs — Donor Units", "كمبيوترات محرك ECU — وحدات بديلة",
     "Donor ECUs for cloning and replacement work, matched by part number and bench-verified before dispatch.",
     "كمبيوترات بديلة لشغل الاستنساخ والتبديل، تُطابَق برقم القطعة وتُفحص على الطاولة قبل الإرسال.",
     "Part request — Engine ECU (donor unit)"),
    ("key-programming.webp", "Keys &amp; Remotes", "المفاتيح والريموتات",
     "Replacement keys and remotes for the cars we program — supplied ready for programming, or programmed by us locally.",
     "مفاتيح وريموتات بديلة للسيارات اللي نبرمجها — تُورَّد جاهزة للبرمجة، أو نبرمجها لك محليًا.",
     "Part request — Key / remote"),
    ("car-dashboard.webp", "Clusters &amp; Small Modules", "العدادات والكمبيوترات الصغيرة",
     "Instrument clusters, TPMS modules and other small control units — ask with the part number from the label.",
     "عدادات وكمبيوترات TPMS وكمبيوترات تحكم صغيرة ثانية — اسأل برقم القطعة من الملصق.",
     "Part request — Cluster / small module"),
]

def _parts_cards(lang):
    if lang in I18N_FULL:
        return _xl_parts_cards(lang)
    out = []
    for img, ten, tar, den, dar, svc in PARTS_CATS:
        name = tar if lang == "ar" else ten
        desc = dar if lang == "ar" else den
        price = "يُسعّر برقم القطعة" if lang == "ar" else "Priced by part number"
        btn = "اطلب هذي القطعة" if lang == "ar" else "Order This Part"
        note = ("السعر الثابت + الشحن يُؤكَّدان قبل الدفع" if lang == "ar"
                else "Fixed price + shipping confirmed before payment")
        out.append(f'<article class="card part-card"><div class="card-media"><img src="/assets/img/{img}" alt="{name}" loading="lazy"></div>'
                   f'<h3>{name}</h3><p>{desc}</p><div class="price" style="font-size:1.15rem">{price}</div>'
                   f'<div class="card-foot"><button class="btn js-request" type="button" data-service="{svc}">{btn}</button>'
                   f'<p class="buy-note">{note}</p></div></article>')
    return "".join(out)

def en_store():
    cards1, nav1, head1 = _stock_first_page("en", "store")
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Store</span>
<h1>The Store — files, software &amp; parts</h1>
<p>Two kinds of products live here. <strong>Digital files</strong> are paid by PayPal and delivered by secure download link. <strong>Physical parts</strong> are ordered through the request form — send the part number, and we confirm the fixed price <em>and</em> the shipping quote before you pay anything. Services live on their own pages; this page is for products.</p>
<div class="hero-actions"><a class="btn btn-ghost" href="#files">Browse Files</a><a class="btn btn-ghost" href="#parts">Browse Parts</a></div>
</div></section>
<section id="files"><div class="wrap">
<div class="section-head"><span class="eyebrow">Digital · Instant Delivery</span><h2>Ready files &amp; software</h2>
<p>Original (stock) calibration files from the Toyota &amp; Lexus library. Files marked <strong>In Stock</strong> are verified, listed one by one by part number, and delivered instantly after PayPal payment. Coverage entries are matched to your exact part number before payment.</p></div>
<div class="grid grid-3">{cards1}</div>
{nav1}
<div class="section-head" style="margin-top:34px"><h2>Coverage — confirmed by part number</h2></div>
<div class="grid grid-3">{_product_cards("en")}</div>
<p style="margin-top:20px">Looking for a file that isn't listed? <button class="btn btn-ghost btn-sm js-request" type="button" data-service="File request — not listed on the store">Request it by part number</button> — coverage is wider than any single page.</p>
</div></section>
<section class="section-alt" id="how-buying"><div class="wrap">{_how_buying("en")}</div></section>
<section id="parts"><div class="wrap">
<div class="section-head"><span class="eyebrow">Physical · Shipped Worldwide</span><h2>Parts</h2>
<p>Real hardware from the same bench that does the programming. Parts are priced by part number — there is no honest shelf price for a used module — so the order path is the request form: send the part number (a label photo is best), we confirm availability, the fixed price and the shipping quote for your country, and only then do you pay, by PayPal.</p></div>
<div class="grid grid-2">{_parts_cards("en")}</div>
<div class="note-box" style="margin-top:24px"><h3>How parts shipping works</h3>
<ul class="check-list">
<li>Send the part number first — availability and condition are confirmed from stock, never guessed</li>
<li>Your quote is one fixed number: part + tracked shipping to your country</li>
<li>Payment by PayPal; the part ships after payment, packed like the modules we return every week</li>
<li>Electronic modules only — never airbags, inflators or pretensioners (dangerous goods, UN3268)</li>
</ul></div>
</div></section>
{cta_band("en", "Not sure which route fits?", "Tell us the vehicle and the part number — we point you at the file, the service or the part, with a fixed price.", "Ask Us")}
"""
    return page("en", "store", "Store — Calibration Files, Software & Parts | Advance Checkup",
                "Buy original calibration files by secure download, and order bench-tested parts — SRS modules, donor ECUs, keys and clusters — priced by part number, shipped worldwide.",
                body, head1 + CHECKOUT_SCRIPT)

def ar_store():
    cards1, nav1, head1 = _stock_first_page("ar", "store")
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">المتجر</span>
<h1>المتجر — ملفات وبرامج وقطع</h1>
<p>نوعان من المنتجات يعيشان هنا. <strong>الملفات الرقمية</strong> تُدفع بـPayPal وتُسلَّم برابط تنزيل آمن. و<strong>القطع المادية</strong> تُطلب عبر نموذج الطلب — أرسل رقم القطعة، ونؤكد السعر الثابت <em>وسعر الشحن</em> قبل ما تدفع أي شيء. الخدمات لها صفحاتها الخاصة؛ هالصفحة للمنتجات.</p>
<div class="hero-actions"><a class="btn btn-ghost" href="#files">تصفح الملفات</a><a class="btn btn-ghost" href="#parts">تصفح القطع</a></div>
</div></section>
<section id="files"><div class="wrap">
<div class="section-head"><span class="eyebrow">رقمي · تسليم فوري</span><h2>ملفات وبرامج جاهزة</h2>
<p>ملفات معايرة أصلية (Stock) من مكتبة تويوتا ولكزس. الملفات المعلَّمة <strong>متوفر</strong> متحقق منها ومذكورة وحدة وحدة برقم القطعة وتُسلَّم فورًا بعد الدفع بـPayPal. وإدخالات التغطية تُطابَق برقم قطعتك الدقيق قبل الدفع.</p></div>
<div class="grid grid-3">{cards1}</div>
{nav1}
<div class="section-head" style="margin-top:34px"><h2>التغطية — تُؤكَّد برقم القطعة</h2></div>
<div class="grid grid-3">{_product_cards("ar")}</div>
<p style="margin-top:20px">تدور ملف مو مذكور؟ <button class="btn btn-ghost btn-sm js-request" type="button" data-service="File request — not listed on the store">اطلبه برقم القطعة</button> — التغطية أوسع من أي صفحة وحدة.</p>
</div></section>
<section class="section-alt" id="how-buying"><div class="wrap">{_how_buying("ar")}</div></section>
<section id="parts"><div class="wrap">
<div class="section-head"><span class="eyebrow">مادي · شحن لجميع دول العالم</span><h2>القطع</h2>
<p>عتاد حقيقي من نفس الطاولة اللي تسوي البرمجة. القطع تُسعّر برقم القطعة — ما في سعر رف صادق لكمبيوتر مستعمل — فطريق الطلب هو نموذج الطلب: أرسل رقم القطعة (صورة الملصق أفضل شيء)، ونؤكد التوفر والسعر الثابت وسعر الشحن لبلدك، وبعدها بس تدفع، بـPayPal.</p></div>
<div class="grid grid-2">{_parts_cards("ar")}</div>
<div class="note-box" style="margin-top:24px"><h3>كيف يمشي شحن القطع</h3>
<ul class="check-list">
<li>أرسل رقم القطعة أولًا — التوفر والحالة يُؤكَّدان من المخزون، أبدًا مو تخمين</li>
<li>عرض سعرك رقم ثابت واحد: القطعة + شحن متتبَّع لبلدك</li>
<li>الدفع بـPayPal؛ والقطعة تُشحن بعد الدفع، مغلّفة مثل الكمبيوترات اللي نرجّعها كل أسبوع</li>
<li>كمبيوترات إلكترونية فقط — أبدًا لا إيرباقات ولا منفاخات ولا شدّادات (مواد خطرة، UN3268)</li>
</ul></div>
</div></section>
{cta_band("ar", "مو متأكد أي طريق يناسبك؟", "اذكر السيارة ورقم القطعة — نرشدك للملف أو الخدمة أو القطعة، بسعر ثابت.", "اسألنا")}
"""
    return page("ar", "store", "المتجر — ملفات معايرة وبرامج وقطع | أدفانس تشيك أب",
                "اشترِ ملفات معايرة أصلية بتنزيل آمن، واطلب قطعًا مفحوصة على الطاولة — كمبيوترات SRS ووحدات ECU بديلة ومفاتيح وعدادات — تُسعّر برقم القطعة وتُشحن للعالم.",
                body, head1 + CHECKOUT_SCRIPT)

def en_tutorials():
    if TUTORIAL_BUNDLES:
        catalog = (f'<div class="section-head"><span class="eyebrow">The Bundles</span><h2>Pick your bundle</h2>'
                   f'<p>Every bundle is a one-time purchase — pay once with PayPal, download it and keep it. No subscription, no recurring charges.</p></div>'
                   f'<div class="grid grid-3">{_tutorial_cards("en")}</div>')
    else:
        catalog = (f'<div class="note-box"><h3>The library is being prepared</h3>'
                   f'<p>The first recorded bundles are being put together now. When a bundle is ready it appears here as a normal store product — one fixed price, PayPal checkout, secure download. '
                   f'Want a specific topic covered, or a heads-up when the first bundle lands? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>')
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">Tutorials</span>
<h1>Programming tutorials — recorded video bundles</h1>
<p>Ready-recorded video tutorial sets from the bench: ECU programming, SRS airbag systems, and immobilizer &amp; key work — step by step, on real modules and real tools. Buy the bundle you need <strong>once</strong>: download it and it is yours to keep. No subscription, nothing renews.</p>
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">What You Get</span><h2>Built for the bench, not the classroom</h2></div>
<div class="grid grid-3">
<article class="card"><h3>The complete set</h3><p>Each bundle is the full recorded set for its topic — every video in the set, in order. Not a teaser, not a sample.</p></article>
<article class="card"><h3>Yours to keep</h3><p>One payment, then download the bundle and keep the files. Come back to them any time, at your own pace.</p></article>
<article class="card"><h3>Watch anywhere</h3><p>Standard video files that play on phone, tablet and computer — at the bench, in the workshop, or offline once downloaded.</p></article>
</div>
<div class="section-head" style="margin-top:38px"><span class="eyebrow">Topics</span><h2>What the library covers</h2></div>
<div class="grid grid-3">
<article class="card"><h3>ECU programming</h3><p>Reading, writing, cloning and recovering engine computers with professional bench tools.</p></article>
<article class="card"><h3>SRS airbag systems</h3><p>Crash-data reset and module work on the bench — from reading the dump to a verified clear.</p></article>
<article class="card"><h3>Immobilizer &amp; keys</h3><p>Immo data, key programming, and the module-side work behind them.</p></article>
</div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">How It Works</span><h2>Three steps, once</h2></div>
{steps_html([("Pick your bundle", "Choose the set that matches what you want to learn — its full contents are listed on the bundle's own page before you pay."),
             ("Pay once with PayPal", "One fixed price, by card or PayPal balance. There is no subscription and nothing renews."),
             ("Download & keep", "Your secure download link appears on screen and by email — valid 7 days, up to 3 downloads. The files stay yours to rewatch.")])}
</div></section>
<section><div class="wrap">
{catalog}
</div></section>
{cta_band("en", "Looking for a topic?", "Tell us what you want to learn — new bundles are added as sets are completed, and requests shape what comes next.", "Ask Us")}
"""
    return page("en", "tutorials", "Tutorials — ECU Programming, SRS & Immobilizer Video Bundles | Advance Checkup",
                "Recorded video tutorial bundles for ECU programming, SRS airbag reset and immobilizer work. One-time purchase by PayPal, secure download, yours to keep — no subscription.",
                body, CHECKOUT_SCRIPT)

def ar_tutorials():
    if TUTORIAL_BUNDLES:
        catalog = (f'<div class="section-head"><span class="eyebrow">الحزم</span><h2>اختر حزمتك</h2>'
                   f'<p>كل حزمة شراء مرة وحدة — ادفع مرة بـPayPal، نزّلها وتبقى عندك. بدون اشتراك، ولا شيء يتجدد.</p></div>'
                   f'<div class="grid grid-3">{_tutorial_cards("ar")}</div>')
    else:
        catalog = (f'<div class="note-box"><h3>المكتبة قيد التجهيز</h3>'
                   f'<p>أول الحزم المسجلة تُجهَّز الحين. لما تجهز أي حزمة بتظهر هنا كمنتج متجر عادي — سعر ثابت واحد، دفع بـPayPal، تنزيل آمن. '
                   f'تبي موضوع معين يتغطى، أو تنبيه لما تنزل أول حزمة؟ راسلنا على <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>')
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">تعليم</span>
<h1>شروحات البرمجة — حزم فيديو مسجلة</h1>
<p>حزم شروحات فيديو جاهزة ومسجلة من على الطاولة: برمجة كمبيوترات ECU، وأنظمة الإيرباق SRS، وشغل الإيموبلايزر والمفاتيح — خطوة بخطوة، على كمبيوترات حقيقية وبأدوات حقيقية. اشترِ الحزمة اللي تحتاجها <strong>مرة وحدة</strong>: نزّلها وتبقى عندك. بدون اشتراك، ولا شيء يتجدد.</p>
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">شنو تحصل</span><h2>مصنوعة للطاولة، مو للفصل</h2></div>
<div class="grid grid-3">
<article class="card"><h3>المجموعة كاملة</h3><p>كل حزمة هي المجموعة المسجلة كاملة لموضوعها — كل فيديوهات المجموعة، بالترتيب. مو مقطع تجريبي ولا عينة.</p></article>
<article class="card"><h3>تبقى عندك</h3><p>دفعة وحدة، وبعدها تنزّل الحزمة وتحتفظ بالملفات. ارجع لها أي وقت، وبراحتك.</p></article>
<article class="card"><h3>شاهدها بأي مكان</h3><p>ملفات فيديو قياسية تشتغل على الجوال والتابلت والكمبيوتر — على الطاولة، في الورشة، أو بدون نت بعد التنزيل.</p></article>
</div>
<div class="section-head" style="margin-top:38px"><span class="eyebrow">المواضيع</span><h2>شنو تغطي المكتبة</h2></div>
<div class="grid grid-3">
<article class="card"><h3>برمجة الكمبيوترات ECU</h3><p>قراءة وكتابة واستنساخ واسترجاع كمبيوترات المحرك بأدوات طاولة احترافية.</p></article>
<article class="card"><h3>أنظمة الإيرباق SRS</h3><p>تصفير بيانات الحوادث وشغل الكمبيوتر على الطاولة — من قراءة الذاكرة إلى تصفير متحقق منه.</p></article>
<article class="card"><h3>الإيموبلايزر والمفاتيح</h3><p>بيانات الإيمو وبرمجة المفاتيح والشغل اللي وراها من جهة الكمبيوتر.</p></article>
</div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">كيف تمشي</span><h2>ثلاث خطوات، مرة وحدة</h2></div>
{steps_html([("اختر حزمتك", "اختر المجموعة اللي تناسب اللي تبي تتعلمه — محتوياتها الكاملة مذكورة في صفحة الحزمة نفسها قبل ما تدفع."),
             ("ادفع مرة وحدة بـPayPal", "سعر ثابت واحد، ببطاقة أو رصيد PayPal. ما في اشتراك ولا شيء يتجدد."),
             ("نزّل واحتفظ فيها", "رابط تنزيلك الآمن يظهر على الشاشة ويوصلك بالإيميل — صالح ٧ أيام ولغاية 3 تنزيلات. والملفات تبقى عندك ترجع لها متى ما بغيت.")])}
</div></section>
<section><div class="wrap">
{catalog}
</div></section>
{cta_band("ar", "تدور موضوع معين؟", "قول لنا شنو تبي تتعلم — الحزم الجديدة تنضاف كل ما تجهز مجموعة، والطلبات تشكّل اللي يجي بعدها.", "اسألنا")}
"""
    return page("ar", "tutorials", "تعليم — حزم فيديو برمجة ECU وتصفير SRS والإيموبلايزر | أدفانس تشيك أب",
                "حزم شروحات فيديو مسجلة لبرمجة كمبيوترات ECU وتصفير SRS وشغل الإيموبلايزر. شراء مرة وحدة بـPayPal وتنزيل آمن يبقى عندك — بدون اشتراك.",
                body, CHECKOUT_SCRIPT)

# ---------------- Extra languages renderer (i18n_core) ----------------
CORE_IMG = {"srs": "srs-module.webp", "ecu": "ecu-board.webp", "files": "svc-files.webp",
            "tuning": "svc-tuning.webp", "toyota": "toyota-lc.webp", "work": "work-isuzu.webp",
            "bench": "bench-programming.webp", "key": "key-programming.webp", "diag": "diag-laptop.webp",
            "hero": "hero-car.webp", "engine": "engine-bay.webp", "shipping": "shipping.webp",
            "dashboard": "car-dashboard.webp", "workshop": "workshop.webp", "dyno": "svc-tuning.webp",
            "unlock": "engine-bay.webp", "flex": "flex-tool.webp", "kess3": "kess3-tool.webp"}

def core_page(lang, slug):
    d = I18N_CORE[lang]
    p = d["pages"][slug]
    ui = d["ui"]
    out = []
    if slug == "home":
        out.append(section_tiles(lang))
    out.append(f'<section class="page-hero"><div class="wrap"><span class="eyebrow">{p.get("eyebrow", "")}</span>'
           f'<h1>{p["h1"]}</h1><p>{p["intro"]}</p>'
           f'<div class="hero-actions"><button class="btn js-request" type="button">{ui["order"]}</button></div></div></section>')
    secs = p.get("sections", [])
    for i, s in enumerate(secs):
        cls = ' class="section-alt"' if i % 2 == 1 else ""
        inner = [f'<h2 style="margin-bottom:16px">{s["h"]}</h2>']
        for para in s.get("paras", []):
            inner.append(f"<p>{para}</p>")
        if s.get("bullets"):
            inner.append('<ul class="check-list">' + "".join(f"<li>{b}</li>" for b in s["bullets"]) + "</ul>")
        img = CORE_IMG.get(s.get("img", ""))
        if img:
            body_in = (f'<div class="split"><div><img class="rounded" src="/assets/img/{img}" alt="{s["h"]}" loading="lazy"></div>'
                       f'<div>{"".join(inner)}</div></div>')
        else:
            body_in = "".join(inner)
        out.append(f'<section{cls}><div class="wrap">{body_in}</div></section>')
    if p.get("steps"):
        out.append(f'<section><div class="wrap">{steps_html([tuple(x) for x in p["steps"]])}</div></section>')
    if p.get("table"):
        t = p["table"]
        head = "".join(f"<th>{h}</th>" for h in t["head"])
        rows = "".join("<tr>" + "".join(f'<td class="{"price-cell" if j == len(r) - 1 else ""}">{c}</td>' for j, c in enumerate(r)) + "</tr>" for r in t["rows"])
        out.append(f'<section><div class="wrap"><div class="table-scroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></div></section>')
    if p.get("faq"):
        out.append(f'<section><div class="wrap" style="max-width:860px">{faq_html([tuple(x) for x in p["faq"]])}</div></section>')
    if slug == "toyota-files":
        if lang in I18N_FULL:
            out.append(_xl_category_section(lang))
            out.append(f'<section class="section-alt"><div class="wrap"><div class="grid grid-3">{_product_cards(lang)}</div></div></section>')
            out.append(f'<section><div class="wrap">{_how_buying(lang)}</div></section>')
        else:
            out.append(f'<section class="section-alt"><div class="wrap"><div class="grid grid-3">{_product_cards("en")}</div></div></section>')
    if slug == "tuning-file-service":
        out.append(f'<section><div class="wrap">{dyno_svg("en")}</div></section>')
    if p.get("cta"):
        out.append(cta_band(lang, p["cta"][0], p["cta"][1]))
    return page(lang, slug, p["title"], p["desc"], "\n".join(out))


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
    g = GUIDE_CONTENT[slug].get(lang)
    if g is None:
        gx = GUIDES_XL[slug][lang]
        g = dict(gx)
        g["sections"] = [(h, html.replace("{L}", lang + "/")) for h, html in gx["sections"]]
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
<span class="eyebrow">{"Guide" if lang == "en" else ("دليل" if lang == "ar" else I18N_FULL[lang]["ui"]["guide_eyebrow"])}</span>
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
    # Stock categories — classified model pages (2027-01-01)
    for _cslug, _ckeys, _cen, _car in TOYOTA_CATEGORIES:
        _cprods = _cat_groups()[_cslug]
        if not _cprods:
            continue
        add(f"/{{L}}toyota-files/{_cslug}/",
            f"{_cen} — original files in stock ({len(_cprods)})",
            f"{_car} — ملفات أصلية متوفرة ({len(_cprods)})",
            f"{TYT[0]} · By Model", f"{TYT[1]} · حسب الموديل",
            f"buy download original stock calibration files {_cen.lower()} {_car} toyota lexus denso in stock category شراء تنزيل ملفات اصلية متوفر حسب الموديل قسم")
    # Store products
    for pid, m_en, m_ar, engine, ecu, part, ftype, price in TOYOTA_PRODUCTS:
        add("/{L}toyota-files/#shop",
            f"Calibration File: {part} — {m_en} {engine} ${price}" if part else f"Calibration File — {m_en} {engine} (Original Stock) ${price}",
            f"ملف معايرة: {part} — {m_ar} {engine} بسعر ${price}" if part else f"ملف معايرة — {m_ar} {engine} (أصلي) بسعر ${price}",
            f"{TYT[0]} · Store", f"{TYT[1]} · المتجر",
            f"buy download original stock calibration file {pid} {m_en.lower()} {m_ar} {engine.lower()} {part or ''} {(part or '').replace('-', '')} شراء تنزيل ملف اصلي معايرة رقم قطعة")
    # Stocked products (real inventory, own product pages)
    for p in STOCK_PRODUCTS:
        pn = p["partNumber"]
        add(f"/{{L}}toyota-files/{pn.lower()}/",
            f"Calibration File: {pn} — {p['brand']} {p['model']} ${p['price']:g}",
            f"ملف معايرة: {pn} — {p['brand']} {p['model']} بسعر ${p['price']:g}",
            f"{TYT[0]} · Store", f"{TYT[1]} · المتجر",
            f"buy download original stock calibration file {pn} {pn.replace('-', '')} {p['brand'].lower()} {p['model'].lower()} denso in stock شراء تنزيل ملف اصلي معايرة متوفر")
    add("/{L}dodge-jeep-pcm-unlock/", "Dodge / Jeep / Chrysler PCM Unlock — HP Tuners $149", "فتح قفل PCM دودج / جيب / كرايسلر — HP Tuners بسعر $149", "ECU Unlock", "فتح قفل PCM",
        "dodge jeep chrysler ram pcm ecu unlock gpec2 gpec2a gpec3 gpec4 hp tuners locked فتح قفل كمبيوتر دودج جيب")
    add("/{L}dodge-jeep-pcm-unlock/", "Unlock + Stage 1 Bundle $199", "باقة الفتح + Stage 1 بسعر $199", "ECU Unlock", "فتح قفل PCM",
        "unlock stage 1 bundle 199 hemi pentastar hellcat باقة فتح تيون")
    add("/{L}our-work/", "Our Work — Bench Jobs & Real Results", "شغلنا — أعمال الطاولة ونتائج حقيقية", "Our Work", "شغلنا",
        "our work bench jobs photos videos reels warranty شغلنا صور فيديو ضمان")
    add("/{L}store/", "Store — Files, Software & Parts", "المتجر — ملفات وبرامج وقطع", "Store", "المتجر",
        "store shop buy files software parts متجر شراء ملفات برامج قطع")
    add("/{L}tutorials/", "Tutorials — Recorded Video Bundles", "تعليم — حزم فيديو مسجلة", "Tutorials", "تعليم",
        "tutorials video bundles courses lessons ecu programming srs immobilizer تعليم شروحات فيديو حزم دروس برمجة")
    for b in TUTORIAL_BUNDLES:
        add(f"/{{L}}tutorials/{b['slug']}/", b["title"], b["titleAr"], "Tutorials", "تعليم",
            f"tutorial video bundle {b['title'].lower()} {b['titleAr']} شروحات فيديو حزمة تعليم")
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
    catalog += [{"id": p["id"], "brand": p["brand"], "model": p["model"], "modelAr": p["modelAr"],
                 "engine": p["engine"], "ecu": p["ecu"], "partNumber": p["partNumber"],
                 "type": p["type"], "price": p["price"], "format": p["format"],
                 "sizeCompressed": p["sizeCompressed"], "sizeUncompressed": p["sizeUncompressed"]}
                for p in STOCK_PRODUCTS]
    with open(os.path.join(js_dir, "catalog.js"), "w", encoding="utf-8") as f:
        f.write("/* Advance Checkup — store catalog (generated by build.py from TOYOTA_PRODUCTS).\n"
                "   Seed rows are COVERAGE entries: partNumber is null until real inventory is entered.\n"
                "   Adding products later = data entry in this array only. */\n")
        f.write("window.AC_CATALOG = " + json.dumps(catalog, ensure_ascii=False) + ";\n")
    return len(E), len(catalog)

# ---------------- extras + main ----------------
# ---------------- Extra-language full renderers (i18n_full) ----------------
# Every page type that exists in EN/AR also exists, fully translated, in
# es/fr/de/ru/tr/pt (Yousef's all-languages-full rule, 2027-01-01). All
# strings come from i18n_full.FULL[lang]; part numbers, brand/model names
# and codes stay untranslated by design. These renderers mirror the EN
# ones section for section.

def _F(lang):
    return I18N_FULL[lang]

def _xl_file_label(lang, p):
    u = _F(lang)["ui"]
    return u["file_stock"] if "Stock" in (p.get("type") or "") else u["file_cal"]

def _xl_add_cart_btn(lang, p, title):
    label = _F(lang)["ui"]["add_cart"]
    return (f'<button class="btn btn-ghost btn-sm ac-add-cart" type="button" data-ac-add-cart '
            f'data-product="{p["id"]}" data-title="{title}" data-price="{p["price"]:g}">{label}</button>')

def _xl_stock_specs(lang, p):
    u = _F(lang)["ui"]
    L = u["spec_labels"]
    rows = [(L[0], p["brand"]), (L[1], p["model"] or u["by_part_number"]),
            (L[2], p["years"] or "—"), (L[3], p["engine"] or "—"),
            (L[4], p["ecu"] or "Denso"), (L[5], p["partNumber"]),
            (L[6], u["type_stock"] if "Stock" in (p.get("type") or "") else p["type"]),
            (L[7], p["format"]),
            (L[8], _mb(p["sizeCompressed"])),
            (L[9], _mb(p["sizeUncompressed"]))]
    icons = ["toyota", "toyota", "file", "tuning", "ecu", "pricing", "file", "file", "file", "file"]
    return "".join(f'<li><span>{icon(icons[i], "ic ic-sm")}{k}</span><strong>{v}</strong></li>'
                   for i, (k, v) in enumerate(rows))

def _xl_stock_card(lang, p):
    u = _F(lang)["ui"]
    pn = p["partNumber"]
    url = path_of(lang, f"toyota-files/{pn.lower()}")
    title = u["card_title"].format(pn=pn)
    img, _mk = _product_photo(p)
    alt = f'{p["brand"]} {p["model"] or p["brand"]}'
    src, w, h = _card_img(img)
    dims = f' width="{w}" height="{h}"' if w else ""
    media = (f'<div class="card-media product-media"><img src="/assets/img/{src}.webp" '
             f'alt="{alt}" loading="lazy"{dims}><span class="file-chip">{_xl_file_label(lang, p)}</span></div>')
    return (f'<article class="card product-card">{media}<span class="tag">{u["card_tag"]}</span>'
            f'<h3>{title}</h3><ul class="spec-list">{_xl_stock_specs(lang, p)}</ul>'
            f'<div class="price">${p["price"]:g}</div>'
            f'<div class="card-foot"><div class="ac-buy" data-ac-buy data-product="{p["id"]}"></div>'
            f'<div data-ac-confirm></div>'
            f'<p class="buy-note">{_xl_add_cart_btn(lang, p, title)} <a href="{url}">{u["details"]}</a></p>'
            f'<p class="buy-policy">{u["policy_dl"]}</p></div></article>')

def _xl_stock_cards(lang, products):
    return "".join(_xl_stock_card(lang, p) for p in products)

def _xl_product_cards(lang):
    u = _F(lang)["ui"]
    out = []
    for pid, m_en, m_ar, engine, ecu, part, ftype, price in TOYOTA_PRODUCTS:
        model = m_en
        if part:
            title = u["card_title"].format(pn=part)
        else:
            title = u["card_title"].format(pn=f"{model} · {engine}")
        rows = [(u["cov_rows"][0], model), (u["cov_rows"][1], engine), (u["cov_rows"][2], ecu),
                (u["cov_rows"][3], part or u["cov_part_tbd"]), (u["cov_rows"][4], ftype)]
        spec_icons = ["toyota", "tuning", "ecu", "pricing", "file"]
        specs = "".join(f'<li><span>{icon(spec_icons[i], "ic ic-sm")}{k}</span><strong>{v}</strong></li>'
                        for i, (k, v) in enumerate(rows))
        svc_name = f"Calibration File — {m_en} · {engine} (Ref {pid})"
        ref = u["cov_ref"].format(ref=f"{m_en} · {engine} · {ftype}")
        out.append(f'<article class="card product-card"><span class="tag">{u["cov_tag"]} · {ftype}</span>'
                   f'<h3>{title}</h3><ul class="spec-list">{specs}</ul>'
                   f'<div class="price">${price}</div>'
                   f'<div class="card-foot"><button class="btn buy-btn js-request" type="button" data-service="{svc_name}" data-product="{pid}">{u["cov_buy"]}</button>'
                   f'<p class="buy-note">{ref}<br>{u["cov_note"]}</p>'
                   f'<p class="buy-policy">{u["policy_cov"]}</p></div></article>')
    return "".join(out)

def _xl_how_buying(lang):
    u = _F(lang)["ui"]
    cards = "".join(f'<div class="note-box"><h3>{t}</h3><p>{p}</p></div>' for t, p in u["how_items"])
    return f'<div class="section-head"><h2>{u["how_h"]}</h2></div><div class="grid grid-3">{cards}</div>'

def _xl_parts_cards(lang):
    s = _F(lang)["store"]
    out = []
    for (img, ten, tar, den, dar, svc), (name, desc) in zip(PARTS_CATS, s["parts_cats"]):
        out.append(f'<article class="card part-card"><div class="card-media"><img src="/assets/img/{img}" alt="{name}" loading="lazy"></div>'
                   f'<h3>{name}</h3><p>{desc}</p><div class="price" style="font-size:1.15rem">{s["priced_by"]}</div>'
                   f'<div class="card-foot"><button class="btn js-request" type="button" data-service="{svc}">{s["order_part"]}</button>'
                   f'<p class="buy-note">{s["part_note"]}</p></div></article>')
    return "".join(out)

def _xl_cat_name(lang, cat):
    if cat[2] == "Other Models":
        return _F(lang)["ui"]["other_models"]
    return cat[2]

def _xl_category_tiles(lang):
    u = _F(lang)["ui"]
    groups = _cat_groups()
    out = []
    for cat in TOYOTA_CATEGORIES:
        slug = cat[0]
        prods = groups[slug]
        if not prods:
            continue
        name = _xl_cat_name(lang, cat)
        img = _cat_photo(cat, prods)
        src, w, h = _card_img(img)
        dims = f' width="{w}" height="{h}"' if w else ""
        count = len(prods)
        low = min(p["price"] for p in prods)
        tag = u["cat_instock"].format(count=count)
        line = u["cat_line"].format(low=f"{low:g}")
        out.append(f'<article class="card model-card"><div class="card-media"><img src="/assets/img/{src}.webp" '
                   f'alt="{name}" loading="lazy"{dims}></div>'
                   f'<div class="model-head"><h3>{icon("toyota")}{name}</h3><span class="tag">{tag}</span></div>'
                   f'<p class="model-engines">{line}</p>'
                   f'<div class="card-foot"><a class="btn btn-ghost btn-sm" href="{_cat_url(lang, slug)}">{u["browse_buy"]}</a></div></article>')
    return "".join(out)

def _xl_category_section(lang):
    eyebrow, h2, intro, callout = _F(lang)["ui"]["catsec"]
    tiles = _xl_category_tiles(lang)
    return f"""
<section class="section-alt" id="shop"><div class="wrap">
<div class="section-head" id="models"><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2><p>{intro}</p></div>
<div class="grid grid-3">{tiles}</div>
<div class="callout" style="margin-top:26px"><p>{callout}</p></div>
</div></section>
"""

def _xl_category_page(lang, cat, n=1):
    cp = _F(lang)["ui"]["catp"]
    slug = cat[0]
    prods = _cat_groups()[slug]
    total = _cat_page_count(prods)
    chunk = prods[(n - 1) * CAT_PAGE_SIZE: n * CAT_PAGE_SIZE]
    name = _xl_cat_name(lang, cat)
    count = len(prods)
    img = _cat_photo(cat, prods)
    cards = _stock_cards(lang, chunk)
    nav = _cat_pagination_nav(lang, slug, n, total)
    back = path_of(lang, "toyota-files")
    title = (cp["title1"].format(name=name) if n == 1
             else cp["titleN"].format(name=name, n=n, t=total))
    desc = cp["desc"].format(count=count, name=name)
    h1 = cp["h1"].format(name=name) + (cp["h1_page"].format(n=n, t=total) if total > 1 else "")
    intro = cp["intro"].format(count=count, name=name)
    caption = cp["caption"].format(name=name, count=count)
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{cp["eyebrow"]}</span>
<h1>{h1}</h1>
<p>{intro}</p>
<figure class="product-photo"><img src="/assets/img/{img}.webp" alt="{name}"><figcaption><span class="file-chip">{_xl_file_label(lang, prods[0])}</span> {caption}</figcaption></figure>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">{cp["back"]}</a></div>
</div></section>
<section><div class="wrap">
<div class="grid grid-3">{cards}</div>
{nav}
<div class="note-box" style="margin-top:26px"><h3>{cp["miss_h"]}</h3><p>{cp["miss_p"].format(name=name)}</p>
<p style="margin-top:12px"><button class="btn btn-ghost btn-sm js-request" type="button" data-service="Toyota file — {_cat_name('en', cat)}">{cp["miss_b"].format(name=name)}</button></p></div>
</div></section>
"""
    head = _cat_pagination_head(lang, slug, n, total)
    if n == 1:
        head += _category_ld(lang, cat, prods)
    return page(lang, f"toyota-files/{slug}" if n == 1 else f"toyota-files/{slug}/page/{n}",
                title, desc, body, head + CHECKOUT_SCRIPT)

def _xl_product_page(lang, pn, group):
    pr = _F(lang)["ui"]["prod"]
    slug = f"toyota-files/{pn.lower()}"
    p0 = group[0]
    img, _mk = _product_photo(p0)
    _cat = _cat_for(p0)
    back = _cat_url(lang, _cat[0])
    back_label = pr["back_more"].format(name=_xl_cat_name(lang, _cat))
    card_title = pr["card_title"].format(pn=pn)
    buys = ""
    for p in group:
        buys += (f'<article class="card product-card"><h3>{card_title}</h3>'
                 f'<ul class="spec-list">{_xl_stock_specs(lang, p)}</ul>'
                 f'<div class="price">${p["price"]:g}</div>'
                 f'<div class="card-foot"><div class="ac-buy" data-ac-buy data-product="{p["id"]}"></div>'
                 f'<div data-ac-confirm></div></div></article>')
    ecu = p0["ecu"] or "Denso"
    title = pr["title"].format(pn=pn, brand=p0["brand"], model=p0["model"])
    desc = pr["desc"].format(pn=pn, brand=p0["brand"], model=p0["model"], ecu=ecu)
    intro = pr["intro"].format(brand=p0["brand"], model=p0["model"], ecu=ecu, pn=pn)
    badges = "".join(f'<span class="badge">{b}</span>' for b in pr["badges"])
    del_items = []
    for it in pr["del_items"]:
        if "{format}" in it:
            it = it.format(format=p0["format"], sc=_mb(p0["sizeCompressed"]), su=_mb(p0["sizeUncompressed"]))
        del_items.append(f"<li>{it}</li>")
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{pr["eyebrow"]}</span>
<h1>{pr["h1"].format(pn=pn)}</h1>
<p>{intro}</p>
<figure class="product-photo"><img src="/assets/img/{img}.webp" alt="{p0['brand']} {p0['model']}"><figcaption><span class="file-chip">{_xl_file_label(lang, p0)}</span> {p0['brand']} {p0['model']} · {pr["caption_part"].format(pn=pn)}</figcaption></figure>
<div class="trust-badges">{badges}</div>
<div class="hero-buy"><div class="price price-lg">${p0['price']:g}</div><div class="ac-buy" data-ac-buy data-product="{p0['id']}"></div><div data-ac-confirm></div><p class="buy-note">{_xl_add_cart_btn(lang, p0, card_title)}</p></div>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">{back_label}</a></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>{pr["buy_h2"]}</h2><p>{pr["buy_p"]}</p></div>
<div class="grid grid-3">{buys}</div>
<div class="grid grid-2" style="margin-top:26px">
<div class="note-box"><h3>{pr["del_h"]}</h3><ul class="check-list">
{"".join(del_items)}
</ul></div>
<div class="note-box"><h3>{pr["lost_h"]}</h3><p>{pr["lost_p"]}</p>
<form data-ac-recover style="margin-top:12px">
<p><label>{pr["f_order"]}<br><input name="orderId" required style="width:100%"></label></p>
<p><label>{pr["f_email"]}<br><input name="email" type="email" required style="width:100%"></label></p>
<p><button class="btn btn-ghost btn-sm" type="submit">{pr["recover"]}</button></p>
<div data-ac-recover-out></div>
</form></div>
</div>
</div></section>
"""
    return page(lang, slug, title, desc, body, _product_ld(lang, pn, group) + CHECKOUT_SCRIPT)

def _xl_tutorial_card(lang, b):
    bd = _F(lang)["tutorials"]["bundle"]
    url = path_of(lang, f"tutorials/{b['slug']}")
    title = b["title"]
    summary = b["summary"]
    items = "".join(f"<li>{c}</li>" for c in b["contents"])
    return (f'<article class="card product-card"><span class="tag">{bd["tag"]}</span>'
            f'<h3>{title}</h3><p>{summary}</p><ul class="check-list">{items}</ul>'
            f'<div class="price">${b["price"]:g}</div>'
            f'<div class="card-foot"><div class="ac-buy" data-ac-buy data-product="{b["id"]}"></div>'
            f'<div data-ac-confirm></div>'
            f'<p class="buy-note">{_xl_add_cart_btn(lang, b, title)} <a href="{url}">{bd["details"]}</a></p>'
            f'<p class="buy-policy">{bd["policy"]}</p></div></article>')

def _xl_tutorial_page(lang, b):
    bd = _F(lang)["tutorials"]["bundle"]
    slug = f"tutorials/{b['slug']}"
    back = path_of(lang, "tutorials")
    title_t = b["title"]
    summary = b["summary"]
    items = "".join(f"<li>{c}</li>" for c in b["contents"])
    size_bit = f" · {_mb(b['sizeBytes'])}" if b.get("sizeBytes") else ""
    title = bd["title"].format(title=title_t, summary=summary)
    desc = bd["desc"].format(title=title_t, summary=summary)
    badges = "".join(f'<span class="badge">{x}</span>' for x in bd["badges"])
    del_items = []
    for it in bd["del_items"]:
        if "{format}" in it:
            it = it.format(format=b["format"], size=size_bit)
        del_items.append(f"<li>{it}</li>")
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{bd["eyebrow"]}</span>
<h1>{title_t}</h1>
<p>{summary}</p>
<div class="trust-badges">{badges}</div>
<div class="hero-buy"><div class="price price-lg">${b['price']:g}</div><div class="ac-buy" data-ac-buy data-product="{b['id']}"></div><div data-ac-confirm></div><p class="buy-note">{_xl_add_cart_btn(lang, b, title_t)}</p></div>
<div class="hero-actions"><a class="btn btn-ghost" href="{back}">{bd["all"]}</a></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>{bd["inside_h"]}</h2><p>{bd["inside_p"]}</p></div>
<ul class="check-list">{items}</ul>
<div class="grid grid-2" style="margin-top:26px">
<div class="note-box"><h3>{bd["del_h"]}</h3><ul class="check-list">
{"".join(del_items)}
</ul></div>
<div class="note-box"><h3>{bd["lost_h"]}</h3><p>{bd["lost_p"]}</p>
<form data-ac-recover style="margin-top:12px">
<p><label>{bd["f_order"]}<br><input name="orderId" required style="width:100%"></label></p>
<p><label>{bd["f_email"]}<br><input name="email" type="email" required style="width:100%"></label></p>
<p><button class="btn btn-ghost btn-sm" type="submit">{bd["recover"]}</button></p>
<div data-ac-recover-out></div>
</form></div>
</div>
</div></section>
"""
    return page(lang, slug, title, desc, body, _tutorial_ld(lang, b) + CHECKOUT_SCRIPT)

def xl_store(lang):
    s = _F(lang)["store"]
    cards1, nav1, head1 = _stock_first_page(lang, "store")
    ship_items = "".join(f"<li>{x}</li>" for x in s["ship_items"])
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{s["eyebrow"]}</span>
<h1>{s["h1"]}</h1>
<p>{s["intro"]}</p>
<div class="hero-actions"><a class="btn btn-ghost" href="#files">{s["b_files"]}</a><a class="btn btn-ghost" href="#parts">{s["b_parts"]}</a></div>
</div></section>
<section id="files"><div class="wrap">
<div class="section-head"><span class="eyebrow">{s["f_eyebrow"]}</span><h2>{s["f_h2"]}</h2>
<p>{s["f_intro"]}</p></div>
<div class="grid grid-3">{cards1}</div>
{nav1}
<div class="section-head" style="margin-top:34px"><h2>{s["cov_h2"]}</h2></div>
<div class="grid grid-3">{_product_cards(lang)}</div>
<p style="margin-top:20px">{s["notlisted"]}</p>
</div></section>
<section class="section-alt" id="how-buying"><div class="wrap">{_how_buying(lang)}</div></section>
<section id="parts"><div class="wrap">
<div class="section-head"><span class="eyebrow">{s["parts_eyebrow"]}</span><h2>{s["parts_h2"]}</h2>
<p>{s["parts_intro"]}</p></div>
<div class="grid grid-2">{_parts_cards(lang)}</div>
<div class="note-box" style="margin-top:24px"><h3>{s["ship_h"]}</h3>
<ul class="check-list">
{ship_items}
</ul></div>
</div></section>
{cta_band(lang, s["cta"][0], s["cta"][1], s["cta"][2])}
"""
    return page(lang, "store", s["title"], s["desc"], body, head1 + CHECKOUT_SCRIPT)

def xl_tutorials(lang):
    t = _F(lang)["tutorials"]
    if TUTORIAL_BUNDLES:
        cath = t["cath"]
        catalog = (f'<div class="section-head"><span class="eyebrow">{cath[0]}</span><h2>{cath[1]}</h2>'
                   f'<p>{cath[2]}</p></div>'
                   f'<div class="grid grid-3">{"".join(_xl_tutorial_card(lang, b) for b in TUTORIAL_BUNDLES)}</div>')
    else:
        catalog = (f'<div class="note-box"><h3>{t["empty_h"]}</h3>'
                   f'<p>{t["empty_p"]} <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>')
    get_cards = "".join(f'<article class="card"><h3>{h}</h3><p>{p}</p></article>' for h, p in t["get"])
    top_cards = "".join(f'<article class="card"><h3>{h}</h3><p>{p}</p></article>' for h, p in t["top"])
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{t["eyebrow"]}</span>
<h1>{t["h1"]}</h1>
<p>{t["intro"]}</p>
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">{t["get_e"]}</span><h2>{t["get_h"]}</h2></div>
<div class="grid grid-3">
{get_cards}
</div>
<div class="section-head" style="margin-top:38px"><span class="eyebrow">{t["top_e"]}</span><h2>{t["top_h"]}</h2></div>
<div class="grid grid-3">
{top_cards}
</div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">{t["how_e"]}</span><h2>{t["how_h"]}</h2></div>
{steps_html([tuple(x) for x in t["steps"]])}
</div></section>
<section><div class="wrap">
{catalog}
</div></section>
{cta_band(lang, t["cta"][0], t["cta"][1], t["cta"][2])}
"""
    return page(lang, "tutorials", t["title"], t["desc"], body, CHECKOUT_SCRIPT)

def xl_about(lang):
    a = _F(lang)["about"]
    specs = "".join(f"<li>{x}</li>" for x in a["specs"])
    hows = "".join(f"<li>{x}</li>" for x in a["hows"])
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{a["eyebrow"]}</span>
<h1>{a["h1"]}</h1>
<p>{a["intro"]}</p>
</div></section>
<section><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/work-isuzu.webp" alt="{a["h1"]}" loading="lazy"></div>
<div>
<h2>{a["what_h"]}</h2>
<p>{a["p1"]}</p>
<p style="margin-top:12px">{a["p2"]}</p>
<h3 style="margin-top:24px">{a["spec_h"]}</h3>
<ul class="check-list">
{specs}
</ul>
<h3 style="margin-top:24px">{a["how_h"]}</h3>
<ul class="check-list">
{hows}
</ul>
<p style="margin-top:18px">{a["follow"]} <a href="{IG_URL}" target="_blank" rel="noopener">@advance_checkup</a>.</p>
</div></div></div></section>
{cta_band(lang, a["cta"][0], a["cta"][1], a["cta"][2])}
"""
    return page(lang, "about", a["title"], a["desc"], body)

def xl_search(lang):
    s = _F(lang)["search"]
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{s["eyebrow"]}</span>
<h1>{s["h1"]}</h1>
<p>{s["intro"]}</p>
<form class="search-form-lg" role="search" action="{path_of(lang, 'search')}" method="get"><input type="search" name="q" class="search-page-input" placeholder="{s["placeholder"]}" aria-label="{s["aria"]}"><button class="btn" type="submit">{s["btn"]}</button></form>
</div></section>
<section style="padding-top:28px"><div class="wrap"><div id="search-results" class="search-results"></div></div></section>
"""
    return page(lang, "search", s["title"], s["desc"],
                body, '<meta name="robots" content="noindex">\n')

def _ufmt(s, un=None):
    return (s.replace("{M}", str(UNLOCK_PRICE_MAILIN)).replace("{F}", str(UNLOCK_PRICE_FILE))
             .replace("{S}", str(UNLOCK_PRICE_SPARE)).replace("{B}", str(UNLOCK_PRICE_BUNDLE)))

def xl_unlock(lang):
    un = _F(lang)["unlock"]
    svc = ld({"@context": "https://schema.org", "@type": "Service", "name": un["svc_name"],
              "provider": {"@type": "ProfessionalService", "@id": BASE + "/#business", "name": "Advance Checkup"}, "areaServed": "Worldwide",
              "offers": {"@type": "Offer", "price": str(UNLOCK_PRICE_MAILIN), "priceCurrency": "USD",
                         "description": un["svc_desc"]}})
    apps = "".join(f'<tr><td>{m}</td><td>{e}</td></tr>' for m, e in UNLOCK_APPS)
    gal_imgs = ["car-challenger.webp", "car-charger.webp", "car-wrangler.webp", "car-grandcherokee.webp"]
    gallery = "".join(f'<figure><img src="/assets/img/{img}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
                      for img, cap in zip(gal_imgs, un["gal_cap"]))
    what_items = "".join(f"<li>{x}</li>" for x in un["what_items"])
    opta_items = "".join(f"<li>{x}</li>" for x in un["opta_items"])
    optb_items = "".join(f"<li>{x}</li>" for x in un["optb_items"])
    sgw2_items = "".join(f"<li>{x}</li>" for x in un["sgw2_items"])
    incl = "".join(f"<li>{x}</li>" for x in un["incl"])
    notincl = "".join(f"<li>{x}</li>" for x in un["notincl"])
    prices = [f"${UNLOCK_PRICE_MAILIN}", f"${UNLOCK_PRICE_FILE}",
              f"${UNLOCK_PRICE_SPARE}{un['spare_suffix']}", f"${UNLOCK_PRICE_BUNDLE}"]
    price_rows = "".join(f'<tr><td>{r}</td><td class="price-cell">{p}</td></tr>'
                         for r, p in zip(un["price_rows"], prices))
    body = f"""
<section class="page-hero"><div class="wrap">
<span class="eyebrow">{un["eyebrow"]}</span>
<h1>{un["h1"]}</h1>
<p>{_ufmt(un["intro"])}</p>
<div class="hero-actions"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — mail-in unlock">{_ufmt(un["btn_a"])}</button><button class="btn btn-ghost js-request" type="button" data-service="{UNLOCK_SVC} — free label check">{un["btn_check"]}</button></div>
</div></section>
<section style="padding-top:34px"><div class="wrap"><div class="split">
<div><img class="rounded" src="/assets/img/gpec2a-hero.webp" alt="Continental GPEC2A PCM" loading="lazy"><p style="margin-top:10px;font-size:.9rem;color:var(--muted)">{un["cap"]}</p></div>
<div><h2>{un["what_h"]}</h2>
<p>{un["what_p1"]}</p>
<p style="margin-top:12px">{un["what_p2"]}</p>
<ul class="check-list" style="margin-top:16px">
{what_items}
</ul></div>
</div></div></section>
<section style="padding-top:6px"><div class="wrap">
<div class="section-head"><span class="eyebrow">{un["cov_e"]}</span><h2>{un["cov_h"]}</h2>
<p>{un["cov_p"]}</p></div>
<div class="grid grid-4 gallery-grid">
{gallery}
</div>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><span class="eyebrow">{un["ways_e"]}</span><h2>{un["ways_h"]}</h2></div>
<div class="grid grid-2">
<article class="card"><span class="tag">{un["opta_tag"]}</span><h3>{un["opta_h"]}</h3>
<div class="price">${UNLOCK_PRICE_MAILIN}</div>
<ul>{opta_items}</ul>
<div class="card-foot"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — Option A mail-in unlock">{un["opta_btn"]}</button></div></article>
<article class="card"><span class="tag">{un["optb_tag"]}</span><h3>{un["optb_h"]}</h3>
<div class="price">${UNLOCK_PRICE_FILE}</div>
<ul>{optb_items}</ul>
<div class="card-foot"><button class="btn js-request" type="button" data-service="{UNLOCK_SVC} — Option B file unlock (full backup)">{un["optb_btn"]}</button></div></article>
</div>
{hex_panel(lang, "unlock")}
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">{un["cov2_e"]}</span><h2>{un["cov2_h"]}</h2>
<p>{un["cov2_p"]}</p></div>
<div class="callout"><p>{un["fams"]}</p></div>
<div class="table-scroll" style="margin-top:22px"><table><thead><tr><th>{un["th"][0]}</th><th>{un["th"][1]}</th></tr></thead><tbody>{apps}</tbody></table></div>
<div class="callout warn" style="margin-top:22px"><p>{un["warn"]}</p></div>
<p style="margin-top:16px">{un["notcov"]}</p>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>{un["how_h"]}</h2></div>
{steps_html([tuple(x) for x in un["steps"]])}
</div></section>
<section><div class="wrap">
<div class="section-head"><span class="eyebrow">{un["sgw_e"]}</span><h2>{un["sgw_h"]}</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>{un["sgw1_h"]}</h3>
<p>{un["sgw1_p"]}</p></div>
<div class="note-box"><h3>{un["sgw2_h"]}</h3>
<ul class="check-list">
{sgw2_items}
</ul>
<p style="margin-top:10px">{un["sgw2_p"]}</p></div>
</div></div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>{un["incl_h"]}</h2></div>
<div class="grid grid-2">
<div class="note-box"><h3>{un["incl_h"]}</h3><ul class="check-list">
{incl}</ul></div>
<div class="note-box"><h3>{un["notincl_h"]}</h3><ul class="check-list x-list">
{notincl}</ul></div>
</div>
<div class="callout" style="margin-top:26px"><p>{_ufmt(un["bundle"])}</p></div>
</div></section>
<section><div class="wrap">
<div class="section-head"><h2>{un["prices_h"]}</h2></div>
<div class="table-scroll"><table><thead><tr><th>{I18N_CORE[lang]["pages"]["pricing"]["table"]["head"][0]}</th><th>{I18N_CORE[lang]["pages"]["pricing"]["table"]["head"][2]}</th></tr></thead><tbody>
{price_rows}
</tbody></table></div>
<p style="margin-top:16px">{un["compare"]}</p>
</div></section>
<section class="section-alt"><div class="wrap">
<div class="section-head"><h2>{un["faq_h"]}</h2></div>
<div style="max-width:860px">{faq_html([tuple(x) for x in un["faq"]])}</div>
</div></section>
{cta_band(lang, un["cta"][0], un["cta"][1], un["cta"][2], UNLOCK_SVC)}
<p class="wrap" style="padding-bottom:56px;font-size:.9rem">{un["legal"]}</p>
"""
    return page(lang, "dodge-jeep-pcm-unlock", _ufmt(un["title"]), _ufmt(un["desc"]), body, svc)


def build_extras():
    urls = []
    for lang in ALL_LANGS:
        for slug in PAGES:
            urls.append(BASE + path_of(lang, slug))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    sm_langs = {}
    for slug in PAGES:
        if slug in EN_ONLY_SLUGS:
            sm_langs[slug] = ["en"]
        else:
            sm_langs[slug] = ALL_LANGS
    for lang in ALL_LANGS:
        for slug in PAGES:
            if lang not in sm_langs[slug]:
                continue
            loc = BASE + path_of(lang, slug)
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, slug)}"/>' for l in sm_langs[slug])
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", slug)}"/>'
            pr = "1.0" if slug == "home" else ("0.9" if slug in ("srs-airbag-module-reset", "ecu-cloning", "tuning-file-service", "toyota-files") else "0.7")
            sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>{pr}</priority></url>")
    for lang in ALL_LANGS:
        for slug in GUIDES:
            loc = BASE + path_of(lang, slug)
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, slug)}"/>' for l in ALL_LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", slug)}"/>'
            sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>0.6</priority></url>")
    for p in STOCK_PRODUCTS:
        pslug = f"toyota-files/{p['partNumber'].lower()}"
        for lang in ALL_LANGS:
            loc = BASE + path_of(lang, pslug)
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, pslug)}"/>' for l in ALL_LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", pslug)}"/>'
            sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>0.8</priority></url>")
    for b in TUTORIAL_BUNDLES:
        pslug = f"tutorials/{b['slug']}"
        for lang in ALL_LANGS:
            loc = BASE + path_of(lang, pslug)
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, pslug)}"/>' for l in ALL_LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", pslug)}"/>'
            sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>0.8</priority></url>")
    for base in ("store",):
        for n in range(2, _stock_page_count(base) + 1):
            pslug = f"{base}/page/{n}"
            for lang in ALL_LANGS:
                loc = BASE + path_of(lang, pslug)
                alts = "".join(
                    f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, pslug)}"/>' for l in ALL_LANGS)
                alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", pslug)}"/>'
                sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>0.6</priority></url>")
    # Classified model categories under /toyota-files/ (2027-01-01) —
    # the retired flat /toyota-files/page/N/ stubs are noindex and stay
    # out of the sitemap.
    for cat in TOYOTA_CATEGORIES:
        _prods = _cat_groups()[cat[0]]
        if not _prods:
            continue
        _slugs = [f"toyota-files/{cat[0]}"] + [
            f"toyota-files/{cat[0]}/page/{n}" for n in range(2, _cat_page_count(_prods) + 1)]
        for pslug in _slugs:
            pr = "0.8" if "/page/" not in pslug else "0.6"
            for lang in ALL_LANGS:
                loc = BASE + path_of(lang, pslug)
                alts = "".join(
                    f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, pslug)}"/>' for l in ALL_LANGS)
                alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", pslug)}"/>'
                sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>{pr}</priority></url>")
    for lang in ALL_LANGS:
        loc = BASE + path_of(lang, "account")
        alts = "".join(
            f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE + path_of(l, "account")}"/>' for l in ALL_LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + path_of("en", "account")}"/>'
        sm.append(f"<url><loc>{loc}</loc>{alts}<changefreq>monthly</changefreq><priority>0.5</priority></url>")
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
    for fn in (en_home, en_srs, en_ecu, en_files, en_tuning, en_toyota, en_unlock, en_work, en_store, en_tutorials, en_how, en_pricing, en_faq, en_about, en_contact, en_search, en_account,
               ar_home, ar_srs, ar_ecu, ar_files, ar_tuning, ar_toyota, ar_unlock, ar_work, ar_store, ar_tutorials, ar_how, ar_pricing, ar_faq, ar_about, ar_contact, ar_search, ar_account):
        built.append(fn())
    for lang in ALL_LANGS:
        for gslug in GUIDES:
            built.append(guide_page(lang, gslug))
    for lang in EXTRA_LANGS:
        for slug in CORE_SLUGS:
            built.append(core_page(lang, slug))
        built.append(xl_store(lang))
        built.append(xl_tutorials(lang))
        built.append(xl_unlock(lang))
        built.append(xl_about(lang))
        built.append(xl_search(lang))
        built.append(account_page(lang))
    built += build_product_pages()
    built += build_tutorial_pages()
    built += build_stock_pagination()
    built += build_category_pages()
    built += build_toyota_redirect_stubs()
    build_extras()
    print(f"Built {len(built)} pages + sitemap.xml + robots.txt + CNAME + 404.html + search-index.js + catalog.js")
