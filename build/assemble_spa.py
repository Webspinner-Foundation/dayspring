#!/usr/bin/env python3
"""Assemble the Dayspring design SPA: one self-contained, portable HTML file.

Inputs (all in the repo):
  docs/requirements.html      requirements (draft 3)
  build/part6-public.html     Part 6, the public face
  build/part7-discipline.html Part 7, Agile / DevOps / Platform Engineering
  docs/architecture.html      architecture (draft 1), with its diagram
  docs/JOURNAL.md             the developer's journal
  build/hotspots.json         the four scenes, their hotspots and modal text with sources
  assets/background.jpg, assets/scenes/*.jpg   embedded as data: URIs

Output: dist/dayspring-design.html  (no external requests of any kind)

Deterministic: the same inputs always produce the same file. No model is called here.
"""
import base64, html, json, os, re, sys
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
read = lambda *a: open(P(*a), encoding="utf-8").read()

# Named references used by Parts 6 and 7, numbered after the requirements' own sources.
EXTRA_REFS = [
    ("gh-wiki", "GitHub Docs: About wikis (Markdown and other markup pages)", "https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis"),
    ("gitleaks", "Gitleaks: secret scanner for git repositories (MIT)", "https://github.com/gitleaks/gitleaks"),
    ("zen", "GoRules ZEN Engine: business rules engine (MIT)", "https://github.com/gorules/zen"),
    ("wsjf", "Scaled Agile Framework: Weighted Shortest Job First", "https://framework.scaledagile.com/wsjf"),
    ("cargo-deny", "cargo-deny: licence, advisory and source checks for Rust dependencies", "https://github.com/EmbarkStudios/cargo-deny"),
    ("rustsec", "RustSec Advisory Database and cargo-audit", "https://rustsec.org/"),
    ("notarize", "Apple: Notarizing macOS software before distribution", "https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution"),
    ("cyclonedx", "CycloneDX: software bill of materials standard", "https://cyclonedx.org/"),
    ("gitea-actions", "Gitea Actions overview (compatible with GitHub Actions)", "https://docs.gitea.com/usage/actions/overview"),
    ("dora", "DORA: the four key software delivery metrics", "https://dora.dev/guides/dora-metrics-four-keys/"),
    ("temporal", "Temporal documentation: durable workflows", "https://docs.temporal.io/"),
    ("mise", "mise: development tool and runtime version manager", "https://mise.jdx.dev/"),
    ("just", "just: a command runner (manual)", "https://just.systems/man/en/"),
    ("cucumber", "cucumber-rs: Cucumber testing framework for Rust (Gherkin scenarios)", "https://github.com/cucumber-rs/cucumber"),
    ("proptest", "proptest: property testing for Rust", "https://github.com/proptest-rs/proptest"),
    ("tauri-webdriver", "Tauri 2: WebDriver testing (no WKWebView driver on macOS)", "https://v2.tauri.app/develop/tests/webdriver/"),
    ("wdio-tauri", "WebdriverIO: Tauri platform support (embedded provider on macOS)", "https://webdriver.io/docs/desktop-testing/tauri/platform-support"),
]


def data_uri(path, mime="image/jpeg"):
    return f"data:{mime};base64," + base64.b64encode(open(P(path), "rb").read()).decode()


def main_of(doc):
    m = re.search(r"<main[^>]*>(.*)</main>", doc, re.S)
    if not m:
        sys.exit("no <main> found")
    body = m.group(1)
    body = re.sub(r"<nav class=\"toc\".*?</nav>", "", body, flags=re.S)
    body = re.sub(r"<footer.*?</footer>", "", body, flags=re.S)
    # the SPA supplies the glass panel; inner sections must not draw a second one
    body = re.sub(r'(<section\b[^>]*?)\s+class="panel"', r"\1", body)
    return body


def prefix_ids(frag, pre):
    frag = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{pre}{m.group(1)}"', frag)
    frag = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m.group(1)}"', frag)
    return frag


def balance_sections(frag):
    """Close any <section> left open by a cut, and drop stray closers, so parts can never nest."""
    out, depth = [], 0
    for tok in re.split(r"(<section\b[^>]*>|</section>)", frag):
        if tok.startswith("<section"):
            depth += 1
        elif tok == "</section>":
            if depth == 0:
                continue
            depth -= 1
        out.append(tok)
    res = "".join(out) + "</section>" * depth
    # a cut can leave a section with nothing in it; drop it
    return re.sub(r"<section\b[^>]*>\s*</section>", "", res)


def split_sources(frag, heading_word="Sources"):
    """Cut the document's own Sources section out; return (body, sources_html)."""
    m = re.search(r"<h2[^>]*>(?:\d+\.\s*)?" + heading_word + r"\b.*?</h2>(.*)$", frag, re.S)
    if not m:
        return frag, ""
    return balance_sections(frag[: m.start()]), balance_sections(m.group(1))


