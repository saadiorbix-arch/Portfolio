"""Generates the structure pages. Run from repo root: python3 _dev/build_pages.py"""
import re, os
src = open('contact.html').read()
SOCIALS = re.search(r'<div class="footer-socials">.*?</div>\s*</div>', src, re.S).group(0)
SOCIALS = SOCIALS[:SOCIALS.rfind('</div>')]  # drop the extra closing div of brand column
LOREM = 'Dummy copy. This text holds the place of real content so layout, spacing and reading width can be judged first.'
BRAND = '''<span class="brand-logo-long">Sadiul Alam</span><span class="brand-logo-short" aria-hidden="true">SA<svg class="anthropic-slash" viewBox="0 0 16 24"><path d="M9.57 24L0 0H5.25L14.82 24H9.57Z"/></svg></span>'''
ARROW = '<svg class="btn-arrow-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def nav(active):
    a = lambda h, t, k: f'<a href="{h}" class="nav-link{" active" if active==k else ""}">{t}</a>'
    return f'''<nav class="site-nav"><a href="/" class="brand-logo" aria-label="Sadiul Alam">{BRAND}</a>
<button class="nav-burger" aria-label="Menu">&#9776;</button>
<div class="nav-links">{a("/case-studies/","Case Studies","cases")}{a("/services/","Services","services")}
<div class="nav-dd"><button aria-haspopup="true" class="nav-link{" active" if active in ("blogs","tools") else ""}">Resources &#9662;</button><div class="nav-dd-menu"><a href="/blogs/">Blogs</a><a href="/tools/">Free Tools</a></div></div>
{a("/about/","About","about")}{a("/contact/","Contact","contact")}
<a href="/contact/" class="btn btn-primary">Book a call</a></div></nav>'''
FOOT = f'''<footer class="site-footer"><div><div class="brand-logo" style="margin-bottom:12px">{BRAND}</div>
<p class="footer-desc">Senior Organic Growth Strategist &amp; Technical SEO Consultant engineering scalable inbound pipeline for B2B SaaS and venture-backed tech companies.</p>
{SOCIALS}</div>
<div><div class="footer-col-title">Services</div><ul class="footer-links"><li><a href="/services/ai-content-writing/">AI-Accelerated Content Writing</a></li><li><a href="/services/content-audit-refresh/">Content Audit &amp; Refresh</a></li></ul></div>
<div><div class="footer-col-title">Approach</div><ul class="footer-links"><li><a href="/case-studies/">Case Studies</a></li><li><a href="/about/">About Sadiul</a></li><li><a href="/work-process/">Work Process</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><div class="footer-col-title">Resources</div><ul class="footer-links"><li><a href="/blogs/">Blogs</a></li><li><a href="/tools/">Free Tools</a></li></ul></div></footer>
<div class="footer-bottom"><div>&copy; 2026 Sadiul Alam. All rights reserved.</div><div class="footer-bottom-links"><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/editorial-standard/">Editorial Standard</a></div></div>'''
BAR = '<div class="preview-bar">Structure draft &middot; dummy content <a href="/site-structure/">Site structure</a></div>'

