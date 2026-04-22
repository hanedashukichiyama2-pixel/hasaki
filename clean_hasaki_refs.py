# clean_hasaki_refs.py — Clean old Hasaki cosmetics references from index.html, thuong-hieu.html, hot_deals.html
# Replace SEO text, brand references, and update nav links

import codecs, re, glob
import pandas as pd
from collections import Counter

EXCEL_FILE = r'c:\xampp\htdocs\hasaki\DanhSachSanPham_hoang.xlsx'
df = pd.read_excel(EXCEL_FILE)
df = df.dropna(subset=['Tên hàng'])

def get_level1(nhom):
    if pd.isna(nhom): return 'Khác'
    return str(nhom).split('>>')[0].strip()

def get_level2(nhom):
    if pd.isna(nhom): return ''
    parts = str(nhom).split('>>')
    return parts[1].strip() if len(parts) >= 2 else ''

df['Level1'] = df['Nhóm hàng(3 Cấp)'].apply(get_level1)
df['Level2'] = df['Nhóm hàng(3 Cấp)'].apply(get_level2)

# ═══ NEW SEO TEXT ═══
NEW_SEO_TEXT = '''                    <h4>HASU STORE - BÁCH HOÁ TIỆN LỢI - GIÁ TRỊ THẬT</h4>
                    <p><strong>HASU Store</strong> là hệ thống siêu thị bách hoá tiện lợi chuyên cung cấp các sản phẩm tiêu dùng hàng ngày chính hãng với giá cả phải chăng. Chúng tôi phân phối đa dạng các mặt hàng từ thực phẩm, đồ uống, gia vị, bánh kẹo, đến sản phẩm chăm sóc cá nhân và gia đình.</p>
                    <p>Với phương châm "Chất lượng thật - Giá trị thật", <strong>HASU Store</strong> luôn nỗ lực không ngừng nhằm mang đến cho khách hàng những sản phẩm chất lượng nhất. Toàn bộ sản phẩm tại cửa hàng đều được cam kết 100% chính hãng, đảm bảo nguồn gốc xuất xứ rõ ràng.</p>
                    <p>Danh mục sản phẩm phong phú bao gồm: Bánh kẹo & Snack, Đồ uống & Giải khát, Dầu ăn & Gia vị, Gạo & Thực phẩm khô, Sữa & Sản phẩm từ sữa, Thực phẩm đông mát, Chăm sóc cá nhân, Chăm sóc nhà cửa, và Nhà cửa & Đời sống.</p>
                    <p><strong>HASU Store</strong> sở hữu đa dạng các mặt hàng từ cao cấp đến bình dân, đáp ứng mọi nhu cầu mua sắm hàng ngày của gia đình Việt.</p>'''

NEW_CATEGORY_GRID = '''                <h4 style="font-size:15px;font-weight:800;color:#326e51;margin-bottom:20px;text-transform:uppercase;">DANH MỤC SẢN PHẨM</h4>
                <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;font-size:13px;color:#555;">
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Bánh, Kẹo & Snack</div><div><a href="banh-keo-snack.html" style="color:#555;">Đồ ăn vặt</a> | <a href="banh-keo-snack.html" style="color:#555;">Bánh tươi</a> | <a href="banh-keo-snack.html" style="color:#555;">Kẹo</a> | <a href="banh-keo-snack.html" style="color:#555;">Snack</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Đồ Uống & Giải Khát</div><div><a href="do-uong-giai-khat.html" style="color:#555;">Nước ngọt</a> | <a href="do-uong-giai-khat.html" style="color:#555;">Nước ép</a> | <a href="do-uong-giai-khat.html" style="color:#555;">Trà & Cà phê</a> | <a href="do-uong-giai-khat.html" style="color:#555;">Bia & Rượu</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Dầu Ăn, Nước Chấm & Gia Vị</div><div><a href="gia-vi-do-kho.html" style="color:#555;">Dầu ăn</a> | <a href="gia-vi-do-kho.html" style="color:#555;">Nước mắm</a> | <a href="gia-vi-do-kho.html" style="color:#555;">Gia vị</a> | <a href="gia-vi-do-kho.html" style="color:#555;">Nước tương</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Gạo, Bột & Thực Phẩm Khô</div><div><a href="gao-bot-thuc-pham.html" style="color:#555;">Gạo các loại</a> | <a href="gao-bot-thuc-pham.html" style="color:#555;">Mì ăn liền</a> | <a href="gao-bot-thuc-pham.html" style="color:#555;">Lạp xưởng</a> | <a href="gao-bot-thuc-pham.html" style="color:#555;">Bún miến</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Sữa & Sản Phẩm Từ Sữa</div><div><a href="sua-san-pham-tu-sua.html" style="color:#555;">Sữa tươi</a> | <a href="sua-san-pham-tu-sua.html" style="color:#555;">Sữa chua</a> | <a href="sua-san-pham-tu-sua.html" style="color:#555;">Sữa đặc</a> | <a href="sua-san-pham-tu-sua.html" style="color:#555;">Phô mai</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Thực Phẩm Đông Mát</div><div><a href="thuc-pham-dong-mat.html" style="color:#555;">Kem</a> | <a href="thuc-pham-dong-mat.html" style="color:#555;">Đông lạnh</a> | <a href="thuc-pham-dong-mat.html" style="color:#555;">Thịt nguội</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Chăm Sóc Cá Nhân</div><div><a href="cham-soc-ca-nhan.html" style="color:#555;">Sữa tắm</a> | <a href="cham-soc-ca-nhan.html" style="color:#555;">Dầu gội</a> | <a href="cham-soc-ca-nhan.html" style="color:#555;">Chăm sóc răng miệng</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Chăm Sóc Nhà Cửa</div><div><a href="cham-soc-gia-dinh.html" style="color:#555;">Nước giặt</a> | <a href="cham-soc-gia-dinh.html" style="color:#555;">Nước rửa chén</a> | <a href="cham-soc-gia-dinh.html" style="color:#555;">Nước lau sàn</a></div></div>
                    <div><div style="font-weight:800;color:#333;margin-bottom:8px;">Nhà Cửa & Đời Sống</div><div><a href="nha-cua-doi-song.html" style="color:#555;">Giấy vệ sinh</a> | <a href="nha-cua-doi-song.html" style="color:#555;">Khăn ướt</a> | <a href="nha-cua-doi-song.html" style="color:#555;">Đồ dùng gia đình</a></div></div>
                </div>'''

