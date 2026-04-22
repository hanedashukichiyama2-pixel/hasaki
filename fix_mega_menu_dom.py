import codecs
import re
import glob

# The exact pure DOM that matches original layout
menu_panel_html = """
                        <div class="mega-menu-panel">
                            <div class="mega-sidebar">
                                <div class="mega-sidebar-item section-label" style="font-weight: bold; background: #326e51; color: white;">Hệ Thống Bách Hóa</div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('douong')" onclick="window.location.href='do-uong-giai-khat.html'" style="cursor:pointer;">Đồ Uống & Giải Khát <i class="fas fa-chevron-right"></i></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('banhkeo')" onclick="window.location.href='banh-keo-snack.html'" style="cursor:pointer;">Bánh Kẹo & Snack <i class="fas fa-chevron-right"></i></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('giavi')" onclick="window.location.href='gia-vi-do-kho.html'" style="cursor:pointer;">Gia Vị & Đồ Khô <i class="fas fa-chevron-right"></i></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('giadinh')" onclick="window.location.href='cham-soc-gia-dinh.html'" style="cursor:pointer;">Chăm Sóc Gia Đình <i class="fas fa-chevron-right"></i></div>
                                <div class="mega-sidebar-item" onmouseenter="showMegaSubmenu('canhan')" onclick="window.location.href='cham-soc-ca-nhan.html'" style="cursor:pointer;">Chăm Sóc Cá Nhân <i class="fas fa-chevron-right"></i></div>
                            </div>
                            <div class="mega-submenu active" id="mega-douong">
                                <div class="mega-col">
                                    <div class="mega-col-title">Nước Ngọt & Nước Khoáng</div>
                                    <a href="nuoc-ngot.html">Nước Uống Có Gas</a>
                                    <a href="nuoc-ngot.html">Nước Tăng Lực / Giải Khát</a>
                                    <a href="nuoc-ngot.html">Nước Khoáng / Trái Cây</a>
                                    <a href="sua.html" class="bold-link">Sữa Tươi & Sữa Chua</a>
                                    <a href="sua.html">Sữa Thanh Trùng</a>
                                    <a href="sua.html">Sữa Chua Ăn / Uống</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Trà & Cà Phê</div>
                                    <a href="tra-ca-phe.html">Trà Đóng Chai</a>
                                    <a href="tra-ca-phe.html">Trà Khô / Trà Gói</a>
                                    <a href="tra-ca-phe.html">Cà Phê Đen / Sữa</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-banhkeo">
                                <div class="mega-col">
                                    <div class="mega-col-title">Bánh & Kẹo</div>
                                    <a href="banh.html">Bánh Gạo / Bánh Quy</a>
                                    <a href="banh.html">Bánh Tươi / Bánh Mì</a>
                                    <a href="keo.html">Kẹo Dẻo / Kẹo Mút</a>
                                    <a href="keo.html">Kẹo Gum</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Snack & Ăn Vặt</div>
                                    <a href="snack.html">Snack Khoai Tây / Bắp</a>
                                    <a href="thach.html">Thạch Dừa / Thạch Trái Cây</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-giavi">
                                <div class="mega-col">
                                    <div class="mega-col-title">Thực Phẩm Tích Trữ</div>
                                    <a href="chat-bot-gao.html">Mì Gói / Phở Đóng Gói</a>
                                    <a href="chat-bot-gao.html">Gạo / Miến</a>
                                    <a href="dau-an.html">Dầu Ăn</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Gia Vị Đặc Trưng</div>
                                    <a href="nuoc-mam.html">Nước Mắm / Nước Tương</a>
                                    <a href="gia-vi-tam-uop.html">Bột Ngọt / Bột Nêm</a>
                                    <a href="xot-tuong.html">Xốt Ướp / Tương Chấm</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-giadinh">
                                <div class="mega-col">
                                    <div class="mega-col-title">Vệ Sinh Nhà Cửa</div>
                                    <a href="nuoc-rua-chen.html">Nước Rửa Chén (Sunlight,..)</a>
                                    <a href="nuoc-giat-xa.html">Nước Giặt / Bột Giặt (Omo,..)</a>
                                    <a href="nuoc-giat-xa.html">Nước Xả Vải</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Tiện Ích Khác</div>
                                    <a href="giay-tam-goi.html">Giấy Vệ Sinh / Giấy Khô</a>
                                    <a href="tay-rua.html">Túi Nilon / Đồ Dùng Bếp</a>
                                </div>
                            </div>
                            <div class="mega-submenu" id="mega-canhan">
                                <div class="mega-col">
                                    <div class="mega-col-title">Chăm Sóc Cơ Thể</div>
                                    <a href="sua-tam.html">Sữa Tắm / Xà Phòng</a>
                                    <a href="dau-goi-xa.html">Dầu Gội / Dầu Xả</a>
                                </div>
                                <div class="mega-col">
                                    <div class="mega-col-title">Đồ Dùng Khác</div>
                                    <a href="sua-rua-mat.html">Thêm Sữa Rửa Mặt</a>
                                    <a href="tay-trang.html">Tẩy Trang</a>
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
except Exception as e:
    import traceback
    traceback.print_exc()
