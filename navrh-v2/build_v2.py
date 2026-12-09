"""Generátor prototypu nového vzhledu M-Studio Beauty (v2)."""
import json
import pathlib

OUT = pathlib.Path(__file__).parent

NAV = [
    ("", "Domů"),
    ("sluzby/", "Naše služby"),
    ("nase-provozovna/", "Naše provozovna"),
    ("ceniky/", "Ceníky"),
    ("kontakt/", "Kontakt"),
]

FB_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" aria-hidden="true"><path d="M504 256C504 119 393 8 256 8S8 119 8 256c0 123.78 90.69 226.38 209.25 245V327.69h-63V256h63v-54.64c0-62.15 37-96.48 93.67-96.48 27.14 0 55.52 4.84 55.52 4.84v61h-31.28c-30.8 0-40.41 19.12-40.41 38.73V256h68.78l-11 71.69h-57.78V501C413.31 482.38 504 379.78 504 256z"/></svg>"""
MAIL_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="M0 3v18h24v-18h-24zm6.623 7.929l-4.623 5.712v-9.458l4.623 3.746zm-4.141-5.929h19.035l-9.517 7.713-9.518-7.713zm5.694 7.188l3.824 3.099 3.83-3.104 5.612 6.817h-18.779l5.513-6.812zm9.208-1.264l4.616-3.741v9.348l-4.616-5.607z"/></svg>"""
MENU_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 13h18c.55 0 1-.45 1-1s-.45-1-1-1H3c-.55 0-1 .45-1 1s.45 1 1 1zm0-6h18c.55 0 1-.45 1-1s-.45-1-1-1H3c-.55 0-1 .45-1 1s.45 1 1 1zm0 12h18c.55 0 1-.45 1-1s-.45-1-1-1H3c-.55 0-1 .45-1 1s.45 1 1 1z"/></svg>"""

SCHEMA_LD = json.dumps(
    {
        "@context": "https://schema.org",
        "@type": "HealthAndBeautyBusiness",
        "name": "M-Studio Beauty",
        "url": "https://www.m-studiobeauty.cz/",
        "image": "https://www.m-studiobeauty.cz/assets/img/og-image.jpg",
        "email": "info@m-studiobeauty.cz",
        "telephone": ["+420722612252", "+420721381939"],
        "priceRange": "490–1050 Kč",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Rolnická 1538/38",
            "addressLocality": "Opava-Kateřinky",
            "postalCode": "747 05",
            "addressCountry": "CZ",
        },
        "sameAs": ["https://www.facebook.com/mstudiobeauty.cz"],
    },
    ensure_ascii=False,
)


def picture(prefix, name, widths, sizes, alt, loading="lazy", ext="jpg"):
    src_webp = ", ".join(f"{prefix}assets/img/{name}-{w}.webp {w}w" for w in widths)
    src_img = ", ".join(f"{prefix}assets/img/{name}-{w}.{ext} {w}w" for w in widths)
    fallback = f"{prefix}assets/img/{name}-{widths[-1]}.{ext}"
    lazy = f' loading="{loading}"' if loading else ""
    return (
        f'<picture>'
        f'<source type="image/webp" srcset="{src_webp}" sizes="{sizes}">'
        f'<img src="{fallback}" srcset="{src_img}" sizes="{sizes}" alt="{alt}"{lazy}>'
        f'</picture>'
    )


