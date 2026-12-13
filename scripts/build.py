"""Build ATG's static pages. Python 3 standard library only; no runtime required."""
from pathlib import Path
from html import escape as e
import json
from urllib.parse import quote
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / 'data/content.json').read_text())
STYLE_VERSION = sha256((ROOT / 'assets/style.css').read_bytes()).hexdigest()[:12]
FONTS_VERSION = sha256((ROOT / 'assets/fonts/fonts.css').read_bytes()).hexdigest()[:12]
SCRIPT_VERSION = sha256((ROOT / 'assets/main.js').read_bytes()).hexdigest()[:12]
FAVICON_VERSION = sha256((ROOT / 'assets/favicon.svg').read_bytes()).hexdigest()[:12]
INTEREST = 'interest/'
APPLICATION = 'application/'
INSTAGRAM = D['links']['Instagram']
LOGO = D['branding']['preferred_white_wordmark']['file']
PAGES = [('index.html','Home'),('prospective-members.html','Membership Experience'),('investment-fund.html','Investment Fund'),('leadership.html','Leadership'),('placement.html','Alumni & Placements')]

def image(asset, alt, cls='', eager=False, extra=''):
    return f'<img src="{asset["file"]}" alt="{e(alt)}" class="{cls}" width="{asset.get("optimized_width",800)}" height="{asset.get("optimized_height",600)}" loading="{"eager" if eager else "lazy"}" {extra}>'

def ext(url, label, cls=''):
    return f'<a class="{cls}" href="{url}"{' target="_blank" rel="noopener"' if url.startswith("http") else ""}>{label}</a>'

def header(page):
    links=''.join(f'<a href="{"./" if path == "index.html" else path}"'+(' aria-current="page"' if path==page else '')+f'>{name}</a>' for path,name in PAGES)
    forms=ext(INTEREST,'W27 Interest Form ↗','button small nav-interest')+ext(APPLICATION,'Application ↗','button small')
    return f'''<a class="skip-link" href="#main">Skip to content</a><header class="site-header">
    <a class="brand" href="./" aria-label="Apex Trading Group home"><span class="brand-mark"><img src="{LOGO}" alt="ATG" width="{D['branding']['preferred_white_wordmark']['optimized_width']}" height="{D['branding']['preferred_white_wordmark']['optimized_height']}"></span><span class="brand-name">APEX<br>TRADING GROUP</span></a>
    <a class="member-signin" href="https://members.atgumich.com/">Member Sign In</a><style>.site-header .member-signin{{display:inline-flex;align-items:center;justify-content:center;white-space:nowrap;border:1px solid #c5ced8;color:#f3f6f9;padding:10px 13px;font:600 11px/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;transition:background .2s,color .2s}}.site-header .member-signin:hover{{background:#c5ced8;color:#0b1d33}}.site-header nav{{margin-left:auto}}@media(max-width:1150px){{.site-header .member-signin{{margin-left:auto}}.site-header nav{{margin-left:0}}}}@media(max-width:480px){{.site-header{{gap:12px}}.site-header .member-signin{{font-size:10px;padding:9px 10px;letter-spacing:.04em}}}}</style>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav"><span>Menu</span><svg width="16" height="12" viewBox="0 0 16 12" aria-hidden="true" focusable="false"><path d="M1 1H15M1 6H15M1 11H15" fill="none" stroke="currentColor" stroke-width="1.25"/></svg></button><nav id="main-nav" aria-label="Main navigation">{links}{forms}</nav></header>'''

