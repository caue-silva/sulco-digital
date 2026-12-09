#!/usr/bin/env python3
"""Gera o site da Sulco Digital.

Cada página fica em src/pages/*.html: um comentário com JSON no topo (título,
descrição, caminho...) seguido do conteúdo do <main>. Cabeçalho, rodapé, botão
flutuante e dados estruturados vêm de src/partials/ e daqui.

Uso:  python3 build.py      (gera as páginas em Site/, mais sitemap.xml e robots.txt)
"""
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "Site"
DOMAIN = "https://sulcodigital.com.br"
TODAY = date.today().isoformat()

WHATSAPP = "5511986435668"
TELEFONE = "+55-11-98643-5668"
INSTAGRAM = "https://www.instagram.com/sulco.digital/"

ORG_ID = DOMAIN + "/#empresa"
ORG = {
    "@type": "ProfessionalService",
    "@id": ORG_ID,
    "name": "Sulco Digital",
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/img/icons/sulco-simbolo-512.png",
    "image": DOMAIN + "/img/og/sulco-digital.png",
    "description": "Criação de sites, SEO, sistemas sob medida, inteligência artificial e marketing digital para negócios de Pilar do Sul e região.",
    "slogan": "A gente prepara o terreno pro seu negócio crescer.",
    "telephone": TELEFONE,
    "address": {"@type": "PostalAddress", "addressLocality": "Pilar do Sul", "addressRegion": "SP", "addressCountry": "BR"},
    "areaServed": [
        {"@type": "City", "name": "Pilar do Sul"},
        {"@type": "AdministrativeArea", "name": "Região de Sorocaba, SP"},
    ],
    "knowsAbout": ["Criação de sites", "SEO", "Sistemas sob medida", "Inteligência artificial", "Marketing digital"],
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
        "opens": "09:00",
        "closes": "18:00",
    }],
    "sameAs": [INSTAGRAM, "https://www.google.com/search?kgmid=/g/11_0yyrwty"],
}

ICONS = {
    "whatsapp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>',
}
_STROKE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
for name, paths in {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "arrow-right": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "arrow-up-right": '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
    "dashboard": '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 10h.01"/><path d="M12 10h.01"/><path d="M16 10h.01"/>',
    "megaphone": '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
    "map-pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    "shield-check": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "at-sign": '<circle cx="12" cy="12" r="4"/><path d="M16 8v5a3 3 0 0 0 6 0v-1a10 10 0 1 0-4 8"/>',
    "smartphone": '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "wallet": '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "repeat": '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
}.items():
    ICONS[name] = _STROKE.format(paths)

WAVE = '<svg class="step__wave" viewBox="0 0 76 12" aria-hidden="true"><path d="M2 6c6-6 12-6 18 0c6 6 12 6 18 0c6-6 12-6 18 0c6 6 12 6 18 0"/></svg>'

NAV = [
    ("Serviços", "/servicos/"),
    ("SEO", "/seo/"),
    ("Projetos", "/projetos/"),
    ("Guias", "/guias/"),
    ("Contato", "/#contato"),
]


def wa_link(msg="Oi, vim pelo site da Sulco Digital."):
    from urllib.parse import quote
    return f"https://wa.me/{WHATSAPP}?text={quote(msg)}"


def read_page(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--(.*?)-->\s*", text, re.S)
    if not m:
        raise SystemExit(f"{path}: falta o comentário com os dados da página")
    meta = json.loads(m.group(1))
    return meta, text[m.end():]


def nav_html(page_path):
    items = []
    for label, href in NAV:
        attr = ""
        if href == page_path:
            attr = ' aria-current="page"'
        elif href != "/" and not href.startswith("/#") and page_path.startswith(href):
            attr = ' class="is-active"'
        items.append(f'        <li><a href="{href}"{attr}>{label}</a></li>')
    return "\n".join(items)


def breadcrumb(crumbs):
    if not crumbs:
        return "", None
    parts = []
    for i, (label, href) in enumerate(crumbs):
        if href and i < len(crumbs) - 1:
            parts.append(f'<a href="{href}">{html.escape(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{html.escape(label)}</span>')
    sep = '<span aria-hidden="true">/</span>'
    nav = f'<nav class="breadcrumb caption" aria-label="Você está em">{sep.join(parts)}</nav>'
    ld = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label,
             **({"item": DOMAIN + href} if href else {})}
            for i, (label, href) in enumerate(crumbs)
        ],
    }
    return nav, ld


