import pandas as pd
import re
import codecs
import os
import glob
import random

def format_price(price):
    if pd.isna(price) or not str(price).replace('.','').isdigit():
        return "100.000"
    return "{:,.0f}".format(int(price)).replace(',', '.')

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_KV12032026-134437-550.xlsx')
    df = df.dropna(subset=['Tên hàng'])
    df_with_img = df.dropna(subset=['Hình ảnh (url1,url2...)'])
    
    # Build 8 product cards for .dh-products-grid container
    sample = df_with_img.sample(min(8, len(df_with_img)), random_state=7)
    
    cards_html = ""
    for idx, row in sample.iterrows():
        name = str(row.get('Tên hàng', 'Sản phẩm'))
        price = row.get('Giá bán', 100000)
        old_price = int(price * 1.3)
        img = str(row.get('Hình ảnh (url1,url2...)', '')).split(',')[0].strip()
        brand = name.split()[0].upper()
        discount = random.randint(10, 40)
        rating = random.randint(50, 999)
        name_short = name[:55] + '...' if len(name) > 55 else name
        
        cards_html += f"""                <div class="dh-product-card">
                    <span class="dh-badge">CHÍNH HÃNG</span>
                    <span class="dh-badge-sale">-{discount}%</span>
                    <div class="dh-product-img"><img src="{img}" alt="{name_short}" style="width:100%;height:168px;object-fit:cover;"></div>
                    <div class="dh-product-body">
                        <div class="dh-product-brand">{brand}</div>
                        <div class="dh-product-name">{name_short}</div>
                        <div class="dh-product-price"><span class="dh-price-current">{format_price(price)}đ</span><span class="dh-price-old">{format_price(old_price)}đ</span><span class="dh-price-pct">-{discount}%</span></div>
                        <div class="dh-product-stars">★★★★★ <span>(4.9 - {rating})</span></div>
                        <button class="dh-add-cart-btn" onclick="addCartDH(this)">Thêm vào giỏ</button>
                    </div>
                </div>\n"""
    
    # Read current dermahair.html
    with codecs.open(r'C:\xampp\htdocs\hasaki\dermahair.html', 'r', 'utf-8') as f:
        html = f.read()
    
    # 1. Update page title
    html = html.replace(
        'DermaHair - Chăm Sóc Tóc Chuyên Sâu | Hasaki.vn',
        'Khuyến Mãi Đặc Biệt - Ưu Đãi Tốt Nhất | Hasaki.vn'
    )
    
    # 2. Update Hero banner tag & title
    html = html.replace('CHĂM SÓC TÓC CHUYÊN SÂU', 'ƯU ĐÃI HOT - GIÁ SỐC HÔM NAY')
    html = html.replace('<span>DERMA</span>HAIR', '<span>KHUYẾN</span>MÃI')
    html = html.replace('Giải pháp chăm sóc tóc chuyên nghiệp từ da đầu đến từng sợi tóc\u003cbr\u003eĐược nghiên cứu bởi các chuyên gia da liễu hàng đầu', 
                        'Hàng ngàn ưu đãi hấp dẫn mỗi ngày - Sản phẩm chính hãng 100%<br>Chọn nhanh, mua gọn, giao hỏa tốc trong 2 giờ')
    html = html.replace('Công thức khoa học', 'Hàng chính hãng')
    html = html.replace('Thành phần tự nhiên', 'Giá tốt nhất')
    html = html.replace('Sản phẩm tóc', 'Sản phẩm deal')
    html = html.replace('Thương hiệu', 'Danh mục lớn')
    html = html.replace('1M+\u003c/div\u003e\r\n                    \u003cdiv class=\"dh-stat-label\"\u003eKhách hàng', '50K+</div>\r\n                    <div class="dh-stat-label">Đơn thành công')
    
    # 3. Update section title & services
    html = html.replace('⭐ Dịch Vụ DermaHair Nổi Bật', '🔥 Danh Mục Hàng Hoá Nổi Bật')
    html = html.replace('Các liệu trình chăm sóc tóc chuyên sâu từ các chuyên gia hàng đầu', 
                        'Chọn mua nhanh theo nhóm mặt hàng yêu thích của bạn')
    html = html.replace('Gội Đầu Thư Giãn Cao Cấp', '🍜 Thực Phẩm Khô & Gia Vị')
    html = html.replace('Trải nghiệm gội đầu thư giãn với tinh dầu thiên nhiên, massage da đầu chuyên sâu', 
                        'Mì gói, phở, miến, gạo, dầu ăn, nước mắm, tương ớt...')
    html = html.replace('Ủ Tóc Phục Hồi Chuyên Sâu', '🧃 Đồ Uống & Giải Khát')
    html = html.replace('Phục hồi tóc hư tổn, bổ sung dưỡng chất từ protein và keratin tự nhiên', 
                        'Nước ngọt, sữa tươi, trà, cà phê, bia, nước khoáng...')
    html = html.replace('Điều Trị Rụng Tóc', '🍪 Bánh Kẹo & Snack')
    html = html.replace('Phác đồ điều trị rụng tóc toàn diện, kích thích mọc tóc bằng công nghệ hiện đại', 
                        'Bánh quy, bánh tươi, kẹo dẻo, snack khoai tây, thạch...')
    html = html.replace('Tẩy Tế Bào Chết Da Đầu', '🧴 Chăm Sóc Cá Nhân & Gia Đình')
    html = html.replace('Loại bỏ bã nhờn, gàu và tế bào chết, thông thoáng nang tóc và da đầu', 
                        'Dầu gội, sữa tắm, nước giặt, nước rửa chén, giấy vệ sinh...')
    
    # 4. Update experts section → highlight info section     
    html = html.replace('👨‍⚕️ Đội Ngũ Chuyên Gia', '✅ Cam Kết Từ Chúng Tôi')
    html = html.replace('Chuyên gia da liễu và tóc hàng đầu tại Việt Nam', 
                        '4 lý do mua hàng tại Hasaki.vn')
    html = html.replace('👩‍⚕️', '💯')
    html = html.replace('👨‍⚕️', '🚚')
    html = html.replace('👩‍🔬', '🔄')
    html = html.replace('👨‍💼', '🏷️')
    html = html.replace('BS. Nguyễn Thị Lan', 'Hàng 100% Chính Hãng')
    html = html.replace('Chuyên gia da liễu - 15 năm kinh nghiệm', 'Toàn bộ sản phẩm có tem, hóa đơn VAT đầy đủ')
    html = html.replace('BS. Trần Văn Minh', 'Giao Hỏa Tốc 2H')
    html = html.replace('Chuyên gia trichology - 12 năm kinh nghiệm', 'Giao nhanh trong 2 giờ cho đơn từ 90.000đ tại TP.HCM')
    html = html.replace('ThS. Phạm Thu Hà', 'Đổi Trả Miễn Phí 30 Ngày')
    html = html.replace('Nghiên cứu viên công thức tóc', 'Hoàn tiền 100% nếu phát hiện hàng giả')
    html = html.replace('KTV. Lê Văn Đức', 'Giá Luôn Tốt Nhất')
    html = html.replace('Kỹ thuật viên chăm sóc tóc cao cấp', 'Cam kết giá tốt nhất hoặc hoàn tiền chênh lệch')
    
    # 5. Update product section heading and tabs
    html = html.replace('🛒 Sản Phẩm DermaHair', '🛒 Sản Phẩm Khuyến Mãi Đặc Biệt')
    html = html.replace('Bộ sưu tập sản phẩm chăm sóc tóc chuyên sâu từ các thương hiệu uy tín', 
                        'Hàng ngàn sản phẩm đang ưu đãi - Mua nhanh kẻo hết')
    html = html.replace('<div class="dh-tab active" onclick="switchDHTab(this)">Tất Cả</div>', 
                        '<div class="dh-tab active" onclick="switchDHTab(this)">Tất Cả</div>')
    html = html.replace('<div class="dh-tab" onclick="switchDHTab(this)">Dầu Gội</div>', 
                        '<div class="dh-tab" onclick="switchDHTab(this)">Đồ Uống</div>')
    html = html.replace('<div class="dh-tab" onclick="switchDHTab(this)">Dầu Xả</div>', 
                        '<div class="dh-tab" onclick="switchDHTab(this)">Bánh Kẹo</div>')
    html = html.replace('<div class="dh-tab" onclick="switchDHTab(this)">Dưỡng Tóc</div>', 
                        '<div class="dh-tab" onclick="switchDHTab(this)">Gia Vị</div>')
    html = html.replace('<div class="dh-tab" onclick="switchDHTab(this)">Kem Ủ Tóc</div>', 
                        '<div class="dh-tab" onclick="switchDHTab(this)">Chăm Sóc</div>')
    html = html.replace('<div class="dh-tab" onclick="switchDHTab(this)">Serum Tóc</div>', 
                        '<div class="dh-tab" onclick="switchDHTab(this)">Thực Phẩm Khô</div>')
    html = html.replace('<div class="dh-tab" onclick="switchDHTab(this)">Tẩy Da Đầu</div>', 
                        '<div class="dh-tab" onclick="switchDHTab(this)">Hàng Mới Về</div>')
    
    # 6. Replace product grid content
    pat = r'(<div class="dh-products-grid">)(.*?)(</div>\s*</div>\s*</div>\s*</div>\s*<!-- FOOTER -->)'
    match = re.search(pat, html, re.DOTALL)
    if match:
        html = html[:match.end(1)] + '\n' + cards_html + '            ' + html[match.start(3):]
    
    # 7. Update breadcrumb
    html = html.replace('>DermaHair</span>', '>Khuyến Mãi Đặc Biệt</span>')
    
    # 8. Update nav active text
    html = html.replace('<a href="dermahair.html" style="color:#f58220;font-weight:800;">DERMAHAIR</a>',
                        '<a href="khuyen-mai-dac-biet.html" style="color:#f58220;font-weight:800;">KHUYẾN MÃI</a>')
    
    # Write new file
    new_file = r'C:\xampp\htdocs\hasaki\khuyen-mai-dac-biet.html'
    with codecs.open(new_file, 'w', 'utf-8') as f:
        f.write(html)
    print(f"Created khuyen-mai-dac-biet.html with real products!")
    
    # Remove old dermahair (optional: keep for now)
    # os.remove(r'C:\xampp\htdocs\hasaki\dermahair.html')
    
    # Now update ALL other html files to redirect DermaHair → khuyen-mai-dac-biet
    html_files = glob.glob(r'C:\xampp\htdocs\hasaki\*.html')
    for fpath in html_files:
        fname = os.path.basename(fpath)
        if fname in ['khuyen-mai-dac-biet.html', 'dermahair.html']:
            continue
        try:
            with codecs.open(fpath, 'r', 'utf-8') as f:
                c = f.read()
            changed = False
            if 'dermahair.html' in c:
                c = c.replace('"dermahair.html"', '"khuyen-mai-dac-biet.html"')
                changed = True
            if 'DERMAHAIR' in c:
                c = c.replace('>DERMAHAIR<', '>KHUYẾN MÃI<')
                changed = True
            if 'DermaHair' in c and 'DermaHair CENTER' not in c:
                c = c.replace('>DermaHair<', '>Khuyến Mãi Đặc Biệt<')
                changed = True
            if changed:
                with codecs.open(fpath, 'w', 'utf-8') as f:
                    f.write(c)
                print(f"Updated nav in: {fname}")
        except Exception as e:
            print(f"Skip {fname}: {e}")

except Exception as e:
    print(f"Error: {e}")