def footer(page):
    actions=ext(INTEREST,'W27 Interest Form <span>↗</span>','button')
    if page=='prospective-members.html':
        actions=f'''<div class="prospective-actions">{ext(APPLICATION,'<span>View the application</span><span aria-hidden="true">↗</span>','button')}{ext(INTEREST,'<span>W27 Interest Form</span><span aria-hidden="true">↗</span>','button')}</div>'''
    return f'''<section class="join-band"><div class="wrap join-inner"><div><p class="eyebrow light">Your next chapter</p><h2>Build your future.<br><em>Find your people.</em></h2></div><div><p>Curious about investing? Get to know ATG.</p>{actions}</div></div></section>
    <footer class="site-footer"><div class="wrap footer-main"><a class="footer-brand" href="./"><img src="{LOGO}" alt="Apex Trading Group" width="150" height="80"></a><div><p class="eyebrow light">Explore</p>{''.join(f'<a href="{"./" if path == "index.html" else path}">{name}</a>' for path,name in PAGES)}</div><div><p class="eyebrow light">Get in touch</p>{ext(INSTAGRAM,'Instagram ↗')}{ext(INTEREST,'W27 Interest Form ↗')}{ext(APPLICATION,'Application ↗')}</div></div><div class="wrap footer-bottom"><span>© 2026 Apex Trading Group</span><span>Est. 2014 — Ann Arbor, MI</span><a href="#top">Back to top ↑</a></div></footer>'''

def stats():
    return '''<section id="at-a-glance" class="stats wrap" aria-label="ATG at a glance"><div><strong>60<span>+</span></strong><p>Active members</p></div><div><strong>150<span>+</span></strong><p>Alumni</p></div><div><strong>$25,000</strong><p>Assets under management</p></div><div><strong>100<span>%</span></strong><p>Full-time placement</p></div></section>'''

def pillars(full=False, links=True):
    descriptions=["Put your ideas to work. Research businesses, develop investment theses, and help manage ATG’s $25,000 student-run portfolio.","Learn from members who have been in your shoes, with structured support for recruiting, technical preparation, and career decisions.","Connect with a community that shares an interest in finance—and brings a wide range of backgrounds, hobbies, and experiences to Michigan."]
    cards=''
    for i,p in enumerate(D['pillars']):
        desc=p['source_description'].replace('$10k','$25,000').rstrip('.')+'.' if full else descriptions[i]
        photo=p['photo'] if full else p.get('home_photo',p['photo'])
        position=f'style="object-position:{e(photo["display_position"])}"' if photo.get('display_position') else ''
        cards+=f'''<article class="pillar reveal" id="pillar-{i+1}"><div class="pillar-photo">{image(photo,['ATG members together at a club event','ATG members presenting at the Michigan Ross podium','ATG members socializing'][i],extra=position)}<span>0{i+1}</span></div><div class="pillar-copy"><p class="eyebrow">{['Invest','Develop','Belong'][i]}</p><h3>{e(p['title'])}</h3><p>{e(desc)}</p>{f'<a class="text-link" href="prospective-members.html#pillar-{i+1}">Discover more <span>↗</span></a>' if not full and links else ''}</div></article>'''
    return f'<div class="pillars">{cards}</div>'

def recruitment(show_interest=True):
    events=''
    for item in D['recruitment']['events']:
        date=item.get('date'); detail=item.get('location',item.get('time',''))
        if item.get('alternative_sublabel'): detail += ' · '+item['alternative_sublabel']
        date_markup=f'<time datetime="{date}">{e(item.get("display_date",date))}</time>' if date else '<span class="event-tbd">TBD</span>'
        events+=f'<li class="event">{date_markup}<div><h3>{e(item["title"])}</h3>{f"<p>{e(detail)}</p>" if detail else ""}</div><span class="event-line" aria-hidden="true">—</span></li>'
    return f'''<section class="section recruitment" id="recruitment"><div class="wrap recruitment-layout"><div class="recruitment-intro"><p class="eyebrow">Winter 2027 / Recruitment</p><h2>Winter 2027<br><em>Recruitment Timeline.</em></h2>{ext(INTEREST,'W27 Interest Form <span>↗</span>','button dark') if show_interest else ''}</div><ol class="event-list">{events}</ol></div></section>'''

