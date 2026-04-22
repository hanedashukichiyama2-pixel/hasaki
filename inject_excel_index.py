import pandas as pd
import re
import codecs

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000 ₫"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.') + " ₫"

def make_card(row):
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    price_current = row.get('Giá bán', 100000)
    brand_parts = name.split()
    brand = brand_parts[0].upper() if brand_parts else "BRAND"
    price_old_val = int(price_current * 1.3)
    img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_urls and img_urls != 'nan':
        img = img_urls.split(',')[0]
    else:
        img = "https://placehold.co/400x400/f5f5f5/666666?text=Image"
    if len(name) > 60:
        name = name[:57] + "..."
    
    return f'''                    <div class="product-card">
                        <div class="product-card-img" style="position: relative; padding-top: 100%; overflow: hidden;">
                            <img src="{img}" alt="{name}" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: contain; padding: 8px;">
                            <span class="product-badge-discount">-30%</span>
                            <span class="product-badge-hot">HOT</span>
                            <button class="product-quick-add"><i class="fas fa-cart-plus"></i></button>
                        </div>
                        <div class="product-card-body" style="padding: 10px;">
                            <div class="product-card-brand">{brand}</div>
                            <h3 class="product-card-name" style="font-size: 12px; color: #333; line-height: 1.4; height: 34px; overflow: hidden; margin-bottom: 6px;">{name}</h3>
                            <div class="product-card-rating">
                                <span class="stars" style="color: #f58220; font-size: 11px;">
                                    <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star-half-alt"></i>
                                </span>
                                <span class="rating-count" style="color: #999;font-size:11px;">(999)</span>
                                <span class="sold-count" style="color: #999; margin-left: auto;font-size:11px;">Đã bán 1k+</span>
                            </div>
                            <div class="product-card-price" style="display: flex; align-items: center; gap: 6px; flex-wrap: wrap;">
                                <span class="price-current" style="color: #e53935; font-weight: bold; font-size: 13px;">{format_price(price_current)}</span>
                                <span class="price-old" style="color: #aaa; font-size: 11px; text-decoration: line-through;">{format_price(price_old_val)}</span>
                            </div>
                        </div>
                    </div>
'''

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_hoang.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    
    # Generate cards
    df_flash = df.iloc[80:90] # 10 cards
    cards_flash = "".join(make_card(row) for _, row in df_flash.iterrows())
    
    df_suggest = df.iloc[90:150] # 60 cards
    cards_suggest = "".join(make_card(row) for _, row in df_suggest.iterrows())

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'r', 'utf-8') as f:
        html = f.read()

    # Replace .product-grid inside flash-deals-container
    pattern_flash = r'(<div class="([^"]*\s*)?product-grid(\s*[^"]*)?">)(.*?)(                </div>\s*<div class="view-all-deals">)'
    if re.search(pattern_flash, html, re.DOTALL):
        html = re.sub(pattern_flash, rf'\g<1>\n{cards_flash}\g<5>', html, flags=re.DOTALL)
        print("Updated .product-grid")
    
    # Replace .suggested-grid
    pattern_suggest = r'(<div class="([^"]*\s*)?suggested-grid(\s*[^"]*)?">)(.*?)(                </div>\s*<div class="view-more-suggest">)'
    if re.search(pattern_suggest, html, re.DOTALL):
        html = re.sub(pattern_suggest, rf'\g<1>\n{cards_suggest}\g<5>', html, flags=re.DOTALL)
        print("Updated .suggested-grid")

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'w', 'utf-8') as f:
        f.write(html)
    print("Successfully updated index.html")

except Exception as e:
    print(f"Exception occurred: {e}")
