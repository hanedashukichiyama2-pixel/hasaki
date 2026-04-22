import glob
import codecs
import re

files = glob.glob(r'C:\xampp\htdocs\hasaki\*.html')
for filename in files:
    with codecs.open(filename, 'r', 'utf-8') as f:
        html = f.read()

    # The string to replace:
    # <div class="mega-sidebar-item section-label" style="font-weight: bold; background: #326e51; color: white;">Hệ Thống Bách Hóa</div>
    # We will replace it with a cleaner, unstyled header. Even better, change "Hệ Thống Bách Hóa" to "Ngành Hàng Chính" or "Tất Cả Danh Mục"
    
    pat1 = r'<div class="mega-sidebar-item section-label" style="font-weight: bold; background: #326e51; color: white;">Hệ Thống Bách Hóa</div>'
    replacement1 = r'<div class="mega-sidebar-item section-label" style="font-weight: bold; color: #326e51; padding-bottom: 5px; border-bottom: 2px solid #eee; margin-bottom: 8px;">Ngành Hàng Chính</div>'
    
    # Actually, the user's original screenshot showed:
    # `Sức Khỏe - Làm Đẹp`  (bold, dark text)
    # Let's just make it look exactly like that.
    replacement_pure = r'<div class="mega-sidebar-item section-label" style="font-weight: bold; color: #333;">Ngành Hàng Chính</div>'

    if re.search(pat1, html):
        new_html = html.replace(pat1, replacement_pure)
        with codecs.open(filename, 'w', 'utf-8') as f:
            f.write(new_html)
        print(f"Fixed background in {filename}")
    else:
        print(f"Not found in {filename}")