def gallery():
    photos=''
    for i,p in enumerate(D['gallery']):
        focal=p.get('focal_point',[.5,.5]); pos=f'{focal[0]*100:.1f}% {focal[1]*100:.1f}%'
        photos+=f'''<button class="gallery-photo" data-photo="{p['file']}" data-caption="ATG community · Photo {i+1} of {len(D['gallery'])}" aria-label="Open ATG community photo {i+1}">{image(p,f'ATG members at a club gathering, photo {i+1}',extra=f'style="object-position:{pos}"')}</button>'''
    return f'''<section class="section community-section"><div class="wrap section-heading"><div><p class="eyebrow light">Beyond the portfolio</p><h2>A shared interest.<br><em>A lasting community.</em></h2></div><div class="gallery-controls"><button class="round-button" data-gallery-prev aria-label="Previous club photos">←</button><button class="round-button" data-gallery-next aria-label="Next club photos">→</button></div></div><div class="gallery-track wrap" aria-label="ATG community photos" tabindex="0">{photos}</div><div class="wrap gallery-footer"><p>Moments from life at ATG</p>{ext(INSTAGRAM,'Follow @atgumich <span>↗</span>','text-link')}</div></section><dialog class="lightbox" aria-label="ATG community photo"><button class="lightbox-close" aria-label="Close photo">✕</button><img alt=""><p></p><div class="lightbox-controls"><button data-lightbox-prev aria-label="Previous photo">←</button><button data-lightbox-next aria-label="Next photo">→</button></div></dialog>'''

def logo_grid(home=False):
    logos=D['placement']['logos']
    available={logo['company']:logo for logo in logos+D['placement'].get('additional_logos',[])}
    if home:
        logos=[available[company] for company in D['placement']['home_featured_companies']]
    else:
        logos=[available[company] for company in D['placement']['display_companies']]
    cards=''
    for logo in logos:
        company=e(logo['company'])
        extra='style="filter:brightness(0)"' if logo.get('asset',{}).get('monochrome') else ''
        mark=image(logo['asset'],logo['company'],extra=extra)+f'<span>{company}</span>'
        cls=' firm-logo-wide' if logo.get('wide') else ''
        if logo.get('size'): cls+=' firm-logo-'+logo['size']
        cards+=f'<div class="firm-logo{cls}" title="{company}">{mark}</div>'
    return '<div class="logo-grid'+(' home-logos' if home else '')+'">'+cards+'</div>'

def broader_placements():
    companies=D['placement'].get('broader_careers',[])
    if not companies:return ''
    firms=''.join(f'<li>{e(company)}</li>' for company in companies)
    return f'''<section class="section wrap broader-careers"><div class="section-heading"><div><p class="eyebrow">Beyond financial services</p><h2>Different paths.<br><em>Shared foundations.</em></h2></div></div><ul class="career-firms">{firms}</ul></section>'''

def subhero(kicker,heading,copy,photo=None,caption=''):
    if photo:
        return f'''<section class="subhero photo-subhero"><div class="subhero-sky" aria-hidden="true"></div><div class="wrap subhero-grid"><div><p class="eyebrow light">{kicker}</p><h1>{heading}</h1><p class="lead">{copy}</p></div><figure>{image(photo,caption or 'Apex Trading Group members',eager=True)}{f'<figcaption>{caption}</figcaption>' if caption else ''}</figure></div></section>'''
    return f'''<section class="subhero"><div class="subhero-sky"></div><div class="wrap"><p class="eyebrow light">{kicker}</p><h1>{heading}</h1><p class="lead">{copy}</p></div></section>'''

