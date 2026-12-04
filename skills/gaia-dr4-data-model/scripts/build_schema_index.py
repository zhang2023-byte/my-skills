#!/usr/bin/env python3
"""Rebuild the release 1.0 index from the ESA HTML TOC, product pages and TAP metadata.

Run with --cache DIRECTORY --output FILE. Reuse cached files on subsequent runs.
Requires Python 3.9+, lxml, and an internet connection for the initial download.
The public TAP query only requests metadata. No Gaia credentials are used.
"""
import argparse
import csv
import hashlib
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen

from lxml import html

BASE = 'https://gea.esac.esa.int/archive/documentation/GDR4/'
TAP = 'https://gea.esac.esa.int/tap-server/tap/sync'
QUERY = "SELECT table_name,column_name,datatype,unit,arraysize,ucd,description FROM TAP_SCHEMA.columns WHERE table_name LIKE 'gaiadr4.%'"
RELEASE_COUNTS = (141, 120, 21)

def clean(s):
    return ' '.join(s.split())

def cached(path, url):
    if not path.exists():
        request = Request(url, headers={'User-Agent': 'Gaia-DR4-release-schema-audit/1.0'})
        with urlopen(request, timeout=150) as response:
            data = response.read()
        scratch = path.with_suffix(path.suffix+'.part')
        scratch.write_bytes(data)
        scratch.replace(path)
    return path.read_bytes()

def load_sections(toc):
    sections = {}
    tree = html.fromstring(toc, parser=html.HTMLParser(encoding='utf-8'))
    for item in tree.xpath('//a[@href]'):
        match = re.fullmatch(r'(25\.(\d+)\.\d+) ([a-z][a-z0-9_]*)', clean(item.text_content()))
        if match and int(match[2]) < 20:
            section, _, table = match.groups()
            sections[section] = (table, urljoin(BASE, item.get('href')))
    return sections

def render(node, url):
    """Use author-supplied LaTeX for math and retain table coordinates and block boundaries."""
    if not isinstance(node.tag,str):
        return ''
    if node.tag == 'math' and node.get('alttext'):
        return '$'+node.get('alttext')+'$'
    if node.tag == 'img':
        return '['+(node.get('alt') or 'figure')+']('+urljoin(url,node.get('src',''))+')'
    if node.tag == 'br':
        return '\n'
    if node.tag == 'tr':
        cells = [render(c, url).strip() for c in node if c.tag in ('th','td')]
        return '\n'+' '.join(cells)+' |\n'
    inner = (node.text or '')+''.join(render(c,url)+(c.tail or '') for c in node)
    if node.tag in ('td','th'):
        span = ','.join(f'{a}={node.get(a)}' for a in ('colspan','rowspan') if node.get(a) not in (None,'1'))
        return ' | '+('['+span+'] ' if span else '')+clean(inner)
    if node.tag in ('tr','li','p','blockquote','figcaption','div','h2','h3','h4'):
        return '\n'+inner+'\n'
    if node.tag == 'sup':return '^('+inner+')'
    if node.tag == 'sub':return '_('+inner+')'
    return inner

def rich(nodes, url):
    return '\n'.join(clean(line) for node in nodes for line in render(node,url).splitlines() if clean(line))

def parse_heading(heading):
    # The last parenthesized group contains the type and optional quantity. Epoch
    # units and array shapes can themselves contain nested parentheses.
    level = 0
    for i in range(len(heading)-1,-1,-1):
        if heading[i]==')':level+=1
        elif heading[i]=='(':
            level-=1
            if level==0:
                spec = heading[i+1:-1].strip()
                typ, _, quantity = spec.partition(',')
                if not re.match(r'^(?:boolean|byte|short|int(?:eger)?|long|float|double|string|char)(?:\[|$)',typ.strip(),re.I):
                    break
                return heading[:i].rstrip(),typ.strip(),quantity.strip() or None
    raise ValueError(f'Unrecognized field heading: {heading}')

