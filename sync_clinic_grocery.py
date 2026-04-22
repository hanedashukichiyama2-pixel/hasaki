import pandas as pd
import re
import math
import codecs
import random

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.')

def get_grocery_cat(name):
    name_lo = name.lower()
    if any(x in name_lo for x in ['bánh', 'kẹo', 'snack', 'thạch', 'socola', 'kẹo dẻo']):
        return 'mun' # Bánh Kẹo & Snack
    if any(x in name_lo for x in ['nước', 'trà', 'cà phê', 'sữa', 'bia', 'cafe', 'hồng trà']):
        return 'laoHoa' # Đồ Uống & Nước
    if any(x in name_lo for x in ['mì ', 'mì', 'miến', 'gạo', 'phở', 'bún']):
        return 'trietLong' # Thực Phẩm Khô
    if any(x in name_lo for x in ['tương', 'xốt', 'dầu', 'nước mắm', 'gia vị', 'muối', 'hạt nêm', 'đường']):
        return 'duong' # Gia Vị Nấu Ăn
    return 'thuGian' # Mặt Hàng Khác

def make_grocery_card(row, idx):
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    price_current = row.get('Giá bán', 100000)
    
    brand_parts = name.split()
    brand = brand_parts[0].upper() if len(brand_parts) > 0 else "BRAND"
    
    price_old_val = int(price_current * 1.3)
    
    img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_urls and img_urls != 'nan':
        img = img_urls.split(',')[0].strip()
    else:
        img = f"https://placehold.co/400x300/f8faf9/306346?text={brand}"
    
    if len(name) > 60:
        name = name[:57] + "..."
        
    rating_count = random.randint(10, 900)
    data_cat = get_grocery_cat(name)
    
    duration_str = f"Mua ngay | {random.randint(50, 500)} đã bán"
    
    badge = f'<span class="clinic-deal-badge">Hot</span>' if random.random() > 0.5 else f'<span class="clinic-discount-badge">-{random.randint(5, 45)}%</span>'
    
    return f"""                    <!-- Product Card {idx} -->
                    <div class="clinic-service-card" data-cat="{data_cat}">
                        <div class="clinic-service-img">
                            <img src="{img}" alt="{name}" style="width:100%;height:180px;object-fit:cover;">
                            {badge}
                        </div>
                        <div class="clinic-service-body">
                            <div class="clinic-service-cat">HÀNG CHÍNH HÃNG</div>
                            <div class="clinic-service-name" style="height:44px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{name}</div>
                            <div class="clinic-service-rating"><span class="stars">★★★★★</span> 4.9 <span style="color:#666;">({rating_count})</span></div>
                            <div class="clinic-service-duration"><i class="fas fa-shopping-cart"></i> {duration_str}</div>
                            <div class="clinic-service-price">
                                <span class="clinic-price-current">{format_price(price_current)} đ</span>
                                <span class="clinic-price-old">{format_price(price_old_val)} đ</span>
                            </div>
                            <button class="clinic-book-btn" onclick="openBooking('{name[:20]}...')">Bỏ Vào Giỏ</button>
                        </div>
                    </div>\n"""

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    
    df_with_img = df.dropna(subset=['Hình ảnh (url1,url2...)'])
    
    # We want a mix of items so all tabs work. We'll pick 3 from each pseudo category.
    picked_rows = []
    cat_counts = {'mun': 0, 'laoHoa': 0, 'trietLong': 0, 'duong':0, 'thuGian':0}
    
    for idx, row in df_with_img.iterrows():
        c = get_grocery_cat(str(row.get('Tên hàng', '')))
        if cat_counts[c] < 5:  # Pull up to 5 of each class
            picked_rows.append(row)
            cat_counts[c] += 1
        if len(picked_rows) >= 20:
            break
            
    # Add random fill if missing to reach 24
    if len(picked_rows) < 24:
        for idx, row in df_with_img.iterrows():
            if len(picked_rows) >= 24:
                break
            picked_rows.append(row)

    cards_html = ""
    for idx, row in enumerate(picked_rows):
        cards_html += make_grocery_card(row, idx)
        
    with codecs.open(r'C:\xampp\htdocs\hasaki\clinic-spa.html', 'r', 'utf-8') as f:
        html = f.read()

    new_tabs = """<div class="clinic-category-tabs">
                    <button class="clinic-cat-tab active" onclick="switchClinicCat('all', this)"><i class="fas fa-th"></i> Tất Cả</button>
                    <button class="clinic-cat-tab" onclick="switchClinicCat('mun', this)"><i class="fas fa-cookie-bite"></i> Bánh Kẹo & Snack</button>
                    <button class="clinic-cat-tab" onclick="switchClinicCat('laoHoa', this)"><i class="fas fa-coffee"></i> Đồ Uống & Nước</button>
                    <button class="clinic-cat-tab" onclick="switchClinicCat('trietLong', this)"><i class="fas fa-bowl-rice"></i> Thực Phẩm Khô</button>
                    <button class="clinic-cat-tab" onclick="switchClinicCat('duong', this)"><i class="fas fa-pepper-hot"></i> Gia Vị Nấu Ăn</button>
                    <button class="clinic-cat-tab" onclick="switchClinicCat('thuGian', this)"><i class="fas fa-shopping-basket"></i> Mặt Hàng Khác</button>
                </div>"""
                
    # Replace tabs
    html = re.sub(r'<div class="clinic-category-tabs">.*?</div>', new_tabs, html, flags=re.DOTALL)

    # Replace grid
    pat = r'(<div class="clinic-services-grid" id="clinicGrid">\s*)(.*?)(\s*</div>\s*</div>\s*<!-- BOOKING SECTION -->)'
    match = re.search(pat, html, re.DOTALL)
    if match:
        html = html[:match.start(2)] + cards_html + html[match.start(3):]
        with codecs.open(r'C:\xampp\htdocs\hasaki\clinic-spa.html', 'w', 'utf-8') as f:
            f.write(html)
        print("Successfully updated clinic-spa.html tabs & products to match grocery data!")
    else:
        print("Error: Could not locate product grid block via regex.")

except Exception as e:
    print(f"Exception occurred: {e}")
