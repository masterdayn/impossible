from pathlib import Path
from html import escape as E
from urllib.parse import urlparse
import argparse, json, os, re, shutil, subprocess, sys, posixpath
from xml.etree import ElementTree as ET
from content import EXPERIMENTS, UI
ROOT=Path(__file__).resolve().parents[1]
VERSION='1.0.3'
LANGS=('en','it','fr','es')
LABELS={'en':'English','it':'Italiano','fr':'Français','es':'Español'}
parser=argparse.ArgumentParser();parser.add_argument('--base-url',default=os.getenv('SITE_URL',''));parser.add_argument('--out',default='dist');parser.add_argument('--repo-url',default=os.getenv('REPO_URL',''));parser.add_argument('--mirror',action='store_true',help='Build a demo with canonical links to the official base URL and no duplicate sitemap');parser.add_argument('--allow-training',action='store_true');args=parser.parse_args()
base=args.base_url.rstrip('/')+'/' if args.base_url else ''; repo=args.repo_url.rstrip('/')
if args.mirror and not base: parser.error('--mirror requires the official --base-url')
for u in (base,repo):
 if u:
  x=urlparse(u)
  if x.scheme!='https' or not x.netloc or x.query or x.fragment or x.username or x.password: parser.error('Use a public HTTPS URL without query/fragment')
out=(ROOT/args.out).resolve()
if out==ROOT or ROOT not in out.parents: parser.error('Output must be a subdirectory of the repository')
if out.exists():
 if not (out/'.impossible-generated').is_file(): parser.error('Refusing to overwrite an unmanaged directory')
 shutil.rmtree(out)
out.mkdir(); (out/'.impossible-generated').touch(); shutil.copytree(ROOT/'publication/assets',out/'assets'); (out/'.nojekyll').touch()
subprocess.run([sys.executable,str(ROOT/'build.py')],check=True)
def path(lang,slug=''):
 return ('' if lang=='en' else lang+'/')+(('experiments/'+slug+'/') if slug else '')
def rel(current,dest):
 return posixpath.relpath(dest or '.',current or '.')+('/' if not dest or dest.endswith('/') else '')
def absurl(p): return base+p
def write(p,s):
 f=out/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s,encoding='utf-8')
