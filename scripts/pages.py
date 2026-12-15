"""Static routes for the directory. All content and navigation work without JS."""
from html import escape as h
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import quote

from cards import INDEX, HOME, check_cards
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://ukituki.github.io/awesome-proofs/'
GIT = 'https://github.com/ukituki/awesome-proofs'
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'
GTM_ID = 'GTM-TKH3JPW4'
GTM_HEAD = ('<script async src="https://www.googletagmanager.com/gtm.js?id='+GTM_ID+'"></script>\n'
            '<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  gtag(\'js\', new Date());\n</script>')
VERIFY = '19XHB6dbskD8GMw1R0V4g1_YoptBE72N5U0UYv-4ndo'
NOTES = {
    'Rule engine': 'Trace a single input through the rules. Check which version of the rule applies, how exceptions take precedence and what happens if a fact is missing.',
    'Data audit': 'Inspect one flagged record in the original text. A problem in extraction or a missing document can look like an error in the underlying material.',
    'Formal theory': 'Read the hypotheses of one theorem alongside its conclusion. Look for an assumption that rules out a case you would expect the result to cover.',
    'Verified software': 'Follow a property from its specification to the implementation. Check which components the argument covers and what still relies on the execution environment.',
    'Reference library': 'Pick a definition that other files import. Check the conventions it fixes before reusing a result in a different model.',
    'Teaching': 'Try a worked example with one assumption removed. Identify the first step that fails and look up the lemma used there.',
    'Benchmark': 'Inspect a task and the acceptance rule together. Check whether a score counts solved tasks, partial progress or successful runs.'
}


def anchor(url, name, cls=''):
    return f'<a class="{cls}" href="{h(url)}">{h(name)}</a>'


def itemlist(title, items):
    return {'@type':'ItemList','name':title,'numberOfItems':len(items),
            'itemListElement':[{'@type':'ListItem','position':i,'name':name,'url':SITE+path}
                               for i,(name,path) in enumerate(items,1)]}


def share(q, url, image):
    return f"""<div class="sharing">
<a class="btn" href="https://wa.me/?text={quote(q+' '+url,safe='')}">WhatsApp</a>
<button class="border" data-copy="{url}" hidden>Copy link</button>
<button class="border" data-native hidden>Share…</button>
<a class="link" href="{image}" download>Save card ↓</a></div>"""


def read_notes():
    """Notes are Markdown files in notes/ with front matter: title, slug, date, question, description, summary."""
    notes=[]
    folder=ROOT/'notes'
    for file in sorted(folder.glob('*.md')) if folder.is_dir() else []:
        text=file.read_text(encoding='utf8')
        if not text.startswith('---\n') or '\n---\n' not in text[4:]:
            raise ValueError(f'{file.name}: missing front matter')
        head, body=text[4:].split('\n---\n',1)
        meta={}
        for line in head.splitlines():
            key,_,value=line.partition(':')
            meta[key.strip()]=value.strip()
        for key in ('title','slug','date','question','description','summary'):
            if not meta.get(key):
                raise ValueError(f'{file.name}: missing {key}')
        date.fromisoformat(meta['date'])
        if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',meta['slug']) or not meta['question'].endswith('?'):
            raise ValueError(f'{file.name}: bad slug or question')
        if len(meta['description'])>160:
            raise ValueError(f'{file.name}: description over 160 characters')
        meta['body']=body.strip()
        meta['file']=file.name
        notes.append(meta)
    if len({n['slug'] for n in notes}) != len(notes):
        raise ValueError('Duplicate note slug')
    return sorted(notes,key=lambda n:(n['date'],n['slug']),reverse=True)


def inline_md(text, root):
    out=[]
    pos=0
    for m in re.finditer(r'\[([^\]]+)\]\(([^)\s]+)\)',text):
        out.append(h(text[pos:m.start()]))
        url=m.group(2)
        if not re.match(r'(https://|/|#)',url):
            url=root+url
        if not (url.startswith('https://') or url.startswith(root) or url.startswith('#')):
            raise ValueError(f'Unsupported link {url}')
        out.append(f'<a class="link" href="{h(url)}">{h(m.group(1))}</a>')
        pos=m.end()
    out.append(h(text[pos:]))
    return ''.join(out)


