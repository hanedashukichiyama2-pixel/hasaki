import codecs, re, glob
import pandas as pd
from collections import Counter

df = pd.read_excel('DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit(): return "100.000"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.')

def slugify(s):
    s = s.lower()
    s = re.sub(r'[àáạảãâầấậẩẫăằắặẳẵ]', 'a', s)
    s = re.sub(r'[èéẹẻẽêềếệểễ]', 'e', s)
    s = re.sub(r'[ìíịỉĩ]', 'i', s)
    s = re.sub(r'[òóọỏõôồốộổỗơờớợởỡ]', 'o', s)
    s = re.sub(r'[ùúụủũưừứựửữ]', 'u', s)
    s = re.sub(r'[ỳýỵỷỹ]', 'y', s)
    s = re.sub(r'[đ]', 'd', s)
    s = re.sub(r'[^a-z0-9\s-]', '', s)
    return re.sub(r'[-\s]+', '-', s).strip('-')

generics_set = set(['mì', 'nước', 'bánh', 'kẹo', 'sữa', 'trà', 'bia', 'dầu', 'bột', 'gạo', 'tương', 'xúc', 'thực', 'đồ', 'mắm', 'kem', 'giấy', 'trái', 'trứng', 'chocopile', 'thạch', 'snack', 'thịt', 'cafe', 'cà'])

# Definition of taxonomy
nav_tree = {
    'do-uong-giai-khat.html': {
        'name': 'Đồ Uống & Giải Khát',
        'subs': {
            'Nước Ngọt': ['nước', 'coca', 'pepsi', 'fanta', 'sprite', 'mirinda', 'sting', 'bò húc', 'redbull'],
            'Sữa': ['sữa', 'fami'],
            'Bia': ['bia'],
            'Trà & Cà Phê': ['trà', 'cà phê', 'cafe'],
            'Nước Yến': ['yến', 'sâm']
        }
    },
    'cham-soc-ca-nhan.html': {
        'name': 'Chăm Sóc Cá Nhân',
        'subs': {
            'Sữa Rửa Mặt': ['sữa rửa mặt'],
            'Kem Chống Nắng': ['kem chống nắng'],
            'Son Môi': ['son'],
            'Serum': ['serum'],
            'Sữa Tắm': ['sữa tắm'],
            'Tẩy Trang': ['tẩy trang'],
            'Kem Dưỡng': ['kem dưỡng', 'dưỡng'],
            'Mặt Nạ': ['mặt nạ'],
            'Dầu Gội & Xả': ['dầu gội', 'dầu xả'],
            'Nước Hoa': ['nước hoa', 'lăn', 'xịt']
        }
    },
    'gia-vi-do-kho.html': {
        'name': 'Gia Vị & Đồ Khô',
        'subs': {
            'Nước Mắm': ['mắm'],
            'Dầu Ăn': ['dầu ăn'],
            'Xốt & Tương': ['xốt', 'nước tương', 'xì dầu', 'tương', 'tỏi', 'ớt'],
            'Gia Vị Tẩm Ướp': ['gia vị', 'đường', 'muối', 'tiêu', 'nêm', 'hảo', 'bột'],
            'Chất Bột & Gạo': ['gạo', 'mì', 'miến', 'phở']
        }
    },
    'banh-keo-snack.html': {
        'name': 'Bánh Kẹo & Snack',
        'subs': {
            'Bánh': ['bánh', 'hura', 'solite', 'chocopile', 'chocopie'],
            'Kẹo': ['kẹo', 'sô cô la', 'chocolate'],
            'Snack': ['snack', 'khoai tây'],
            'Thạch': ['thạch']
        }
    },
    'cham-soc-gia-dinh.html': {
        'name': 'Chăm Sóc Gia Đình',
        'subs': {
            'Nước Giặt & Xả': ['nước giặt', 'nước xả', 'omo', 'comfort', 'downy'],
            'Nước Rửa Chén': ['nước rửa chén', 'sunlight'],
            'Tẩy Rửa': ['tẩy', 'lau', 'sáp thơm', 'xịt phòng', 'nước tẩy bồn cầu', 'nước lau sàn'],
            'Giấy & Tắm Gội': ['giấy', 'khăn ướt', 'xà phòng', 'rửa tay', 'lifebuoy']
        }
    }
}

with codecs.open('hang-moi-ve.html', 'r', 'utf-8') as f:
    template = f.read()

# For each Main category, we will:
# 1. Update the Main Category's own file to have proper sidebar.
# 2. Spawn Sub-Category files.