def home():
    return f'''<section class="hero"><img class="hero-image" src="assets/images/manhattan-blue-hour.jpg" alt="Lower Manhattan and One World Trade Center at blue hour" fetchpriority="high" width="2600" height="1733"><div class="hero-shade"></div><div class="hero-content wrap"><p class="eyebrow light">University of Michigan <span>Est. 2014</span></p><h1>Invest in markets.<br><em>Grow together.</em></h1><p class="hero-intro">Apex Trading Group brings Michigan students together to turn curiosity into conviction—through hands-on investing, shared ambition, and a community that lasts.</p><div class="actions"><a class="button" href="prospective-members.html">The ATG experience <span>↗</span></a><a class="text-link" href="leadership.html">Get to know us <span>→</span></a></div></div><div class="hero-bottom wrap"><a href="#at-a-glance">Explore ATG <span>↓</span></a></div></section>{stats()}
    <section class="section wrap">{logo_grid(True)}<div class="home-placement-link"><a class="text-link" href="placement.html">Explore our placement <span>↗</span></a></div></section>
    <section class="section wrap story"><div class="story-heading reveal"><p class="eyebrow">01 / Our story</p><h2>Built by students.<br><em>For students.</em></h2><a class="text-link" href="leadership.html">Meet Apex Trading Group <span>↗</span></a></div><div class="story-copy reveal"><p class="story-lead">An education in the markets.<br>A community for everything after.</p><p>Founded in 2014, Apex Trading Group is a student-run investment organization at the University of Michigan’s Ross School of Business. Through hands-on portfolio management, equity research, and stock pitches, our members turn classroom learning into real investing experience.</p><p>We learn from one another, challenge each other’s ideas, and support each other’s growth. That shared commitment prepares our members for careers in finance and beyond—and builds connections that last well past Michigan.</p></div></section>
    <section class="section pillars-section"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">02 / Our pillars</p><h2>More than <em>investing.</em></h2></div></div>{pillars()}</div></section>
    {gallery()}
    {recruitment()}'''

def people(entries):
    cards=''
    for person in entries:
        email=person.get('email')
        photo=person['photo']
        styles=[]
        if photo.get('zoom'): styles.append(f"--photo-zoom:{photo['zoom']}")
        if photo.get('position'): styles.append(f"object-position:{photo['position']}")
        photo_style=f'style="{e(";".join(styles))}"' if styles else ''
        linkedin=person.get('linkedin')
        linkedin_icon=(f'<a class="linkedin-icon" href="{e(linkedin)}" target="_blank" rel="noopener noreferrer" aria-label="{e(person["name"])} on LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.45 2H3.55C2.69 2 2 2.68 2 3.52v16.96c0 .84.69 1.52 1.55 1.52h16.9c.86 0 1.55-.68 1.55-1.52V3.52C22 2.68 21.31 2 20.45 2zM7.93 18.75H4.98V9.2h2.95v9.55zM6.45 7.9a1.71 1.71 0 1 1 0-3.42 1.71 1.71 0 0 1 0 3.42zm12.31 10.85h-2.94V14.1c0-1.11-.02-2.53-1.55-2.53-1.55 0-1.79 1.21-1.79 2.45v4.73H9.54V9.2h2.82v1.3h.04c.39-.74 1.35-1.52 2.78-1.52 2.97 0 3.52 1.95 3.52 4.49v5.28z"/></svg></a>') if linkedin else ''
        email_icon=(f'<a class="contact-icon email-icon" href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={quote(email, safe="")}" target="_blank" rel="noopener noreferrer" aria-label="Email {e(person["name"])}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="2.5" y="4.5" width="19" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m3.5 6 8.5 7 8.5-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a>') if email else ''
        cards+=f'''<article class="person reveal"><div class="person-photo">{image(person['photo'],person['name'],extra=photo_style)}</div><div class="person-info"><p>{e(person['role'])}{f"<br>{e(person['secondary_role'])}" if person.get('secondary_role') else ''}</p><h3>{e(person['name'])}</h3><div class="person-links">{linkedin_icon}{email_icon}</div></div></article>'''
    return f'<div class="people-grid">{cards}</div>'

