"""Writes preview/ : the site with relative links and no analytics, for the preview artifact."""
import re,pathlib,os
site=pathlib.Path('site'); out=pathlib.Path('preview')
def rel(u,up):
    u,_,f=u.partition('#'); f='#'+f if _ else ''
    t='index.html' if u=='/' else u.strip('/')+'/index.html' if u.endswith('/') else u.lstrip('/')
    return up+t+f
for src in sorted(site.rglob('index.html')):
    r=src.relative_to(site); up='../'*(len(r.parts)-1); s=src.read_text()
    s=re.sub(r'<script>window\.va=.*?</script><script defer src="/_vercel[^>]*></script>','',s)
    s=re.sub(r'(href|src)="(/[^"]*?)(?:\?v=\d+)?"',lambda m:f'{m[1]}="{rel(m[2],up)}"',s)
    s=re.sub(r'((?:image)?srcset)="([^"]+)"',lambda m:m[1]+'="'+m[2].replace('/img/',up+'img/')+'"',s)
    s=s.replace('url(/fonts/','url('+up+'fonts/')
    d=out/r; d.parent.mkdir(parents=True,exist_ok=True); d.write_text(s)
js=(site/'site.js').read_text()
js=js.replace("(function(){","(function(){\n  var UP=document.querySelector('script[src$=\"site.js\"]').getAttribute('src').replace('site.js','');",1)
js=js.replace("""'<a href="'+l[1]+'">'""","""'<a href="'+UP+(l[1]==='/'?'':l[1].slice(1))+'index.html">'""")
(out/'site.js').write_text(js)