def page(lang,slug=''):
 current=path(lang,slug);u=UI[lang];title,desc=(EXPERIMENTS[slug][lang][:2] if slug else u[:2]);full=title+' | IMPOSSIBLΞ';image='assets/'+(slug+'.webp' if slug else 'social.jpg');launch=rel(current,'experience/')+'?lang='+lang+('&amp;start='+slug if slug else '')+('#void' if slug and slug!='journey' else '')
 alternates=''.join(f'<link rel="alternate" hreflang="{l}" href="{E(absurl(path(l,slug)))}">' for l in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{E(absurl(path("en",slug)))}">' if base else ''
 meta=f'<link rel="canonical" href="{E(absurl(current))}"><meta property="og:url" content="{E(absurl(current))}"><meta property="og:image" content="{E(absurl(image))}"><meta name="twitter:image" content="{E(absurl(image))}">' if base else ''
 data={'@context':'https://schema.org','@type':'WebPage' if slug else 'WebSite','name':title,'description':desc,'inLanguage':lang,'author':{'@type':'Person','name':'Danilo Spadaro'}}
 if base: data.update(url=absurl(current),image=absurl(image))
 if not slug: data['about']={'@type':'SoftwareApplication','name':'IMPOSSIBLΞ','applicationCategory':'MultimediaApplication','operatingSystem':'Web browser','softwareVersion':VERSION,'description':u[1],'author':{'@type':'Person','name':'Danilo Spadaro'}}
 if repo and not slug: data['about']['sameAs']=repo
 langnav=''.join(f'<a href="{rel(current,path(l,slug))}" hreflang="{l}" lang="{l}"'+(' aria-current="page"' if l==lang else '')+'>'+LABELS[l]+'</a>' for l in LANGS)
 header=f'<header><a class="brand" href="{rel(current,path(lang))}">◈ IMPOSSIBLΞ</a><nav class="langs" aria-label="Language">{langnav}</nav></header>'
 cta=f'<a class="cta" href="{launch}">{E(u[2])} ↗</a>'
 if not slug:
  cards=''.join(f'<a class="tile" href="{rel(current,path(lang,k))}"><img loading="lazy" src="{rel(current,"assets/"+k+".webp")}" alt="{E(v[lang][0])}" width="1200" height="750"><div><span class="kicker">EXPERIMENT / {i:02d}</span><h3>{E(v[lang][0])}</h3><p>{E(v[lang][1])}</p></div></a>' for i,(k,v) in enumerate(EXPERIMENTS.items(),1))
 # Tuple layout: title, description, CTA, experiments, technology heading, technology text, how, back, note, documentation.
 # Correct references for all labels below, retaining semantic markup.
 if slug:
  body=f'<article class="detail"><a class="back" href="{rel(current,path(lang))}">← {E(u[7])}</a><p class="kicker">EXPERIMENT / {list(EXPERIMENTS).index(slug)+1:02d}</p><h1>{E(title)}</h1><p>{E(desc)}</p>{cta}<img src="{rel(current,image)}" alt="{E(title)}" width="1200" height="750" style="height:auto"><h2>{E(u[6])}</h2><p>{E(EXPERIMENTS[slug][lang][2])}</p><p>{E(u[8])}</p></article>'
 else:
  body=f'<section class="hero"><div><p class="kicker">CREATIVE CODING / {VERSION}</p><h1>{E(title)}</h1><p>{E(desc)}</p>{cta}</div><img src="{rel(current,"assets/social.jpg")}" alt="IMPOSSIBLΞ — AURELIA" width="1200" height="630" fetchpriority="high"></section><section><h2>{E(u[3])}</h2><div class="catalog">{cards}</div></section><section class="about"><h2>{E(u[4])}</h2><p>{E(u[5])}</p><p>{E(u[8])}</p></section>'
 footer=f'<footer>IMPOSSIBLΞ / {VERSION} · Danilo Spadaro · <a href="{rel(current,"SDK.md")}">{E(u[9])} (EN)</a>'+(f' · <a href="{E(repo)}">GitHub</a>' if repo else '')+(f' · <a href="{E(absurl(current))}">Official website ↗</a>' if args.mirror else '')+'</footer>'
 schema=json.dumps(data,ensure_ascii=False).replace('<','\\u003c')
 html=f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(full)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#090c12"><meta property="og:type" content="website"><meta property="og:site_name" content="IMPOSSIBLΞ"><meta property="og:title" content="{E(full)}"><meta property="og:description" content="{E(desc)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(full)}"><meta name="twitter:description" content="{E(desc)}">{meta}{alternates}<link rel="stylesheet" href="{rel(current,"assets/site.css")}"><script type="application/ld+json">{schema}</script></head><body><div class="wrap">{header}<main>{body}</main>{footer}</div></body></html>'
 write(current+'index.html',html)
for lang in LANGS:
 for slug in ['',*EXPERIMENTS]: page(lang,slug)
experience=(ROOT/'index.html').read_text(encoding='utf-8');experience=experience.replace('</head>','<meta name="robots" content="noindex,follow"></head>',1).replace('</body>','<script>'+ (ROOT/'publication/launch.js').read_text()+'</script></body>',1);write('experience/index.html',experience)
shutil.copyfile(ROOT/'SDK.md',out/'SDK.md')
# Standard crawlers and search discovery; training is a separate choice.
robots='User-agent: *\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: GPTBot\n'+('Allow: /' if args.allow_training else 'Disallow: /')+'\n'
if base and not args.mirror:
 robots+='\nSitemap: '+base+'sitemap.xml\n';ns='http://www.sitemaps.org/schemas/sitemap/0.9';alt='http://www.w3.org/1999/xhtml';ET.register_namespace('',ns);ET.register_namespace('xhtml',alt);tree=ET.Element('{'+ns+'}urlset')
 for lang in LANGS:
  for slug in ['',*EXPERIMENTS]:
   el=ET.SubElement(tree,'{'+ns+'}url');ET.SubElement(el,'{'+ns+'}loc').text=absurl(path(lang,slug))
   for l in (*LANGS,'x-default'): ET.SubElement(el,'{'+alt+'}link',rel='alternate',hreflang=l,href=absurl(path('en' if l=='x-default' else l,slug)))
 ET.ElementTree(tree).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
write('robots.txt',robots)
llms='# IMPOSSIBLΞ\n\n> Interactive digital art and creative coding by Danilo Spadaro. Experimental browser simulations and an original JavaScript SDK; not a scientific simulator.\n\n## Experiments\n\n'+''.join(f'- [{v["en"][0]}]({absurl(path("en",k)) if base else path("en",k)}): {v["en"][1]}\n' for k,v in EXPERIMENTS.items())+'\n## Documentation\n\n- [SDK]('+absurl('SDK.md')+')\n'
write('llms.txt',llms);write('404.html','<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex"><title>404 — IMPOSSIBLΞ</title><h1>Reality not found.</h1><p><a href="'+E(base or './')+'">Return to IMPOSSIBLΞ</a></p></html>');print(f'Built 40 editorial pages + experience at {out}; public URL: {base or "preview (no sitemap or absolute canonical)"}')
