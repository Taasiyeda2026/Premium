"""Premium poster logo-header acceptance: frame geometry, school logo shrink, draft persist, PDF."""
import os
from pathlib import Path
import fitz
from playwright.sync_api import sync_playwright

out = Path('test-results/poster-header')
out.mkdir(parents=True, exist_ok=True)
artifacts = Path('/opt/cursor/artifacts')
artifacts.mkdir(parents=True, exist_ok=True)
url = os.getenv('POSTER_TEST_URL', 'http://127.0.0.1:8765/premium%20web/posterpremium.html')
chrome = os.getenv('CHROMIUM_PATH', '/usr/local/bin/google-chrome')

ROUND_SVG = 'data:image/svg+xml;base64,' + __import__('base64').b64encode(
    '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120"><circle cx="60" cy="60" r="55" fill="#1d4ed8"/><text x="60" y="68" text-anchor="middle" fill="white" font-size="28" font-family="Arial">BS</text></svg>'.encode()
).decode()
WIDE_SVG = 'data:image/svg+xml;base64,' + __import__('base64').b64encode(
    b'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="80"><rect width="240" height="80" rx="8" fill="#0f766e"/><text x="120" y="48" text-anchor="middle" fill="white" font-size="22" font-family="Arial">School Wide</text></svg>'
).decode()
TALL_SVG = 'data:image/svg+xml;base64,' + __import__('base64').b64encode(
    b'<svg xmlns="http://www.w3.org/2000/svg" width="60" height="160"><rect width="60" height="160" fill="#7c3aed"/><text x="30" y="90" text-anchor="middle" fill="white" font-size="16" font-family="Arial" transform="rotate(-90 30 90)">TALL</text></svg>'
).decode()

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=chrome, args=['--no-sandbox'])
    errors = []
    page = browser.new_page(viewport={'width': 1400, 'height': 1200})
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.once('dialog', lambda d: d.dismiss())
    page.goto(url, wait_until='networkidle')
    page.evaluate("() => { document.body.classList.remove('panel-open'); fitPreview(); layoutLogoHeader(); }")
    page.wait_for_timeout(200)

    # Default: frame on, no school logo, Taasiyeda present
    metrics = page.evaluate("""() => {
      const area=G('logo-header'), poster=G('poster');
      const pr=poster.getBoundingClientRect(), ar=area.getBoundingClientRect();
      const scale=pr.width/poster.offsetWidth;
      return {
        rightGap:(pr.right-ar.right)/scale,
        topGap:(ar.top-pr.top)/scale,
        height:ar.height/scale,
        width:ar.width/scale,
        frameOn:area.classList.contains('is-frame-on'),
        dividerHidden:G('logo-header-divider').hidden,
        schoolHidden:G('school-logo-box').hidden,
        svgPaths:G('logo-header-svg').querySelectorAll('path').length,
        colorInputs:G('tab-design').querySelectorAll('input[type=color]').length,
        draft:collectDraft().design.logoHeader
      };
    }""")
    assert metrics['frameOn'] and metrics['dividerHidden'] and metrics['schoolHidden'], metrics
    assert abs(metrics['rightGap'] - 8) < 1.5 and abs(metrics['topGap'] - 8) < 1.5, metrics
    assert abs(metrics['height'] - 72) < 1.5, metrics
    assert metrics['width'] < 140 and metrics['svgPaths'] >= 2, metrics
    assert metrics['colorInputs'] == 6, metrics  # bg, border, q, t, frame fill, frame stroke
    assert metrics['draft']['show'] is True and metrics['draft']['opacity'] == 92, metrics
    page.locator('#poster').screenshot(path=str(artifacts / 'premium_logo_header_after_taasi_only.png'))
    page.screenshot(
        path=str(artifacts / 'premium_logo_header_after_corner.png'),
        clip={
            'x': page.locator('#poster').bounding_box()['x'] + page.locator('#poster').bounding_box()['width'] - 280,
            'y': page.locator('#poster').bounding_box()['y'],
            'width': 280,
            'height': 160,
        },
    )

    # Round school logo
    page.evaluate("""src => schoolLogo(src)""", ROUND_SVG)
    page.wait_for_timeout(150)
    round_m = page.evaluate("""() => {
      const area=G('logo-header'), school=G('school-logo-box'), div=G('logo-header-divider');
      return {w:area.offsetWidth,h:area.offsetHeight,schoolW:school.offsetWidth,schoolH:school.offsetHeight,div:!div.hidden,school:!school.hidden};
    }""")
    assert round_m['school'] and round_m['div'], round_m
    assert round_m['schoolH'] <= 52 and round_m['schoolW'] <= 96, round_m
    assert round_m['w'] > metrics['width'], round_m
    page.locator('#poster').screenshot(path=str(artifacts / 'premium_logo_header_after_with_school.png'))

    # Wide school logo shrinks into max width
    page.evaluate("""src => schoolLogo(src)""", WIDE_SVG)
    page.wait_for_timeout(150)
    wide_m = page.evaluate("""() => ({areaW:G('logo-header').offsetWidth,schoolW:G('school-logo-box').offsetWidth,schoolH:G('school-logo-box').offsetHeight,max:220})""")
    assert wide_m['areaW'] <= wide_m['max'] + 1, wide_m
    assert wide_m['schoolW'] <= 96 and wide_m['schoolH'] <= 52, wide_m

    # Tall school logo
    page.evaluate("""src => schoolLogo(src)""", TALL_SVG)
    page.wait_for_timeout(150)
    tall_m = page.evaluate("""() => ({schoolW:G('school-logo-box').offsetWidth,schoolH:G('school-logo-box').offsetHeight})""")
    assert tall_m['schoolH'] <= 52 and tall_m['schoolW'] <= 96, tall_m
    page.locator('#poster').screenshot(path=str(artifacts / 'premium_logo_header_after_tall_school.png'))

    # Frame off shrinks treatment; glow can be set
    page.evaluate("""() => { G('logo-frame-show').value='off'; applyDesign(); setGlow('logo','light'); }""")
    off_m = page.evaluate("""() => ({frameOff:G('logo-header').classList.contains('is-frame-off'),glow:G('logo-box').classList.contains('glow-light'),svgDisplay:getComputedStyle(G('logo-header-svg')).display})""")
    assert off_m['frameOff'] and off_m['glow'] and off_m['svgDisplay'] == 'none', off_m

    # Frame on forces glow off
    page.evaluate("""() => { G('logo-frame-show').value='on'; applyDesign(); }""")
    on_m = page.evaluate("""() => ({frameOn:G('logo-header').classList.contains('is-frame-on'),glow:G('logo-box').classList.contains('glow-light'),draft:collectDraft().design.logoHeader})""")
    assert on_m['frameOn'] and not on_m['glow'], on_m
    assert on_m['draft']['show'] is True, on_m

    # Draft round-trip without school logo field on old drafts stays compatible
    page.evaluate("""() => schoolLogo(null)""")
    draft = page.evaluate("""() => { const d=collectDraft(); delete d.design.logoHeader; return d; }""")
    page.evaluate("""d => applyDraft(d)""", draft)
    page.wait_for_timeout(100)
    compat = page.evaluate("""() => ({show:G('logo-frame-show').value, opacity:G('logo-frame-opacity').value, school:G('school-logo-box').hidden})""")
    assert compat['show'] == 'on' and compat['opacity'] == '92' and compat['school'], compat

    # Persist logoHeader explicitly
    page.evaluate("""() => {
      G('logo-frame-color').value='#eef2f7';
      G('logo-frame-stroke').value='#334155';
      logoHeaderStrokeManual=true;
      G('logo-frame-opacity').value='80';
      G('logo-frame-ornament').value='off';
      applyDesign();
    }""")
    saved = page.evaluate('() => collectDraft()')
    page.evaluate("""d => applyDraft(d)""", saved)
    page.wait_for_timeout(100)
    restored = page.evaluate("""() => ({
      color:G('logo-frame-color').value, stroke:G('logo-frame-stroke').value,
      opacity:G('logo-frame-opacity').value, ornament:G('logo-frame-ornament').value,
      ornamentOff:G('logo-header').classList.contains('is-ornament-off'),
      draft:collectDraft().design.logoHeader
    })""")
    assert restored['color'] == '#eef2f7' and restored['stroke'] == '#334155', restored
    assert restored['opacity'] == '80' and restored['ornament'] == 'off' and restored['ornamentOff'], restored

    # Restore defaults for PDF visual
    page.evaluate("""async (src) => {
      G('logo-frame-show').value='on'; G('logo-frame-ornament').value='on';
      G('logo-frame-color').value='#f3f6fa'; logoHeaderStrokeManual=false;
      G('logo-frame-stroke').value=G('border-color').value; G('logo-frame-opacity').value='92';
      G('poster-project').value='מיזם לבדיקת הידר לוגו'; updateCounterFor(G('poster-project'));
      await schoolLogo(src);
      applyDesign(); fitPreview();
    }""", ROUND_SVG)
    page.wait_for_timeout(200)
    page.locator('#poster').screenshot(path=str(artifacts / 'premium_logo_header_after_full.png'))
    page.pdf(path=str(out / 'premium-logo-header.pdf'), prefer_css_page_size=True, print_background=True)
    with fitz.open(out / 'premium-logo-header.pdf') as doc:
        assert len(doc) == 1
        assert abs(doc[0].rect.width - 595.28) < 1 and abs(doc[0].rect.height - 841.89) < 1
        doc[0].get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(artifacts / 'premium_logo_header_pdf_render.png')

    # Physical anchoring independent of document dir
    rtl = page.evaluate("""() => {
      const before=G('logo-header').getBoundingClientRect();
      document.documentElement.setAttribute('dir','ltr');
      document.body.setAttribute('dir','ltr');
      layoutLogoHeader();
      const after=G('logo-header').getBoundingClientRect();
      const poster=G('poster').getBoundingClientRect();
      document.documentElement.setAttribute('dir','rtl');
      document.body.setAttribute('dir','rtl');
      layoutLogoHeader();
      return {beforeRight:poster.right-before.right, afterRight:poster.right-after.right};
    }""")
    assert abs(rtl['beforeRight'] - rtl['afterRight']) < 2, rtl

    assert not errors, errors
    browser.close()
    print('PASS: Premium logo-header acceptance (frame, school sizes, draft, PDF, physical right)')
