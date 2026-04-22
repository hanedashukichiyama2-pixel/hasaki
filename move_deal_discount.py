import glob
import codecs
import re

for filepath in glob.glob(r'c:\xampp\htdocs\hasaki\*.html'):
    with codecs.open(filepath, 'r', 'utf-8') as f:
        html = f.read()

    # Pattern to match <span class="deal-discount-pill">-30 %</span> ... <div class="deal-img-wrapper">
    # We capture the percentage, and the whitespace between them.
    pat = r'<span class="deal-discount-pill">(-?\d+\s*%)</span>([\s\S]*?)<div class="deal-img-wrapper">'
    
    def replacer(m):
        pct = m.group(1).replace(' ', '')
        between = m.group(2)
        # Inject style='position: relative;' to guarantee the anchor works if it was missing CSS.
        return between + '<div class="deal-img-wrapper" style="position: relative;">\n                        <span class="product-badge-discount">' + pct + '</span>'

    new_html = re.sub(pat, replacer, html)

    if new_html != html:
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.write(new_html)
        print(f'Fixed deals UI in {filepath}')
print('Done!')
