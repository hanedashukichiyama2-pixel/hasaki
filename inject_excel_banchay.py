import pandas as pd
import re
import math
import codecs

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000 ₫"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.') + " ₫"

def make_card(row):
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    price_current = row.get('Giá bán', 100000)
    
    # Extract first word as brand, just as a placeholder
    brand_parts = name.split()
    brand = brand_parts[0].upper() if brand_parts else "BRAND"
    
    # Old price simulation (around 30% higher)
    price_old_val = int(price_current * 1.3)
    
    img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_urls and img_urls != 'nan':
        img = img_urls.split(',')[0]
    else:
        img = "https://placehold.co/400x400/f5f5f5/666666?text=Image"
    
    # Limit name
    if len(name) > 60:
        name = name[:57] + "..."
    
    return f'''                    <div class="product-card">
                        <div class="product-card-img">
                            <img src="{img}" alt="{name}">
                            <span class="product-badge-discount">-30%</span>
                            <span class="product-badge-hot">HOT</span>
                            <button class="product-quick-add"><i class="fas fa-cart-plus"></i></button>
                        </div>
                        <div class="product-card-body">
                            <div class="product-card-brand">{brand}</div>
                            <h3 class="product-card-name" style="font-size: 12px; color: #333; line-height: 1.4; height: 34px; overflow: hidden; margin-bottom: 6px;">{name}</h3>
                            <div class="product-card-rating">
                                <span class="stars">
                                    <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star-half-alt"></i>
                                </span>
                                <span class="rating-count">(999)</span>
                                <span class="sold-count">Đã bán 1k+</span>
                            </div>
                            <div class="product-card-price">
                                <span class="price-current">{format_price(price_current)}</span>
                                <span class="price-old">{format_price(price_old_val)}</span>
                            </div>
                        </div>
                    </div>
'''

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    # Filter valid rows
    df = df.dropna(subset=['Tên hàng'])
    
    # Take first 40 products for san-pham-ban-chay
    df_sample = df.head(40)
    
    cards_html = ""
    for _, row in df_sample.iterrows():
        cards_html += make_card(row)
        
    with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'r', 'utf-8') as f:
        html = f.read()

    # The grid is between <div class="products-grid"> and </div> <!-- Pagination --> or similar.
    # Let's isolate <div class="products-grid"> block.
    # Using regex to find the contents inside <div class="products-grid">...</div>
    match = re.search(r'(<div class="products-grid">)(.*?)(</div>\s*<!-- Pagination -->)', html, re.DOTALL)
    if match:
        new_html = html[:match.start(2)] + "\n" + cards_html + "                    " + html[match.start(3):]
        with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'w', 'utf-8') as f:
            f.write(new_html)
        print("Successfully updated san-pham-ban-chay.html")
    else:
        # Fallback regex if the pagination comment isn't exactly matching
        match2 = re.search(r'(<div class="products-grid">)(.*?)(<div class="pagination">)', html, re.DOTALL)
        if match2:
            new_html = html[:match2.start(2)] + "\n" + cards_html + "                    </div>\n                    " + html[match2.start(3):]
            with codecs.open(r'C:\xampp\htdocs\hasaki\san-pham-ban-chay.html', 'w', 'utf-8') as f:
                f.write(new_html)
            print("Successfully updated san-pham-ban-chay.html via fallback regex")
        else:
            print("Error: Could not locate products-grid in san-pham-ban-chay.html")

except Exception as e:
    print(f"Exception occurred: {e}")
