import pandas as pd
import codecs
import re
import random

def extract_brand(name):
    parts = str(name).split()
    if len(parts) >= 2:
        if parts[0].upper() in ['HAZELINE', 'PONDS', 'KORENO', 'CADBURY', 'KNORR', 'TRIDENT', 'OISHI', 'OMO', 'SUNLIGHT', 'DOVE', 'CLEAR']:
            return parts[0].upper()
        if parts[0].upper() == '108DOVE': return 'DOVE'
        return (parts[0] + " " + parts[1]).upper()
    elif len(parts) == 1:
        return parts[0].upper()
    return "KHÁC"

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000 ₫"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.') + " ₫"

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    df_sample = df.head(32)

    html_products = ""
    random.seed(42) # Consistent quantities
    
    for _, row in df_sample.iterrows():
        name = str(row.get('Tên hàng', 'Sản phẩm mới'))
        price_current = row.get('Giá bán', 100000)
        price_old_val = int(price_current * 1.3)
        brand = extract_brand(name)
        
        img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
        if img_urls and img_urls != 'nan':
            img = img_urls.split(',')[0]
        else:
            img = "https://placehold.co/400x400/f5f5f5/666666?text=Image"
            
        discount = "-30%"
        left_in_stock = random.randint(2, 8)
        percent_sold = random.randint(75, 95)
        sales_str = f"Đã bán {random.randint(1, 15)}.{random.randint(1,9)}k" if percent_sold < 85 else f"🔥 Sắp cháy hàng (Còn {left_in_stock})"
        
        html_products += f'''
                    <div class="product-card" style="border: 1px solid #eee; border-radius: 8px; background: white; overflow: hidden; position: relative; display: flex; flex-direction: column;">
                        <img src="{img}" style="width:100%; aspect-ratio: 1/1; object-fit: contain;">
                        <!-- 2. Fast Delivery Badge -->
                        <div style="position:absolute; top:8px; left:8px; background: linear-gradient(90deg, #ff9900, #ff5500); color:white; font-size:10px; font-weight:800; padding:4px 8px; border-radius:4px; box-shadow: 0 2px 4px rgba(255,85,0,0.3);"><i class="fas fa-rocket"></i> Giao Nhanh 2H</div>
                        <!-- Discount -->
                        <div style="position:absolute; top:12px; right:12px; background:#e74c3c; color:white; font-size:11px; font-weight:800; padding:3px 6px; border-radius:4px;">{discount}</div>
                        
                        <div style="padding: 12px; display: flex; flex-direction: column; flex-grow: 1;">
                            <div style="font-weight: 800; font-size: 13px; color: #333; margin-bottom: 4px;">{brand}</div>
                            <div style="font-size: 13px; color: #333; line-height: 1.4; height: 36px; overflow: hidden; margin-bottom: 6px;">{name}</div>
                            
                            <!-- Price -->
                            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
                                <div style="color: #e74c3c; font-weight: 800; font-size: 16px;">{format_price(price_current)} <span style="color: #888; text-decoration: line-through; font-size: 11px; font-weight: normal; margin-left:4px;">{format_price(price_old_val)}</span></div>
                            </div>
                            
                            <!-- 3. FOMO Progress Bar -->
                            <div style="margin-bottom: 14px; margin-top: auto;">
                                <div style="background:#ffeaef; border-radius:10px; height:16px; width:100%; position:relative; overflow:hidden;">
                                    <div style="background: linear-gradient(90deg, #ff4e50, #f9d423); width: {percent_sold}%; height:100%; border-radius:10px;"></div>
                                    <div style="position:absolute; width:100%; top:0; left:0; text-align:center; font-size:10px; font-weight:bold; color:#cc0000; line-height:16px; text-shadow: 0 0 2px white;">{sales_str}</div>
                                </div>
                            </div>
                            
                            <!-- 1. Add to Cart & Quantity Selector -->
                            <div style="display: flex; gap: 6px; align-items: center; justify-content: space-between;">
                                <div style="display: flex; align-items: center; border: 1px solid #ddd; border-radius: 4px; overflow: hidden; height: 32px; width: 80px; flex-shrink: 0;">
                                    <button style="background:#f9f9f9; border:none; width:26px; height:100%; cursor:pointer; color:#555; font-weight:bold; font-size:14px;">-</button>
                                    <input type="text" value="1" style="width:28px; height:100%; border:none; text-align:center; font-size:13px; outline:none; border-left:1px solid #eee; border-right:1px solid #eee; font-weight:600; color:#333;">
                                    <button style="background:#f9f9f9; border:none; width:26px; height:100%; cursor:pointer; color:#555; font-weight:bold; font-size:14px;">+</button>
                                </div>
                                <button style="background:#4a7251; color:white; border:none; border-radius:4px; height:32px; width: 100%; font-size:12px; font-weight:bold; cursor:pointer; display:flex; align-items:center; justify-content:center; gap:6px; transition: background 0.2s;">
                                    <i class="fas fa-cart-plus"></i> Thêm vào giỏ
                                </button>
                            </div>
                        </div>
                    </div>
'''

    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
        html = f.read()

    # Replacements
    grid_match = re.search(r'(<div class="products-grid"[^>]*>)(.*?)(</div>\s*<!-- Pagination matched to screenshot -->)', html, re.DOTALL)
    if grid_match:
        html = html[:grid_match.start(2)] + "\n" + html_products + "                    " + html[grid_match.start(3):]
        print("Updated products grid with FOMO logic.")
    else:
        grid_match = re.search(r'(<div class="products-grid"[^>]*>)(.*?)(</div>)', html, re.DOTALL)
        if grid_match:
            html = html[:grid_match.start(2)] + "\n" + html_products + "                    " + html[grid_match.start(3):]
            print("Updated products grid via simple div closing.")

    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
        f.write(html)
        
    print("Done UX UI transition for cards.")

except Exception as e:
    print(f"Exception: {e}")
