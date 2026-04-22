import pandas as pd
import codecs
import re
import traceback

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

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'r', 'utf-8') as f:
        html = f.read()

    # Flash Deals (10 cards)
    cards_flash = "".join(make_card_clean(row) for _, row in df.iloc[80:90].iterrows())
    pat_flash = r'(<div class="product-grid">)(.*?)(</div>\s*</div>\s*</section>)'
    if re.search(pat_flash, html, re.DOTALL):
        html = re.sub(pat_flash, rf'\1\n{cards_flash}\n\g<3>', html, flags=re.DOTALL)
        print("Updated .product-grid")
    else:
        print("Failed to find .product-grid")

    # Suggested (60 cards)
    cards_suggest = "".join(make_card_clean(row) for _, row in df.iloc[90:150].iterrows())
    pat_sug = r'(<div class="suggested-grid">)(.*?)(</div>\s*</div>\s*</section>)'
    if re.search(pat_sug, html, re.DOTALL):
        html = re.sub(pat_sug, rf'\1\n{cards_suggest}\n\g<3>', html, flags=re.DOTALL)
        print("Updated .suggested-grid")
    else:
        print("Failed to find .suggested-grid")

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'w', 'utf-8') as f:
        f.write(html)
        
except Exception as e:
    traceback.print_exc()
