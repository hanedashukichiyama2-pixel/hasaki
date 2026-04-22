import pandas as pd
import re
import codecs

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000 ₫"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.') + " ₫"

def make_deal_card(row, index):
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
        
    # Variation in progress bar depending on index
    progress = 50 + (index % 40)
        
    return f'''                <div class="deal-card">
                    <img src="assets/images/partner-nowfree.png" class="deal-brand-tag" alt="NowFree" onerror="this.style.display='none'">
                    <span class="deal-discount-pill">-30 %</span>
                    
                    <div class="deal-img-wrapper">
                        <img src="{img}" class="deal-img" alt="{name}">
                        <div class="deal-gift-overlay">Chớp Giá Siêu Hời</div>
                    </div>
                    
                    <div class="deal-info">
                        <div class="deal-price-block">
                            <span class="deal-current-price">{format_price(price_current)}</span>
                            <span class="deal-old-price">{format_price(price_old_val)}</span>
                        </div>
                        <div class="deal-brand">{brand}</div>
                        <div class="deal-title">{name}</div>
                        
                        <div class="deal-rating">
                            <div class="deal-rating-left">
                                <span class="deal-stars"><i class="fas fa-star"></i> 4.9</span>
                                <span class="deal-reviews">({99 + index*2})</span>
                            </div>
                            <span class="deal-sold"><i class="fas fa-shopping-cart"></i> 1.4k/tháng</span>
                        </div>
                        
                        <div class="deal-progress-container">
                            <div class="deal-progress-bar" style="width: {progress}%;"></div>
                            <div class="deal-progress-text">
                                <span>còn 1 ngày 00:00:00</span>
                                <span>{progress}%</span>
                            </div>
                        </div>
                    </div>
                    <button class="deal-btn-add">THÊM VÀO GIỎ HÀNG</button>
                </div>
'''

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    
    # We will use the next 40 items for deals
    df_sample = df.iloc[40:80]
    
    cards_html = ""
    for i, row in df_sample.iterrows():
        cards_html += make_deal_card(row, i)
        
    with codecs.open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'r', 'utf-8') as f:
        html = f.read()

    pattern = r'(<div class="deals-grid">).*?(            <!-- Pagination -->)'
    if re.search(pattern, html, re.DOTALL):
        new_html = re.sub(pattern, rf'\g<1>\n{cards_html}\n            </div>\n\g<2>', html, flags=re.DOTALL)
        with codecs.open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'w', 'utf-8') as f:
            f.write(new_html)
        print("Successfully updated hasaki_deals.html")
    else:
        print("Error: Could not locate deals-grid in hasaki_deals.html")

except Exception as e:
    print(f"Exception occurred: {e}")
