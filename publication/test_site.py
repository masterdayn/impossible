from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import argparse,json,xml.etree.ElementTree as ET
p=argparse.ArgumentParser();p.add_argument('--base-url',required=True);p.add_argument('--out',default='dist');p.add_argument('--mirror',action='store_true');a=p.parse_args();base=a.base_url.rstrip('/')+'/';root=Path(__file__).resolve().parents[1]/a.out
class Page(HTMLParser):
 def __init__(self):super().__init__();self.h1=0;self.lang='';self.canon=[];self.alt={};self.links=[];self.meta={};self.data=[];self.injson=False
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if t=='html':self.lang=d.get('lang')
  if t=='h1':self.h1+=1
  if t=='link' and d.get('rel')=='canonical':self.canon.append(d['href'])
  if t=='link' and d.get('rel')=='alternate':self.alt[d['hreflang']]=d['href']
  if t=='meta' and 'name' in d:self.meta[d['name']]=d.get('content')
  if t in ('a','img') or t=='link' and d.get('rel')=='stylesheet':self.links.append(d.get('href') or d.get('src'))
  if t=='script' and d.get('type')=='application/ld+json':self.injson=True
 def handle_endtag(self,t):
  if t=='script':self.injson=False
 def handle_data(self,d):
  if self.injson:self.data.append(d)
pages=[f for f in root.rglob('index.html') if f.parent.name!='experience'];assert len(pages)==40
seen={};count=0
for f in pages:
 q=Page();q.feed(f.read_text());path=f.parent.relative_to(root).as_posix();url=base+(path+'/' if path!='.' else '');assert q.h1==1 and q.canon==[url] and q.meta['description'];assert set(q.alt)=={'en','it','fr','es','x-default'};assert q.alt[q.lang]==url;assert q.alt['x-default']==q.alt['en'];assert json.loads(''.join(q.data))['inLanguage']==q.lang;seen[url]=q
 for link in q.links:
  if not link:continue
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(f.parent/unquote(u.path)).resolve();assert target.is_relative_to(root.resolve()),link
  if target.is_dir():target=target/'index.html'
  assert target.exists(),(str(f),link);count+=1
for url,q in seen.items():
 for l,v in q.alt.items():assert v in seen and seen[v].alt==q.alt,(url,v)
if a.mirror:
 assert not (root/'sitemap.xml').exists();assert 'Sitemap:' not in (root/'robots.txt').read_text()
else:
 ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'};entries=ET.parse(root/'sitemap.xml').findall('s:url',ns);assert {e.find('s:loc',ns).text for e in entries}==set(seen)
 assert 'Sitemap: '+base+'sitemap.xml' in (root/'robots.txt').read_text()
assert 'noindex,follow' in (root/'experience/index.html').read_text();print(f'PASS {len(seen)} localized pages, {count} internal links, reciprocal hreflang, JSON-LD, sitemap policy and robots')