def build_requirements():
    body = main_of(read("docs", "requirements.html"))
    body, sources = split_sources(body)
    # Parts 6 and 7 go before the Recommendations.
    p6 = read("build", "part6-public.html").replace("<h2>Part 6 — ", "<h2>16. Part 6: ")
    p7 = read("build", "part7-discipline.html").replace("<h2>Part 7 — ", "<h2>17. Part 7: ")
    rec = re.search(r"<h2[^>]*>\s*\d*\.?\s*Recommendations", body)
    if not rec:
        sys.exit("requirements: no Recommendations heading")
    body = body[: rec.start()] + p6 + p7 + body[rec.start():]
    # Number the named references after the existing ones.
    n = max([int(x) for x in re.findall(r'id="ref-(\d+)"', sources)] or [0])
    extra = []
    for key, title, url in EXTRA_REFS:
        if f"#ref-{key}" not in body:
            continue
        n += 1
        body = re.sub(rf'<a href="#ref-{re.escape(key)}">\[[^\]]+\]</a>', f'<a href="#ref-{n}">[{n}]</a>', body)
        extra.append(f'<li id="ref-{n}">{html.escape(title)}. <a href="{url}">{html.escape(url)}</a></li>')
    sources = re.sub(r"</ol>\s*$", "", sources.strip())
    sources = re.sub(r"</ol>(?!.*</ol>)", "", sources, flags=re.S) + "\n" + "\n".join(extra) + "\n</ol>"
    # requirement ids, prefixed so they cannot collide with the architecture's
    return prefix_ids(body, "req-"), prefix_ids(sources, "req-")


def build_architecture():
    body = main_of(read("docs", "architecture.html"))
    body, sources = split_sources(body)
    return prefix_ids(body, "arch-"), prefix_ids(sources, "arch-")


def build_journal():
    md = read("docs", "JOURNAL.md")
    md = re.sub(r"^# .*\n", "", md, count=1)  # the SPA supplies its own heading
    out = markdown.markdown(md, extensions=["extra", "sane_lists"])
    out = out.replace("<h2>", '<h3 class="day">').replace("</h2>", "</h3>")
    return out


def build_scenes(spots_doc):
    figs, picture_sources = [], {}
    for si, sc in enumerate(spots_doc["scenes"]):
        markers, legend = [], []
        for k, sp in enumerate(sc["spots"], 1):
            sid = f"{sc['id']}-{sp['id']}"
            label = html.escape(sp["label"])
            markers.append(
                f'<button class="spot" style="left:{sp["x"]}%;top:{sp["y"]}%" data-spot="{sid}" '
                f'aria-label="{k}. {label}"><span>{k}</span></button>')
            legend.append(f'<li><button class="legend-btn" data-spot="{sid}"><span class="n">{k}</span>{label}</button></li>')
            for s in sp.get("sources", []):
                picture_sources.setdefault(s["url"], s["title"])
        figs.append(f'''
<figure class="scene" id="scene-{sc['id']}">
  <div class="frame">
    <img src="{data_uri(sc['image'])}" alt="{html.escape(sc['alt'])}" width="1664" height="928" loading="{'eager' if si == 0 else 'lazy'}" decoding="async">
    {''.join(markers)}
  </div>
  <figcaption><span class="scene-title">{html.escape(sc['title'])}</span> {html.escape(sc.get('caption', ''))}</figcaption>
  <ol class="legend">{''.join(legend)}</ol>
</figure>''')
    return "\n".join(figs), picture_sources


def modal_data(spots_doc):
    data = {}
    for sc in spots_doc["scenes"]:
        ids = [f"{sc['id']}-{sp['id']}" for sp in sc["spots"]]
        for i, sp in enumerate(sc["spots"]):
            sid = ids[i]
            data[sid] = {
                "scene": sc["title"], "n": i + 1, "of": len(ids),
                "kicker": sp.get("kicker", sc["title"]), "title": sp.get("title", sp["label"]),
                "body": sp["body"], "sources": sp.get("sources", []),
                "prev": ids[i - 1] if i > 0 else None, "next": ids[i + 1] if i + 1 < len(ids) else None,
            }
    return data


def main():
    spots_doc = json.load(open(P("build", "hotspots.json")))
    req, req_src = build_requirements()
    arch, arch_src = build_architecture()
    journal = build_journal()
    scenes, pic_src = build_scenes(spots_doc)
    modals = modal_data(spots_doc)
    pic_list = "\n".join(f'<li>{html.escape(t)}. <a href="{u}">{html.escape(u)}</a></li>' for u, t in sorted(pic_src.items(), key=lambda kv: kv[1].lower()))
    tpl = read("build", "spa-template.html")
    out = (tpl.replace("{{BACKGROUND}}", data_uri("assets/background.jpg"))
              .replace("{{SCENES}}", scenes)
              .replace("{{REQUIREMENTS}}", req)
              .replace("{{ARCHITECTURE}}", arch)
              .replace("{{JOURNAL}}", journal)
              .replace("{{REQ_SOURCES}}", req_src)
              .replace("{{ARCH_SOURCES}}", arch_src)
              .replace("{{PIC_SOURCES}}", f'<ul class="src">{pic_list}</ul>')
              .replace("{{MODALS}}", json.dumps(modals, ensure_ascii=False).replace("</", "<\\/")))
    if len(re.findall(r"<section\b", out)) != out.count("</section>"):
        sys.exit("unbalanced <section> tags: a part would nest inside another")
    left = re.findall(r"\{\{[A-Z_]+\}\}", out)
    if left:
        sys.exit(f"unfilled placeholders: {left}")
    if re.search(r'(src|href)="(https?:)?//(?!)', out) and re.search(r'<(script|link|img)[^>]+(src|href)="https?://', out):
        sys.exit("an external script, stylesheet or image would be loaded; the SPA must be self-contained")
    os.makedirs(P("dist"), exist_ok=True)
    open(P("dist", "dayspring-design.html"), "w", encoding="utf-8").write(out)
    print(f"dist/dayspring-design.html  {len(out)/1e6:.2f} MB  scenes={len(spots_doc['scenes'])} modals={len(modals)}")


if __name__ == "__main__":
    main()
