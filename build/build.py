#!/usr/bin/env python3
"""Builds the static site into ../site from the content below.

Usage: python3 build.py [--base-url https://omniotics.com]
Everything is plain HTML/CSS/JS; the output folder can be uploaded to any static host.
"""
import html, json, os, shutil, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'site')
BASE = 'https://omniotics.com'
PREVIEW = '--preview' in sys.argv
if PREVIEW:
    OUT = os.path.join(os.path.dirname(HERE), 'preview')
if '--base-url' in sys.argv:
    BASE = sys.argv[sys.argv.index('--base-url') + 1].rstrip('/')

NAME = 'Steven Johnson'
SITE = 'Omniotics'
EMAIL_USER, EMAIL_DOMAIN = 'steven.johnson', 'omniotics.com'
LINKEDIN = 'https://www.linkedin.com/in/StevenJohnsonMEME'
TAGLINE = 'Mechanical and systems engineer'
DESC = ('Steven Johnson is a mechanical and systems engineer with eight years of machine, fixture and '
        'product design experience, now a graduate student in Systems Engineering at the University of Virginia.')

e = html.escape
SEARCH_META = ('<meta name="claude:search" content="A private preview of a personal engineering portfolio website. '
               'It has a home page with project cards, case study pages with photo galleries, a research page and a printable web resume. '
               'Clean light layout with a teal accent and a faint grid, like a spec sheet.">')

# ---------------------------------------------------------------- icons
ICON = {
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'in': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.84-2.05 3.78-2.05 4.04 0 4.79 2.66 4.79 6.12V21h-4v-5.5c0-1.31-.02-3-1.83-3-1.83 0-2.11 1.43-2.11 2.9V21H9z"/></svg>',
 'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'gear': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>',
 'nodes': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 6h9M6.3 8.2l4.4 7.6M17.7 8.2l-4.4 7.6"/></svg>',
 'beaker': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7.5 15h9"/></svg>',
 'print': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="7"/></svg>',
}
MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="var(--accent)"/>'
        '<circle cx="16" cy="16" r="8.5" fill="none" stroke="var(--accent-ink)" stroke-width="2.6"/>'
        '<circle cx="22" cy="10" r="3" fill="var(--accent-ink)"/></svg>')

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#0a6b66"/>'
           '<circle cx="16" cy="16" r="8.5" fill="none" stroke="#fff" stroke-width="2.6"/><circle cx="22" cy="10" r="3" fill="#fff"/></svg>')

