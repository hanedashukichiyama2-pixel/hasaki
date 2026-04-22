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

def make_clinic_card(row, idx):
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
    cats = ['mun', 'laoHoa', 'trietLong', 'duong', 'thuGian']
    data_cat = random.choice(cats)
    
    progress = random.randint(20, 80)
    duration = f"{random.randint(10, 60)} phút"
    
    badge = f'<span class="clinic-deal-badge">Deals đang diễn ra</span>' if random.random() > 0.5 else f'<span class="clinic-discount-badge">-{random.randint(5, 45)}%</span>'
    
    return f"""                    <!-- Service Card {idx} -->
                    <div class="clinic-service-card" data-cat="{data_cat}">
                        <div class="clinic-service-img">
                            <img src="{img}" alt="{name}" style="width:100%;height:180px;object-fit:cover;">
                            {badge}
                        </div>
                        <div class="clinic-service-body">
                            <div class="clinic-service-cat">CHĂM SÓC & DỊCH VỤ</div>
                            <div class="clinic-service-name" style="height:44px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{name}</div>
                            <div class="clinic-service-rating"><span class="stars">★★★★★</span> 4.9 <span style="color:#666;">({rating_count})</span> | {random.randint(1,9)}.{random.randint(1,9)}k lượt đặt</div>
                            <div class="clinic-service-duration"><i class="fas fa-clock"></i> Thực hiện | {duration}</div>
                            <div class="clinic-service-price">
                                <span class="clinic-price-current">{format_price(price_current)} đ</span>
                                <span class="clinic-price-old">{format_price(price_old_val)} đ</span>
                            </div>
                            <button class="clinic-book-btn" onclick="openBooking('{name[:20]}...')">Đặt Lịch Ngay</button>
                        </div>
                    </div>\n"""

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    
    # Priority to items that ACTUALLY have an image
    df_with_img = df.dropna(subset=['Hình ảnh (url1,url2...)'])
    # Pick a random sample or top 12 items for the grid
    if len(df_with_img) >= 12:
        df_sample = df_with_img.sample(12, random_state=42)
    else:
        df_sample = df.head(12)
    
    cards_html = ""
    for idx, row in df_sample.iterrows():
        cards_html += make_clinic_card(row, idx)
        
    with codecs.open(r'C:\xampp\htdocs\hasaki\clinic-spa.html', 'r', 'utf-8') as f:
        html = f.read()

    pat = r'(<div class="clinic-services-grid" id="clinicGrid">\s*)(.*?)(\s*</div>\s*</div>\s*<!-- BOOKING SECTION -->)'
    
    match = re.search(pat, html, re.DOTALL)
    if match:
        new_html = html[:match.start(2)] + cards_html + html[match.start(3):]
        with codecs.open(r'C:\xampp\htdocs\hasaki\clinic-spa.html', 'w', 'utf-8') as f:
            f.write(new_html)
        print("Successfully updated clinic-spa.html products while preserving layout!")
    else:
        print("Error: Could not locate product grid block via regex.")

except Exception as e:
    print(f"Exception occurred: {e}")