def booking_section(prefix):
    return f"""<section class="section section--blush" id="objednani">
  <div class="container">
    <div class="section-head">
      <h2>Objednejte si svůj termín</h2>
      <p>Na procedury se u nás objednává předem telefonicky nebo e-mailem. Pokud si nejste jistá výběrem, rády vám poradíme.</p>
    </div>
    <div class="booking-grid">
      <div class="person-card">
        <div class="person-role">Masérka</div>
        <h3>Markéta Cojocaru</h3>
        <div class="person-ico">IČO: 08822077</div>
        <a class="person-tel" href="tel:+420722612252">722 612 252</a>
      </div>
      <div class="person-card">
        <div class="person-role">Masérka</div>
        <h3>Michaela Nováková</h3>
        <div class="person-ico">IČO: 87373980</div>
        <a class="person-tel" href="tel:+420721381939">721 381 939</a>
      </div>
    </div>
    <div class="info-strip">
      <div><strong>Provozovna:</strong> Rolnická 1538/38, Kateřinky, 747 05 Opava 5</div>
      <div><strong>E-mail:</strong> <a href="mailto:info@m-studiobeauty.cz">info@m-studiobeauty.cz</a></div>
      <a class="btn btn--sm btn--outline" href="{prefix}kontakt/">Mapa a kontakty</a>
    </div>
  </div>
</section>"""


def page(rel_dir, title, description, content):
    prefix = "" if rel_dir == "" else "../"
    home_href = "./" if rel_dir == "" else "../"
    nav_items = []
    for href, label in NAV:
        full_href = home_href if href == "" else f"{prefix}{href}"
        current = ' aria-current="page"' if href == rel_dir else ""
        nav_items.append(f'<li><a href="{full_href}"{current}>{label}</a></li>')
    nav_html = "\n          ".join(nav_items)

    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://www.m-studiobeauty.cz/assets/img/og-image.jpg">
<link rel="icon" href="{prefix}assets/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}css/style.css">
<script type="application/ld+json">{SCHEMA_LD}</script>
</head>
<body>
<a class="skip-link" href="#obsah">Přeskočit na obsah</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{home_href}" aria-label="M-Studio Beauty – úvodní stránka">
      <img src="{prefix}assets/img/logo-131.png" srcset="{prefix}assets/img/logo-131.png 1x, {prefix}assets/img/logo-262.png 2x" alt="M-Studio Beauty" width="48" height="54">
      <span class="brand-text">
        <span class="brand-name">M-Studio Beauty</span>
        <span class="brand-sub">Opava · Kateřinky</span>
      </span>
    </a>
    <input type="checkbox" id="nav-toggle" class="nav-toggle" aria-hidden="true">
    <label for="nav-toggle" class="nav-toggle-label" aria-label="Otevřít menu">{MENU_SVG}</label>
    <nav class="site-nav" aria-label="Hlavní navigace">
      <ul>
          {nav_html}
          <li class="polozka-btn"><a class="btn btn--sm" href="{prefix}kontakt/">Objednat se</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="obsah">
{content}
</main>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h3>M-Studio Beauty</h3>
        <p>Masérské studio v Opavě-Kateřinkách zaměřené na lymfatické masáže VacuPress, maderoterapii, liftingovou masáž obličeje a relaxační masáže zad a šíje.</p>
        <p>Rolnická 1538/38, 747 05 Opava 5</p>
      </div>
      <div>
        <h3>Navigace</h3>
        <ul>
          <li><a href="{home_href}">Domů</a></li>
          <li><a href="{prefix}sluzby/">Naše služby</a></li>
          <li><a href="{prefix}nase-provozovna/">Naše provozovna</a></li>
          <li><a href="{prefix}ceniky/">Ceníky</a></li>
          <li><a href="{prefix}kontakt/">Kontakt</a></li>
        </ul>
      </div>
      <div>
        <h3>Objednávky</h3>
        <ul>
          <li>Markéta: <a href="tel:+420722612252">722 612 252</a></li>
          <li>Michaela: <a href="tel:+420721381939">721 381 939</a></li>
          <li><a href="mailto:info@m-studiobeauty.cz">info@m-studiobeauty.cz</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>Copyright &copy; 2026 M-Studio Beauty</span>
      <div class="footer-social">
        <a href="https://www.facebook.com/mstudiobeauty.cz" aria-label="Facebook M-Studio Beauty">{FB_SVG}</a>
        <a href="mailto:info@m-studiobeauty.cz" aria-label="Napsat e-mail">{MAIL_SVG}</a>
      </div>
    </div>
  </div>
