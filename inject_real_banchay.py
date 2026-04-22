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

def make_card(row, idx):
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    price_current = row.get('Giá bán', 100000)
    
    brand_parts = name.split()
    brand = brand_parts[0].upper() if len(brand_parts) > 0 else "BRAND"
    
    price_old_val = int(price_current * 1.3)
    
    img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_urls and img_urls != 'nan':
        img = img_urls.split(',')[0].strip()
    else:
        # Realistic fallback image from Unsplash or placebo if no image
        img = f"https://placehold.co/220x220/f8faf9/306346?text={brand}"
    
    if len(name) > 60:
        name = name[:57] + "..."
        
    rating_count = random.randint(100, 9000)
    sold = f"{random.randint(1, 9)}.{random.randint(1,9)}k" if random.random() > 0.5 else str(random.randint(100, 900))
    discount = random.randint(10, 45)
    progress = random.randint(20, 80)
    
    return f"""                    <a href="san-pham.html" style="display:block;text-decoration:none;background:#fff;border:1px solid #eee;border-radius:10px;overflow:hidden;transition:box-shadow .2s;color:inherit;" onmouseover="this.style.boxShadow='0 4px 14px rgba(0,0,0,0.1)'" onmouseout="this.style.boxShadow='none'">
                        <div style="position:relative;background:#fafafa;">
                            <img src="{img}" alt="{name}" style="width:100%;height:200px;object-fit:cover;">
                            <div style="position:absolute;top:8px;right:8px;background:#f58220;color:#fff;font-size:11px;font-weight:800;padding:4px 9px;border-radius:4px;">-{discount}%</div>
                        </div>
                        <div style="padding:10px 12px 14px;">
                            <div style="font-size:16px;font-weight:800;color:#f58220;">{format_price(price_current)} <span style="font-weight:600;font-size:13px;text-decoration:underline;text-underline-offset:2px;">đ</span> <span style="font-size:12px;font-weight:400;color:#999;text-decoration:line-through;">{format_price(price_old_val)} đ</span></div>
                            <div style="font-size:12px;font-weight:700;color:#306346;margin-top:6px;">{brand}</div>
                            <div style="font-size:13px;color:#222;margin-top:4px;line-height:1.45;height:40px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{name}</div>
                            <div style="display:flex;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap;">
                                <span style="display:inline-flex;align-items:center;gap:4px;background:#fff5f0;color:#f58220;font-size:12px;font-weight:700;padding:2px 8px;border-radius:4px;"><i class="fas fa-star" style="font-size:10px;"></i>4.9</span>
                                <span style="font-size:12px;color:#888;">({rating_count})</span>
                                <span style="font-size:12px;color:#666;"><i class="fas fa-shopping-cart" style="margin-right:4px;color:#888;"></i>{sold}</span>
                            </div>
                            <div style="margin-top:8px;">
                                <div style="background:#eee;border-radius:4px;height:5px;overflow:hidden;">
                                    <div style="background:linear-gradient(90deg,#f58220,#ffb366);width:{progress}%;height:100%;border-radius:4px;"></div>
                                </div>
                            </div>
                            <div style="margin-top:6px;border:1px dashed #f58220;color:#c65d12;font-size:11px;padding:3px 8px;border-radius:4px;line-height:1.3;">Bill {brand} từ {random.choice(['199k','399k','500k'])}...</div>
                        </div>
                    </a>\n"""

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    
    # Priority to items that ACTUALLY have an image to make it look realistic!
    df_with_img = df.dropna(subset=['Hình ảnh (url1,url2...)'])
    if len(df_with_img) >= 40:
        df_sample = df_with_img.head(40)
    else:
        df_sample = df.head(40)
    
    cards_html = ""
    for idx, row in df_sample.iterrows():
        cards_html += make_card(row, idx)
        
    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8') as f:
        html = f.read()

    pat = r'(<div style="display:grid;grid-template-columns:repeat\(4,1fr\);gap:14px;">\s*)(.*?)(</div>\s*<div style="display:flex;justify-content:center;gap:8px;margin-top:28px;">)'
    
    match = re.search(pat, html, re.DOTALL)
    if match:
        new_html = html[:match.start(2)] + cards_html + "                    " + html[match.start(3):]
        with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8') as f:
            f.write(new_html)
        print("Successfully updated ban-chay.html products while deeply preserving layout!")
    else:
        print("Error: Could not locate product grid block via regex.")

except Exception as e:
    print(f"Exception occurred: {e}")
