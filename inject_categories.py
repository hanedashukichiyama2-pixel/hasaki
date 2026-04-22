import pandas as pd
import re
import codecs
from collections import Counter

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    names = df['Tên hàng'].dropna().tolist()

    # Heuristic for categories
    cat_counts = Counter()
    brand_counts = Counter()
    
    for name in names:
        n_lower = name.lower()
        if 'kem chống nắng' in n_lower: cat_counts['Kem Chống Nắng'] += 1
        elif 'sữa rửa mặt' in n_lower: cat_counts['Sữa Rửa Mặt'] += 1
        elif 'tẩy trang' in n_lower: cat_counts['Tẩy Trang'] += 1
        elif 'son' in n_lower: cat_counts['Son Môi'] += 1
        elif 'serum' in n_lower: cat_counts['Serum'] += 1
        elif 'mặt nạ' in n_lower: cat_counts['Mặt Nạ'] += 1
        elif 'sữa tắm' in n_lower: cat_counts['Sữa Tắm'] += 1
        elif 'kem dưỡng' in n_lower: cat_counts['Kem Dưỡng'] += 1
        elif 'dầu dừa' in n_lower: cat_counts['Dầu Dừa'] += 1
        elif 'dầu gội' in n_lower: cat_counts['Dầu Gội'] += 1
        else: cat_counts['Chăm Sóc Da Khác'] += 1
            
        parts = name.split()
        if parts:
            b = parts[0].upper()
            if len(b) > 2 and b.isalpha():
                brand_counts[b] += 1
                
    top_cats = [c[0] for c in cat_counts.most_common(6)]
    top_brands = [b[0] for b in brand_counts.most_common(6)]

    print("Top Cats:", top_cats)
    print("Top Brands:", top_brands)
    
    # 1. Update san-pham-ban-chay.html Sidebar Checklists
    with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'r', 'utf-8') as f:
        html = f.read()
        
    cat_html = '<li><a href="#" class="active">Tất cả sản phẩm bán chạy</a></li>\n'
    for c in top_cats:
        cat_html += f'                            <li><a href="#">{c}</a></li>\n'
        
    brand_html = ''
    for b in top_brands:
        brand_html += f'                            <label><input type="checkbox"> {b}</label>\n'

    # Regex replace Danh Muc
    pat_cat = r'(<div class="filter-group-title">Danh Mục <i class="fas fa-chevron-up"></i></div>\s*<ul class="filter-list">)(.*?)(</ul>)'
    html = re.sub(pat_cat, rf'\g<1>\n{cat_html}                        \g<3>', html, flags=re.DOTALL)
    
    # Regex replace Thuong Hieu
    pat_brand = r'(<div class="filter-search-input">.*?</div>\s*<div class="filter-check-list">)(.*?)(</div>\s*<div class="filter-show-more">)'
    html = re.sub(pat_brand, rf'\g<1>\n{brand_html}                        \g<3>', html, flags=re.DOTALL)

    with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'w', 'utf-8') as f:
        f.write(html)
        
    print("Updated categories and brands in san-pham-ban-chay.html")

except Exception as e:
    print(f"Exception occurred: {e}")
