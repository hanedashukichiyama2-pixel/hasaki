import codecs
import re
import pandas as pd
from collections import Counter
import unicodedata
import glob

print("Loading Excel data...")
EXCEL_FILE = r'c:\xampp\htdocs\hasaki\DanhSachSanPham_hoang.xlsx'
df = pd.read_excel(EXCEL_FILE)
df = df.dropna(subset=['Thương hiệu'])
valid_brands = sorted([b.strip() for b in df['Thương hiệu'].unique() if b.strip()])

brand_images = {}
img_col = next((c for c in df.columns if c.startswith('Hình ảnh')), None)
for idx, row in df.iterrows():
    b = str(row['Thương hiệu']).strip()
    if b and b not in brand_images and img_col is not None:
        img_val = str(row[img_col]).strip()
        if img_val and img_val != 'nan':
            # Images are comma-separated or newline-separated
            brand_images[b] = img_val.replace('\n', ',').split(',')[0].strip()

brand_counts = Counter(df['Thương hiệu'].str.strip())
featured_brands = [b for b, c in brand_counts.most_common(12)]

alphabet_groups = {}
for b in valid_brands:
    first_char = unicodedata.normalize('NFKD', b[0]).encode('ASCII', 'ignore').decode('utf-8').upper()
    if not first_char.isalpha():
        first_char = '0-9'
    if first_char not in alphabet_groups:
        alphabet_groups[first_char] = []
    alphabet_groups[first_char].append(b)

sorted_keys = sorted(alphabet_groups.keys(), key=lambda k: ('0' if k=='0-9' else k))

# Generate HTML
html_out = f"""<!-- COUNT -->
                <div style="font-size:16px;font-weight:700;color:#333;margin-bottom:16px;">
                    Xem {len(valid_brands)} thương hiệu
                </div>

                <!-- ALPHABET NAV -->
                <div style="background:white;border-radius:8px;padding:10px 12px;margin-bottom:24px;display:flex;flex-wrap:wrap;gap:2px;align-items:center;">
"""

for k in sorted_keys:
    html_out += f"""                    <a href="#brand-{k}" style="display:inline-block;padding:6px 12px;border-radius:6px;font-size:14px;font-weight:600;color:#326e51;text-decoration:none;transition:background .15s;" onmouseover="this.style.background='#e8f5e9'" onmouseout="this.style.background='transparent'">{k}</a>\n"""

html_out += """                </div>

                <!-- THƯƠNG HIỆU NỔI BẬT -->
                <div style="margin-bottom:32px;">
                    <div class="th-featured-title"><i class="fas fa-star"></i> THƯƠNG HIỆU NỔI BẬT</div>
                    <div class="th-featured-sub">Những thương hiệu được yêu thích nhất tại HASU Store</div>
                    <div class="th-featured-grid">
"""

import hashlib
import urllib.parse

def get_color(name):
    # generate a nice light background and dark text color pair based on hash
    h = hashlib.md5(name.encode('utf-8')).hexdigest()
    # light pastel bg
    bg_r = 200 + int(h[0:2], 16) % 55
    bg_g = 200 + int(h[2:4], 16) % 55
    bg_b = 200 + int(h[4:6], 16) % 55
    # dark text
    text_r = int(h[6:8], 16) % 100
    text_g = int(h[8:10], 16) % 100
    text_b = int(h[10:12], 16) % 100
    return f"{bg_r:02x}{bg_g:02x}{bg_b:02x}", f"{text_r:02x}{text_g:02x}{text_b:02x}"

def get_brand_img_tag(b, style_str):
    if b in brand_images:
        # Some images in Excel might be relative paths, so just emit them as is (they are handled by UI)
        return f'<img src="{brand_images[b]}" alt="{b}" style="{style_str}">'
    else:
        bg, fg = get_color(b)
        url_name = urllib.parse.quote(b)
        return f'<img src="https://placehold.co/160x160/{bg}/{fg}?text={url_name}" alt="{b}" style="{style_str}">'

for b in featured_brands:
    img_tag = get_brand_img_tag(b, "max-height:80px;object-fit:contain;margin:0 auto;")
    html_out += f"""                        <a href="danh-muc.html" style="text-decoration:none;">
                            <div class="th-featured-card">
                                <div class="th-featured-card-img">
                                    {img_tag}
                                </div>
                                <div class="th-featured-card-body">
                                    <div class="th-featured-card-name" style="text-align:center;">{b}</div>
                                </div>
                            </div>
                        </a>
"""

html_out += """                    </div>
                </div>
"""

# A-Z blocks
for k in sorted_keys:
    if k == '0-9': label = '0-9'
    else: label = k
    
    html_out += f"""                <!-- {label} -->
                <div id="brand-{label}" style="margin-bottom:32px;">
                    <h3 style="font-size:18px;font-weight:800;color:#333;margin-bottom:16px;padding-bottom:8px;border-bottom:2px solid #e8f5e9;">{label}</h3>
                    <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:16px;">
"""
    for b in alphabet_groups[k]:
        img_tag = get_brand_img_tag(b, "width:100%;height:160px;object-fit:cover;display:block;")
        html_out += f"""                        <a href="danh-muc.html" style="display:block;text-decoration:none;text-align:center;">
                            <div style="border:1px solid #eee;border-radius:8px;overflow:hidden;background:white;transition:box-shadow .2s;" onmouseover="this.style.boxShadow='0 4px 12px rgba(0,0,0,0.12)'" onmouseout="this.style.boxShadow='none'">
                                {img_tag}
                            </div>
                            <div style="margin-top:8px;font-size:13px;color:#333;font-weight:500;">{b}</div>
                        </a>
"""
    html_out += """                    </div>
                </div>
"""


# Apply to thuong-hieu.html
print("Updating thuong-hieu.html...")
content = codecs.open(r'c:\xampp\htdocs\hasaki\thuong-hieu.html', 'r', 'utf-8-sig').read()

pattern = r'(<!-- COUNT -->.*?)(\s*</div>\s*</main>)'
if re.search(pattern, content, re.DOTALL):
    content = re.sub(pattern, html_out + r'\2', content, flags=re.DOTALL)
    with codecs.open(r'c:\xampp\htdocs\hasaki\thuong-hieu.html', 'w', 'utf-8-sig') as f:
        f.write(content)
    print("Done generating brand elements!")
else:
    print("Could not find replacement boundaries in thuong-hieu.html")