</footer>
</body>
</html>
"""


def build_home():
    p = ""
    return f"""<section class="hero-home">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Masérské studio · Opava-Kateřinky</span>
      <h1>Chvíle klidu, péče o tělo i viditelná úleva</h1>
      <p class="hero-lead">Dopřejte si odbornou lymfatickou masáž VacuPress, maderoterapii, liftingovou masáž obličeje nebo uvolnění zad a šíje. V klidném prostředí a bez spěchu.</p>
      <div class="hero-actions">
        <a class="btn" href="#objednani">Objednat termín</a>
        <a class="btn btn--outline" href="ceniky/">Ceník a permanentky</a>
      </div>
      <div class="hero-trust">
        <span><strong>2 zkušené masérky</strong></span>
        <span><strong>Individuální péče</strong></span>
        <span><strong>Výhodné permanentky</strong></span>
      </div>
    </div>
    <div class="hero-media">
      {picture(p, "hero", [800, 1200], "(max-width: 900px) 100vw, 540px", "M-Studio Beauty – masážní studio v Opavě", loading=None)}
      <div class="hero-badge-card">
        <strong>Rolnická 1538/38, Opava</strong>
        <span>Objednání telefonicky i e-mailem</span>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <h2>Naše nabídka procedur</h2>
      <p>Každá procedura má jasný cíl — od nastartování lymfy a zpevnění pokožky až po hluboké uvolnění ztuhlých svalů.</p>
    </div>
    <div class="cards-3">
      <article class="service-card">
        <div class="service-card-img">
          {picture(p, "vacupress", [380, 760], "(max-width: 960px) 100vw, 360px", "Lymfatická masáž přístrojem VacuPress")}
        </div>
        <div class="service-card-body">
          <div class="service-meta">
            <span class="meta-pill">od 490 Kč</span>
            <span class="meta-pill meta-pill--muted">20–50 min</span>
          </div>
          <h3>VacuPress lymfatická masáž</h3>
          <p>Šetrná podtlaková masáž pro aktivaci lymfatického systému, odvod přebytečné vody a zpevnění podkoží.</p>
          <ul class="benefits">
            <li>Pevnější, pružnější a hladší pokožka</li>
            <li>Podpora detoxikace a látkové výměny</li>
            <li>Také varianta pro dekolt, vrásky a paže</li>
          </ul>
          <a class="service-card-link" href="sluzby/#vacupress">Více o VacuPressu →</a>
        </div>
      </article>

      <article class="service-card">
        <div class="service-card-img">
          {picture(p, "maderoterapie", [380, 760], "(max-width: 960px) 100vw, 360px", "Dřevěné nástroje pro maderoterapii")}
        </div>
        <div class="service-card-body">
          <div class="service-meta">
            <span class="meta-pill">590 Kč</span>
            <span class="meta-pill meta-pill--muted">cca 45 min</span>
          </div>
          <h3>Maderoterapie</h3>
          <p>Dynamická masáž anatomicky tvarovanými dřevěnými válečky pro tvarování postavy a vyhlazení celulitidy.</p>
          <ul class="benefits">
            <li>Viditelné zmírnění celulitidy a otoků</li>
            <li>Prokrvení svalů i podkožní tkáně</li>
            <li>Nohy, hýždě a břicho v jedné proceduře</li>
          </ul>
          <a class="service-card-link" href="sluzby/#maderoterapie">Více o maderoterapii →</a>
        </div>
      </article>

      <article class="service-card">
        <div class="service-card-img">
          {picture(p, "masaz-zad", [380, 760], "(max-width: 960px) 100vw, 360px", "Masáž zad a šíje")}
        </div>
        <div class="service-card-body">
          <div class="service-meta">
            <span class="meta-pill">od 490 Kč</span>
            <span class="meta-pill meta-pill--muted">30–60 min</span>
          </div>
          <h3>Masáž zad, šíje &amp; lifting obličeje</h3>
          <p>Cílené uvolnění přetížené krční páteře a zad, nebo vypínací liftingová masáž obličeje pro svěží vzhled.</p>
          <ul class="benefits">
            <li>Úleva od ztuhlých ramen a bolestí hlavy</li>
            <li>Lifting obličeje ve variantě 30 i 60 min</li>
            <li>Hluboký odpočinek od každodenního stresu</li>
          </ul>
          <a class="service-card-link" href="sluzby/#masaz-zad">Více o masážích →</a>
        </div>
      </article>
    </div>

    <div class="promo-banner">
      <div>
        <span class="promo-tag">Nejvýhodnější volba</span>
        <h3>Akční balíček komplet &amp; permanentky na 10 procedur</h3>
        <p>Spojte VacuPress těla, lifting dekoltu a paží se <strong>vyhlazujícím zábalem ZDARMA</strong> (cca 70 min za 1 050 Kč). U permanentky na 10 kompletů získáte navíc <strong>11. proceduru zdarma</strong>.</p>
      </div>
      <a class="btn" href="ceniky/">Zobrazit celý ceník</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split-about">
    <div>
      <span class="eyebrow">Jak to u nás chodí</span>
      <h2>Klidné studio bez čekání a shonu</h2>
      <p>U nás máte jistotu, že čas patří jen vám. Žádná přeplněná čekárna — každá návštěva probíhá v soukromí a podle vašich aktuálních potřeb.</p>
      <div class="steps">
        <div class="step">
          <div class="step-num">01</div>
          <div>
            <h3>Domluvíte si termín</h3>
            <p>Zavoláte nebo napíšete přímo Markétě či Michaele a vyberete si čas, který vám vyhovuje.</p>
          </div>
        </div>
        <div class="step">
          <div class="step-num">02</div>
          <div>
            <h3>Vybereme vhodnou péči</h3>
            <p>Na místě probereme váš cíl a doporučíme nejvhodnější proceduru nebo kombinaci s permanentkou.</p>
          </div>
        </div>
        <div class="step">
          <div class="step-num">03</div>
          <div>
            <h3>Odpočinete si v Kateřinkách</h3>
            <p>Čeká vás čisté, útulné prostředí na adrese Rolnická 1538/38 s klidnou atmosférou pro váš restart.</p>
          </div>
        </div>
      </div>
    </div>
    <div class="photo-pair">
      {picture(p, "salon2", [600, 850], "(max-width: 900px) 50vw, 260px", "Odpočinkový koutek s logem M-Studio Beauty", loading=None)}
      {picture(p, "salon1", [600], "(max-width: 900px) 50vw, 260px", "Masérské lehátko a dřevěné nástroje", loading=None)}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <h2>Časté dotazy</h2>
      <p>Krátké odpovědi na to, na co se nás klientky ptají nejčastěji před první návštěvou.</p>
    </div>
    <div class="faq-list">
      <details class="faq-item">
        <summary>Jak se mám objednat a jak dlouho dopředu?</summary>
        <p>Objednávky přijímáme telefonicky přímo u obou masérek (Markéta 722 612 252, Michaela 721 381 939) nebo e-mailem na info@m-studiobeauty.cz. Doporučujeme ozvat se alespoň pár dní předem, abyste si mohla vybrat ideální čas.</p>
      </details>
      <details class="faq-item">
        <summary>Co si vzít s sebou na proceduru?</summary>
        <p>Nic speciálního nepotřebujete — ve studiu je vše připravené. Na VacuPress a maderoterapii doporučujeme pohodlné oblečení a dodržet pitný režim před i po ošetření.</p>
      </details>
      <details class="faq-item">
        <summary>Vyplatí se permanentka na 10 procedur?</summary>
        <p>Ano. U všech procedur ušetříte 500 Kč oproti jednotlivým návštěvám a u permanentky na Akční balíček komplet získáte navíc 1 kompletní proceduru v hodnotě 1 050 Kč zdarma.</p>
      </details>
      <details class="faq-item">
        <summary>Kdy je lepší návštěvu odložit nebo se předem poradit?</summary>
        <p>Lymfatické a přístrojové masáže nejsou vhodné při akutním zánětu, horečce, onkologickém onemocnění v léčbě nebo v prvním trimestru těhotenství. Pokud si nejste jistá, řekněte nám to při objednání a rády poradíme.</p>
      </details>
    </div>
  </div>
