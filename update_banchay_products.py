import pandas as pd
import codecs
import re
import math

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000 ₫"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.') + " ₫"

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    df_sample = df.head(32) # Get 32 products

    html_products = ""
    for _, row in df_sample.iterrows():
        name = str(row.get('Tên hàng', 'Sản phẩm mới'))
        price_current = row.get('Giá bán', 100000)
        price_old_val = int(price_current * 1.3)
        
        brand_parts = name.split()
        brand = brand_parts[0].upper() if brand_parts else "BRAND"
        
        img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
        if img_urls and img_urls != 'nan':
            img = img_urls.split(',')[0]
        else:
            img = "https://placehold.co/400x400/f5f5f5/666666?text=Image"
            
        discount = "-30%"
        
        html_products += f'''
                    <div class="product-card" style="border: 1px solid #eee; border-radius: 8px; background: white; overflow: hidden; position: relative;">
                        <img src="{img}" style="width:100%; aspect-ratio: 1/1; object-fit: contain;">
                        <div style="position:absolute; top:8px; left:8px; background:#d4edda; color:#28a745; font-size:10px; font-weight:800; padding:3px 6px; border-radius:4px;">14.4</div>
                        <div style="position:absolute; top:12px; right:12px; background:#e74c3c; color:white; font-size:11px; font-weight:800; padding:2px 4px; border-radius:4px;">{discount}</div>
                        <div style="position:absolute; top:36px; left:8px; background:#f1c40f; color:#fff; font-size:10px; font-weight:800; padding:2px 6px; border-radius:12px; text-shadow: 1px 1px 0 rgba(0,0,0,0.2);">DUY NHẤT 10H - 24H | 14.4</div>
                        
                        <div style="padding: 10px;">
                            <div style="font-weight: 800; font-size: 13px; color: #333; margin-bottom: 4px;">{brand}</div>
                            <div style="font-size: 12px; color: #333; line-height: 1.4; height: 34px; overflow: hidden; margin-bottom: 6px;">{name}</div>
                            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                                <div style="color: #e74c3c; font-weight: 800; font-size: 16px;">{format_price(price_current)} <span style="color: #888; text-decoration: line-through; font-size: 11px; font-weight: normal;">{format_price(price_old_val)}</span></div>
                            </div>
                            <div style="display: flex; align-items: center; justify-content: space-between; font-size: 11px; color: #888;">
                                <span style="color:#f39c12; font-weight:bold; background:#fdf0d5; padding:2px 4px; border-radius:4px;"><i class="fas fa-star"></i> 5.0 <span style="font-weight:normal; color:#888;">(99+)</span></span>
                                <span><i class="fas fa-shopping-cart"></i> 1.2k/tháng</span>
                            </div>
                            <div style="margin-top: 8px; border-top: 1px dashed #eee; padding-top: 8px; font-size: 10px; color: #d35400;">
                                Giảm 10K + Tặng Quà Kèm Theo
                            </div>
                        </div>
                    </div>
'''

    with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
        html = f.read()
    
    # Replace the contents of <div class="products-grid" ...> ... </div>
    # Using regex to find the grid and replace the inside
    match = re.search(r'(<div class="products-grid"[^>]*>)(.*?)(</div>\s*</div>\s*</div>\s*</div>)', html, re.DOTALL)
    
    if match:
        new_html = html[:match.start(2)] + "\n" + html_products + "                    \n                " + html[match.start(3):]
        with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
            f.write(new_html)
        print("Successfully updated ban-chay.html with real products from Excel")
    else:
        print("Couldn't find products-grid in ban-chay.html")

except Exception as e:
    print(f"Exception: {e}")