def about():
    return subhero('About Apex Trading Group','Shared ambition.<br><em>Individual potential.</em>','The University of Michigan’s premier student investment organization. Built around real-world experience, professional growth, and the people who make it possible.')+f'''
    <nav class="section-nav wrap" aria-label="About sections"><a href="#executive-board">Executive board ↓</a><a href="#pillars">Our pillars ↓</a><a href="#mentorship">Seniors &amp; alumni ↓</a></nav>
    <section id="executive-board" class="section wrap"><div class="section-heading"><div><p class="eyebrow">The people behind ATG</p><h2>Executive <em>board.</em></h2></div></div>{people(D['board'])}</section>
    <section id="pillars" class="section wrap"><div class="section-heading"><div><p class="eyebrow">Our foundation</p><h2>The ATG <em>pillars.</em></h2></div></div>{pillars(True)}</section>
    <section id="mentorship" class="section wrap mentorship-section"><div class="mentorship-copy"><p class="eyebrow">Seniors &amp; alumni</p><h2>Learn from those<br><em>who’ve been there.</em></h2><p>ATG’s seniors and alumni stay involved in the next generation of members. Through career panels, one-on-one mentorship, and recruiting guidance, they share lessons from internships and full-time roles, help members prepare for interviews, and offer perspective on the paths ahead.</p></div><figure class="mentorship-photo">{image(D['placement']['club_photo'],'ATG members sharing their recruiting experiences at a career panel')}<figcaption>2026 ATG Career Panel: Firms Featured: PJT, Blackstone, UBS, Barclays, Jefferies</figcaption></figure></section>'''

def placement():
    tabs='<div class="year-tabs" role="group" aria-label="Filter placement by class year">'
    default_year='2026'
    panels=''
    for year,entries in D['placement']['recent'].items():
        hidden='' if year==default_year else ' hidden'
        tabs+=f'<button type="button" aria-controls="class-{year}" aria-pressed="{str(year==default_year).lower()}" data-year="{year}" aria-label="Class of {year}">{year}</button>'
        panels+=f'<section class="placement-panel" id="class-{year}" aria-labelledby="class-title-{year}"{hidden}><h3 id="class-title-{year}">Class of {year}</h3><ul>'+''.join(f'<li><span>{e(entry)}</span><span class="placement-dash" aria-hidden="true">—</span></li>' for entry in entries)+'</ul></section>'
    tabs+='</div>'
    return subhero('Placement / Our alumni network','Ambition meets<br><em>opportunity.</em>','Our members go on to work at leading firms in finance and beyond. An enduring alumni network connects every new class with the experience of those who came before.')+f'''
    <section class="section wrap">{logo_grid()}</section>
    <section class="section recent-section" id="recent-placement"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Recent placement</p><h2>Every class.<br><em>New possibilities.</em></h2></div></div>{tabs}{panels}</div></section>'''

def pitch_highlights():
    entries=sorted(D['prospective_members'].get('pitch_highlights',[]), key=lambda p: p['return_percent'] if 'return_percent' in p else (p['closing_price']/p.get('baseline_price',p.get('pitch_price'))-1)*100, reverse=True)
    sections=''
    for group,title in [('selected','Selected pitch highlights'),('recent','Recent pitches')]:
        rows=''
        for p in entries:
            if p.get('highlight_group','recent') != group: continue
            gain=p['return_percent'] if 'return_percent' in p else (p['closing_price']/(p['baseline_price'] if 'baseline_price' in p else p['pitch_price'])-1)*100
            precision=p.get('return_precision',1)
            rows+=f'''<article class="pitch-result"><div><p class="pitch-ticker">{e(p['ticker'])} <span>· {e(p['pitch_term'])}</span></p><h4>{e(p['company'])}</h4></div><div><strong>{gain:+.{precision}f}%</strong><p>{e(p.get('return_label','Return since pitch'))}</p></div></article>'''
        if rows: sections+=f'''<div class="pitch-highlights"><p class="eyebrow">{title}</p>{rows}</div>'''
    return sections

