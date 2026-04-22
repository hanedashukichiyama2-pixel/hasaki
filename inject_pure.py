import pandas as pd
import codecs
import re

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000 ₫"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.') + " ₫"

def make_card_clean(row, with_progress=False):
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    price_current = row.get('Giá bán', 100000)
    brand_parts = name.split()
    brand = brand_parts[0].upper() if brand_parts else "BRAND"
    price_old_val = int(price_current * 1.3)
    img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_urls and img_urls != 'nan':
        img = img_urls.split(',')[0]
    else:
        img = "assets/images/sp1.png"
    if len(name) > 60:
        name = name[:57] + "..."
        
    progress_html = ""
    if with_progress:
        progress_html = '''
                            <div class="deal-progress">
                                <div class="deal-progress-bar" style="width: 85%;"></div>
                                <span class="deal-progress-text">Đã Bán 1100</span>
                            </div>'''
    
    return f'''
                    <div class="product-card">
                        <div class="product-card-img">
                            <img src="{img}" alt="{name}">
                            <span class="product-badge">-30%</span>
                            <button class="product-quick-add"><i class="fas fa-cart-plus"></i></button>
                        </div>
                        <div class="product-card-body">
                            <div class="product-card-brand">{brand}</div>
                            <h3 class="product-card-name">{name}</h3>
                            <div class="product-card-rating">
                                <span class="stars"><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i></span>
                                <span class="rating-count">(999)</span>
                            </div>{progress_html}
                            <div class="product-card-price">
                                <span class="price-current">{format_price(price_current)}</span>
                                <span class="price-old">{format_price(price_old_val)}</span>
                            </div>
                        </div>
                    </div>'''

df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

# 1. index.html
try:
    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'r', 'utf-8') as f:
        html = f.read()
    
    cards_flash = "".join(make_card_clean(row) for _, row in df.iloc[80:90].iterrows())
    parts_flash = html.split('<div class="product-grid">')
    if len(parts_flash) > 1:
        sub_parts = parts_flash[1].split('</div>\n            </div>\n        </section>', 1)
        if len(sub_parts) > 1:
            html = parts_flash[0] + '<div class="product-grid">\n' + cards_flash + '\n                </div>\n            </div>\n        </section>' + sub_parts[1]

    cards_suggest = "".join(make_card_clean(row) for _, row in df.iloc[90:150].iterrows())
    parts_sug = html.split('<div class="suggested-grid">')
    if len(parts_sug) > 1:
        sub_parts_sug = parts_sug[1].split('</div>\n            </div>\n        </section>', 1)
        if len(sub_parts_sug) > 1:
            html = parts_sug[0] + '<div class="suggested-grid">\n' + cards_suggest + '\n                </div>\n            </div>\n        </section>' + sub_parts_sug[1]

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'w', 'utf-8') as f:
        f.write(html)
    print("Fixed index.html cleanly")
except Exception as e:
    print("Exception index.html", e)

# 2. hasaki_deals.html
try:
    with codecs.open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'r', 'utf-8') as f:
        html_deals = f.read()
        
    cards_deals = "".join(make_card_clean(row, with_progress=True) for _, row in df.iloc[150:190].iterrows())
    parts_deals = html_deals.split('<div class="deals-grid">')
    if len(parts_deals) > 1:
        sub_parts_deals = parts_deals[1].split('</div>\n        </div>\n    </section>', 1)
        if len(sub_parts_deals) > 1:
            html_deals = parts_deals[0] + '<div class="deals-grid">\n' + cards_deals + '\n                </div>\n        </div>\n    </section>' + sub_parts_deals[1]
            with codecs.open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'w', 'utf-8') as f:
                f.write(html_deals)
            print("Fixed hasaki_deals.html")
except Exception as e:
    print("Exception deals", e)

# 3. san-pham-ban-chay.html
try:
    with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'r', 'utf-8') as f:
        html_bc = f.read()
        
    cards_bc = "".join(make_card_clean(row) for _, row in df.iloc[190:230].iterrows())
    parts_bc = html_bc.split('<div class="products-grid">')
    if len(parts_bc) > 1:
        # Looking down for section closure or pagination
        sub_parts_bc = parts_bc[1].split('</div>\n                    \n                    <!-- Pagination -->', 1)
        if len(sub_parts_bc) > 1:
            html_bc = parts_bc[0] + '<div class="products-grid">\n' + cards_bc + '\n                </div>\n                    \n                    <!-- Pagination -->' + sub_parts_bc[1]
            with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'w', 'utf-8') as f:
                f.write(html_bc)
            print("Fixed san-pham-ban-chay.html")
        else:
            print("Could not find pagination boundary in san-pham-ban-chay")
except Exception as e:
    print("Exception ban chay", e)
