import codecs, re, glob
import pandas as pd
from collections import Counter

df = pd.read_excel('DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

categories = {
    'do-uong-giai-khat.html': { 'name': 'Đồ Uống & Giải Khát', 'keywords': ['nước', 'sữa', 'bia', 'trà', 'cà phê', 'cafe', 'yến', 'coca', 'pepsi', 'fanta', 'sprite', 'mirinda', 'fami', 'sâm', 'bò húc', 'redbull', 'sting'] },
    'cham-soc-ca-nhan.html': { 'name': 'Chăm Sóc Cá Nhân', 'keywords': ['sữa rửa mặt', 'kem chống nắng', 'son', 'serum', 'sữa tắm', 'tẩy trang', 'kem dưỡng', 'mặt nạ', 'dầu gội', 'dầu xả', 'dưỡng', 'lăn', 'xịt', 'băng dạ', 'bàn chải', 'kem đánh răng', 'kem', 'sáp', 'nước hoa'] },
    'gia-vi-do-kho.html': { 'name': 'Gia Vị & Đồ Khô', 'keywords': ['mắm', 'dầu ăn', 'bột', 'xốt', 'gia vị', 'nước tương', 'đường', 'muối', 'tiêu', 'nêm', 'hảo', 'gạo', 'mì', 'miến', 'phở', 'tương', 'tỏi', 'ớt', 'xì dầu'] },
    'banh-keo-snack.html': { 'name': 'Bánh Kẹo & Snack', 'keywords': ['bánh', 'kẹo', 'snack', 'thạch', 'chocopile', 'khoai tây', 'hura', 'solite', 'kẹo dẻo', 'bánh quy', 'chocopie', 'sô cô la', 'chocolate'] },
    'cham-soc-gia-dinh.html': { 'name': 'Chăm Sóc Gia Đình', 'keywords': ['nước giặt', 'nước rửa chén', 'nước xả', 'omo', 'sunlight', 'xà phòng', 'giấy', 'khăn ướt', 'tẩy', 'lau', 'comfort', 'downy', 'sáp thơm', 'xịt phòng', 'nước tẩy bồn cầu', 'rửa tay', 'lifebuoy', 'nước lau sàn'] }
}

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit(): return "100.000"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.')

generics = ['mì', 'nước', 'bánh', 'kẹo', 'sữa', 'trà', 'bia', 'dầu', 'bột', 'gạo', 'tương', 'xúc', 'thực', 'đồ', 'mắm', 'kem', 'giấy', 'trái', 'trứng', 'chocopile', 'thạch', 'snack', 'thịt', 'cafe', 'cà']
generics_set = set(generics)

with codecs.open('hang-moi-ve.html', 'r', 'utf-8') as f:
    template = f.read()

for fpath, data in categories.items():
    cat_name = data['name']
    keywords = data['keywords']
    
    # 1. Filter Database
    cat_df = df[df['Tên hàng'].astype(str).str.lower().apply(lambda x: any(k in x for k in keywords))]
    # Get top 40 products for this category
    prods = cat_df.tail(40)
    
    KNOWN_BRANDS = [
        'Unilever', 'Omo', 'Comfort', 'Sunlight', 'Lifebuoy', 'Clear', 'Dove', 'Sunsilk', 
        'Hasu', 'Niva', 'Kleen', 'Ajinomoto', 'Oreo', 'Chocopie', 'Coca Cola', 'Pepsi', 'Sting',
        'Fami', 'Redbull', 'Gấu', 'Knorr', 'Maggi', 'Nam Dương', 'Chin-su', 'Cholimex',
        'L\'oreal', 'Maybelline', 'Vichy', 'Cocoon', 'Senka', 'Hada Labo', 'P/S', 'Close up',
        'Nivea', 'Romano', 'X-Men', 'Gillette', 'Kotex', 'Diana', 'Laurier', 'Simply', 'Neptune',
        'Derladie', 'Colab', 'Garnier', 'Bioderma', 'Klairs', 'SVR', 'Eucerin', 'Laroche Posay', 
        'CeraVe', 'Paula', 'Simple', 'Acnes', 'Aquafina', 'Dasani', 'Lavie', 'Nước Ngọt', 'Bia'
    ]

    brand_counts = Counter()
    for name in cat_df['Tên hàng'].astype(str):
        name_lower = name.lower()
        extracted_brand = None
        for b in KNOWN_BRANDS:
            if b.lower() in name_lower:
                extracted_brand = b
                break
        
        if not extracted_brand:
            parts = name.split()
            if not parts: continue
            first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
            extracted_brand = first.replace('+', '').replace('-', '').title()
            
        if len(extracted_brand) > 1: brand_counts[extracted_brand] += 1
        
    top_brands = [b[0] for b in brand_counts.most_common(40)]
    brand_html = ''
    for i, b in enumerate(top_brands):
        display_style = ' style="display:none;" class="hidden-brand"' if i >= 6 else ''
        brand_html += f'                            <label{display_style}><input type="checkbox"> {b}</label>\n'
        
    # 3. Build HTML
    cards_html = ""
    for _, row in prods.iterrows():
        name = str(row.get('Tên hàng', 'Sản phẩm mới'))
        price_current = row.get('Giá bán', 100000)
        
        parts = name.split()
        brand = "Khác"
        name_lower_p = name.lower()
        for b in KNOWN_BRANDS:
            if b.lower() in name_lower_p:
                brand = b
                break
        if brand == "Khác" and parts:
            first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
            brand = first.replace('+', '').replace('-', '').title()
            
        price_old_val = int(price_current * 1.1)
        img_val = str(row.get('Hình ảnh (url1,url2...)', ''))
        if img_val and img_val != 'nan':
            img = img_val.split(',')[0]
        else:
            import urllib.parse
            safe_text = urllib.parse.quote(name[:12] + '..')
            img = f"https://placehold.co/160x160/e0f7fa/006064?text={safe_text}"
            
        cards_html += f'''                    <a href="san-pham.html" style="display:block;text-decoration:none;background:white;border:1px solid #eee;border-radius:10px;overflow:hidden;transition:box-shadow .2s;" onmouseover="this.style.boxShadow=\'0 4px 16px rgba(0,0,0,0.12)\'" onmouseout="this.style.boxShadow=\'none\'">
                        <div style="position:relative;">
                            <img src="{img}" alt="{name}" style="width:100%;height:200px;object-fit:cover;display:block;">
                            <div style="position:absolute;top:8px;left:8px;background:#e74c3c;color:white;font-size:11px;font-weight:800;padding:3px 8px;border-radius:4px;">-10 %</div>
                        </div>
                        <div style="padding:10px 12px 12px;">
                            <div style="font-size:16px;font-weight:800;color:#e74c3c;">{format_price(price_current)} <u>đ</u> <span style="font-size:12px;font-weight:400;color:#aaa;text-decoration:line-through;">{format_price(price_old_val)} đ</span></div>
                            <div style="font-size:12px;font-weight:700;color:#326e51;margin-top:3px;">{brand}</div>
                            <div style="font-size:13px;color:#333;margin-top:3px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{name}</div>
                        </div>
                    </a>\n'''

    # Replace content
    html = template
    html = re.sub(r'<title>.*?</title>', f'<title>{cat_name} | Hasaki VN</title>', html, flags=re.DOTALL)
    html = html.replace('Hàng Mới Về', cat_name)
    pat_brand = r'(<div class="filter-search-input">.*?</div>\s*<div class="filter-check-list">)(.*?)(</div>\s*<div class="filter-show-more">)'
    html = re.sub(pat_brand, rf'\g<1>\n{brand_html}                        \g<3>', html, flags=re.DOTALL)
    pat_grid = r'(<div style="display:grid;grid-template-columns:repeat\(4,1fr\);gap:12px;">\s*)(.*?)(?=</div>\s*<!-- Pagination -->)'
    html = re.sub(pat_grid, rf'\g<1>{cards_html}\n                    ', html, flags=re.DOTALL)

    with codecs.open(fpath, 'w', 'utf-8') as f:
        f.write(html)
    print(f"Generated {fpath} with {len(prods)} products. Found {len(top_brands)} specific brands.")

print("DONE")