for main_html, main_data in nav_tree.items():
    main_name = main_data['name']
    subs = main_data['subs']
    
    # Generate unified Sidebar HTML for this entire category tree
    sidebar_html = f'<li><a href="{main_html}">{main_name}</a></li>\\n'
    for s_name in subs.keys():
        s_slug = slugify(s_name) + '.html'
        sidebar_html += f'                            <li><a href="{s_slug}">{s_name}</a></li>\\n'
        
    def replace_sidebar(html_content, active_text):
        # We need to add class="active" to the mapped element
        replaced = html_content
        pat = r'(<div class="filter-group-title">Danh Mục <i class="fas fa-chevron-up"></i></div>\s*<ul class="filter-list">)(.*?)(</ul>)'
        new_side = sidebar_html.replace(f'>{active_text}</a>', f'" class="active" style="font-weight: 800; color: #326e51;">{active_text}</a>')
        return re.sub(pat, rf'\\g<1>\\n{new_side}                        \\g<3>', replaced, flags=re.DOTALL)

    # 1. Update Main File
    try:
        with codecs.open(main_html, 'r', 'utf-8') as f:
            t_m = f.read()
        t_m = replace_sidebar(t_m, main_name)
        with codecs.open(main_html, 'w', 'utf-8') as f:
            f.write(t_m)
        print(f"Updated Sidebar for {main_html}")
    except:
        pass
        
    # 2. Spawn Subcategory Files
    for s_name, kws in subs.items():
        s_slug = slugify(s_name) + '.html'
        cat_df = df[df['Tên hàng'].astype(str).str.lower().apply(lambda x: any(k in x for k in kws))]
        prods = cat_df.tail(40)
        
        # Build Brands Checkbox
        brand_counts = Counter()
        for name in cat_df['Tên hàng'].astype(str):
            parts = name.split()
            if not parts: continue
            first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
            first = first.replace('+', '').replace('-', '')
            if len(first) > 1: brand_counts[first.title()] += 1
            
        top_brands = [b[0] for b in brand_counts.most_common(40)]
        brand_html = ''
        for i, b in enumerate(top_brands):
            display_style = ' style="display:none;" class="hidden-brand"' if i >= 6 else ''
            brand_html += f'                            <label{display_style}><input type="checkbox"> {b}</label>\n'
            
        # Build Products HTML
        cards_html = ""
        for _, row in prods.iterrows():
            name = str(row.get('Tên hàng', 'Sản phẩm mới'))
            price_current = row.get('Giá bán', 100000)
            
            parts = name.split()
            brand = "BRAND"
            if parts:
                first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
                brand = first.replace('+', '').replace('-', '').title()
                
            price_old_val = int(price_current * 1.1)
            img_val = str(row.get('Hình ảnh (url1,url2...)', ''))
            if img_val and img_val != 'nan':
                img = img_val.split(',')[0]
            else:
                import urllib.parse
                safe_b = urllib.parse.quote(brand.replace(' ', '+'))
                img = f"https://placehold.co/160x160/e0f7fa/006064?text={safe_b}"
                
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
                        
        # Substitute into template
        html = template
        html = re.sub(r'<title>.*?</title>', f'<title>{s_name} | Hasaki VN</title>', html, flags=re.DOTALL)
        html = html.replace('Hàng Mới Về', f"{main_name} > {s_name}")
        html = html.replace('Bạt Ngàn Quà Tặng', s_name)
        
        # Replace Brands Checkbox
        pat_brand = r'(<div class="filter-search-input">.*?</div>\s*<div class="filter-check-list">)(.*?)(</div>\s*<div class="filter-show-more">)'
        html = re.sub(pat_brand, rf'\g<1>\n{brand_html}                        \g<3>', html, flags=re.DOTALL)
        
        # Replace Grid
        pat_grid = r'(<div style="display:grid;grid-template-columns:repeat\(4,1fr\);gap:12px;">\s*)(.*?)(?=</div>\s*<!-- Pagination -->)'
        html = re.sub(pat_grid, rf'\g<1>{cards_html}\n                    ', html, flags=re.DOTALL)
        
        # Replace Category Sidebar
        html = replace_sidebar(html, s_name)
        
        with codecs.open(s_slug, 'w', 'utf-8') as f:
            f.write(html)
            
        print(f"Generated subcategory {s_slug} with {len(prods)} products.")

print("Sub-Category Spawning Complete.")
