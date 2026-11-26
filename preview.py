import pathlib,re,shutil
shutil.rmtree('preview',ignore_errors=True); shutil.copytree('site','preview')
root=pathlib.Path('preview')
for f in root.rglob('*.html'):
    pre='../'*(len(f.relative_to(root).parts)-1)
    s=f.read_text()
    s=re.sub(r'href="(/(?:[a-z-]+/)*)"',lambda m:'href="'+pre+(m.group(1).strip('/')+'/' if m.group(1)!='/' else '')+'index.html"',s)
    f.write_text(s.replace('href="/favicon.svg"',f'href="{pre}favicon.svg"'))