# ---------------------------------------------------------------- content
PROJECTS = [
 dict(slug='calibration-station', title='Portable sensor calibration station', short='Calibration station',
      org='CEVA, Inc.', years='2021 to 2023', area='Test fixture design',
      teaser='A passive, portable fixture that swings motion sensors through 180 degrees for calibration.',
      result='Validated to 0.01°, at about 90% less than comparable fixtures',
      card='calibration-3', tags=['80/20 extrusion', 'Electromagnets', 'Fixture design'],
      problem=['The motion-sensing software team needed a way to rotate motion sensors through exactly 180 degrees during calibration.',
               'The brief was to keep cost and complexity low without giving up accuracy.'],
      approach=['Built the frame from 80/20 extruded aluminum, so it could be assembled, adjusted and modified without custom machining.',
                'Used electromagnets to hold the rotating stage firmly at each end position, so the repeatable stops come from the fixture rather than the operator.',
                'Added shock absorbers so the stage arrives at each stop without impact.',
                'Left motors out entirely: the station is moved by hand and held by the magnets, which keeps the part count and the controls simple.'],
      outcome='The station is fully portable, needs no motors, and was validated to 0.01 degrees. It cost about 90% less than alternatives of similar precision.',
      skills=['Concept to fabrication', 'Precision fixturing', 'Design for low cost', 'Validation testing'],
      images=[('calibration-1', 'Bare frame: 80/20 extrusion on a rotating ring, with carry handles'),
              ('calibration-2', 'During assembly, with the electromagnet wiring and indicator lights'),
              ('calibration-3', 'Finished station with a sensor board mounted at the center')]),
 dict(slug='headphone-latency', title='Headphone motion-to-sound latency rig', short='Headphone latency testing',
      org='CEVA, Inc.', years='2021 to 2023', area='Test rig and measurement',
      teaser='A test rig that measures the delay between head movement and the spatial-audio (HRTF) response in headphones.',
      result='Motor output validated to under 1 ms; HRTF response to under 10 ms',
      card='headphone-3', tags=['3D printing', 'Motion control', 'Audio test'],
      problem=['Head-tracked spatial audio only feels right if the sound responds quickly to head motion.',
               'The team needed to measure the latency between a physical movement and the headphones\' HRTF effect, which meant mounting headphones rigidly on prosthetic ear microphones on a moving rig.'],
      approach=['Designed 3D-printed flexible straps that conform to the shape of each headset, so different headphones could be mounted without custom parts.',
                'Added a rotary dial tensioner to set the clamping force precisely and repeatably.',
                'Checked the motor controller\'s analog output against a potentiometer, so the motion reference itself could be trusted before measuring the headphones.'],
      outcome='The motor controller output was validated to under 1 ms, and the HRTF effect was validated to under 10 ms for the best-performing chips.',
      skills=['Test rig design', 'Measurement validation', 'Flexible 3D-printed parts', 'Cross-team support'],
      images=[('headphone-1', 'A headset strapped to the head simulator with printed straps'),
              ('headphone-2', 'Rotation stage gearing, with test leads on the motor controller output'),
              ('headphone-3', 'Over-ear headset held by printed straps and a rotary tensioner')]),
 dict(slug='pcb-pliers', title='Parallel-action PCB separating pliers', short='PCB pliers',
      org='CEVA, Inc.', years='2021 to 2023', area='Hand tool design',
      teaser='A hand tool that separates stacked circuit boards without bending their connector pins.',
      result='Separated and reconnected boards with no connector damage',
      card='pliers-2', tags=['Mechanism design', 'Iterative prototyping', '3D printing'],
      problem=['Stacked circuit boards were being pried apart by hand, which bends the connector pins.',
               'The team needed a tool that pulls the boards straight apart.'],
      approach=['Looked at parallel-action pliers for inspiration, since their jaws stay parallel as they open.',
                'Built and tested a series of printed prototypes, shown in the lineup above.',
                'Prioritized durability, and added steel tips held by interlocking bolts where the tool meets the board.'],
      outcome='The final design was robust and easily separated (and reconnected) boards without damage to the connectors.',
      skills=['Mechanism design', 'Rapid prototyping', 'Design for durability', 'User-centered tooling'],
      images=[('pliers-1', 'The prototype lineup'),
              ('pliers-2', 'Final design with steel tips and interlocking bolts')]),
 dict(slug='coil-holder', title='Sheet metal coil lifting hook', short='Sheet metal coil holder',
      org='Artazn, LLC', years='2016 to 2019', area='Material handling',
      teaser='A high-strength lifting hook for moving heavy metal coils between mandrels.',
      result='Carries a full coil, with handles and a locking bar added for safety',
      card='coil-3', tags=['Weldment', 'Material handling', 'Safety'],
      problem=['Operators needed to transfer sheet metal coils between mandrels.',
               'The hook had to carry the coil from its center without touching the mandrel.'],
      approach=['Designed an A-frame weldment that supports the coil on both sides of the mandrel.',
                'Added angles under the mandrel edges so the A-frame cannot catch underneath.'],
      outcome='The hook works as intended and supports the weight of the coil. Handles and a locking bar were added for safety and ease of use.',
      skills=['Structural design', 'Weldment design', 'Operator safety', 'Shop-floor collaboration'],
      images=[('coil-1', 'The hook seated in the coil\'s center, clear of the mandrel'),
              ('coil-2', 'The A-frame hook hanging from the hoist'),
              ('coil-3', 'Lifting a full coil')]),
 dict(slug='coin-turner', title='Multi-axis coin turner', short='Multi-axis coin turner',
      org='Artazn, LLC', years='2016 to 2019', area='Production machine design',
      teaser='A guide that turns coins about two perpendicular axes at production speed, so they stop jamming.',
      result='A printed part that kept production running for two weeks',
      card='coin-1', tags=['High-speed handling', '3D printing', 'Wear testing'],
      problem=['One machine step needed coins turned about two perpendicular axes, and coins were jamming there.',
               'The finished turner had to run at about 15 coins per second as part of the machine design.'],
      approach=['Made a 3D-printed proof of concept to prove the geometry quickly.',
                'Explored electroplating options to improve the printed part\'s wear resistance.',
                'Followed with interchangeable steel tooling for long-term use.'],
      outcome='The printed design was durable enough to keep production running for two weeks until the interchangeable steel tooling was ready.',
      skills=['Machine design', 'Rapid prototyping', 'Wear and materials', 'Keeping production running'],
      images=[('coin-1', 'The 3D-printed proof of concept, with coins in the channel'),
              ('coin-2', 'A printed part prepared for plating trials'),
              ('coin-3', 'Printed turner halves')]),
 dict(slug='machine-guarding', title='Machine guarding program', short='Machine guarding',
      org='Artazn, LLC', years='2016 to 2019', area='Safety engineering',
      teaser='Retrofitting existing equipment with guarding and getting new installations safety-approved before production.',
      result='Operators protected from pinch points, with interlocks where applicable',
      card='guarding-1', tags=['OSHA compliance', 'Retrofit design', 'Interlocks'],
      problem=['Existing equipment needed to be upgraded and retrofitted with machine guarding.',
               'New installations needed proper guarding and safety approval before production could begin.'],
      approach=['Worked closely with the safety department to make sure the guarding meets OSHA requirements.',
                'Worked with maintenance so the guarding can be removed easily when the machine needs service.'],
      outcome='The guarding protects operators from pinch points and other hazards, and includes interlocks where applicable.',
      skills=['Human-centered safety', 'OSHA requirements', 'Design for maintenance', 'Stakeholder coordination'],
      images=[('guarding-1', 'Retrofit guarding on existing equipment'),
              ('guarding-2', 'A mesh guard panel'),
              ('guarding-3', 'A guard over a sprocket drive\'s pinch point')]),
]