def prospective(show_fund_examples=False):
    sectors=''.join(f'<article class="sector-card"><div class="sector-card-image">{image(s["image"],s["alt"])}<span>0{i+1}</span></div><h3>{e(s["name"])}</h3></article>' for i,s in enumerate(D['prospective_members']['sector_cards']))
    experiences=''
    for i,item in enumerate(D['prospective_members']['experiences']):
        text=item['description'].replace('cold- emailing','cold emailing').replace('bank- specific','bank-specific')
        content=f"<p>{e(text.rstrip('.'))}.</p>"
        if item['title']=='Pitches':
            content+=pitch_highlights()
        elif item['title']=='Sector Teams':
            content+=f'<div class="experience-sectors sector-card-grid">{sectors}</div>'
        elif item['title']=='Education':
            content=('<p>Our comprehensive education program prepares members for recruiting through:</p>'
                     '<ul class="education-points"><li><strong>Freshman-year education:</strong> All six Breaking Into Wall Street (BIWS) guides before the end of freshman year.</li>'
                     '<li><strong>Summer education:</strong> Continued learning that builds on that foundation, so members enter sophomore year prepared for technical interviews and recruiting.</li>'
                     '<li><strong>Recruiting support:</strong> Résumé and cover letter guidance, mock interviews, and networking support.</li></ul>')
        experiences+=f'<details class="experience-row"'+' '+f'><summary><span>0{i+1}</span><h3>{e(item["title"])}</h3><span class="disclosure" aria-hidden="true">+</span></summary>{content}</details>'
    example_links="""<div class=\"fund-examples\"><p><b>Vista Energy [NYSE: VIST]</b><br>Sample Pitch</p><a class=\"button outline\" href=\"assets/resources/vista-energy-sample-pitch.pdf\" download><svg class="office-download-icon" viewBox="0 0 28 28" aria-hidden="true" focusable="false"><path fill="#e8a18b" d="M9 3h14l3 3v18H9z"/><path fill="#d56a47" d="M9 12h17v12H9z"/><rect x="1" y="7" width="17" height="17" rx="2" fill="#b84529"/><text x="9.5" y="19.5" text-anchor="middle" fill="white" font-family="Arial,sans-serif" font-size="12" font-weight="700">P</text></svg><span>Download Pitch Deck</span></a><a class=\"button outline\" href=\"assets/resources/vista-energy-sample-model.xlsx\" download><svg class="office-download-icon" viewBox="0 0 28 28" aria-hidden="true" focusable="false"><path fill="#e8a18b" d="M9 3h14l3 3v18H9z"/><path fill="#d56a47" d="M9 12h17v12H9z"/><rect x="1" y="7" width="17" height="17" rx="2" fill="#b84529"/><text x="9.5" y="19.5" text-anchor="middle" fill="white" font-family="Arial,sans-serif" font-size="12" font-weight="700">P</text></svg><span>Download Pitch Deck</span></a><a class="button outline" href="assets/resources/vista-energy-sample-model.xlsx" download><svg class="office-download-icon" viewBox="0 0 28 28" aria-hidden="true" focusable="false"><path fill="#82c9a3" d="M9 3h14l3 3v18H9z"/><path fill="#228755" d="M9 12h17v12H9z"/><rect x="1" y="7" width="17" height="17" rx="2" fill="#17683f"/><text x="9.5" y="19.5" text-anchor="middle" fill="white" font-family="Arial,sans-serif" font-size="12" font-weight="700">X</text></svg><span>Download DCF Model</span></a></div>""" if show_fund_examples else ''
    page = subhero('Prospective members','Your curiosity.<br><em>Our collective edge.</em>','The ATG experience connects practical investing, personal mentorship, and a community ready to grow with you.')+f'''
    <section class="section wrap experience-layout"><div class="experience-list"><h2 class="experience-title">New member <em>experience.</em></h2>{experiences}</div></section>
    <section class="section sector-grid-section" id="investment-sectors"><div class="wrap sector-grid-layout"><div class="desk-section-content"><div class="sector-grid-intro"><p class="eyebrow light">Sector teams</p><h2>Six investment<br><em>desks.</em></h2><p>Members develop investment pitches and present them to our 60-person club. The Investment Committee votes on which ideas to add to ATG’s $25,000 fund.</p></div><div class="sector-card-grid">{sectors}</div></div><div class="fund-summary"><div class="fund-visual"><p class="eyebrow light">Assets under management</p><strong>$25,000</strong><div class="fund-desks"><p>Six investment desks</p><div class="desk-symbols" aria-label="Six investment desks"><span tabindex="0">TMT</span><span tabindex="0">FIXED INCOME</span><span tabindex="0">HEALTHCARE</span><span tabindex="0">INDUSTRIALS</span><span tabindex="0">REGAL</span><span tabindex="0">GLOBAL EQUITIES</span></div></div></div>{example_links}</div></div></section>
    {recruitment(show_interest=False)}'''
    if not show_fund_examples:
        start=page.index('<section class="section sector-grid-section"')
        finish=page.index('<section class="section recruitment"', start)
        mentorship=about()[about().index('<section id="mentorship"'):]
        restored=f'''<section class="section pillars-section"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">The ATG experience</p><h2>More than <em>investing.</em></h2></div></div>{pillars(links=False)}</div></section>{gallery()}{mentorship}'''
        page=page[:start]+restored+page[finish:]
    return page



