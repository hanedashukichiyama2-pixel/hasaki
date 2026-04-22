import codecs
import re

print('Reading full bottom section from ban-giao-hoan-chinh/index.html...')
with codecs.open(r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\index.html', 'r', 'utf-8') as f:
    source_html = f.read()

start_idx = source_html.find('<!-- FOOTER -->')
end_idx = source_html.find('<!-- Script Placeholder -->')
if start_idx == -1 or end_idx == -1:
    print('Failed to find footer bounds')
    exit(1)

full_footer_html = source_html[start_idx:end_idx].strip()
print(f'Found full footer block! Size: {len(full_footer_html)} chars')

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\index.html'
]

for path in paths:
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()
    
    f_start = html.find('<!-- FOOTER -->')
    if f_start == -1:
        f_start = html.find('<footer')
        
    s_end = html.find('<!-- Script Placeholder -->')
    if s_end == -1:
        s_end = html.find('<!-- Mega Menu JS -->')
    if s_end == -1:
        s_end = html.find('<script id="cat-toggle-js"')
    if s_end == -1:
        s_end = html.find('<script>')
        
    if f_start != -1 and s_end != -1 and s_end > f_start:
        html = html[:f_start] + full_footer_html + '\n\n        ' + html[s_end:]
        print(f'Replaced bottom section in {path}')
    else:
        print(f'Could not safely replace in {path}: f_start={f_start}, s_end={s_end}')

    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(html)
        
print('Done!')
