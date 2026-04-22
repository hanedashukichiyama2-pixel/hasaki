import re
import codecs
from collections import Counter

fpaths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

for fpath in fpaths:
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()

        brand_pattern = r'<div style="font-size:12px;font-weight:700;color:#326e51;margin-top:3px;">(.*?)</div>'
        brands = re.findall(brand_pattern, html)
        brands = [b.strip() for b in brands if b.strip()]
        
        brand_counts = Counter(brands)
        distinct_brands = [b[0] for b in brand_counts.most_common()]

        brand_html = ''
        for i, b in enumerate(distinct_brands):
            display_style = ' style="display:none;" class="hidden-brand"' if i >= 6 else ''
            brand_html += f'                            <label{display_style}><input type="checkbox"> {b}</label>\n'

        pat_brand = r'(<div class="filter-search-input">.*?</button>\s*</div>\s*<div class="filter-check-list">)(.*?)(</div>\s*<div class="filter-show-more">)'
        # wait, the previous code had:
        pat_brand2 = r'(<div class="filter-search-input">.*?</div>\s*<div class="filter-check-list">)(.*?)(</div>\s*<div class="filter-show-more">)'
        
        html = re.sub(pat_brand2, rf'\g<1>\n{brand_html}                        \g<3>', html, flags=re.DOTALL)

        with codecs.open(fpath, 'w', 'utf-8') as f:
            f.write(html)
        print(f"✅ Updated {fpath} with brands: {distinct_brands[:10]}...")
    except Exception as e:
        print(f"❌ Error on {fpath}: {e}")