EXPERIENCE = [
 dict(when='Aug 2025 to present', title='Graduate student and researcher', org='University of Virginia, Charlottesville, VA',
      bullets=['ME in Systems Engineering, 4.00 GPA.',
               'Research in the Claure Lab: building simulated robot tasks for a hospital emergency department.',
               'Coursework in systems engineering, human factors and optimization.']),
 dict(when='Oct 2021 to Jul 2023', title='Mechanical Engineer', org='CEVA, Inc., Rockville, MD',
      bullets=['Provided hardware support for software development, including fixtures, enclosures and motion systems.',
               'Managed projects from concept to part design, technical drawings, sourcing and 3D printing.',
               'Made sure solutions met functional needs, stayed within budget and kept to schedule.',
               'Worked with packaging, artwork, rendering, testing, and motion sensors and controllers.']),
 dict(when='May 2020 to May 2021', title='Volunteer English Teacher', org='Hanoi, Vietnam',
      bullets=['Created lesson plans, including games, and taught over 500 hours of classes for children and young adults.']),
 dict(when='Oct 2016 to Aug 2019', title='Mechanical Engineer', org='Artazn, LLC, Greeneville, TN',
      bullets=['Increased production capacity by 25%, improved quality and safety, and kept to OSHA and EPA requirements.',
               'Made diameter inspection 10 times faster by integrating a line scanner into the quality inspection machine.',
               'Developed a high-speed (15 coins per second) coin turner critical to the machine design.',
               'Worked with welding, plating, annealing, casting, pressing, machining and optical inspection.']),
 dict(when='Dec 2013 to Sep 2016', title='Mechanical Engineer', org='American Accessories International, LLC, Knoxville, TN',
      bullets=['Led international manufacturing of high-volume (over 300,000 pieces) consumer electronics: design for manufacturing, safety testing and certification, production validation, quality inspection and fulfillment.',
               'Worked with the design firm, factory and client to find and fix the cause of a 5% product defect rate.',
               'Worked with plastic injection molding, high-pressure die casting, machining, plating and SMT assembly.']),
]

EDUCATION = [
 ('ME, Systems Engineering', 'University of Virginia', 'Aug 2025 to present', 'GPA 4.00'),
 ('ME, Mechanical and Aerospace Engineering', 'University of Virginia', 'Aug 2020 to Aug 2021', 'GPA 3.91'),
 ('BS, Mechanical Engineering', 'University of Virginia', 'Aug 2011 to May 2014', 'GPA 3.57'),
]
COURSES = ['Introduction to Systems Engineering', 'Human Factors', 'Optimization (SYS 6003)', 'MATLAB multibody analysis project']

