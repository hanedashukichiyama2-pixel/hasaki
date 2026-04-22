import pandas as pd
import re
import codecs
from collections import Counter

df = pd.read_excel('DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

generics = ['mì', 'nước', 'bánh', 'kẹo', 'sữa', 'trà', 'bia', 'dầu', 'bột', 'gạo', 'tương', 'xúc', 'thực', 'đồ', 'mắm', 'kem', 'giấy', 'trái', 'trứng', 'chocopile', 'thạch', 'snack', 'thịt', 'cafe', 'cà']
generics_set = set(generics)

brand_counts = Counter()

for name in df['Tên hàng'].astype(str):
    parts = name.split()
    if not parts: continue
    
    first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
    first = first.replace('+', '').replace('-', '')
    if len(first) > 1:
        brand_counts[first.title()] += 1

top_brands = [b[0] for b in brand_counts.most_common(40)]

brand_html = ''
for i, b in enumerate(top_brands):
    display_style = ' style="display:none;" class="hidden-brand"' if i >= 6 else ''
    brand_html += f'                            <label{display_style}><input type="checkbox"> {b}</label>\n'

for fpath in ['hang-moi-ve.html', 'san-pham-ban-chay.html', 'hasaki_deals.html']:
    with codecs.open(fpath, 'r', 'utf-8') as f:
        html = f.read()

    pat_brand = r'(<div class="filter-search-input">.*?</div>\s*<div class="filter-check-list">)(.*?)(</div>\s*<div class="filter-show-more">)'
    html = re.sub(pat_brand, rf'\g<1>\n{brand_html}                        \g<3>', html, flags=re.DOTALL)

    # Also add the toggle JS snippet before the end of the file if not present
    toggle_js = """
<script>
document.querySelectorAll('.filter-show-more').forEach(btn => {
    btn.addEventListener('click', function() {
        const list = this.previousElementSibling;
        const hiddens = list.querySelectorAll('.hidden-brand');
        const isExpanding = this.innerHTML.includes('Xem thêm');
        
        hiddens.forEach(el => {
            el.style.display = isExpanding ? 'block' : 'none';
        });
        
        if (isExpanding) {
            this.innerHTML = 'Thu gọn <i class="fas fa-angle-up"></i>';
        } else {
            this.innerHTML = 'Xem thêm <i class="fas fa-angle-down"></i>';
        }
    });
});
</script>
"""
    if "Thu gọn <i class=" not in html:
        html = html.replace('</body>', toggle_js + '\n</body>')

    with codecs.open(fpath, 'w', 'utf-8') as f:
        f.write(html)
        
print("Replaced Brands in Sidebars with Show More logic.")
