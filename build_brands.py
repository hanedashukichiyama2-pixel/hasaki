import pandas as pd
import codecs
import re
from string import ascii_uppercase

df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
df = df.dropna(subset=['Tên hàng'])

generics = ['mì', 'nước', 'bánh', 'kẹo', 'sữa', 'trà', 'bia', 'dầu', 'bột', 'gạo', 'tương', 'xúc', 'thực', 'đồ', 'mắm', 'kem', 'giấy', 'trái', 'trứng', 'chocopile', 'thạch', 'snack', 'thịt', 'cafe', 'cà']
generics_set = set(generics)

brands_set = set()
brand_images = {}
for idx, row in df.iterrows():
    name = str(row.get('Tên hàng', 'Sản phẩm mới'))
    parts = name.split()
    if not parts: continue
    
    first = (parts[0] + ' ' + parts[1]) if len(parts) > 1 and parts[0].lower() in generics_set else parts[0]
    first = first.replace('+', '').replace('-', '')
    if len(first) > 1:
        brand_name = first.title()
        brands_set.add(brand_name)
        
        if brand_name not in brand_images:
            img_val = str(row.get('Hình ảnh (url1,url2...)', ''))
            if img_val and img_val != 'nan':
                brand_images[brand_name] = img_val.split(',')[0]

brands_list = sorted(list(brands_set))

alphabet_map = {letter: [] for letter in ascii_uppercase}
alphabet_map['0-9'] = []

for b in brands_list:
    initial = b[0].upper()
    if initial in ascii_uppercase:
        alphabet_map[initial].append(b)
    elif initial.isdigit():
        alphabet_map['0-9'].append(b)
    else:
        alphabet_map['0-9'].append(b)

total_brands = sum(len(v) for v in alphabet_map.values())

# HTML GENERATION
nav_html = '<div style="background:white;border-radius:8px;padding:10px 12px;margin-bottom:24px;display:flex;flex-wrap:wrap;gap:2px;align-items:center;">\n'
for letter in ['0-9'] + list(ascii_uppercase):
    if len(alphabet_map[letter]) > 0:
        nav_html += f'<a href="#brand-{letter}" style="display:inline-block;padding:6px 12px;border-radius:6px;font-size:14px;font-weight:600;color:#326e51;text-decoration:none;transition:background .15s;" onmouseover="this.style.background=\'#e8f5e9\'" onmouseout="this.style.background=\'transparent\'">{letter}</a>\n'
nav_html += '</div>\n'

sections_html = ''
import urllib.parse
# Colors assignment based on letters for placeholdco
colors = ['e8f5e9/2e7d32', 'fff8e1/e65100', 'fce4ec/880e4f', 'e3f2fd/0d47a1', 'f3e5f5/6a1b9a', 'e8f4fd/1976d2', 'fafafa/444']

col_idx = 0
for letter in ['0-9'] + list(ascii_uppercase):
    items = alphabet_map[letter]
    if not items: continue
    
    sections_html += f'<!-- {letter} -->\n'
    sections_html += f'<div id="brand-{letter}" style="margin-bottom:32px;">\n'
    sections_html += f'    <h3 style="font-size:18px;font-weight:800;color:#333;margin-bottom:16px;padding-bottom:8px;border-bottom:2px solid #e8f5e9;">{letter}</h3>\n'
    sections_html += '    <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:16px;">\n'
    
    for brand in items:
        # User requested real images instead of placeholders
        if brand in brand_images:
            img_src = brand_images[brand]
        else:
            color_theme = colors[col_idx % len(colors)]
            safe_b = urllib.parse.quote(brand.replace(' ', '+'))
            img_src = f"https://placehold.co/160x160/{color_theme}?text={safe_b}"
        safe_brand = urllib.parse.quote(brand.replace(' ', '+'))
        sections_html += f'''                <a href="san-pham-ban-chay.html" style="display:block;text-decoration:none;text-align:center;">
                    <div style="border:1px solid #eee;border-radius:8px;overflow:hidden;background:white;transition:box-shadow .2s;" onmouseover="this.style.boxShadow=\'0 4px 12px rgba(0,0,0,0.12)\'" onmouseout="this.style.boxShadow=\'none\'">
                        <img src="{img_src}" alt="{brand}" style="width:100%;height:160px;object-fit:cover;display:block;padding:15px;background:#f9f9f9;">
                    </div>
                    <div style="margin-top:8px;font-size:13px;color:#333;font-weight:500;">{brand}</div>
                </a>\n'''
                
    sections_html += '    </div>\n</div>\n'

# Parse original file and replace
with codecs.open(r'C:\xampp\htdocs\hasaki\thuong-hieu.html', 'r', 'utf-8') as f:
    html = f.read()

count_pattern = r'Xem \d+ thương hiệu'
html = re.sub(count_pattern, f'Xem {total_brands} thương hiệu', html)

# The block to replace is between `<!-- ALPHABET NAV -->` and `</main>`
start_marker = '<!-- ALPHABET NAV -->'
end_marker = '</main>'

parts = html.split(start_marker)
if len(parts) > 1:
    sub_parts = parts[1].split(end_marker, 1)
    if len(sub_parts) > 1:
        new_html = parts[0] + start_marker + '\n' + nav_html + '\n' + sections_html + '        </div>\n    ' + end_marker + sub_parts[1]
        
        with codecs.open(r'C:\xampp\htdocs\hasaki\thuong-hieu.html', 'w', 'utf-8') as f:
            f.write(new_html)
        print("Injected generated brands into thuong-hieu.html successfully!")
    else:
        print("Could not find end marker.")
else:
    print("Could not find start marker.")
