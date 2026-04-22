import pandas as pd
import codecs
import re

df = pd.read_excel('DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.')

def generate_hmv_card(row):
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    price_current = row.get('Giá bán', 100000)
    brand_parts = name.split()
    brand = brand_parts[0].upper() if brand_parts else "BRAND"
    price_old_val = int(price_current * 1.1)
    
    img_val = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_val and img_val != 'nan':
        img = img_val.split(',')[0]
    else:
        import urllib.parse
        safe_b = urllib.parse.quote(brand.replace(' ', '+'))
        img = f"https://placehold.co/160x160/e0f7fa/006064?text={safe_b}"
        
    return f'''                    <a href="san-pham.html" style="display:block;text-decoration:none;background:white;border:1px solid #eee;border-radius:10px;overflow:hidden;transition:box-shadow .2s;" onmouseover="this.style.boxShadow=\'0 4px 16px rgba(0,0,0,0.12)\'" onmouseout="this.style.boxShadow=\'none\'">
                        <div style="position:relative;">
                            <img src="{img}" alt="{name}" style="width:100%;height:200px;object-fit:cover;display:block;">
                            <div style="position:absolute;top:8px;left:8px;background:#e74c3c;color:white;font-size:11px;font-weight:800;padding:3px 8px;border-radius:4px;">-10 %</div>
                            <div style="position:absolute;top:8px;right:8px;background:white;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;box-shadow:0 1px 4px rgba(0,0,0,0.15);">
                                <i class="fas fa-check" style="font-size:10px;color:#326e51;"></i>
                            </div>
                        </div>
                        <div style="padding:10px 12px 12px;">
                            <div style="font-size:16px;font-weight:800;color:#e74c3c;">{format_price(price_current)} <u>đ</u> <span style="font-size:12px;font-weight:400;color:#aaa;text-decoration:line-through;">{format_price(price_old_val)} đ</span></div>
                            <div style="font-size:12px;font-weight:700;color:#326e51;margin-top:3px;">{brand}</div>
                            <div style="font-size:13px;color:#333;margin-top:3px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{name}</div>
                            <div style="font-size:12px;color:#f39c12;margin-top:4px;">★★★★★ <span style="color:#999;">(99+)</span></div>
                        </div>
                    </a>\n'''

with codecs.open(r'C:\xampp\htdocs\hasaki\hang-moi-ve.html', 'r', 'utf-8') as f:
    html = f.read()

# Generate exactly 40 products from the end of the DB (simulating "Mới về")
cards_html = "".join(generate_hmv_card(row) for _, row in df.iloc[-40:].iterrows())

# REGEX Replacement for structural safety
pattern = re.compile(
    r'(<div style="display:grid;grid-template-columns:repeat\(4,1fr\);gap:12px;">\s*)(.*?)(?=</div>\s*<!-- Pagination -->)',
    re.DOTALL
)

def replacer(match):
    return match.group(1) + cards_html + '\n                    '

new_html, count = pattern.subn(replacer, html)

if count > 0:
    with codecs.open(r'C:\xampp\htdocs\hasaki\hang-moi-ve.html', 'w', 'utf-8') as f:
        f.write(new_html)
    print("Injected into hang-moi-ve.html successfully!")
else:
    print("Failed to find injection marker using regex.")