</section>

{booking_section(p)}"""


def build_sluzby():
    p = "../"
    return f"""<section class="page-head">
  <div class="container">
    <h1>Naše služby</h1>
    <p>Nabízíme osvědčené procedury pro tvarování postavy, podporu lymfatického systému, omlazení pleti i uvolnění ztuhlých zad.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="service-detail" id="vacupress">
      <div class="service-detail-img">
        {picture(p, "vacupress", [380, 760], "(max-width: 860px) 100vw, 480px", "Lymfatická masáž přístrojem VacuPress")}
      </div>
      <div>
        <div class="service-meta">
          <span class="meta-pill">tělo 690 Kč / 50 min</span>
          <span class="meta-pill">dekolt &amp; ruce 490 Kč / 20 min</span>
        </div>
        <h2>VacuPress – lymfatická podtlaková masáž</h2>
        <p>Přístrojová podtlaková masáž jemně uvolňuje tukové buňky ze shluků, podporuje přirozený odtok lymfy a zpevňuje podkožní vazivo. Výsledkem je pružnější, hladší pokožka, zmírnění otoků a postupný úbytek centimetrů v ošetřovaných partiích.</p>
        <p>Kromě klasického ošetření těla (nohy, hýždě, břicho, záda) nabízíme také <strong>VacuPress lifting dekoltu, vyhlazení vrásek a paží</strong> a doplňkový <strong>vyhlazující zábal</strong> (50 Kč, v akčním balíčku komplet zdarma).</p>
        <a class="btn btn--sm" href="../ceniky/">Zobrazit ceník</a>
      </div>
    </article>

    <article class="service-detail service-detail--reverse" id="maderoterapie">
      <div class="service-detail-img">
        {picture(p, "maderoterapie", [380, 760], "(max-width: 860px) 100vw, 480px", "Dřevěné nástroje pro maderoterapii")}
      </div>
      <div>
        <div class="service-meta">
          <span class="meta-pill">590 Kč / cca 45 min</span>
          <span class="meta-pill meta-pill--muted">permanentka 10× za 5 400 Kč</span>
        </div>
        <h2>Maderoterapie</h2>
        <p>Oblíbená přírodní technika využívající sadu anatomicky tvarovaných dřevěných válečků. Rytmické masážní pohyby stimulují lymfatický systém, prokrvují podkoží a pomáhají tělu odplavovat zadrženou vodu i toxiny.</p>
        <p>Procedura je zaměřená na nohy, hýždě a břicho — pomáhá vyhlazovat tzv. pomerančovou kůži, zpevňuje kontury těla a zanechává příjemný pocit lehkých nohou.</p>
        <a class="btn btn--sm" href="../ceniky/">Zobrazit ceník</a>
      </div>
    </article>

    <article class="service-detail" id="masaz-zad">
      <div class="service-detail-img">
        {picture(p, "masaz-zad", [380, 760], "(max-width: 860px) 100vw, 480px", "Masáž zad a šíje")}
      </div>
      <div>
        <div class="service-meta">
          <span class="meta-pill">790 Kč / cca 55 min</span>
          <span class="meta-pill meta-pill--muted">permanentka 10× za 7 400 Kč</span>
        </div>
        <h2>Masáž zad a šíje</h2>
        <p>Cílená manuální masáž ulevuje od přetížení a ztuhlosti v oblasti beder, mezilopatkových svalů, ramen a krční páteře. Pomáhá zmírňovat napětí, které často vyvolává bolesti hlavy a únavu ze sedavého zaměstnání.</p>
        <p>Podporuje prokrvení svalů, odtok lymfy z horní poloviny těla a přináší rychlý pocit uvolnění i psychického odpočinku.</p>
        <a class="btn btn--sm" href="../ceniky/">Zobrazit ceník</a>
      </div>
    </article>

    <article class="service-detail service-detail--reverse" id="lifting-obliceje">
      <div class="service-detail-img">
        {picture(p, "salon4", [1000], "(max-width: 860px) 100vw, 480px", "Klidná místnost pro liftingovou masáž obličeje")}
      </div>
      <div>
        <div class="service-meta">
          <span class="meta-pill">30 min · 490 Kč</span>
          <span class="meta-pill">60 min · 790 Kč</span>
        </div>
        <h2>Lifting vypínací masáž obličeje</h2>
        <p>Jemná, ale účinná masáž obličejových svalů, která uvolňuje mimické napětí, podporuje tvorbu kolagenu a přirozeně vypíná kontury tváře. Pleť po ošetření působí svěže, odpočatě a jasněji.</p>
        <p>Vybrat si můžete kratší 30minutovou péči pro rychlé osvěžení nebo plnohodnotnou 60minutovou liftingovou masáž s hlubokou relaxací.</p>
        <a class="btn btn--sm" href="../ceniky/">Zobrazit ceník</a>
      </div>
    </article>
  </div>
