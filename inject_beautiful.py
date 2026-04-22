import pandas as pd
from collections import Counter
from bs4 import BeautifulSoup
import codecs
import math
import traceback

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
    
    # 1. Gather all realistic categories from data
    names = df['Tên hàng'].dropna().tolist()
    cat_counts = Counter()
    for n in names:
        nl = n.lower()
        if 'kem chống nắng' in nl: cat_counts['Kem Chống Nắng'] += 1
        elif 'sữa rửa mặt' in nl: cat_counts['Sữa Rửa Mặt'] += 1
        elif 'tẩy trang' in nl: cat_counts['Tẩy Trang'] += 1
        elif 'son' in nl: cat_counts['Son Môi'] += 1
        elif 'serum' in nl: cat_counts['Serum'] += 1
        elif 'mặt nạ' in nl: cat_counts['Mặt Nạ'] += 1
        elif 'sữa tắm' in nl: cat_counts['Sữa Tắm'] += 1
        elif 'kem dưỡng' in nl: cat_counts['Kem Dưỡng'] += 1
        elif 'dầu dừa' in nl: cat_counts['Dầu Dừa'] += 1
        elif 'dầu gội' in nl: cat_counts['Dầu Gội'] += 1
        elif 'bông r' in nl or 'bông t' in nl: cat_counts['Bông Tẩy Trang'] += 1
            
    top_cats = [c[0] for c in cat_counts.most_common(20)]
    
    # Safely pad if fewer than 10 categories found
    while len(top_cats) < 10:
        top_cats.append("Sản Phẩm Khác")
    
    # 2. Make HTML chunks
    df_flash = df.iloc[80:90] # 10 cards
    cards_flash = BeautifulSoup("".join(make_card(row) for _, row in df_flash.iterrows()), 'html.parser')
    
    df_suggest = df.iloc[90:150] # 60 cards
    cards_suggest = BeautifulSoup("".join(make_card(row) for _, row in df_suggest.iterrows()), 'html.parser')
    
    cat_items = BeautifulSoup("".join(make_cat_card(c) for c in top_cats[:10]), 'html.parser')
    banchay_items = BeautifulSoup("".join(make_cat_card(c) for c in reversed(top_cats[:10])), 'html.parser')

    # Load HTML
    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'r', 'utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')
        
    # Replace .product-grid inside flash-deals-container
    flash_grid = soup.select_one('.flash-deals-container .product-grid')
    if flash_grid:
        flash_grid.clear()
        flash_grid.append(cards_flash)
        
    # Replace .suggested-grid
    suggest_grid = soup.select_one('.suggested-grid')
    if suggest_grid:
        suggest_grid.clear()
        suggest_grid.append(cards_suggest)
        
    # Replace .category-grid contents
    cat_headers = soup.find_all('h3', class_='section-title')
    for h3 in cat_headers:
        text = h3.get_text().strip()
        grid = h3.parent.find('div', class_='category-grid')
        if grid:
            if text == 'Danh mục':
                grid.clear()
                grid.append(cat_items)
            elif text == 'Bán chạy':
                grid.clear()
                grid.append(banchay_items)
            elif text == 'Top tìm kiếm':
                grid.clear()
                grid.append(cat_items)

    with codecs.open(r'C:\xampp\htdocs\hasaki\index.html', 'w', 'utf-8') as f:
        f.write(str(soup))
    print("Successfully updated index.html using BeautifulSoup")

except Exception as e:
    traceback.print_exc()