def render_md(body, root):
    html=[]
    for block in re.split(r'\n\s*\n',body.strip()):
        lines=block.splitlines()
        if block.startswith('## '):
            html.append(f'<h2>{inline_md(block[3:].strip(),root)}</h2>')
        elif all(l.startswith('- ') for l in lines):
            html.append('<ul class="listing">'+''.join(f'<li>{inline_md(l[2:].strip(),root)}</li>' for l in lines)+'</ul>')
        else:
            html.append(f'<p>{inline_md(" ".join(l.strip() for l in lines),root)}</p>')
    return '\n'.join(html)


def build(rows, collections, check):
    subjects=json.loads((ROOT/'subjects.json').read_text())
    topics={s['title']:s for s in subjects}
    by_name={r['name']:r for r in rows}
    if set(topics) != {r['domain'] for r in rows}:
        raise ValueError('Check subjects.json')
    for group in (subjects,collections,rows):
        if len(set(r['slug'] for r in group)) != len(group):
            raise ValueError('Duplicate slug')
        for r in group:
            if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',r['slug']) or not r['question'].endswith('?'):
                raise ValueError(r['slug'])
    check_cards()
    def elsewhere(r):
        items=r.get('links') or []
        if not items:
            return ''
        lis=''.join(f'<li><a href="{h(l["url"])}" rel="noopener">{h(l["label"])} ↗</a></li>' for l in items)
        return f'<h2>Elsewhere</h2><ul class="elsewhere">{lis}</ul>'

    routes=[]
    def version(*files):
        return hashlib.sha256(b''.join((ROOT/f).read_bytes() for f in files)).hexdigest()[:12]
    stylesheet=version('style.css')
    sharing=version('share.js')
    explorer=version('app.js','projects.json','collections.json')
    def emit(file, value):
        out=ROOT/file
        if check:
            if not out.exists() or out.read_text(encoding='utf8')!=value:
                raise ValueError(f'Stale {file}. Run python3 scripts/catalogue.py')
        else:
            out.parent.mkdir(parents=True,exist_ok=True)
            out.write_text(value,encoding='utf8')

    def page(path, key, title, q, desc, content, schema=None, trail=(), short=None, page_title=None):
        routes.append(path)
        root='../'*path.count('/') or './'
        url=SITE+path
        card='cards/'+key+'.png'
        meta=[schema] if schema else []
        if path:
            items=[('Awesome Proofs',''),*trail,(title,path)]
            meta.append({'@type':'BreadcrumbList','itemListElement':[
                {'@type':'ListItem','position':i,'name':name,'item':SITE+link}
                for i,(name,link) in enumerate(items,1)]})
        structured=json.dumps({'@context':'https://schema.org','@graph':meta},
                              ensure_ascii=False).replace('<',r'\u003c')
        tabs=''
        for label,target in [('Explore',''),('All projects','projects/'),('Subjects','subjects/'),('Collections','collections/'),('Notes','notes/'),('About','about/')]:
            active=target==path or (target=='subjects/' and path.startswith('subject/')) or (target in ('projects/','collections/','notes/') and path.startswith(target))
            attr=' class="on" aria-current="page"' if active else ''
            tabs+=f'<a id="{label.lower().replace(' ','-')}" href="{root+target}"{attr}>{label}</a>'
        tabs+=anchor(GIT,'GitHub','github')
        actions=('<button id="saved"><i data-icon="bookmark"></i> Saved <span id="savedNum"></span></button>'
                 '<button class="solid" id="export"><i data-icon="download"></i> Export<span class="wide"> data</span></button>'
                 if not path else anchor(root+'?saved=1','Saved')+anchor(root+'projects.json','JSON ↓','btn'))
        extra='' if path else f'<meta name="google-site-verification" content="{VERIFY}" />\n<script defer src="app.js?v={explorer}"></script>'
        og_type='article' if path.startswith('notes/') and path!='notes/' else 'website'
        sharebar=share(q,url,root+card)
        if path:
            crumbs=' &nbsp; / &nbsp; '.join(anchor(root+link,name) for name,link in [('Explore',''),*trail])
            content=f'<main class="wrap reading"><div class="crumbs">{crumbs}</div>'+content.replace('<!--share-->',sharebar)+'</main>'
        else:
            content=content.replace('<!--share-->',sharebar)
        emit(path+'index.html',f"""<!doctype html>
<html lang="en"><head>
{GTM_HEAD}
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(page_title or title)} | Awesome Proofs</title>
<meta name="description" content="{h(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Awesome Proofs">
<meta property="og:title" content="{h(q)}">
<meta property="og:description" content="{h(short or desc)}">
<meta property="og:image" content="{SITE+card}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png"><meta property="og:image:alt" content="{h(title+' — '+q)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE+card}">
<meta name="twitter:title" content="{h(q)}"><meta name="twitter:description" content="{h(short or desc)}">
<link rel="alternate" type="application/atom+xml" title="Awesome Proofs: recently added or reviewed projects" href="{root}feed.xml">
<link rel="icon" href="{root}logo.svg"><link rel="stylesheet" href="{root}style.css?v={stylesheet}">
<script type="application/ld+json">{structured}</script>
{extra}
<script defer src="{root}share.js?v={sharing}"></script>
</head><body>
<header><nav class="wrap"><a class="brand" href="{root}"><img src="{root}logo.svg" alt="" width="39" height="39">Awesome Proofs</a>
<div class="tabs">{tabs}</div><div class="actions">{actions}</div></nav></header>
{content}
<footer><div class="wrap"><strong>Awesome Proofs</strong>
<a href="{GIT}/issues/new?template=suggest-project.yml">Suggest a project</a>
<a href="{root}projects/">All Lean 4 projects</a>
<a href="{root}subjects/">Browse Lean projects by subject</a>
<a href="{root}notes/">Notes</a>
<a href="{root}about/">Methodology &amp; sources</a><a href="{GIT}/blob/main/CITATION.cff">Cite this directory</a>
<a href="{root}llms.txt">llms.txt</a><a href="{root}llms-full.txt">llms-full.txt</a><a href="{root}feed.xml">Feed</a><a href="{root}sitemap.xml">Sitemap</a></div></footer>
</body></html>
""")

    def project_path(r):
        return 'p/'+r['slug']+'/'

    def tiles(items, root):
        return '<div class="tiles">'+''.join(
            f'<a class="tile" href="{root+project_path(r)}"><small>{h(r["domain"])} · {h(r["kind"])}</small>'
            f'<h3>{h(r["name"])}</h3><p>{h(r["summary"])}</p><strong>{h(r["question"])} →</strong></a>'
            for r in items)+'</div>'

    description=f'Browse {len(rows)} public Lean 4 projects and formalizations across {len(subjects)} subjects. Explore formal models of law, science, finance and software with scope notes and sources.'
    home=(ROOT/'scripts/home.html').read_text().replace('<!--featured-->',tiles(rows[:9],''))
    home=home.replace('<!--topics-->', ' · '.join(anchor('subject/'+s['slug']+'/',s['title']+' in Lean 4') for s in subjects))
    home=home.replace('<!--all-->', anchor('projects/',f'See all {len(rows)} Lean 4 projects, grouped by subject →','link'))
    notes=read_notes()
    if notes:
        latest=notes[0]
        home=home.replace('<!--latest-->', '<p class="latest">Latest note: '+anchor('notes/'+latest['slug']+'/',latest['title'],'link')+'</p>')
    else:
        home=home.replace('<!--latest-->','')
    page('', 'home','Lean 4 projects in the wild',HOME,description,home,page_title='Lean 4 projects and formalizations',schema={
        '@type':'Dataset','name':'Awesome Proofs','description':description,'license':CC0,
        'creator':{'@type':'Organization','name':'Awesome Proofs contributors','url':GIT+'/graphs/contributors'},
        'url':SITE,'sameAs':GIT,'citation':GIT+'/blob/main/CITATION.cff',
        'distribution':{'@type':'DataDownload','contentUrl':SITE+'projects.json','encodingFormat':'application/json'}})
    llms=['# Awesome Proofs','', '> '+description,'',
          'Coverage varies. Entries summarise project documentation and selected sources. We have not independently rebuilt the proofs.',
          '', '## Directory','',f'- [Project data in JSON]({SITE}projects.json)',f'- [Review method]({SITE}about/)',
          f'- [GitHub repository]({GIT})',f'- [Citation]({GIT}/blob/main/CITATION.cff)',
          f'- [Notes]({SITE}notes/)',f'- [Feed]({SITE}feed.xml)']
    if notes:
        llms.extend(['','## Notes',''])
        llms.extend(f'- [{n["title"]}]({SITE+('notes/'+n['slug']+'/')}) ({n["date"]}) — {n["summary"]}' for n in notes)
    subject_titles={
        'Law':'Lean 4 formalizations of law','Tax & trade':'Lean 4 projects on tax and trade',
        'Physics':'Lean 4 formalizations of physics','Chemistry':'Lean 4 formalizations of chemistry',
        'Life sciences':'Lean 4 projects on the life sciences','Earth science':'Lean 4 projects on earth science',
        'Economics':'Lean 4 formalizations of economics','Finance':'Lean 4 formalizations of finance',
        'Algorithms':'Lean 4 formalizations of algorithms','Hardware':'Lean 4 projects on hardware',
        'Software':'Lean 4 projects on software verification','AI':'Lean 4 projects on AI and machine learning',
        'Statistics':'Lean 4 projects on statistics','Mathematics':'Lean 4 formalizations of mathematics',
        'Society':'Lean 4 projects on society and social choice','Humanities':'Lean 4 projects on the humanities',
        'Philosophy':'Lean 4 formalizations of philosophy'}
    if set(subject_titles) != set(topics):
        raise ValueError('Check subject titles')

    def clip(text, limit=160):
        """Shorten to at most limit characters, cutting at a word boundary."""
        text=' '.join(text.split())
        if len(text) <= limit:
            return text
        cut=text[:limit-1].rsplit(' ',1)[0].rstrip(' ,;:.–—-(')
        return cut+'…'

    for group, directory, prefix, key, line in [
            (collections,'collections','collections','c','Follow a question across several fields with these short reading lists.'),
            (subjects,'subjects','subject','s','Browse Lean 4 projects by their primary subject, from tax law to statistical inference.')]:
        title=directory.title()
        llms.extend(['','## '+title,''])
        links=[]
        content=f'<h1>{title if key=="c" else "Lean 4 projects by subject"}</h1><p class="lead">{line}</p><!--share--><div class="tiles">'
        for s in group:
            name=s['title']
            route=prefix+'/'+s['slug']+'/'
            members=([by_name[n] for n in s['projects']] if key=='c' else
                     [r for r in rows if r['domain']==name])
            intro=s.get('description') or s['intro']
            links.append((name,route))
            llms.append(f'- [{name}]({SITE+route}) — {s["question"]}')
            content+=f"""<a class="tile" href="../{route}"><small>{len(members)} projects</small>
<h3>{h(name)}</h3><p>{h(s['question'])}</p></a>"""
            if key=='s':
                about=s['about']
                body=f"""<h1>{h(subject_titles[name])}</h1><h2 class="question">{h(s['question'])}</h2><p class="lead">{h(about)}</p>
<p>{h(intro)}</p>
<!--share--><h2>{len(members)} Lean 4 projects in {h(name)}</h2>{tiles(members,'../../')}
<p>{anchor('../../projects/#subject-'+s['slug'],'See every subject in the full list of Lean 4 projects →','link')}</p>"""
                page(route,key+'-'+s['slug'],subject_titles[name],s['question'],about,body,
                     itemlist(name,[(r['name'],project_path(r)) for r in members]),[(title,directory+'/')],s.get('description') or members[0]['summary'])
            else:
                used=[]
                for m in members:
                    if m['domain'] not in used:
                        used.append(m['domain'])
                subject_links=' · '.join(anchor('../../subject/'+topics[d]['slug']+'/',topics[d]['title']+' in Lean 4') for d in used)
                body=f"""<h1>{h(name)}</h1><h2 class="question">{h(s['question'])}</h2><p class="lead">{h(intro)}</p>
<!--share--><h2>{len(members)} projects</h2>{tiles(members,'../../')}
<div class="further"><h2>Subjects in this collection</h2><p>{subject_links}</p></div>"""
                page(route,key+'-'+s['slug'],name,s['question'],
                     f'{len(members)} Lean projects. '+intro,body,
                     itemlist(name,[(r['name'],project_path(r)) for r in members]),[(title,directory+'/')],s.get('description') or members[0]['summary'])
        page(directory+'/',directory,title if key=='c' else 'Lean 4 projects by subject',INDEX[directory][1],line,content+'</div>',itemlist(title,links))

    # Static list of every project, grouped by subject, so crawlers and readers can reach all entries without JavaScript.
    listing=''
    jumps=[]
    for s in subjects:
        members=sorted([r for r in rows if r['domain']==s['title']],key=lambda r:r['name'].lower())
        jumps.append(anchor('#subject-'+s['slug'],f'{s["title"]} ({len(members)})'))
        items=''.join(f'<li>{anchor("../"+project_path(r),r["name"])} — {h(r["summary"])}</li>' for r in members)
        listing+=(f'<h2 id="subject-{s["slug"]}">{anchor("../subject/"+s["slug"]+"/",subject_titles[s["title"]])} '
                  f'<small>({len(members)})</small></h2><p>{h(s["about"])}</p><ul class="listing">{items}</ul>')
    projects_body=(f'<h1>All {len(rows)} Lean 4 projects, grouped by subject</h1>'
                   f'<p class="lead">Every project listed in Awesome Proofs, grouped by its primary subject. '
                   f'Each name links to a page with a summary, scope notes and the source repository.</p>'
                   f'<p class="jumps">{" · ".join(jumps)}</p><!--share-->{listing}')
    page('projects/','projects','All Lean 4 projects by subject',INDEX['projects'][1],
         f'A list of all {len(rows)} Lean 4 projects and formalizations in Awesome Proofs, grouped by subject, with a one-line summary of each.',
         projects_body,itemlist('All Lean 4 projects',[(r['name'],project_path(r)) for r in rows]))

    # Related projects: the five closest matches by affinity, then reverse links so that
    # suggestions are more often mutual. Each list keeps between 4 and 6 entries where possible.
    def affinity_for(r, other):
        relevant=[c for c in collections if r['name'] in c['projects']]
        return (6*(other['domain']==r['domain']) + 4*len(set(other['tags']) & set(r['tags'])) +
                3*sum(other['name'] in c['projects'] for c in relevant) +
                2*(other['kind']==r['kind']) + (other['group']==r['group']))

    by_repo={r['repo']:r for r in rows}
    picks={}
    for r in rows:
        ranked=sorted([o for o in rows if o is not r],key=lambda o:(-affinity_for(r,o),o['name'].lower()))
        picks[r['repo']]=[o['repo'] for o in ranked[:5]]
    for r in rows:
        for target in list(picks[r['repo']]):
            back=picks[target]
            if r['repo'] in back or len(back) >= 6:
                continue
            back.append(r['repo'])
    # Projects that nothing else points to get a reverse link from their closest relative with room.
    pointed={x for lst in picks.values() for x in lst}
    for r in rows:
        if r['repo'] in pointed:
            continue
        ranked=sorted([o for o in rows if o is not r],key=lambda o:(-affinity_for(r,o),o['name'].lower()))
        for o in ranked:
            if len(picks[o['repo']]) < 6:
                picks[o['repo']].append(r['repo'])
                break
    related_map={repo:[by_repo[x] for x in lst] for repo,lst in picks.items()}

    for r in rows:
        topic=topics[r['domain']]
        path=project_path(r)
        name=r['name']
        sg='subject/'+topic['slug']+'/'
        relevant=[c for c in collections if name in c['projects']]
        related=related_map[r['repo']]
        facts=[('GitHub',anchor('https://github.com/'+r['repo'],r['repo'])),('Reviewed',r['reviewed'])]
        for field,label in [('toolchain','Lean version'),('license','Project licence')]:
            facts.append((label,anchor(r[field+'_url'],r[field].removeprefix('leanprover/lean4:')) if r[field] else 'Unclassified'))
        details=''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k,v in facts)
        links=''.join(anchor('../../?q='+quote(tag,safe=''),tag,'pill') for tag in r['tags'])
        reading=''.join(anchor('../../collections/'+c['slug']+'/',c['title']+' →','listlink') for c in relevant)
        badge=f'[![Listed in Awesome Proofs]({SITE}listed.svg)]({SITE+path})'
        body=f"""<div class="columns"><article>
<div class="eyebrow">{h(r['domain'])} &nbsp; / &nbsp; {h(r['kind'])}</div>
<h1>{h(name)}</h1><h2 class="question">{h(r['question'])}</h2><p class="lead">{h(r['summary'])}</p>
<div class="scope"><h2>Scope &amp; limitations</h2><p>{h(r['scope'])}</p></div>
<h2>What to check in the source</h2><p>{h(r['prompt'])}</p>
<p>{h(NOTES[r['kind']])}</p>
<div class="sharing">{anchor(r['source'],'Read the source ↗','btn')}<button class="border" data-bookmark="{h(r['repo'])}" hidden>Save project</button>
{anchor(GIT+'/issues/new?title='+quote('Correction — '+name),'Suggest a correction','link')}</div>
</article><aside>
<h2>Project details</h2><dl>{details}</dl><div class="pills">{links}</div>
{elsewhere(r)}<h2>Share this project</h2><!--share-->
<details><summary>Get the README badge</summary><img src="../../listed.svg" alt="Listed in Awesome Proofs" width="188" height="24">
<textarea readonly aria-label="Badge Markdown">{h(badge)}</textarea><button class="border" data-copy="{h(badge)}" hidden>Copy Markdown</button></details>
</aside></div>
<div class="further"><h2>Related reading</h2>{reading}{anchor('../../'+sg,'All Lean 4 projects in '+topic['title']+' →','listlink')}{anchor('../../projects/#subject-'+topic['slug'],'Full list of Lean 4 projects by subject →','listlink')}</div>
<h2>Related Lean 4 projects</h2>
{tiles(related,'../../')}
<p class="fine">This entry draws on project documentation and selected sources. We have not independently rebuilt the proofs. <a class="link" href="../../about/">How we review projects</a></p>"""
        page(path,'p-'+r['slug'],name+' · Lean for '+r['domain'],r['question'],clip(r['summary']+' '+r['scope']),body,
             {'@type':'SoftwareSourceCode','name':name,'description':r['summary'],'programmingLanguage':'Lean',
              'url':SITE+path,'codeRepository':'https://github.com/'+r['repo'],
              **({'sameAs':[l['url'] for l in r['links'] if l['kind'] in ('site','docs')]} if any(l['kind'] in ('site','docs') for l in r.get('links') or []) else {}),
              **({'subjectOf':[{'@type':{'post':'SocialMediaPosting','paper':'ScholarlyArticle','video':'VideoObject'}[l['kind']],'name':l['label'],'url':l['url']} for l in r['links'] if l['kind'] in ('post','paper','video')]} if any(l['kind'] in ('post','paper','video') for l in r.get('links') or []) else {}),
              **({'license':r['license_url']} if r['license_url'] else {})},
             [('Subjects','subjects/'),(topic['title'],sg)],r['summary'])

    def note_path(n):
        return 'notes/'+n['slug']+'/'

    def note_date(n):
        d=date.fromisoformat(n['date'])
        return f'{d.day} {d.strftime("%B %Y")}'

    for i,n in enumerate(notes):
        path=note_path(n)
        newer=notes[i-1] if i>0 else None
        older=notes[i+1] if i+1<len(notes) else None
        nav=''.join(x for x in [
            anchor('../../'+note_path(newer),'← Newer note: '+newer['title'],'listlink') if newer else '',
            anchor('../../notes/','All notes','listlink'),
            anchor('../../'+note_path(older),'Older note: '+older['title']+' →','listlink') if older else ''])
        body=(f'<div class="eyebrow">Note &nbsp; / &nbsp; <time datetime="{n["date"]}">{note_date(n)}</time></div>'
              f'<h1>{h(n["title"])}</h1>'
              + render_md(n['body'],'../../') +
              '<!--share-->'
              f'<div class="further">{nav}</div>')
        page(path,'n-'+n['slug'],n['title'],n['question'],n['description'],body,
             {'@type':'BlogPosting','headline':n['title'],'description':n['description'],
              'datePublished':n['date'],'dateModified':n['date'],
              'author':{'@type':'Organization','name':'Awesome Proofs contributors','url':GIT+'/graphs/contributors'},
              'publisher':{'@type':'Organization','name':'Awesome Proofs','url':SITE},
              'mainEntityOfPage':SITE+path,'url':SITE+path,'image':SITE+'cards/n-'+n['slug']+'.png'},
             [('Notes','notes/')],n['summary'])
    index_items=''.join(
        f'<li><time datetime="{n["date"]}">{note_date(n)}</time> · {anchor(n["slug"]+"/",n["title"])}<br>{h(n["summary"])}</li>'
        for n in notes)
    page('notes/','notes','Notes',INDEX['notes'][1],
         'Notes from Awesome Proofs about new entries, updates and how to read the directory.',
         f'<h1>Notes</h1><p class="lead">Short notes about what is in the directory and what has changed.</p><!--share-->'
         f'<ul class="listing">{index_items}</ul>',
         itemlist('Notes',[(n['title'],note_path(n)) for n in notes]))

    about=(ROOT/'scripts/about.html').read_text()
    page('about/','about','About the catalogue',INDEX['about'][1],
         'How Awesome Proofs selects Lean projects, describes evidence and records the limits of each claim.',about)
    extra=[(r,l) for r in rows for l in (r.get('links') or [])]
    if extra:
        llms.extend(['','## Elsewhere',''])
        for r in rows:
            for l in r.get('links') or []:
                llms.append(f'- [{r["name"]}]({SITE+project_path(r)}): [{l["label"]}]({l["url"]})')
    emit('llms.txt','\n'.join(llms)+'\n')
    full=['# Awesome Proofs: full directory','', '> '+description,'',
          'Coverage varies. Entries summarise project documentation and selected sources. We have not independently rebuilt the proofs.',
          '',f'Source data: {SITE}projects.json','',f'Short index: {SITE}llms.txt','',
          f'All projects grouped by subject: {SITE}projects/']
    if notes:
        full.extend(['',f'## Notes','',f'Index: {SITE}notes/'])
        for n in notes:
            plain=re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',
                         lambda m: f'{m.group(1)} ({m.group(2) if m.group(2).startswith("https://") else SITE+m.group(2)})', n['body'])
            full.extend(['',f'### {n["title"]}','',f'{SITE+('notes/'+n['slug']+'/')} · {n["date"]}','',plain])
    for s in subjects:
        members=sorted([r for r in rows if r['domain']==s['title']],key=lambda r:r['name'].lower())
        full.extend(['',f'## {s["title"]}','',s['about'],''])
        for r in members:
            full.append(f'### [{r["name"]}]({SITE+project_path(r)})')
            full.append('')
            full.append(f'- Summary: {r["summary"]}')
            full.append(f'- Scope and limitations: {r["scope"]}')
            full.append(f'- Type: {r["kind"]}')
            full.append(f'- Repository: https://github.com/{r["repo"]}')
            full.append(f'- Source inspected: {r["source"]}')
            if r.get('toolchain'):
                full.append(f'- Lean version: {r["toolchain"].removeprefix("leanprover/lean4:")}')
            if r.get('license'):
                full.append(f'- Licence: {r["license"]}')
            for l in r.get('links') or []:
                full.append(f'- {l["label"]}: {l["url"]}')
            full.append(f'- Reviewed: {r["reviewed"]}')
            full.append('')
    emit('llms-full.txt','\n'.join(full).rstrip()+'\n')
    # Atom feed. Dates come only from reviewed dates, so rebuilds are deterministic.
    def stamp(day):
        date.fromisoformat(day)
        return day+'T00:00:00Z'
    recent=sorted(rows,key=lambda r:r['name'].lower())
    recent=sorted(recent,key=lambda r:r['reviewed'],reverse=True)[:30]
    entries=''
    for n in notes:
        url=SITE+note_path(n)
        content=render_md(n['body'],SITE)
        entries+=(f'  <entry>\n    <title>{h(n["title"])}</title>\n    <link href="{h(url)}"/>\n'
                  f'    <id>tag:ukituki.github.io,2026:awesome-proofs:note:{h(n["slug"])}</id>\n'
                  f'    <updated>{stamp(n["date"])}</updated>\n    <published>{stamp(n["date"])}</published>\n'
                  f'    <category term="Notes"/>\n    <summary>{h(n["summary"])}</summary>\n'
                  f'    <content type="html">{h(content.replace("&#x27;","’"))}</content>\n  </entry>\n')
    for r in recent:
        url=SITE+project_path(r)
        entries+=(f'  <entry>\n    <title>{h(r["name"])}</title>\n    <link href="{h(url)}"/>\n'
                  f'    <id>{h(url)}</id>\n    <updated>{stamp(r["reviewed"])}</updated>\n'
                  f'    <category term="{h(r["domain"])}"/>\n'
                  f'    <summary>{h(r["summary"])}</summary>\n  </entry>\n')
    emit('feed.xml','<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
         '  <title>Awesome Proofs: notes and recently reviewed Lean 4 projects</title>\n'
         f'  <link href="{SITE}feed.xml" rel="self"/>\n  <link href="{SITE}"/>\n'
         f'  <id>{SITE}feed.xml</id>\n  <updated>{stamp(max([r["reviewed"] for r in rows]+[n["date"] for n in notes]))}</updated>\n'
         '  <author><name>Awesome Proofs contributors</name></author>\n'+entries+'</feed>\n')
    # lastmod comes from the projects' reviewed dates, never the build time, so rebuilds do not churn.
    newest=max(r['reviewed'] for r in rows)
    lastmod={}
    for r in rows:
        lastmod[project_path(r)]=r['reviewed']
    for c in collections:
        members=[by_name[n] for n in c['projects']]
        lastmod['collections/'+c['slug']+'/']=max((m['reviewed'] for m in members),default=newest)
    for t in subjects:
        members=[r for r in rows if r['domain']==t['title']]
        lastmod['subject/'+t['slug']+'/']=max((m['reviewed'] for m in members),default=newest)
    for n in notes:
        lastmod[note_path(n)]=n['date']
    if notes:
        lastmod['notes/']=max(n['date'] for n in notes)
    emit('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
         ''.join(f'  <url><loc>{SITE+path}</loc><lastmod>{lastmod.get(path,newest)}</lastmod></url>\n' for path in sorted(routes))+'</urlset>\n')
    emit('404.html',f"""<!doctype html><html lang="en"><head>
{GTM_HEAD}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Page missing | Awesome Proofs</title><link rel="stylesheet" href="{SITE}style.css"></head>
<body><main class="wrap reading"><h1>Page missing</h1><p>Try the project name or repository in the directory.</p>
<p>{anchor(SITE,'Search Awesome Proofs →','link')}</p></main></body></html>
""")
    print(f'Checked {len(routes)} static pages and their preview images.')