</section>

{booking_section(p)}"""


def build_ceniky():
    p = "../"
    return f"""<section class="page-head">
  <div class="container">
    <h1>Ceníky</h1>
    <p>Přehled cen jednotlivých procedur a zvýhodněných permanentek platný od 1. 5. 2025.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="pricing-grid">
      <div class="pricing-card">
        <h2>Jednotlivé procedury</h2>
        <div class="pricing-valid">Platný od 1. 5. 2025</div>
        <ul class="pricing-list">
          <li class="pricing-row">
            <div class="pricing-name">Maderoterapie<span class="pricing-sub">nohy, hýždě, břicho</span></div>
            <div class="pricing-price">590 Kč<span class="pricing-time">cca 45 min</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">VacuPress<span class="pricing-sub">nohy, hýždě, břicho, záda</span></div>
            <div class="pricing-price">690 Kč<span class="pricing-time">cca 50 min</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">VacuPress – lifting dekoltu<span class="pricing-sub">vyhlazení vrásek, ruce</span></div>
            <div class="pricing-price">490 Kč<span class="pricing-time">cca 20 min</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Vyhlazující zábal<span class="pricing-sub">nohy, hýždě, břicho</span></div>
            <div class="pricing-price">50 Kč</div>
          </li>
          <li class="pricing-row pricing-row--highlight">
            <div class="pricing-name">Akční balíček komplet<span class="pricing-sub">VacuPress tělo + lifting dekoltu a rukou + vyhlazující zábal ZDARMA</span></div>
            <div class="pricing-price">1 050 Kč<span class="pricing-time">cca 70 min</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Lifting vypínací masáž obličeje<span class="pricing-sub">intenzivní péče</span></div>
            <div class="pricing-price">790 Kč<span class="pricing-time">cca 60 min</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Lifting vypínací masáž obličeje<span class="pricing-sub">osvěžující varianta</span></div>
            <div class="pricing-price">490 Kč<span class="pricing-time">cca 30 min</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Masáž zad a šíje</div>
            <div class="pricing-price">790 Kč<span class="pricing-time">cca 55 min</span></div>
          </li>
        </ul>
      </div>

      <div class="pricing-card">
        <h2>Permanentky (10 procedur)</h2>
        <div class="pricing-valid">Platný od 1. 5. 2025 · úspora 500 Kč</div>
        <ul class="pricing-list">
          <li class="pricing-row">
            <div class="pricing-name">Maderoterapie<span class="pricing-sub">nohy, hýždě, břicho</span></div>
            <div class="pricing-price">5 400 Kč<span class="pricing-time">10 procedur</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">VacuPress<span class="pricing-sub">nohy, hýždě, břicho, záda</span></div>
            <div class="pricing-price">6 400 Kč<span class="pricing-time">10 procedur</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">VacuPress – lifting dekoltu<span class="pricing-sub">vyhlazení vrásek, ruce</span></div>
            <div class="pricing-price">4 400 Kč<span class="pricing-time">10 procedur</span></div>
          </li>
          <li class="pricing-row pricing-row--highlight">
            <div class="pricing-name">Akční balíček komplet<span class="pricing-sub">VacuPress tělo + dekolt + zábal<br><strong>+ 1 procedura v hodnotě 1 050 Kč ZDARMA</strong></span></div>
            <div class="pricing-price">10 500 Kč<span class="pricing-time">10 + 1 zdarma</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Lifting vypínací masáž obličeje (60 min)</div>
            <div class="pricing-price">7 400 Kč<span class="pricing-time">10 procedur</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Lifting vypínací masáž obličeje (30 min)</div>
            <div class="pricing-price">4 400 Kč<span class="pricing-time">10 procedur</span></div>
          </li>
          <li class="pricing-row">
            <div class="pricing-name">Masáž zad a šíje</div>
            <div class="pricing-price">7 400 Kč<span class="pricing-time">10 procedur</span></div>
          </li>
        </ul>
      </div>
    </div>

    <div class="section-head">
      <h2>Původní letáky ceníků</h2>
      <p>Ceníky si můžete prohlédnout nebo stáhnout také v původní grafické podobě.</p>
    </div>
    <div class="ceniky-grid">
      <figure class="cenik-card">
        <figcaption>Ceník procedur</figcaption>
        {picture(p, "cenik-procedur", [600, 848], "(max-width: 860px) 100vw, 540px", "Ceník procedur M-Studio Beauty", loading="lazy")}
      </figure>
      <figure class="cenik-card">
        <figcaption>Ceník permanentek</figcaption>
        {picture(p, "cenik-permanentky", [600, 848], "(max-width: 860px) 100vw, 540px", "Ceník permanentek M-Studio Beauty", loading="lazy")}
      </figure>
    </div>
  </div>