def cta(meta):
    title = meta.get("cta_title", 'Bora tirar a sua ideia do papel e fazer <span class="kw">crescer.</span>')
    text = meta.get("cta_text", "Chama no WhatsApp e conta o que você precisa. A gente responde em até um dia útil.")
    link = wa_link(meta.get("cta_msg", "Oi, vim pelo site da Sulco Digital."))
    return f'''<section class="section" id="fale" aria-labelledby="fale-title">
      <div class="wrap">
        <div class="cta-panel">
          <div class="cta-panel__inner" data-theme="dark">
            <h2 id="fale-title" class="h1 cta-band__title">{title}</h2>
            <p class="body-lg">{text}</p>
            <div class="actions">
              <a class="sd-btn sd-btn--accent" href="{link}" target="_blank" rel="noopener">
                {ICONS["whatsapp"]}
                Falar no WhatsApp
              </a>
              <a class="sd-btn sd-btn--secondary" href="/#contato">Prefiro mandar uma mensagem</a>
            </div>
          </div>
        </div>
      </div>
    </section>'''


def expand(content, meta, crumb_html):
    content = content.replace("{{breadcrumb}}", crumb_html)
    content = content.replace("{{wave}}", WAVE)
    content = content.replace("{{cta}}", cta(meta))
    content = re.sub(r"\{\{wa:(.*?)\}\}", lambda m: html.escape(wa_link(m.group(1))), content)
    content = re.sub(r"\{\{icon:([a-z-]+)\}\}", lambda m: ICONS[m.group(1)], content)
    left = re.findall(r"\{\{.*?\}\}", content)
    if left:
        raise SystemExit(f"{meta['path']}: marcador desconhecido {left}")
    return content


def jsonld(meta, crumb_ld, url):
    graph = [ORG]
    for item in meta.get("schema", []):
        item = dict(item)
        item.setdefault("url", url)
        if item.get("@type") in ("Service",):
            item.setdefault("provider", {"@id": ORG_ID})
            item.setdefault("areaServed", "Pilar do Sul e região, SP")
        if item.get("@type") in ("Article", "CreativeWork"):
            item.setdefault("author", {"@id": ORG_ID})
            item.setdefault("publisher", {"@id": ORG_ID})
            item.setdefault("inLanguage", "pt-BR")
        graph.append(item)
    if crumb_ld:
        graph.append(crumb_ld)
    data = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


def render(meta, content, layout, header, footer, floating):
    path = meta["path"]
    url = DOMAIN + path
    crumb_html, crumb_ld = breadcrumb(meta.get("crumbs"))
    body = expand(content, meta, crumb_html)
    page = layout
    repl = {
        "title": html.escape(meta["title"]),
        "og_title": html.escape(meta.get("og_title", meta["title"])),
        "description": html.escape(meta["description"]),
        "url": url,
        "og_type": meta.get("og_type", "website"),
        "robots": meta.get("robots", "index, follow, max-image-preview:large"),
        "jsonld": jsonld(meta, crumb_ld, url),
        "header": header.replace("{{nav}}", nav_html(path)),
        "footer": footer.replace("{{wa}}", wa_link()),
        "float": floating.replace("{{wa}}", wa_link()),
        "content": body.strip(),
        "scripts": "".join(f'\n  <script src="{s}" defer></script>' for s in meta.get("scripts", [])),
    }
    for k, v in repl.items():
        page = page.replace("{{" + k + "}}", v)
    for name, svg in ICONS.items():
        page = page.replace("{{icon:" + name + "}}", svg)
    left = re.findall(r"\{\{.*?\}\}", page)
    if left:
        raise SystemExit(f"{path}: marcador sem valor {left}")
    return page


def main():
    partials = {p.stem: p.read_text(encoding="utf-8") for p in (SRC / "partials").glob("*.html")}
    pages = []
    for src in sorted((SRC / "pages").glob("*.html")):
        meta, content = read_page(src)
        out = OUT / meta["out"] if "out" in meta else OUT / meta["path"].lstrip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(meta, content, partials["layout"], partials["header"], partials["footer"], partials["float"]), encoding="utf-8")
        pages.append(meta)
        print(f"  {meta['path']:45} -> {out.relative_to(ROOT)}")

    urls = [m for m in pages if m.get("sitemap", True)]
    urls.sort(key=lambda m: (m["path"] != "/", m["path"]))
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for m in urls:
        sitemap.append(f"  <url><loc>{DOMAIN}{m['path']}</loc><lastmod>{m.get('updated', TODAY)}</lastmod></url>")
    sitemap.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    print(f"  sitemap.xml ({len(urls)} páginas) e robots.txt")


if __name__ == "__main__":
    main()
