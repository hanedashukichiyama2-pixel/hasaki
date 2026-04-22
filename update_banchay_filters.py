import pandas as pd
import codecs
import re

def extract_brand(name):
    # Basic brand extraction from first word
    parts = name.split()
    return parts[0].upper() if parts else "KHÁC"

def extract_type(name):
    name_low = name.lower()
    if 'sữa' in name_low or 'sua' in name_low: return 'Sữa uống & Sữa rửa mặt'
    if 'mỳ' in name_low or 'mì' in name_low: return 'Mì & Bún phở'
    if 'kẹo' in name_low or 'keo' in name_low: return 'Bánh kẹo'
    if 'snack' in name_low: return 'Snack'
    if 'hạt' in name_low: return 'Hạt các loại'
    if 'tắm' in name_low or 'gội' in name_low: return 'Chăm sóc cơ thể'
    return 'Thực phẩm khác'

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    df_sample = df.head(32)

    brands = {}
    types = {}
    for _, row in df_sample.iterrows():
        name = str(row.get('Tên hàng', ''))
        b = extract_brand(name)
        brands[b] = brands.get(b, 0) + 1
        t = extract_type(name)
        types[t] = types.get(t, 0) + 1

    html_filters = f'''
                    <div class="filter-group">
                        <div class="filter-group-title">KHOẢNG GIÁ</div>
                        <div class="price-inputs">
                            <input type="text" placeholder="đ TỪ">
                            <span>-</span>
                            <input type="text" placeholder="đ ĐẾN">
                        </div>
                        <button style="width:100%;background:#466c54;color:white;border:none;padding:8px;border-radius:4px;font-weight:bold;margin-top:10px;cursor:pointer;">Áp dụng</button>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">THƯƠNG HIỆU <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
'''
    for b, count in sorted(brands.items(), key=lambda x: -x[1]):
        html_filters += f'                            <label><input type="checkbox"> {b}({count})</label>\n'

    html_filters += '''
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">LOẠI SẢN PHẨM <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
'''
    for t, count in sorted(types.items(), key=lambda x: -x[1]):
        html_filters += f'                            <label><input type="checkbox"> {t}({count})</label>\n'

    html_filters += '''
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">CÔNG DỤNG/TÍNH CHẤT <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Làm sạch(5)</label>
                            <label><input type="checkbox"> Dinh dưỡng(8)</label>
                            <label><input type="checkbox"> Ăn vặt(15)</label>
                            <label><input type="checkbox"> Gia vị(4)</label>
                        </div>
                    </div>
'''

    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
        html = f.read()

    # The block we replace is everything between <aside class="cat-sidebar"...> and </aside>
    match = re.search(r'(<aside class="cat-sidebar"[^>]*>)(.*?)(</aside>)', html, re.DOTALL)
    
    if match:
        new_html = html[:match.start(2)] + "\n" + html_filters + "                " + html[match.start(3):]
        with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
            f.write(new_html)
        print("Successfully updated ban-chay.html filters with semantic product logic")
    else:
        print("Couldn't find cat-sidebar in ban-chay.html")

except Exception as e:
    print(f"Exception: {e}")