</section>

{booking_section(p)}"""


def build_provozovna():
    p = "../"
    return f"""<section class="page-head">
  <div class="container">
    <h1>Naše provozovna</h1>
    <p>Nahlédněte do našeho studia na adrese Rolnická 1538/38 v Opavě-Kateřinkách. Zakládáme si na čistotě, soukromí a klidné atmosféře.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="gallery-grid">
      <figure class="gallery-item">
        {picture(p, "salon2", [600, 850], "(max-width: 760px) 100vw, 540px", "Odpočinkový koutek s křesly a logem M-Studio Beauty", loading=None)}
        <figcaption>Vstupní a odpočinkový koutek studia</figcaption>
      </figure>
      <figure class="gallery-item">
        {picture(p, "salon4", [1000], "(max-width: 760px) 100vw, 540px", "Masérské lehátko v M-Studio Beauty", loading=None)}
        <figcaption>Klidná místnost připravená pro vaše procedury</figcaption>
      </figure>
      <figure class="gallery-item">
        {picture(p, "salon1", [600], "(max-width: 760px) 100vw, 540px", "Masérské lehátko s dřevěnými nástroji na maderoterapii")}
        <figcaption>Dřevěné nástroje pro maderoterapii</figcaption>
      </figure>
      <figure class="gallery-item">
        {picture(p, "salon3", [600], "(max-width: 760px) 100vw, 540px", "Interiér masérského studia M-Studio Beauty")}
        <figcaption>Detail interiéru provozovny v Kateřinkách</figcaption>
      </figure>
    </div>
  </div>