PERSONAL = [
 ('Bluetooth SOS device', 'A prototype Bluetooth Low Energy SOS communication protocol for nightlife safety.'),
 ('E-Nable prosthetic hand', 'Customized and assembled an E-Nable prosthetic arm and hand, with articulating fingers, for a coworker.'),
 ('Impact-resistant glasses', 'Worked with a coworker to design an impact-resistant glasses frame with built-in side shields for a neighbor.'),
 ('Jet board', 'Assembled and tested a user-controllable PVC jet board that redirects a jet ski\'s output stream to fly.'),
]

SKILLS = [
 ('gear', 'Mechanical design', ['Certified SolidWorks Expert, 8 years of frequent professional use', 'Fixtures, enclosures, motion systems and production tooling', 'Design for manufacturing at volumes over 300,000 units', 'Comfortable in Inventor and similar CAD tools']),
 ('nodes', 'Systems and people', ['Graduate training in systems engineering, human factors and optimization', 'Safety-first design, including OSHA machine guarding', 'Root-cause work across design firm, factory and client', 'Simulation of robots in hospital settings']),
 ('beaker', 'Build and test', ['3D printing, surface finishing and laser cutting', 'Breadboarding and soldering', 'Python, MATLAB, Arduino and Java', 'Validation to sub-millisecond and 0.01° levels']),
]

# Research section text. Kept general on purpose: the lab work is unpublished.
RESEARCH = dict(
 title='Robots in the emergency department',
 lab='Claure Lab, University of Virginia',
 summary=('Emergency departments are crowded, time-pressured and full of equipment. I am helping build a '
          'simulated emergency department where robot tasks can be defined, attempted and checked automatically.'),
 points=['Modeling realistic, physically simulated hospital equipment, such as rolling carts, bins with working lids and supply shelving.',
         'Writing task definitions with automatic success checks, so different robots can be compared on the same tasks.',
         'Scripting reference solutions and rendering them to video, to show what a successful run looks like.',
         'Keeping the people in mind: tasks are set in a busy department where staff and patients share the space with the robot.'],
 tools=['NVIDIA Isaac Sim', 'Python', 'USD scene assembly', 'Physics simulation'],
)

# ---------------------------------------------------------------- layout helpers
def email_link(cls='btn', label='Email me', icon=True):
    ic = ICON['mail'] if icon else ''
    return (f'<a class="{cls}" href="#contact" data-u="{EMAIL_USER}" data-d="{EMAIL_DOMAIN}">{ic}'
            f'<span>{e(label)}</span></a>')