def page(path, title, active, body, desc=''):
    d = os.path.join('.', path.strip('/'))
    os.makedirs(d, exist_ok=True)
    crumbs = ''
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Sadiul Alam</title><meta name="description" content="{desc or title}">
<link rel="icon" type="image/svg+xml" href="https://sadiulalam.com/wp-content/themes/sadiul-growth-theme/assets/images/favicon.svg">
<link rel="stylesheet" href="/assets/site.css"></head><body>{BAR}<div class="container">{nav(active)}<main>{body}</main>{FOOT}</div><script src="/assets/site.js"></script></body></html>'''
    open(os.path.join(d, 'index.html'), 'w').write(html)

def crumbs(*items):
    out = '<li class="breadcrumbs-item"><a href="/" class="breadcrumbs-link">Home</a></li>'
    for i, (t, h) in enumerate(items):
        out += '<li class="breadcrumbs-divider" aria-hidden="true">/</li>'
        out += f'<li class="breadcrumbs-item active" aria-current="page">{t}</li>' if i == len(items)-1 else f'<li class="breadcrumbs-item"><a href="{h}" class="breadcrumbs-link">{t}</a></li>'
    return f'<nav aria-label="Breadcrumb" class="breadcrumbs-list-wrap"><ol class="breadcrumbs-list">{out}</ol></nav>'
def hero(eyebrow, h1, p, btns=''):
    return f'<header class="cta-hero"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{p}</p>{btns}</header>'
def sec(eb, h, inner, p=''):
    return f'<section class="section"><div class="section-head"><span class="eyebrow">{eb}</span><h2>{h}</h2>{"<p>"+p+"</p>" if p else ""}</div>{inner}</section>'
CTA = '<section class="cta-box"><h2>Ready to grow organic pipeline?</h2><p>Tell me about your product and goals. I reply within 48 hours.</p><div class="btn-row"><a class="btn btn-primary" href="/contact/">Book a call</a><a class="btn btn-ghost" href="https://wa.me/8801744420669" target="_blank" rel="noopener">WhatsApp</a><a class="btn btn-ghost" href="mailto:sadiul.writes@gmail.com">Email</a></div></section>'
def card(t, d, href, tag=None, thumb=False, cta='Read more'):
    return f'<div class="card">{"<div class=thumb>Image</div>" if thumb else ""}{"<span class=pill>"+tag+"</span>" if tag else ""}<h3><a href="{href}">{t}</a></h3><p>{d}</p><a class="card-link" href="{href}">{cta} &rarr;</a></div>'
def plain(t, d='Dummy text.'): return f'<div class="card"><h3>{t}</h3><p>{d}</p></div>'

SERV = [('AI-Accelerated Content Writing', '/services/ai-content-writing/', 'Search-led articles produced faster with AI drafting and human editing.'),
        ('Content Audit &amp; Refresh', '/services/content-audit-refresh/', 'Find what to fix, merge or retire, then refresh pages that already rank.')]
CASES = [('B2B SaaS comparison engine', '/case-studies/b2b-saas/', 'B2B SaaS', 'Dummy result summary for this case study.'),
         ('eCommerce catalog rewrite', '/case-studies/ecommerce-growth/', 'eCommerce', 'Dummy result summary for this case study.')]
POSTS = [('How to plan a content calendar around search demand', '/blogs/content-calendar/', '12 Jan 2026'),
         ('A simple content audit checklist', '/blogs/content-audit-checklist/', '28 Jan 2026')]
sc = ''.join(card(t, d, h, 'Service') for t, h, d in SERV)
cc = ''.join(card(t, d, h, g, True, 'View case study') for t, h, g, d in CASES)
pc = ''.join(card(t, 'Dummy summary of the article in two lines so the card has realistic height.', h, dt, True) for t, h, dt in POSTS)
STEPS = '<div class="steps">' + ''.join(plain(x) for x in ['Discover', 'Plan', 'Produce', 'Measure']) + '</div>'
STATS = '<div class="stats">' + ''.join(f'<div><div class="stat-n">{n}</div><div class="stat-l">Metric label</div></div>' for n in ['+000%', '$0.0M', '00', '0x']) + '</div>'

# Services
page('services', 'Services', 'services', crumbs(('Services', '')) + hero('Services', 'Two ways to work together', 'Dummy overview of the services and who each one is for.') + f'<section class="section"><div class="grid grid-2">{sc}</div></section>' + sec('Process', 'How it works', STEPS) + CTA)
for t, h, d in SERV:
    page(h.strip('/'), t.replace('&amp;', '&'), 'services', crumbs(('Services', '/services/'), (t, '')) + hero('Service', t, d, '<div class="btn-row"><a class="btn btn-primary" href="/contact/">Book a call</a></div>') +
         sec('What you get', 'Deliverables', '<div class="grid grid-3">' + ''.join(plain(f'Deliverable {i}', LOREM) for i in 'abc') + '</div>') +
         sec('Best fit', 'Who this is for', f'<div class="prose"><p>{LOREM}</p></div>') +
         sec('FAQ', 'Common questions', '<div class="prose faq"><details><summary>Question one?</summary><p>Dummy answer.</p></details><details><summary>Question two?</summary><p>Dummy answer.</p></details></div>') + CTA)
# Case studies
page('case-studies', 'Case Studies', 'cases', crumbs(('Case Studies', '')) + hero('Case studies', 'Results from real organic growth work', 'Dummy intro for the case study index.') + f'<section class="section"><div class="grid grid-2">{cc}</div></section>' + CTA)
for t, h, g, d in CASES:
    page(h.strip('/'), t, 'cases', crumbs(('Case Studies', '/case-studies/'), (t, '')) + hero(g + ' &middot; Case study', t, d) + f'<section class="section">{STATS}</section>' +
         f'<section class="section"><div class="prose"><h2>The challenge</h2><p>{LOREM}</p><h2>The approach</h2><p>{LOREM}</p><ul><li>Dummy step one</li><li>Dummy step two</li><li>Dummy step three</li></ul><h2>The result</h2><p>{LOREM}</p></div></section>' +
         '<section class="section"><p class="quote-big">&ldquo;Dummy client quote about the outcome.&rdquo;</p><p class="quote-by">Client Name, Role</p></section>' + CTA)
# Blogs
page('blogs', 'Blogs', 'blogs', crumbs(('Resources', ''), ('Blogs', '')) + hero('Blogs', 'Notes on content, SEO and organic growth', 'Dummy intro for the blog index.') + f'<section class="section"><div class="grid grid-2">{pc}</div></section>' + CTA)
for t, h, dt in POSTS:
    page(h.strip('/'), t, 'blogs', crumbs(('Blogs', '/blogs/'), (t, '')) + hero(dt + ' &middot; 6 min read', t, '') +
         f'<section class="section"><div class="prose"><p>{LOREM}</p><h2>First section heading</h2><p>{LOREM}</p><p>{LOREM}</p><h2>Second section heading</h2><p>{LOREM}</p><ul><li>Dummy point one</li><li>Dummy point two</li></ul></div></section>' + CTA)
# Tools
page('tools', 'Free Tools', 'tools', crumbs(('Resources', ''), ('Free Tools', '')) + hero('Free tools', 'Free tools for content teams', 'Dummy intro. Small utilities people can use without signing up.') +
     '<section class="section"><div class="grid grid-3">' + ''.join(f'<div class="card"><span class="pill">Tool</span><h3>Tool {n}</h3><p>Dummy description.</p><a class="card-link" href="#">Open tool &rarr;</a></div>' for n in ['one', 'two']) + '<div class="card"><span class="pill">Coming soon</span><h3>Tool three</h3><p>Dummy description.</p></div></div></section>' + CTA)
# About
page('about', 'About', 'about', crumbs(('About', '')) + hero('About', 'Hi, I am Sadiul Alam', 'Dummy bio headline: one sentence on your background and who you help.') +
     f'<section class="section"><div class="grid grid-2"><div class="thumb" style="aspect-ratio:4/5">Photo placeholder</div><div class="prose" style="margin:0"><p>{LOREM}</p><p>{LOREM}</p><h2>What I believe</h2><ul><li>Dummy principle one</li><li>Dummy principle two</li><li>Dummy principle three</li></ul><a class="btn btn-primary" href="/work-process/">See my work process {ARROW}</a></div></div></section>' +
     sec('Experience', 'Where I have worked', '<div class="logo-row"><span>Company One</span><span>Company Two</span><span>Company Three</span></div>') + CTA)
# Work process
page('work-process', 'Work Process', 'about', crumbs(('Work Process', '')) + hero('Work process', 'How we work together', 'Dummy intro to the process.') + f'<section class="section">{STEPS}</section>' + CTA)
# Legal
for p, t in [('privacy', 'Privacy'), ('terms', 'Terms'), ('editorial-standard', 'Editorial Standard')]:
    page(p, t, '', crumbs((t, '')) + hero('Policy', t, '') + f'<section class="section"><div class="prose"><p>{LOREM}</p><h2>Section heading</h2><p>{LOREM}</p><h2>Section heading</h2><p>{LOREM}</p></div></section>')
# Contact (keeps the existing form styling)
page('contact', 'Contact', 'contact', crumbs(('Contact', '')) + hero('Contact', "Let's discuss your product's organic growth", 'Pick whichever way is easiest. I reply within 48 hours.') + '''<section class="subscribe-row" id="booking"><div class="slider-testimonail-wrap"><div class="card-testim-wrap"><div class="quote-text">"Dummy testimonial. One strong sentence from a client about the result and the working style."</div><div class="quote-author"><div class="author-info"><div class="author-name">Client Name</div><div class="author-title">Role at Company</div></div></div></div>
<div class="direct-contacts-box"><div class="direct-header">Direct Lines</div><div class="direct-pills-row"><a href="mailto:sadiul.writes@gmail.com" class="direct-channel-btn"><span>sadiul.writes@gmail.com</span></a><a href="https://wa.me/8801744420669" target="_blank" rel="noopener" class="direct-channel-btn"><span>WhatsApp</span></a><a href="https://linkedin.com/in/sadiulalam" target="_blank" rel="noopener" class="direct-channel-btn"><span>LinkedIn</span></a></div><span class="sla-badge"><span class="sla-dot"></span>Will reply within 48h</span></div></div>
<div class="subscribe-box"><form onsubmit="handleFormSubmit(event)"><div class="form-group-row"><div class="form-group-input"><label for="FullName" class="contact-us-label">Full name</label><input id="FullName" class="contact-us-input" placeholder="Your name" required></div><div class="form-group-input"><label for="Company" class="contact-us-label">Your company</label><input id="Company" class="contact-us-input" placeholder="Your company"></div></div>
<div class="form-group-input full"><label for="Email" class="contact-us-label">E-mail</label><input id="Email" type="email" class="contact-us-input" placeholder="Your e-mail" required></div>
<div class="form-group-input full"><label for="Description" class="contact-us-label">How can I help?</label><textarea id="Description" class="contact-us-textarea" placeholder="Tell me about your product..." required></textarea></div>
<div class="form-group-input full"><label for="CameFrom" class="contact-us-label">How did you hear about me?</label><select id="CameFrom" class="contact-us-select"><option>LinkedIn</option><option>Google / Search</option><option>Referral</option><option>AI engine</option><option>Other</option></select></div>
<div class="submit-button-wrap"><button type="submit" class="btn btn-primary submit-call-btn">Book a call</button></div><div class="form-success-box" id="formOk"><div class="success-h">Thanks!</div><div class="success-p">Dummy confirmation. The real form will be connected later.</div></div></form></div></section>''')
# Site structure doc
rows = [('/', 'Home', 'index.html (existing file, not yet restyled)', 'Existing scroll-reveal home page', 'Logo'), ('/case-studies/', 'Case Studies', '', 'Hero, 2 case cards, CTA', 'Main nav, footer'),
 ('/case-studies/b2b-saas/', 'Case study: B2B SaaS', '', 'Hero, stats, challenge, approach, result, quote, CTA', 'Case Studies'), ('/case-studies/ecommerce-growth/', 'Case study: eCommerce', '', 'Same template', 'Case Studies'),
 ('/services/', 'Services', '', 'Hero, 2 service cards, process, CTA', 'Main nav'), ('/services/ai-content-writing/', 'AI-Accelerated Content Writing', '', 'Hero, deliverables, best fit, FAQ, CTA', 'Services, footer'),
 ('/services/content-audit-refresh/', 'Content Audit &amp; Refresh', '', 'Same template', 'Services, footer'), ('/blogs/', 'Blogs', '', 'Hero, 2 post cards, CTA', 'Resources menu, footer'),
 ('/blogs/content-calendar/', 'Blog post 1', '', 'Hero, article, CTA', 'Blogs'), ('/blogs/content-audit-checklist/', 'Blog post 2', '', 'Same template', 'Blogs'),
 ('/tools/', 'Free Tools', '', 'Hero, tool cards, CTA', 'Resources menu, footer'), ('/about/', 'About', '', 'Hero, photo and bio, principles, experience, CTA', 'Main nav, footer'),
 ('/work-process/', 'Work Process', '', 'Hero, 4 steps, CTA', 'Footer'), ('/contact/', 'Contact', '', 'Direct lines, form', 'Main nav, footer'),
 ('/privacy/', 'Privacy', '', 'Text page', 'Footer bar'), ('/terms/', 'Terms', '', 'Text page', 'Footer bar'), ('/editorial-standard/', 'Editorial Standard', '', 'Text page', 'Footer bar')]
tr = ''.join(f'<tr><td><a href="{u}"><code>{u}</code></a></td><td>{n}</td><td>{s}</td><td>{w}</td></tr>' for u, n, _, s, w in rows)
page('site-structure', 'Site Structure', '', crumbs(('Site structure', '')) + hero('Documentation', 'Site structure', f'{len(rows)} pages, based on the Page Structure Skeleton outline.') +
     f'<section class="section"><div class="scroll-x"><table class="doc"><tr><th>URL</th><th>Page</th><th>Sections</th><th>Reached from</th></tr>{tr}</table></div></section>' +
     sec('Navigation', 'Header and footer', '<div class="grid grid-2"><div class="card"><h3>Top bar</h3><p>Logo (/), Case Studies, Services, Resources (Blogs, Free Tools), About, Contact. Desktop: one bar. Tablet: compact bar. Mobile: logo and hamburger menu with the Book a call button.</p></div><div class="card"><h3>Footer</h3><p>Brand and socials, Services, Approach, Resources, bottom bar with copyright, Privacy, Terms, Editorial Standard. Desktop: 4 columns. Tablet: 2 columns. Mobile: stacked.</p></div></div>') +
     sec('Open questions', 'To decide', '<div class="card"><p>1. Home page: rebuild with the new header and footer?<br>2. Pricing, old Blog and old nav pages are still in the repo. Remove them?<br>3. Which Free Tools will exist?<br>4. Final fonts and accent colour (the draft keeps the existing look).<br>5. Booking tool for Book a call.</p></div>'))
print('done')