</section>

{booking_section(p)}"""


def build_kontakt():
    p = "../"
    return f"""<section class="page-head">
  <div class="container">
    <h1>Kontakt</h1>
    <p>Objednejte se telefonicky u jedné z našich masérek nebo nám napište e-mail. Rády vám poradíme i s výběrem vhodné procedury.</p>
  </div>
</section>

<section class="section">
  <div class="container contact-layout">
    <div class="contact-box">
      <h2>Provozovna</h2>
      <p>Rolnická 1538/38, Kateřinky<br>747 05 Opava 5</p>

      <h2>Markéta Cojocaru</h2>
      <p>IČO: 08822077<br>Tel.: <a href="tel:+420722612252"><strong>722 612 252</strong></a></p>

      <h2>Michaela Nováková</h2>
      <p>IČO: 87373980<br>Tel.: <a href="tel:+420721381939"><strong>721 381 939</strong></a></p>

      <h2>E-mail &amp; sociální sítě</h2>
      <p>E-mail: <a href="mailto:info@m-studiobeauty.cz">info@m-studiobeauty.cz</a><br>
      Facebook: <a href="https://www.facebook.com/mstudiobeauty.cz">facebook.com/mstudiobeauty.cz</a></p>

      <div class="contact-actions">
        <a class="btn btn--sm" href="tel:+420722612252">Zavolat Markétě</a>
        <a class="btn btn--sm btn--outline" href="tel:+420721381939">Zavolat Michaele</a>
        <a class="btn btn--sm btn--outline" href="mailto:info@m-studiobeauty.cz">Napsat e-mail</a>
      </div>
    </div>
    <div class="map-box">
      <iframe src="https://frame.mapy.cz/zakladni?x=17.9096427142&amp;y=49.9468646462&amp;z=17&amp;source=firm&amp;id=13624673&amp;widgetFirmy=13624673" title="Mapa – M-Studio Beauty, Rolnická 1538/38, Opava" loading="lazy" allowfullscreen></iframe>
    </div>
  </div>