def parse_page(raw, sec, name, url):
    tree=html.fromstring(raw, parser=html.HTMLParser(encoding='utf-8'))
    section,=tree.xpath('//div[@class="ltx_page_content"]/section')
    title=clean(section.find('h1').text_content())
    access=re.search(r'\[(.*?)\]',title)[1]
    assert title.startswith(f'{sec} {name} '),title
    crumbs=tree.xpath('//header//a[@rel="up"]/@title')
    chapter=clean(crumbs[0].split('‣')[0]).split(' ',1)[1]
    introduction=[];fields=[];body=[];header=None
    def finish():
        if header is None:return
        fname, heading, anchor=header
        if body and not re.search(r'\)\s*$',heading):
            possible=clean(body[0].text_content())
            if possible.startswith('('):
                heading+=' '+possible
                body.pop(0)
        label,typ,quantity=parse_heading(heading)
        assert label.split(':',1)[0].strip()==fname,(fname,heading)
        unit=dim=None
        if quantity:
            match=re.fullmatch(r'(.*?)\s*\[(.*)\]',quantity)
            if match:dim,unit=(x.strip() for x in match.groups())
            else:dim=quantity
        fields.append(dict(name=fname,type=typ,unit=unit,dimension=dim,quantity_unit_raw=quantity,label=label.split(':',1)[1].strip(),anchor=anchor,description=rich(body,url),
            links=sorted({urljoin(url, a.get('href')) for node in body for a in node.xpath('.//a[@href]')})))
    for element in section:
        if element.tag=='h1' or 'ltx_pagination' in element.get('class',''):continue
        anchors=element.xpath('./p/span[contains(@class,"ltx_font_smallcaps")]/a[@name]')
        if anchors:
            assert len(anchors)==1
            finish()
            anchor=anchors[0]
            fname=clean(anchor.text_content())
            header=(fname,clean(element.text_content()),anchor.get('id'));body=[]
        elif header is not None:body.append(element)
        elif clean(element.text_content())!='Columns description:':introduction.append(element)
    finish()
    assert (fields or name.endswith('_supp')) and len(fields)==len({f['name'] for f in fields}),name
    assert len(fields)==len(section.xpath('.//span[contains(@class,"ltx_font_smallcaps")]/a[@name]')),name
    desc=rich(introduction,url)
    summary=next((line for line in desc.splitlines() if not line.startswith('(N.B.')),desc)
    return dict(section=sec,chapter=chapter,access=access,url=url,summary=summary,description=desc,columns=fields)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cache',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    a.cache.mkdir(parents=True,exist_ok=True)
    toc=cached(a.cache/'index.html',BASE)
    sections=load_sections(toc)
    def load(item):
        sec,(name,url)=item
        raw=cached(a.cache/(sec+'.html'),url)
        return name,parse_page(raw,sec,name,url),hashlib.sha256(raw).hexdigest()
    with ThreadPoolExecutor(max_workers=4) as ex:
        products=list(ex.map(load,sections.items()))
    tables={n:t for n,t,_ in products}
    if (len(tables),sum(t['access']=='TAP' for t in tables.values()),sum(t['access']=='DataLink' for t in tables.values()))!=RELEASE_COUNTS:
        raise ValueError('Release document structure has changed; review the product counts.')
    tap_url=TAP+'?'+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC='20000',QUERY=QUERY))
    tap=cached(a.cache/'tap_columns.csv',tap_url)
    rows=sorted(csv.DictReader(io.StringIO(tap.decode())),key=lambda r:(r['table_name'],r['column_name']))
    for r in rows:
        table=tables[r['table_name'].split('.',1)[1]]
        table.setdefault('tap_columns',{})[r['column_name']]={k:r[k] or None for k in ('datatype','unit','arraysize','ucd','description')}
    for name, table in tables.items():
        if not table['columns']:
            parent = name[:-5]
            assert parent in table['description'] and 'same structure' in table['description']
            table['columns_defined_by'] = parent
            table['columns'] = tables[parent]['columns']
    assert {n for n,t in tables.items() if t['access']=='TAP'}=={r['table_name'].split('.',1)[1] for r in rows}
    for name, table in tables.items():
        if table['access'] == 'TAP':
            described = {column['name'] for column in table['columns']}
            served = set(table['tap_columns'])
            if described != served:
                raise ValueError(f"{name}: fields disagree: {sorted(described ^ served)}")
    source=dict(edition='Gaia Data Release 4 Documentation release 1.0, 2026-11-30, Chapter 25',url=BASE+'Gaia_archive/chap_datamodel/',pdf=urljoin(BASE,'pdf/GaiaDR4_documentation_1.0.pdf'),tap_metadata=tap_url,sha256_by_section={t['section']:h for n,t,h in products},tap_columns_canonical_sha256=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest())
    a.output.write_text(json.dumps(dict(source=source,tables=tables),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()
