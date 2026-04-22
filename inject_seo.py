import codecs
import re

print('Reading full bottom section from ban-giao-hoan-chinh/index.html...')
with codecs.open(r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\index.html', 'r', 'utf-8') as f:
    source_html = f.read()

# The target is the SEO section and Category section starting from <!-- SEO & COMPANY INFO FOOTER --> down to before <!-- Script Placeholder -->
start_idx = source_html.find('<!-- SEO & COMPANY INFO FOOTER -->')
end_idx = source_html.find('<!-- Script Placeholder -->')

if start_idx == -1 or end_idx == -1:
    print('Failed to find SEO blocks')
    exit(1)

seo_block = source_html[start_idx:end_idx].strip()
print(f'Found SEO+Category block! Size: {len(seo_block)} chars')

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\index.html'
]

for path in paths:
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()
    
    if seo_block[:20] in html:
        print(f'Already has SEO block in {path}')
        continue

    # We will inject seo_block right after </footer>
    footer_end_idx = html.rfind('</footer>')
    if footer_end_idx == -1:
        print(f'No footer found in {path}')
        continue
        
    footer_end_idx += len('</footer>')
    
    html = html[:footer_end_idx] + '\n\n' + seo_block + '\n' + html[footer_end_idx:]
    print(f'Injected SEO block into {path}')

    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(html)
        
print('Done!')
