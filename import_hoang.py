import openpyxl
import codecs
import re
import random

# Load products
wb = openpyxl.load_workbook(r'c:\xampp\htdocs\hasaki\DanhSachSanPham_hoang.xlsx', read_only=True, data_only=True)
ws = wb.active
rows = list(ws.iter_rows(min_row=2, values_only=True))
wb.close()

# Format price Vietnamese style
def fmt(n):
    return f"{int(n):,}".replace(',', '.')

def get_category(nhom_raw, ten):
    nhom = (nhom_raw or '').lower()
    ten = (ten or '').lower()
    if 'tóc' in nhom or 'dầu gội' in nhom or 'dầu xả' in nhom:
        return 'Chăm Sóc Tóc'
    if 'chăm sóc cá nhân' in nhom or 'vệ sinh cá nhân' in nhom or 'sữa tắm' in nhom or 'xà bông' in nhom:
        return 'Chăm Sóc Cơ Thể'
    if 'nhà cửa' in nhom or 'giặt' in nhom or 'rửa' in nhom or 'tẩy' in nhom:
        return 'Vệ Sinh Nhà Cửa'
    return 'Khác'

# Build products list
products = []
for r in rows:
    ten = (r[4] or '').strip()
    if not ten:
        continue
    nhom = (r[1] or '').strip()
    brand = (r[5] or '').strip()
    gia_ban = int(r[6] or 0)
    if gia_ban <= 0:
        continue
    ton = int(r[8] or 0)
    
    # Don't fallback to category as brand
    if not brand:
        brand = ten.split()[0].title()  # Use first word of product name
    
    pct = random.choice([10, 12, 15, 18, 20])
    gia_goc = int(gia_ban * (1 + pct / 100))
    cat = get_category(nhom, ten)
    ton_pct = min(90, max(5, int((ton / 300) * 100))) if ton > 0 else 5
    
    # Use a working icon-based placeholder (no placehold.co dependency)
    img_color = {
        'Chăm Sóc Tóc': '9b59b6',
        'Chăm Sóc Cơ Thể': '27ae60',
        'Vệ Sinh Nhà Cửa': '2980b9',
        'Khác': '7f8c8d'
    }.get(cat, '7f8c8d')
    
    # Use stable Picsum photo based on hash for consistent image per product
    img_id = abs(hash(ten)) % 1000
    img_url = f"https://picsum.photos/seed/{img_id}/220/220"
    
    products.append({
        'ten': ten,
        'brand': brand,
        'gia_ban': gia_ban,
        'gia_goc': gia_goc,
        'pct': pct,
        'ton': ton,
        'ton_pct': ton_pct,
        'cat': cat,
        'img': img_url,
        'color': img_color,
    })

print(f"Total valid products: {len(products)}")

def card(p):
    return f'''<a href="san-pham.html" data-category="{p['cat']}" data-brand="{p['brand']}" style="display:block;text-decoration:none;background:white;border:1px solid #eee;border-radius:10px;overflow:hidden;transition:box-shadow .2s;" onmouseover="this.style.boxShadow='0 4px 16px rgba(0,0,0,0.12)'" onmouseout="this.style.boxShadow='none'">
                        <div style="position:relative;">
                            <img src="{p['img']}" alt="{p['ten']}" loading="lazy" style="width:100%;height:200px;object-fit:cover;display:block;" onerror="this.style.background='#f5f5f5';this.src=''">
                            <div style="position:absolute;top:8px;left:8px;background:#e74c3c;color:white;font-size:11px;font-weight:800;padding:3px 8px;border-radius:4px;">-{p['pct']} %</div>
                            <div style="position:absolute;top:8px;right:8px;background:white;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;box-shadow:0 1px 4px rgba(0,0,0,0.15);">
                                <i class="fas fa-check" style="font-size:10px;color:#326e51;"></i>
                            </div>
                        </div>
                        <div style="padding:10px 12px 12px;">
                            <div style="font-size:15px;font-weight:800;color:#e74c3c;">{fmt(p['gia_ban'])} <u>đ</u> <span style="font-size:12px;font-weight:400;color:#aaa;text-decoration:line-through;">{fmt(p['gia_goc'])} đ</span></div>
                            <div style="font-size:12px;font-weight:700;color:#326e51;margin-top:3px;">{p['brand']}</div>
                            <div style="font-size:13px;color:#333;margin-top:3px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{p['ten']}</div>
                            <div style="margin-top:6px;">
                                <div style="background:#eee;border-radius:3px;height:4px;overflow:hidden;">
                                    <div style="background:#e74c3c;width:{p['ton_pct']}%;height:100%;border-radius:3px;"></div>
                                </div>
                                <div style="font-size:11px;color:#999;margin-top:2px;">Còn {p['ton']} sản phẩm</div>
                            </div>
                        </div>
                    </a>'''

grid_html = '\n'.join(card(p) for p in products[:40])

# Update brand list
from collections import Counter
brand_counts = Counter(p['brand'] for p in products)
top_brands = [b[0] for b in brand_counts.most_common(12)]
brand_labels = ''
for i, b in enumerate(top_brands):
    cnt = brand_counts[b]
    hidden = 'class="hidden-brand" style="display:none;"' if i >= 6 else ''
    brand_labels += f'<label {hidden}><input type="checkbox" value="{b}"> {b}({cnt})</label>\n'

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

for path in paths:
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()

    # Fix 1: Update product count
    html = re.sub(r'\(\d+ sản phẩm\)', f'({len(products)} sản phẩm)', html, count=1)

    # Fix 2: Replace entire grid — look for the grid div and replace all content
    # Pattern: find the SINGLE grid div directly after <!-- Product grid -->
    grid_pat = re.compile(
        r'(<div style="display:grid;grid-template-columns:repeat\(4,1fr\);gap:12px;">)'
        r'(?:<div style="display:grid;grid-template-columns:repeat\(4,1fr\);gap:12px;">)?'  # remove double wrapper
        r'[\s\S]*?'
        r'(</div>\s*</div>\s*<(?:!--|div style="display:flex;justify-content:center))',
        re.DOTALL
    )
    result = grid_pat.search(html)
    if result:
        replacement = f'{result.group(1)}\n{grid_html}\n</div>\n\n<div style="display:flex;justify-content:center'
        html = html[:result.start()] + replacement + html[result.end():]
        print(f"  Grid replaced in {path}")
    else:
        print(f"  WARNING: Could not find grid pattern in {path}")

    # Fix 3: Update brand filter
    brand_pat = re.compile(r'(<div class="filter-check-list" id="brand-check-list">)[\s\S]*?(</div>)', re.DOTALL)
    html = brand_pat.sub(rf'\g<1>\n{brand_labels}\g<2>', html, count=1)

    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(html)
    print(f"  Saved {path}")

print("DONE!")