# ═══ PROCESS ALL HTML FILES ═══
html_files = glob.glob(r'c:\xampp\htdocs\hasaki\*.html')

for filepath in html_files:
    # Skip backup folder
    if 'ban-giao-hoan-chinh' in filepath:
        continue
    
    try:
        with codecs.open(filepath, 'r', 'utf-8-sig') as f:
            content = f.read()
        
        original = content
        
        # 1. Replace SEO text block
        seo_pattern = r'(<div class="seo-left">)\s*<h4>HASAKI\.VN.*?(?=</div>\s*<div class="seo-right">)'
        if re.search(seo_pattern, content, re.DOTALL):
            content = re.sub(seo_pattern, r'\1\n' + NEW_SEO_TEXT + '\n                ', content, flags=re.DOTALL)
        
        # 2. Replace category grid in footer by targeting the whole section
        cat_grid_pattern = r'<section style="background:#f0f0f0;padding:30px 0;border-top:1px solid #ddd;">.*?<h4[^>]*>\s*DANH MỤC SẢN PHẨM\s*</h4>.*?</section>'
        new_section = '''<section style="background:#f0f0f0;padding:30px 0;border-top:1px solid #ddd;">
            <div class="container">
''' + NEW_CATEGORY_GRID + '''
            </div>
        </section>'''
        if re.search(cat_grid_pattern, content, re.DOTALL):
            content = re.sub(cat_grid_pattern, new_section, content, flags=re.DOTALL)
        
        # 3. Replace "Hasaki.vn" with "HASU Store" in text (not in URLs)
        content = content.replace('Hasaki.vn', 'HASU Store')
        content = content.replace('hasaki.vn', 'HASU Store')
        content = content.replace('HASAKI.VN', 'HASU STORE')
        content = content.replace('Hasaki VN', 'HASU Store')
        
        # 4. Replace company info
        content = content.replace('Công Ty cổ phần HASAKI BEAUTY &amp; CLINIC', 'Công Ty HASU STORE')
        content = content.replace('Công Ty cổ phần HASAKI BEAUTY & CLINIC', 'Công Ty HASU STORE')
        content = content.replace('Bản quyền © 2016 HASU Store', 'Bản quyền © 2024 HASU Store')
        
        # 4b. Remove top promotion banner
        promo_pattern = r'<!-- TOP PROMOTION TIMELINE -->\s*<div class="top-promo-timeline">.*?</div>\s*</div>\s*</div>'
        content = re.sub(promo_pattern, '', content, flags=re.DOTALL)
        
        # 4c. Replace suggested search keywords
        keywords_pattern = r'<div class="suggested-keywords">.*?</div>'
        new_keywords = '''<div class="suggested-keywords">
                    <a href="tim-kiem.html?q=Bánh+kẹo">Bánh kẹo</a>
                    <a href="tim-kiem.html?q=Nước+ngọt">Nước ngọt</a>
                    <a href="tim-kiem.html?q=Gia+vị">Gia vị</a>
                    <a href="tim-kiem.html?q=Sữa+tươi">Sữa tươi</a>
                    <a href="tim-kiem.html?q=Nước+giặt">Nước giặt</a>
                </div>'''
        content = re.sub(keywords_pattern, new_keywords, content, flags=re.DOTALL)
        
        # 5. Replace footer partner names
        content = content.replace('HASAKI CLINIC', 'HASU MART')
        content = content.replace('DermaHair CENTER', 'HASU FRESH')
        content = content.replace('SYNCTIVES', 'HASU EXPRESS')
        content = content.replace('Mastige', 'HASU Plus')
        
        # 6. Replace title tags referencing Hasaki
        content = re.sub(r'Hasaki\.vn', 'HASU Store', content)
        
        # 7. Replace "HASAKI DEALS" nav link text
        content = content.replace('>HASAKI DEALS<', '>HASU DEALS<')
        
        # 8. Update cache buster
        content = re.sub(r'\?v=4\.\d+', '?v=5.0', content)
        content = re.sub(r'\?v=3\.\d+', '?v=5.0', content)
        
        if content != original:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            print(f"  Cleaned: {filepath.split(chr(92))[-1]}")
    except Exception as e:
        print(f"  Error processing {filepath}: {e}")

print("\n═══ ALL HASAKI REFERENCES CLEANED ═══")
