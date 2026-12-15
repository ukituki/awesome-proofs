"""Generate share cards with Pillow and DejaVu Sans. Ordinary builds need neither."""
from pathlib import Path
import json
import re
import hashlib

ROOT = Path(__file__).resolve().parents[1]
HOME = "What can you prove with Lean?"
INDEX = {"home": ("Field guide", HOME, "Lean projects across disciplines"),
         "subjects": ("Subject index", "Where are people using Lean?", "Browse by subject"),
         "collections": ("Reading lists", "Which Lean projects should you read together?", "Browse collections"),
         "projects": ("All projects", "Which Lean 4 projects are listed here?", "All projects by subject"),
         "notes": ("Notes", "What is new in the directory?", "Notes from Awesome Proofs"),
         "notes": ("Notes", "What is new in the directory?", "Notes from Awesome Proofs"),
         "notes": ("Notes", "What is new in the directory?", "Notes from Awesome Proofs"),
         "notes": ("Notes", "What is new in the directory?", "Notes from Awesome Proofs"),
         "notes": ("Notes", "What is new in the directory?", "Notes from Awesome Proofs"),
         "notes": ("Notes", "What is new in the directory?", "Notes from Awesome Proofs"),
         "about": ("About the directory", "What does a checked proof tell us?", "How we review projects"),
         "repository": ("Open catalogue", HOME, "Explore the directory on GitHub")}


def specs():
    yield from INDEX.items()
    for note in sorted((ROOT/'notes').glob('*.md')) if (ROOT/'notes').is_dir() else []:
        meta = note.read_text(encoding='utf8').split('---')[1]
        fields = dict(line.split(':',1) for line in meta.strip().splitlines())
        fields = {k.strip(): v.strip() for k,v in fields.items()}
        yield 'n-'+fields['slug'], ('Note', fields['question'], fields['title'])
    for note in sorted((ROOT/'notes').glob('*.md')) if (ROOT/'notes').is_dir() else []:
        meta = note.read_text(encoding='utf8').split('---')[1]
        fields = dict(line.split(':',1) for line in meta.strip().splitlines())
        fields = {k.strip(): v.strip() for k,v in fields.items()}
        yield 'n-'+fields['slug'], ('Note', fields['question'], fields['title'])
    for note in sorted((ROOT/'notes').glob('*.md')) if (ROOT/'notes').is_dir() else []:
        meta = note.read_text(encoding='utf8').split('---')[1]
        fields = dict(line.split(':',1) for line in meta.strip().splitlines())
        fields = {k.strip(): v.strip() for k,v in fields.items()}
        yield 'n-'+fields['slug'], ('Note', fields['question'], fields['title'])
    for note in sorted((ROOT/'notes').glob('*.md')) if (ROOT/'notes').is_dir() else []:
        meta = note.read_text(encoding='utf8').split('---')[1]
        fields = dict(line.split(':',1) for line in meta.strip().splitlines())
        fields = {k.strip(): v.strip() for k,v in fields.items()}
        yield 'n-'+fields['slug'], ('Note', fields['question'], fields['title'])
    for note in sorted((ROOT/'notes').glob('*.md')) if (ROOT/'notes').is_dir() else []:
        meta = note.read_text(encoding='utf8').split('---')[1]
        fields = dict(line.split(':',1) for line in meta.strip().splitlines())
        fields = {k.strip(): v.strip() for k,v in fields.items()}
        yield 'n-'+fields['slug'], ('Note', fields['question'], fields['title'])
    for note in sorted((ROOT/'notes').glob('*.md')) if (ROOT/'notes').is_dir() else []:
        meta = note.read_text(encoding='utf8').split('---')[1]
        fields = dict(line.split(':',1) for line in meta.strip().splitlines())
        fields = {k.strip(): v.strip() for k,v in fields.items()}
        yield 'n-'+fields['slug'], ('Note', fields['question'], fields['title'])
    for file, prefix, label in [('projects','p',None), ('collections','c','Collection'), ('subjects','s','Subject')]:
        for row in json.loads((ROOT / (file+'.json')).read_text()):
            yield prefix+'-'+row['slug'], (label or row['domain'], row['question'], row.get('name') or row['title'])


def render():
    from PIL import Image, ImageFont, ImageDraw, PngImagePlugin
    blue, ink = '#204fd9', '#101f40'
    faces = re.findall(r'<path fill="rgb\((.*?)\)" d="M(.*?)Z"', (ROOT/'knot.svg').read_text())
    assert faces
    knot = Image.new("RGB",(452,330),'#f1f5ff')
    for rgb, points in faces:
        xy = [tuple(map(float,p.split(','))) for p in points.split()]
        ImageDraw.Draw(knot).polygon([(round((x+264)*.96),round((y+166)*.96)) for x,y in xy],
                                     fill=tuple(map(int,rgb.split(','))),outline='#2854c3')
    def font(n,b=True):
        return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
    (ROOT/'cards').mkdir(exist_ok=True)
    for key, spec in specs():
        label, q, title = spec
        w,h = (1280,640) if key=='repository' else (1200,630)
        im = Image.new('RGB',(w,h),'#f1f5ff')
        im.paste(knot,(w-478,148))
        d = ImageDraw.Draw(im)
        for i,col in enumerate(['#183fae','#3c70ff','#2c5fed']):
            y=87-i*10
            d.polygon([(62,y),(88,y-13),(114,y),(88,y+13)],fill=col,outline='white',width=2)
        d.text((127,76),'Awesome Proofs',font=font(32),fill=ink,anchor='lm')
        d.text((64,174),label.upper(),font=font(23),fill=blue,anchor='lm')
        for n in range(66,31,-1):
            f=font(n)
            lines=['']
            for word in q.split():
                v=(lines[-1]+' '+word).strip()
                if f.getlength(v)>w-565:
                    lines.append(word)
                else:
                    lines[-1]=v
            if len(lines)*n*1.17 <= 258 and all(f.getlength(s)<=w-565 for s in lines):
                break
        for i,line in enumerate(lines):
            d.text((60,202+round(i*n*1.17)),line,font=f,fill=ink,anchor='lt')
        d.line((64,h-128,w-64,h-128),fill='#b9cdf3',width=2)
        fs=next(font(n) for n in range(30,12,-1) if font(n).getlength(title)<w-445)
        d.text((64,h-72),title,font=fs,fill=blue,anchor='lm')
        d.text((w-64,h-72),'LEAN  /  FIELD GUIDE',font=font(20,False),fill=ink,anchor='rm')
        info=PngImagePlugin.PngInfo()
        info.add_text('spec',fingerprint(spec))
        im.quantize(colors=48,dither=0).save(ROOT/f'cards/{key}.png',pnginfo=info,optimize=True)


def fingerprint(spec):
    return hashlib.sha256(json.dumps(spec).encode()).hexdigest()


def check_cards():
    for key,spec in specs():
        data=(ROOT/f'cards/{key}.png').read_bytes()
        size = (1280,640) if key=='repository' else (1200,630)
        if (len(data)>300000 or fingerprint(spec).encode() not in data or
                data[16:24]!=b''.join(n.to_bytes(4,'big') for n in size)):
            raise ValueError(f'Update {key} with python3 scripts/cards.py')


if __name__=='__main__':
    render()
    check_cards()