def interest_page():
    return subhero('Winter 2027 / Recruitment','Get to know<br><em>ATG.</em>','Join our interest list for updates on recruitment events and application details.')+'''<section class="section wrap interest-section"><div class="interest-intro"><p class="eyebrow">Winter 2027</p><h2>Stay in<br><em>the loop.</em></h2><p>Let us know you’re interested. Confirmation will be sent to your email address.</p></div><form class="interest-form" id="interest-form" method="post" target="interest-result" action=""><div class="interest-fields"><label>First name<input name="first_name" autocomplete="given-name" maxlength="80" required></label><label>Last name<input name="last_name" autocomplete="family-name" maxlength="80" required></label><label>Uniqname<input name="uniqname" autocomplete="username" pattern="[A-Za-z][A-Za-z0-9]{1,7}" maxlength="8" aria-describedby="uniq-hint" required><small id="uniq-hint">Your confirmation will be sent to uniqname@umich.edu.</small></label><label>College<select name="college" required><option value="">Select your college</option><option>Ross</option><option>Engineering</option><option>LSA</option><option>Other</option></select></label><label>Major<input name="major" maxlength="120" required></label><label>Grade<select name="grade" required><option value="">Select your grade</option><option>Freshman</option><option>Sophomore</option><option>Exchange</option></select></label></div><label class="interest-honeypot" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label><input type="hidden" name="origin"><input type="hidden" name="request_id"><button class="button dark" type="submit">Join the interest list <span aria-hidden="true">↗</span></button><p class="interest-status" role="status" aria-live="polite"></p></form><iframe class="interest-response" name="interest-result" title="Form submission result"></iframe></section><script src="assets/interest.js" defer></script>'''

def application_page():
    return subhero('Winter 2027 / Recruitment','Applications<br><em>Winter 2027.</em>','Applications for Winter 2027 will open in mid January.') + '''<section class="application-timeline"><div class="wrap"><div class="application-timeline-heading"><p class="eyebrow">Winter 2027 / Recruitment</p><h2>What to <em>expect.</em></h2></div><div class="application-timeline-grid"><article><p class="application-timeline-date">Mid January</p><h3>Applications open</h3><p>The Winter 2027 application will open in mid January.</p></article><article><p class="application-timeline-date">Late January</p><h3>Interviews</h3><p>Selected applicants will be invited to interview with ATG.</p></article><article><p class="application-timeline-date">Late January – Early February</p><h3>Offers extended</h3><p>New members will be welcomed into the ATG community.</p></article></div></div></section>'''

def leadership():
    existing=about()
    hero=existing.split('<nav class="section-nav',1)[0].replace('The University of Michigan’s premier student investment organization. Built around real-world experience, professional growth, and the people who make it possible.', 'Meet the student leaders who guide ATG’s investment fund, education, professional development, and community.')
    board=existing[existing.index('<section id="executive-board"'):existing.index('<section id="pillars"')]
    return hero+board

