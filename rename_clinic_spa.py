import os
import glob
import codecs
import re

html_files = glob.glob(r'C:\xampp\htdocs\hasaki\*.html')

# 1. Rename the file locally
old_file = r'C:\xampp\htdocs\hasaki\clinic-spa.html'
new_file = r'C:\xampp\htdocs\hasaki\goc-sieu-thi.html'

if os.path.exists(old_file):
    os.rename(old_file, new_file)

# We must include the newly renamed file in our scan if it wasn't in glob originally
if old_file in html_files:
    html_files.remove(old_file)
if new_file not in html_files:
    html_files.append(new_file)

for fpath in html_files:
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()

        changed = False

        # Replace URL
        if 'clinic-spa.html' in html:
            html = html.replace('clinic-spa.html', 'goc-sieu-thi.html')
            changed = True
            
        # Replace Menu Label (handling the &amp; edgecase in HTML)
        if 'CLINIC &amp; SPA' in html:
            html = html.replace('CLINIC &amp; SPA', 'GÓC SIÊU THỊ')
            changed = True
        elif 'CLINIC & SPA' in html:
            html = html.replace('CLINIC & SPA', 'GÓC SIÊU THỊ')
            changed = True

        # Footer references
        if 'Hasaki Clinic' in html:
            html = html.replace('Hasaki Clinic', 'Góc Siêu Thị')
            changed = True

        # Inside the specific goc-sieu-thi.html page, change the Hero wording
        if fpath == new_file:
            html = html.replace('Chăm Sóc Sắc Đẹp Chuyên Sâu', 'Trải Nghiệm Mua Sắm Thông Minh')
            html = html.replace('Hasaki Clinic & SPA', 'Góc Siêu Thị Cao Cấp')
            html = html.replace('Hệ thống phòng khám da liễu và spa chuyên biệt với đội ngũ bác sĩ giàu kinh nghiệm và trang thiết bị hiện đại. Cam kết mang lại làn da khỏe đẹp cho bạn.', 'Mua sắm hàng hóa đa dạng, chọn lọc với đội ngũ tư vấn nhiệt tình và giao hàng hỏa tốc. Cam kết cung cấp sản phẩm chuẩn 100% đến gia đình bạn.')
            html = html.replace('Bác sĩ da liễu', 'Thương hiệu lớn')
            html = html.replace('Năm kinh nghiệm', 'Hàng nghìn deals')
            html = html.replace('Dịch Vụ Chăm Sóc Sắc Đẹp', 'Tuyển Tập Hàng Hoá Ưu Đãi')
            html = html.replace('Khám và Soi Da Miễn Phí', 'Tư vấn Sản phẩm Miễn Phí')
            html = html.replace('Miễn phí tư vấn da liễu với bác sĩ chuyên khoa', 'Miễn phí đổi trả trong 30 ngày')
            changed = True

        if changed:
            with codecs.open(fpath, 'w', 'utf-8') as f:
                f.write(html)
            print(f"Updated terms in: {os.path.basename(fpath)}")
            
    except Exception as e:
        print(f"Failed to process {os.path.basename(fpath)}: {e}")

print("Global rename and SEO banner update completed successfully!")
