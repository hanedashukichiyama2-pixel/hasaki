import codecs, re

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

ICON = '<i class="fas fa-chevron-right cat-arrow"></i> '

for path in paths:
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()
    
    html = html.replace(ICON, '')
    
    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(html)
    print(f'Fixed: {path}')