def page(path, title, desc, body, current='', og_image='/assets/og.jpg', extra_head='', jsonld=None):
    depth = path.count('/')
    root = '../' * depth
    canon = BASE + '/' + (path[:-len('index.html')] if path.endswith('index.html') else path)
    nav_items = [('Work', 'index.html#work', 'work'), ('Research', 'research.html', 'research'),
                 ('About', 'index.html#about', 'about'), ('Resume', 'resume.html', 'resume')]
    nav = ''.join(f'<a href="{root}{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for t, h, k in nav_items)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>' if jsonld else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
{SEARCH_META if (PREVIEW and path == 'index.html') else ''}
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta name="author" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME} | {SITE}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a6b66">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="stylesheet" href="{root}assets/site.css">
{extra_head}{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{root}index.html">{MARK}<span>{NAME}<small>{SITE}</small></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">{nav}{email_link('btn', 'Contact', icon=False)}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>&copy; {datetime.date.today().year} {NAME}. omniotics.com</span>
    <span><a href="{LINKEDIN}" rel="me noopener">LinkedIn</a> &middot; <a href="{root}resume.html">Resume</a> &middot; <a href="#main">Back to top</a></span>
  </div>
</footer>
<script src="{root}assets/site.js" defer></script>
</body>
</html>
'''

def img(name, alt, root='', sm=True, eager=False, w=None, h=None):
    src = f'{root}assets/img/{name}{"-sm" if sm else ""}.jpg'
    load = 'eager' if eager else 'lazy'
    return f'<img src="{src}" alt="{e(alt)}" loading="{load}" decoding="async"{f" width=\"{w}\" height=\"{h}\"" if w else ""}>'

def research_svg():
    # A generic schematic, not the lab's actual floor plan.
    return '''<svg viewBox="0 0 560 380" role="img" aria-labelledby="edsvg-t" style="display:block;width:100%;height:auto;color:var(--ink)">
<title id="edsvg-t">Schematic of a simulated emergency department: a robot travels from the supply room down the hallway to a patient bay, pushing a cart.</title>
<defs><pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="var(--grid)" stroke-width="1"/></pattern></defs>
<rect width="560" height="380" fill="url(#g)"/>
<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" opacity=".85">
<rect x="30" y="30" width="500" height="320" rx="6"/>
<path d="M30 160H90M130 160H200M240 160H335M375 160H455M495 160H530M30 230H120M160 230H250M290 230H370M410 230H530"/>
<path d="M150 30V160M290 30V160M420 30V160M200 230V350M330 230V350"/>
</g>
<g font-family="ui-monospace, Menlo, monospace" font-size="12" fill="var(--muted)" letter-spacing="1">
<text x="48" y="58">SUPPLY</text><text x="168" y="58">EXAM</text><text x="308" y="58">BAY 1</text><text x="438" y="58">BAY 2</text>
<text x="48" y="258">TRAUMA</text><text x="218" y="258">STATION</text><text x="348" y="258">BAY 3</text>
<text x="420" y="218" fill="var(--accent)">HALLWAY</text>
</g>
<g fill="var(--surface-2)" stroke="currentColor" stroke-width="1.6" opacity=".9">
<rect x="44" y="76" width="16" height="64"/><rect x="66" y="76" width="16" height="64"/>
<rect x="320" y="80" width="60" height="30" rx="4"/><rect x="450" y="80" width="60" height="30" rx="4"/><rect x="350" y="290" width="60" height="30" rx="4"/>
<rect x="60" y="280" width="70" height="34" rx="4"/><rect x="226" y="276" width="76" height="22" rx="3"/>
</g>
<path d="M110 118 V176 Q110 195 130 195 H335 Q355 195 355 176 V126" fill="none" stroke="var(--accent)" stroke-width="3" stroke-dasharray="7 7"/>
<g transform="translate(250 195)"><rect x="-34" y="-12" width="26" height="24" rx="3" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2"/>
<circle r="13" fill="var(--accent)"/><path d="M-4 -5l9 5-9 5z" fill="var(--accent-ink)"/></g>
<circle cx="110" cy="118" r="6" fill="var(--accent)"/><circle cx="355" cy="126" r="7" fill="none" stroke="var(--accent)" stroke-width="3"/>
</svg>'''

# ---------------------------------------------------------------- pages
def home():
    p_by = {p['slug']: p for p in PROJECTS}
    cards = ''.join(f'''
    <a class="card" href="work/{p["slug"]}.html">
      <div class="img">{img(p["card"], p["images"][[i[0] for i in p["images"]].index(p["card"])][1])}</div>
      <div class="body">
        <span class="label" style="margin:0">{e(p["org"])}</span>
        <h3>{e(p["short"])}</h3>
        <p>{e(p["teaser"])}</p>
        <div class="result">{e(p["result"])}</div>
      </div>
    </a>''' for p in PROJECTS)
    skills = ''.join(f'''<div class="box"><div class="icon">{ICON[ic]}</div><h3>{e(t)}</h3><ul>{''.join(f"<li>{e(x)}</li>" for x in items)}</ul></div>''' for ic, t, items in SKILLS)
    tl = ''.join(f'''<li><span class="when">{e(x["when"])}</span><h3>{e(x["title"])}</h3><div class="org">{e(x["org"])}</div><ul>{''.join(f"<li>{e(b)}</li>" for b in x["bullets"])}</ul></li>''' for x in EXPERIENCE)
    edu = ''.join(f'<div class="box"><h3>{e(d)}</h3><div class="muted">{e(s)} &middot; {e(w)}{(" &middot; " + e(g)) if g else ""}</div></div>' for d, s, w, g in EDUCATION)
    courses = ''.join(f'<span class="tag">{e(c)}</span>' for c in COURSES)
    personal = ''.join(f'<div class="box"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in PERSONAL)
    r = RESEARCH
    body = f'''
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap">
    <div>
      <span class="label">{TAGLINE}</span>
      <h1 id="hero-title">I design hardware that works for the <span>people around it</span>.</h1>
      <p class="lede">I'm Steven Johnson. I spent eight years designing fixtures, production machines and consumer products, from the factory floor to motion-sensing labs. Now I'm a graduate student in Systems Engineering at the University of Virginia, building simulated robot tasks for hospital emergency departments.</p>
      <div class="cta">
        <a class="btn" href="#work">See my work {ICON["arrow"]}</a>
        <a class="btn ghost" href="resume.html">{ICON["doc"]} Resume</a>
        {email_link('btn ghost', 'Email', True)}
      </div>
    </div>
    <div class="hero-figure" aria-hidden="true">
      <div class="tile t1">{img('calibration-3', '', eager=True)}</div>
      <div class="tile t2">{img('headphone-3', '', eager=True)}</div>
      <div class="tile t3">{img('coil-3', '', eager=True)}</div>
      <div class="tile t4">{img('pliers-2', '', eager=True)}</div>
    </div>
  </div>
</section>

<div class="wrap">
  <div class="stats" role="list">
    <div class="stat" role="listitem"><b>8 years</b><span>of professional mechanical engineering</span></div>
    <div class="stat" role="listitem"><b>300,000+</b><span>consumer electronics units taken to production</span></div>
    <div class="stat" role="listitem"><b>10&times;</b><span>faster diameter inspection after a line-scanner upgrade</span></div>
    <div class="stat" role="listitem"><b>4.00</b><span>GPA, ME in Systems Engineering at UVA</span></div>
  </div>
</div>

<section id="work" aria-labelledby="work-title">
  <div class="wrap">
    <div class="section-head">
      <div><span class="label">Selected work</span><h2 id="work-title">Engineering projects</h2></div>
      <p class="muted">Each project starts with a real constraint: a budget, a jam, a safety risk or a measurement nobody could make yet. Open one for the problem, my approach and the result.</p>
    </div>
    <div class="grid">{cards}
    </div>
  </div>
</section>

<section id="research" aria-labelledby="research-title">
  <div class="wrap">
    <div class="feature">
      <div>
        <span class="label">Current research &middot; {e(r["lab"])}</span>
        <h2 id="research-title">{e(r["title"])}</h2>
        <p class="muted">{e(r["summary"])}</p>
        <div class="tags" style="margin:18px 0 24px">{''.join(f'<span class="tag">{e(t)}</span>' for t in r["tools"])}</div>
        <a class="btn ghost" href="research.html">About the research {ICON["arrow"]}</a>
      </div>
      <div class="art">{research_svg()}</div>
    </div>
  </div>
</section>

<section id="about" aria-labelledby="about-title">
  <div class="wrap">
    <div class="section-head">
      <div><span class="label">What I bring</span><h2 id="about-title">From the shop floor to systems thinking</h2></div>
      <p class="muted">I've shipped hardware in high volume, kept production lines running and made machines safer. Graduate school is adding the systems, human factors and optimization tools to do that at a larger scale.</p>
    </div>
    <div class="cols3">{skills}</div>
  </div>
</section>

<section id="experience" aria-labelledby="exp-title">
  <div class="wrap two">
    <div>
      <span class="label">Experience</span>
      <h2 id="exp-title">Where I've worked</h2>
      <ol class="timeline">{tl}</ol>
    </div>
    <div>
      <span class="label">Education</span>
      <h2>University of Virginia</h2>
      <div class="edu">{edu}</div>
      <h3 style="margin-top:28px">Relevant coursework</h3>
      <div class="courses">{courses}</div>
      <span class="label" style="margin-top:44px">Outside work</span>
      <h2>Personal projects</h2>
      <div class="mini">{personal}</div>
    </div>
  </div>
</section>

<section id="contact" class="contact" aria-labelledby="contact-title">
  <div class="wrap">
    <span class="label">Contact</span>
    <h2 id="contact-title">Let's talk</h2>
    <p class="lede">I'm interested in mechanical, systems, robotics and human factors engineering roles. The best way to reach me is email.</p>
    <div class="cta">
      <a class="btn" href="mailto:" data-u="{EMAIL_USER}" data-d="{EMAIL_DOMAIN}">{ICON["mail"]}<span class="addr">Email me</span></a>
      <a class="btn ghost" href="{LINKEDIN}" rel="me noopener">{ICON["in"]} LinkedIn</a>
      <a class="btn ghost" href="resume.html">{ICON["doc"]} Resume</a>
    </div>
    <noscript><p class="note" style="margin-top:16px">Email: {EMAIL_USER} [at] {EMAIL_DOMAIN}</p></noscript>
  </div>
</section>
'''
    jsonld = {
        '@context': 'https://schema.org', '@type': 'Person', 'name': NAME, 'url': BASE + '/',
        'jobTitle': TAGLINE, 'sameAs': [LINKEDIN],
        'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'University of Virginia'},
        'knowsAbout': ['Mechanical engineering', 'Systems engineering', 'Human factors', 'Robotics simulation', 'Design for manufacturing', 'SolidWorks'],
    }
    return page('index.html', f'{NAME} | {TAGLINE}', DESC, body, jsonld=jsonld)

def case(i):
    p = PROJECTS[i]
    root = '../'
    n = len(p['images'])
    gal = ''.join(f'''<figure><button type="button" data-full="{root}assets/img/{name}.jpg" data-caption="{e(cap)}" aria-label="Enlarge: {e(cap)}">{img(name, cap, root, eager=(k == 0))}</button><figcaption>{e(cap)}</figcaption></figure>''' for k, (name, cap) in enumerate(p['images']))
    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    body = f'''
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{root}index.html#work">&larr; All work</a></nav>
  <header class="cs-head">
    <span class="label">{e(p["org"])} &middot; {e(p["area"])}</span>
    <h1>{e(p["title"])}</h1>
    <p class="lede">{e(p["teaser"])}</p>
  </header>
  <dl class="facts">
    <div><dt>Company</dt><dd>{e(p["org"])}</dd></div>
    <div><dt>When</dt><dd>{e(p["years"])}</dd></div>
    <div><dt>Area</dt><dd>{e(p["area"])}</dd></div>
    <div><dt>Result</dt><dd>{e(p["result"])}</dd></div>
  </dl>
  <div class="gallery n{n}">{gal}</div>
  <div class="cs-body">
    <article>
      <div class="step"><span class="label">01 &middot; The problem</span>{''.join(f"<p>{e(x)}</p>" for x in p["problem"])}</div>
      <div class="step"><span class="label">02 &middot; My approach</span><ul>{''.join(f"<li>{e(x)}</li>" for x in p["approach"])}</ul></div>
      <span class="label">03 &middot; The result</span>
      <div class="outcome"><p>{e(p["outcome"])}</p></div>
    </article>
    <aside class="aside" aria-label="Project details">
      <div class="box"><h3>Skills shown</h3><ul>{''.join(f"<li>{e(s)}</li>" for s in p["skills"])}</ul></div>
      <div class="box"><h3>Methods</h3><div class="tags">{''.join(f'<span class="tag">{e(t)}</span>' for t in p["tags"])}</div></div>
      <div class="box"><h3>Want the details?</h3><p class="muted" style="margin:0 0 12px">I'm happy to walk through the design decisions.</p>{email_link('btn', 'Email me')}</div>
    </aside>
  </div>
  <nav class="next" aria-label="More projects">
    <a href="{prev_p["slug"]}.html"><small>&larr; Previous</small><strong>{e(prev_p["short"])}</strong></a>
    <a href="{next_p["slug"]}.html" style="text-align:right"><small>Next &rarr;</small><strong>{e(next_p["short"])}</strong></a>
  </nav>
</div>
<dialog class="lightbox" aria-label="Enlarged photo"><button class="close" type="button" aria-label="Close">&times;</button><img src="" alt=""><p></p></dialog>
'''
    return page(f'work/{p["slug"]}.html', f'{p["title"]} | {NAME}', p['teaser'] + ' ' + p['result'] + '.', body,
                current='work', og_image=f'/assets/img/{p["card"]}.jpg')

def research():
    r = RESEARCH
    body = f'''
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">&larr; Home</a></nav>
  <header class="cs-head">
    <span class="label">Current research &middot; {e(r["lab"])}</span>
    <h1>{e(r["title"])}</h1>
    <p class="lede">{e(r["summary"])}</p>
  </header>
  <div class="feature" style="margin-bottom:48px">
    <div class="art">{research_svg()}</div>
    <div>
      <span class="label">What I work on</span>
      <ul>{''.join(f"<li>{e(x)}</li>" for x in r["points"])}</ul>
      <div class="tags" style="margin-top:18px">{''.join(f'<span class="tag">{e(t)}</span>' for t in r["tools"])}</div>
    </div>
  </div>
  <div class="cs-body" style="grid-template-columns:1fr">
    <article class="prose">
      <span class="label">Why it matters</span>
      <p>Testing robots in a real emergency department is hard to arrange and harder to repeat. A realistic emergency department in simulation lets researchers try robots on the same tasks again and again, find out where they fail, and think through how they fit around the people who work there, long before a robot goes near a patient.</p>
      <p>The work draws on everything I did in industry. Building simulated equipment is fixture and product design with physics instead of aluminum. Defining tasks and success checks is systems engineering. Deciding what a robot should do around staff is human factors.</p>
      <p class="note">This research is ongoing and not yet published, so this page stays general. I'm glad to talk about it in more detail.</p>
      <p>{email_link('btn', 'Ask me about it')}</p>
    </article>
  </div>
</div>
'''
    return page('research.html', f'Research: {r["title"]} | {NAME}', r['summary'], body, current='research')

def resume():
    jobs = ''.join(f'''<div class="job"><div class="job-top"><b>{e(x["title"])}, {e(x["org"])}</b><span>{e(x["when"])}</span></div><ul>{''.join(f"<li>{e(b)}</li>" for b in x["bullets"])}</ul></div>''' for x in EXPERIENCE if 'Graduate' not in x['title'])
    edu = ''.join(f'<div class="job"><div class="job-top"><b>{e(d)}, {e(s)}</b><span>{e(w)}{(" &middot; " + e(g)) if g else ""}</span></div></div>' for d, s, w, g in EDUCATION)
    body = f'''
<div class="resume">
  <div class="print-bar"><button class="btn ghost" type="button" data-print>{ICON["print"]} Print or save as PDF</button></div>
  <header>
    <div><h1>{NAME}</h1><p>Mechanical and systems engineer</p></div>
    <p><a href="mailto:" data-u="{EMAIL_USER}" data-d="{EMAIL_DOMAIN}"><span class="addr">{EMAIL_USER} [at] {EMAIL_DOMAIN}</span></a><br><a href="{LINKEDIN}">linkedin.com/in/StevenJohnsonMEME</a><br>omniotics.com</p>
  </header>
  <h2>Summary</h2>
  <p>Systems-thinking mechanical engineer with an academic emphasis on modeling, simulation and design. Eight years of domestic and international manufacturing experience, including machine design, product design, and hardware and software development. Focused on systems-level approaches to global challenges.</p>
  <h2>Research</h2>
  <div class="job"><div class="job-top"><b>Graduate researcher, Claure Lab, University of Virginia</b><span>2025 to present</span></div>
  <ul><li>Building simulated robot tasks for a hospital emergency department in NVIDIA Isaac Sim, with automatic success checks and scripted reference solutions rendered to video.</li></ul></div>
  <h2>Professional experience</h2>
  {jobs}
  <h2>Personal projects</h2>
  <ul>{''.join(f"<li>{e(d)}</li>" for t, d in PERSONAL)}</ul>
  <h2>Technical skills</h2>
  <ul>
    <li>Certified SolidWorks Expert with 8 years of frequent professional use; comfortable with Inventor and similar tools.</li>
    <li>Programming: Python, MATLAB (multibody analysis project), Arduino and Java.</li>
    <li>Hands-on prototyping: 3D printing, surface finishing, laser cutting, breadboarding and soldering.</li>
    <li>Builds and troubleshoots PCs; uses Ubuntu, Office and Google tools.</li>
  </ul>
  <h2>Education</h2>
  {edu}
  <p class="note">Relevant coursework: {', '.join(COURSES[:3])}.</p>
</div>
'''
    return page('resume.html', f'Resume | {NAME}', f'Resume of {NAME}, {TAGLINE.lower()}.', body, current='resume')

def notfound():
    body = f'''<div class="wrap notfound"><span class="label">404</span><h1>That page isn't here.</h1><p class="lede" style="margin:0 auto 24px">It may have moved when the site was rebuilt.</p><a class="btn" href="/">Go to the home page</a></div>'''
    return page('404.html', f'Page not found | {NAME}', 'Page not found.', body)

# ---------------------------------------------------------------- write
def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)

def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copytree(os.path.join(HERE, 'static'), OUT, dirs_exist_ok=True)
    write('index.html', home())
    for i in range(len(PROJECTS)):
        write(f'work/{PROJECTS[i]["slug"]}.html', case(i))
    write('research.html', research())
    write('resume.html', resume())
    write('404.html', notfound())
    write('favicon.svg', FAVICON)
    urls = ['', 'research.html', 'resume.html'] + [f'work/{p["slug"]}.html' for p in PROJECTS]
    today = datetime.date.today().isoformat()
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          ''.join(f'  <url><loc>{BASE}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    write('.nojekyll', '')
    if not PREVIEW:
        write('CNAME', BASE.split('//')[1] + '\n')
    print('built', OUT)

if __name__ == '__main__':
    main()