def investment_fund():
    existing=prospective(show_fund_examples=True)
    sectors=existing[existing.index('<section class="section sector-grid-section"'):existing.index('<section class="section recruitment"')]
    return subhero('Investment fund','The ATG<br><em>fund.</em>','Members develop investment pitches and present them to our 60-person club. The Investment Committee votes on which ideas to add to ATG’s $25,000 fund.')+sectors+f'<section class="section wrap">{pitch_highlights()}</section>'

def alumni_placement():
    existing=about()
    mentorship=existing[existing.index('<section id="mentorship"'):]
    return placement()+mentorship

DESCRIPTIONS={
 'index.html':'Built by students, for students. Apex Trading Group is a student investment organization at the University of Michigan’s Ross School of Business.',
 'leadership.html':'Meet the executive board of Apex Trading Group at the University of Michigan.',
 'investment-fund.html':'Explore ATG investment sectors and pitch highlights.',
 'about.html':'Meet the executive board of Apex Trading Group at the University of Michigan.',
 'placement.html':'Explore Apex Trading Group’s alumni network, firm placements, and recent placement for the classes of 2026, 2027, and 2028.',
 'prospective-members.html':'Discover the ATG new member experience, six investment sectors, and Winter 2027 recruitment schedule.'}

def document(page,title,content):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0b1d33"><title>{title} — Apex Trading Group | University of Michigan</title><meta name="description" content="{e(DESCRIPTIONS.get(page,DESCRIPTIONS['index.html']))}"><link rel="icon" type="image/svg+xml" sizes="any" href="assets/favicon.svg?v={FAVICON_VERSION}"><link rel="stylesheet" href="assets/fonts/fonts.css?v={FONTS_VERSION}"><link rel="stylesheet" href="assets/style.css?v={STYLE_VERSION}"></head><body id="top">{header(page)}<main id="main">{content}</main>{footer(page)}<script src="assets/main.js?v={SCRIPT_VERSION}" defer></script></body></html>'''

def clean_page_links(html):
    for name in ('about','team-1','leadership','investment-fund','placement','prospective-members','interest','application'):
        html=html.replace(f'href="{name}.html',f'href="{name}/')
    return html

for path,title,render in [('index.html','Home',home),('about.html','About',about),('leadership.html','Leadership',leadership),('investment-fund.html','Investment Fund',investment_fund),('placement.html','Alumni & Placements',alumni_placement),('prospective-members.html','Membership Experience',prospective),('interest.html','W27 Interest Form',interest_page),('application.html','Applications',application_page)]:
    (ROOT/path).write_text(clean_page_links(document(path,title,render())))

# Preserve the original Wix slugs on both project and custom-domain Pages sites.
for alias,target in [('team-1','about.html'),('about','about.html'),('placement','placement.html'),('prospective-members','prospective-members.html'),('leadership','leadership.html'),('investment-fund','investment-fund.html'),('interest','interest.html'),('application','application.html')]:
    folder=ROOT/alias;folder.mkdir(exist_ok=True)
    text=(ROOT/target).read_text().replace('<head>','<head><base href="../">',1).replace('href="#',f'href="{target.removesuffix(chr(46)+"html")}/#')
    (folder/'index.html').write_text(text)
(ROOT/'team-1.html').write_text((ROOT/'about.html').read_text())
(ROOT/'.nojekyll').touch()
notfound=document('404.html','Page not found','<section class="subhero"><div class="wrap"><p class="eyebrow light">404 / Page not found</p><h1>Let’s get you<br><em>back on track.</em></h1><div class="actions"><a class="button" href="./">Return home →</a></div></div></section>')
notfound=notfound.replace('<head>','<head><base href="https://tejprattipati.github.io/apex-trading-website/">',1).replace('href="#','href="./#')
(ROOT/'404.html').write_text(notfound)
print('Built pages, legacy URL aliases, and 404 page.')
