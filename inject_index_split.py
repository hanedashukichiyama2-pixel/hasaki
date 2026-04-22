import pandas as pd
import codecs
import re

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
    
    return f'''
                    <div class="product-card">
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
                    </div>'''

def make_cat_card(name):
    # Mapping to random image or placeholder
    img = "https://placehold.co/250x250/e8f0e9/326e51?text=" + name.replace(" ", "+")
    return f'''
                    <div class="category-item">
                        <img src="{img}" alt="{name}">
                        <span>{name}</span>
                    </div>'''

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    
    # Generate cards
    df_flash = df.iloc[80:90] # 10 cards
    cards_flash = "".join(make_card(row) for _, row in df_flash.iterrows())
    
    df_suggest = df.iloc[90:150] # 60 cards
    cards_suggest = "".join(make_card(row) for _, row in df_suggest.iterrows())

    # Get string content
    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'r', 'utf-8') as f:
        html = f.read()

    # 1. Replace product-grid
    parts_flash = html.split('<div class="product-grid">')
    if len(parts_flash) > 1:
        sub_parts = parts_flash[1].split('</div>\n            </div>\n        </section>', 1)
        if len(sub_parts) > 1:
            html = parts_flash[0] + '<div class="product-grid">\n' + cards_flash + '\n                </div>\n            </div>\n        </section>' + sub_parts[1]
            print("Replaced .product-grid")

    # 2. Replace suggested-grid
    parts_sug = html.split('<div class="suggested-grid">')
    if len(parts_sug) > 1:
        # Looking down for section closure
        sub_parts_sug = parts_sug[1].split('</div>\n            </div>\n        </section>', 1)
        if len(sub_parts_sug) > 1:
            html = parts_sug[0] + '<div class="suggested-grid">\n' + cards_suggest + '\n                </div>\n            </div>\n        </section>' + sub_parts_sug[1]
            print("Replaced .suggested-grid")

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'w', 'utf-8') as f:
        f.write(html)
    print("Successfully updated index.html using string split")

except Exception as e:
    print(f"Exception occurred: {e}")