</section>"""


PAGES = [
    ("index.html", "", "M-Studio Beauty – Masáže, VacuPress a maderoterapie v Opavě",
     "Masérské studio M-Studio Beauty v Opavě-Kateřinkách. Lymfatická masáž VacuPress, maderoterapie, liftingová masáž obličeje a masáže zad a šíje.",
     build_home()),
    ("sluzby/index.html", "sluzby/", "Naše služby – M-Studio Beauty Opava",
     "VacuPress lymfatická masáž, maderoterapie, liftingová masáž obličeje a masáž zad a šíje v M-Studio Beauty Opava.",
     build_sluzby()),
    ("ceniky/index.html", "ceniky/", "Ceníky procedur a permanentek – M-Studio Beauty",
     "Aktuální ceník masáží, procedur a výhodných permanentek v M-Studio Beauty Opava-Kateřinky.",
     build_ceniky()),
    ("nase-provozovna/index.html", "nase-provozovna/", "Naše provozovna – M-Studio Beauty Opava",
     "Fotogalerie masérského studia M-Studio Beauty na ulici Rolnická 1538/38 v Opavě-Kateřinkách.",
     build_provozovna()),
    ("kontakt/index.html", "kontakt/", "Kontakt a mapa – M-Studio Beauty Opava",
     "Kontakt, telefonní čísla na masérky a mapa studia M-Studio Beauty v Opavě-Kateřinkách.",
     build_kontakt()),
]

for fname, rel_dir, title, desc, body in PAGES:
    target = OUT / fname
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page(rel_dir, title, desc, body), encoding="utf-8")
    print("OK", fname)
