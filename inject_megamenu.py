import codecs
import re
import glob

menu_panel_html = """
                        <div class="mega-menu-panel">
                            <div class="mega-sidebar">
                                <div class="mega-sidebar-item section-label" style="font-weight: bold; background: #326e51; color: white;">Hệ Thống Bách Hóa</div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('douong')"><a href="do-uong-giai-khat.html" style="color:inherit;text-decoration:none;display:flex;justify-content:space-between;align-items:center;">Đồ Uống & Giải Khát <i class="fas fa-chevron-right"></i></a></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('banhkeo')"><a href="banh-keo-snack.html" style="color:inherit;text-decoration:none;display:flex;justify-content:space-between;align-items:center;">Bánh Kẹo & Snack <i class="fas fa-chevron-right"></i></a></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('giavi')"><a href="gia-vi-do-kho.html" style="color:inherit;text-decoration:none;display:flex;justify-content:space-between;align-items:center;">Gia Vị & Đồ Khô <i class="fas fa-chevron-right"></i></a></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('giadinh')"><a href="cham-soc-gia-dinh.html" style="color:inherit;text-decoration:none;display:flex;justify-content:space-between;align-items:center;">Chăm Sóc Gia Đình <i class="fas fa-chevron-right"></i></a></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('canhan')"><a href="cham-soc-ca-nhan.html" style="color:inherit;text-decoration:none;display:flex;justify-content:space-between;align-items:center;">Chăm Sóc Cá Nhân <i class="fas fa-chevron-right"></i></a></div>
                            </div>
                            <div class="mega-submenu active" id="mega-douong">
                                <div class="mega-col">
                                    <div class="mega-col-title">Nước Ngọt & Nước Khoáng</div>
                                    <a href="#">Nước Uống Có Gas</a>
                                    <a href="#">Nước Tăng Lực / Giải Khát</a>
                                    <a href="#">Nước Khoáng / Trái Cây</a>
                                    <a href="#" class="bold-link">Sữa Tươi & Sữa Chua</a>
                                    <a href="#">Sữa Thanh Trùng</a>
                                    <a href="#">Sữa Chua Ăn / Uống</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Trà & Cà Phê</div>
                                    <a href="#">Trà Đóng Chai</a>
                                    <a href="#">Trà Khô / Trà Gói</a>
                                    <a href="#">Cà Phê Đen / Sữa</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-banhkeo">
                                <div class="mega-col">
                                    <div class="mega-col-title">Bánh & Kẹo</div>
                                    <a href="#">Bánh Gạo / Bánh Quy</a>
                                    <a href="#">Bánh Tươi / Bánh Mì</a>
                                    <a href="#">Kẹo Dẻo / Kẹo Mút</a>
                                    <a href="#">Kẹo Gum</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Snack & Ăn Vặt</div>
                                    <a href="#">Snack Khoai Tây / Bắp</a>
                                    <a href="#">Thạch Dừa / Thạch Trái Cây</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-giavi">
                                <div class="mega-col">
                                    <div class="mega-col-title">Thực Phẩm Tích Trữ</div>
                                    <a href="#">Mì Gói / Phở Đóng Gói</a>
                                    <a href="#">Gạo / Miến</a>
                                    <a href="#">Dầu Ăn</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Gia Vị Đặc Trưng</div>
                                    <a href="#">Nước Mắm / Nước Tương</a>
                                    <a href="#">Bột Ngọt / Bột Nêm</a>
                                    <a href="#">Xốt Ướp / Tương Chấm</a>
                                    <a href="#">Đồ Hộp</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-giadinh">
                                <div class="mega-col">
                                    <div class="mega-col-title">Vệ Sinh Nhà Cửa</div>
                                    <a href="#">Nước Rửa Chén (Sunlight,..)</a>
                                    <a href="#">Nước Giặt / Bột Giặt (Omo,..)</a>
                                    <a href="#">Nước Xả Vải</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Tiện Ích Khác</div>
                                    <a href="#">Giấy Vệ Sinh / Giấy Khô</a>
                                    <a href="#">Túi Nilon / Đồ Dùng Bếp</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-canhan">
                                <div class="mega-col">
                                    <div class="mega-col-title">Chăm Sóc Cơ Thể</div>
                                    <a href="#">Sữa Tắm / Xà Phòng</a>
                                    <a href="#">Dầu Gội / Dầu Xả</a>
                                    <a href="#">Kem Đánh Răng / Bàn Chải</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Đồ Dùng Khác</div>
                                    <a href="#">Mỹ Phẩm Cơ Bản</a>
                                    <a href="#">Bông / BVS / Phụ Kiện</a>
                                </div>
                            </div>
                        </div>"""

try:
    files = glob.glob(r'C:\xampp\htdocs\hasaki\*.html')
    
    for filename in files:
        with codecs.open(filename, 'r', 'utf-8') as f:
            html = f.read()
            
        if re.search(r'<div class="mega-menu-panel">', html):
            parts = html.split('<div class="mega-menu-panel">')
            if len(parts) > 1:
                # Target the closing boundary of the mega menu
                # Look for the closing li of the menu parent, which is typically </li> followed by a separator li or direct closing
                # A robust way is to split at <div class="mega-promo-img"> if present, or just the end of the mega-menu-panel
                # But my original string replacing was finding: '</li>\n                    <li class="nav-separator">|</li>'
                # To be purely safe against indentation issues:
                
                # regex replacement:
                pat = r'(<div class="mega-menu-panel">)(.*?)(                            </div>[\s]*</li>[\s]*<li class="nav-separator">\|</li>)'
                if re.search(pat, html, re.DOTALL):
                    new_html = re.sub(pat, rf'\n{menu_panel_html}\n\g<3>', html, flags=re.DOTALL)
                    with codecs.open(filename, 'w', 'utf-8') as f:
                        f.write(new_html)
                    print(f"Updated {filename} successfully.")
                else:
                    pat2 = r'(<div class="mega-menu-panel">)(.*?)(</div>[\s]*</li>)'
                    if re.search(pat2, html, re.DOTALL):
                        new_html = re.sub(pat2, rf'\n{menu_panel_html}\n\g<3>', html, flags=re.DOTALL)
                        with codecs.open(filename, 'w', 'utf-8') as f:
                            f.write(new_html)
                        print(f"Updated {filename} with fallback regex.")
                    else:
                        print(f"Regex mismatch for {filename}")

except Exception as e:
    import traceback
    traceback.print_exc()
