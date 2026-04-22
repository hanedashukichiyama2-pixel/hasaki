import codecs
import re

html_filters = """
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
                            <label><input type="checkbox"> Eucerin(13)</label>
                            <label><input type="checkbox"> Naris Cosmetics(15)</label>
                            <label><input type="checkbox"> Cocoon(16)</label>
                            <label><input type="checkbox"> L'Oreal(15)</label>
                            <label><input type="checkbox"> La Roche-Posay(13)</label>
                            <label><input type="checkbox"> Caryophy(10)</label>
                            <label><input type="checkbox"> CeraVe(8)</label>
                            <label><input type="checkbox"> SVR(8)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">TÌNH TRẠNG TÓC <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Tóc dễ gãy rụng, mỏng và xẹp(8)</label>
                            <label><input type="checkbox"> Tóc khô xơ và hư tổn(3)</label>
                            <label><input type="checkbox"> Da đầu gàu ngứa(2)</label>
                            <label><input type="checkbox"> Tóc xơ rối và khó vào nếp(2)</label>
                            <label><input type="checkbox"> Tóc dầu bết(1)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">DÒNG SẢN PHẨM <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> P&G Nhập Khẩu Từ Mỹ(4)</label>
                            <label><input type="checkbox"> P&G Nội Địa(3)</label>
                            <label><input type="checkbox"> Sébium(3)</label>
                            <label><input type="checkbox"> Sensibio(2)</label>
                            <label><input type="checkbox"> Cicabio(1)</label>
                            <label><input type="checkbox"> Sản Phẩm Dành Cho Bé(1)</label>
                        </div>
                    </div>
                    
                    <div class="filter-group">
                        <div class="filter-group-title">NHÓM HƯƠNG <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Hương Hoa Cỏ (Floral)(1)</label>
                            <label><input type="checkbox"> Hương Gỗ (Woody)(1)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">NỒNG ĐỘ NƯỚC HOA <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Eau de Parfum (EDP)(1)</label>
                            <label><input type="checkbox"> Eau de Toilette (EDT)(1)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">DUNG TÍCH <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Fullsize(247)</label>
                            <label><input type="checkbox"> 1 miếng lẻ(10)</label>
                            <label><input type="checkbox"> Combo(13)</label>
                            <label><input type="checkbox"> Minisize(7)</label>
                            <label><input type="checkbox"> 105ml(1)</label>
                            <label><input type="checkbox"> 30 viên(1)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">THÀNH PHẦN NỔI BẬT <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Niacinamide (Vitamin B3)(15)</label>
                            <label><input type="checkbox"> Hyaluronic Acid(17)</label>
                            <label><input type="checkbox"> Chống nắng vật lý lai hoá học(15)</label>
                            <label><input type="checkbox"> BHA (Salicylic Acid)(12)</label>
                            <label><input type="checkbox"> Panthenol (Vitamin B5)(10)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">LOẠI DA <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Da thường/Mọi loại da(112)</label>
                            <label><input type="checkbox"> Da dầu/Hỗn hợp dầu(38)</label>
                            <label><input type="checkbox"> Da nhạy cảm(33)</label>
                            <label><input type="checkbox"> Da mụn(23)</label>
                            <label><input type="checkbox"> Da khô/Hỗn hợp khô(17)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">CÔNG DỤNG CHÍNH <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Kiểm soát dầu và giảm mụn(30)</label>
                            <label><input type="checkbox"> Làm sáng và đều màu da(49)</label>
                            <label><input type="checkbox"> Làm dịu, phục hồi và tái tạo da(25)</label>
                            <label><input type="checkbox"> Dưỡng ẩm và cấp nước(20)</label>
                            <label><input type="checkbox"> Nâng tông da(12)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">LOẠI SẢN PHẨM <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Kem dưỡng(30)</label>
                            <label><input type="checkbox"> Serum / Tinh chất(33)</label>
                            <label><input type="checkbox"> Sữa rửa mặt(33)</label>
                            <label><input type="checkbox"> Kem chống nắng(24)</label>
                            <label><input type="checkbox"> Nước tẩy trang(22)</label>
                            <label><input type="checkbox"> Mặt nạ giấy(19)</label>
                            <label><input type="checkbox"> Bông tẩy trang(11)</label>
                            <label><input type="checkbox"> Dầu gội(10)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">KẾT CẤU <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Dạng nước(2)</label>
                            <label><input type="checkbox"> Dạng viên(1)</label>
                        </div>
                    </div>

                    <div class="filter-group">
                        <div class="filter-group-title">GIỚI TÍNH <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> Nam(12)</label>
                            <label><input type="checkbox"> Nữ(118)</label>
                        </div>
                    </div>
"""

products = [
    {
        "discount": "-33%", "img": "https://media.hcdn.vn/catalog/product/s/u/sua-rua-mat-cerave-sach-sau-cho-da-thuong-den-da-dau-473ml_1.jpg", 
        "brand": "CeraVe", "name": "Sữa Rửa Mặt CeraVe Sạch Sâu Cho Da Thường Đến Da Dầu 473ml Foaming Cleanser",
        "rating": "4.9", "reviews": "(116)", "sold": "1.6k/tháng", 
        "price": "330.000 ₫", "old_price": "430.000 ₫",
        "gift": "Giảm 30K + Tặng Túi Cosmetic CeraVe"
    },
    {
        "discount": "-58%", "img": "https://media.hcdn.vn/catalog/product/c/o/combo-2-nuoc-tay-trang-bi-dao-cocoon-lam-sach-giam-dau-500mlx2_1.jpg", 
        "brand": "Cocoon", "name": "Combo 2 Nước Tẩy Trang Bí Đao Cocoon Làm Sạch & Giảm Dầu 500ml Winter Melon Micellar Water",
        "rating": "5.0", "reviews": "(57)", "sold": "1.6k/tháng", 
        "price": "246.000 ₫", "old_price": "500.000 ₫",
        "gift": "Giảm 58K + Tặng Tẩy Trang Dầu Gội"
    },
    {
        "discount": "-59%", "img": "https://media.hcdn.vn/catalog/product/c/o/combo-cocoon-nuoc-can-bang-sen-hau-giang-210ml-nuoc-tay-trang-bi-dao-500ml_1.jpg", 
        "brand": "Cocoon", "name": "Combo Cocoon Nước Cân Bằng Sen Hậu Giang 210ml + Nước Tẩy Trang Bí Đao 500ml",
        "rating": "4.9", "reviews": "(12)", "sold": "1.4k/tháng", 
        "price": "246.000 ₫", "old_price": "600.000 ₫",
        "gift": "Giảm Thương Hiệu 59K..."
    },
    {
        "discount": "-57%", "img": "https://media.hcdn.vn/catalog/product/n/u/nuoc-hoa-hong-klairs-khong-mui-cho-da-nhay-cam-180ml_img_380x380_166b55_fit_center.jpg", 
        "brand": "Klairs", "name": "Nước Hoa Hồng Klairs Không Mùi Cho Da Nhạy Cảm 180ml Supple Preparation Unscented Toner",
        "rating": "4.8", "reviews": "(146)", "sold": "1.7k/tháng", 
        "price": "187.000 ₫", "old_price": "435.000 ₫",
        "gift": "Tặng Kem Dưỡng Ẩm Kích Trắng"
    },
    {
        "discount": "-35%", "img": "https://media.hcdn.vn/catalog/product/n/u/nuoc-tay-trang-bioderma-danh-cho-da-nhay-cam-500ml_img_380x380_166b55_fit_center.jpg", 
        "brand": "Bioderma", "name": "Nước Tẩy Trang Bioderma Dành Cho Da Nhạy Cảm 500ml Sensibio H2O",
        "rating": "4.9", "reviews": "(229)", "sold": "807/tháng", 
        "price": "362.000 ₫", "old_price": "500.000 ₫",
        "gift": "Hasaki tặng Sữa tắm 2 Mẫu..."
    },
    {
        "discount": "-47%", "img": "https://media.hcdn.vn/catalog/product/n/u/nuoc-tay-trang-loreal-tuoi-mat-cho-da-dau-hon-hop-400ml_img_380x380_166b55_fit_center.jpg", 
        "brand": "L'Oreal", "name": "Nước Tẩy Trang L'Oreal Tươi Mát Cho Da Dầu, Hỗn Hợp 400ml Micellar Water 3-in-1 Refreshing",
        "rating": "4.8", "reviews": "(295)", "sold": "2.1k/tháng", 
        "price": "131.000 ₫", "old_price": "249.000 ₫",
        "gift": "Giảm Thương Hiệu 47%..."
    },
    {
        "discount": "-54%", "img": "https://media.hcdn.vn/catalog/product/c/o/combo-cocoon-nuoc-tay-trang-bi-dao-500ml-gel-rua-mat-bi-dao-140ml_img_380x380_166b55_fit_center.jpg", 
        "brand": "Cocoon", "name": "Combo Cocoon Nước Tẩy Trang Bí Đao 500ml + Gel Rửa Mặt Bí Đao 140ml",
        "rating": "5.0", "reviews": "(7)", "sold": "949/tháng", 
        "price": "274.000 ₫", "old_price": "595.000 ₫",
        "gift": "Giảm Thương Hiệu 54K..."
    },
    {
        "discount": "-40%", "img": "https://media.hcdn.vn/catalog/product/k/e/kem-chong-nang-la-roche-posay-kiem-soat-dau-50ml_img_380x380_166b55_fit_center.jpg", 
        "brand": "La Roche-Posay", "name": "Kem Chống Nắng La Roche-Posay Phổ Rộng, Nâng Tông Kiểm Soát Dầu 50ml Anthelios XL",
        "rating": "4.9", "reviews": "(25)", "sold": "728/tháng", 
        "price": "355.000 ₫", "old_old_price": "505.000 ₫", # Typo fix
        "old_price": "505.000 ₫",
        "gift": "Tặng Gel rửa mặt La Roche Posay"
    }
]

html_products = ""
for p in products:
    html_products += f'''
                    <div class="product-card" style="border: 1px solid #eee; border-radius: 8px; background: white; overflow: hidden; position: relative;">
                        <img src="{p['img']}" style="width:100%; aspect-ratio: 1/1; object-fit: contain;">
                        <div style="position:absolute; top:8px; left:8px; background:#d4edda; color:#28a745; font-size:10px; font-weight:800; padding:3px 6px; border-radius:4px;">14.4</div>
                        <div style="position:absolute; top:12px; right:12px; background:#e74c3c; color:white; font-size:11px; font-weight:800; padding:2px 4px; border-radius:4px;">{p['discount']}</div>
                        <div style="position:absolute; top:36px; left:8px; background:#f1c40f; color:#fff; font-size:10px; font-weight:800; padding:2px 6px; border-radius:12px; text-shadow: 1px 1px 0 rgba(0,0,0,0.2);">DUY NHẤT 10H - 24H | 14.4</div>
                        
                        <div style="padding: 10px;">
                            <div style="font-weight: 800; font-size: 13px; color: #333; margin-bottom: 4px;">{p['brand']}</div>
                            <div style="font-size: 12px; color: #333; line-height: 1.4; height: 34px; overflow: hidden; margin-bottom: 6px;">{p['name']}</div>
                            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                                <div style="color: #e74c3c; font-weight: 800; font-size: 16px;">{p['price']} <span style="color: #888; text-decoration: line-through; font-size: 11px; font-weight: normal;">{p['old_price']}</span></div>
                            </div>
                            <div style="display: flex; align-items: center; justify-content: space-between; font-size: 11px; color: #888;">
                                <span style="color:#f39c12; font-weight:bold; background:#fdf0d5; padding:2px 4px; border-radius:4px;"><i class="fas fa-star"></i> {p['rating']} <span style="font-weight:normal; color:#888;">{p['reviews']}</span></span>
                                <span><i class="fas fa-shopping-cart"></i> {p['sold']}</span>
                            </div>
                            <div style="margin-top: 8px; border-top: 1px dashed #eee; padding-top: 8px; font-size: 10px; color: #d35400;">
                                {p['gift']}
                            </div>
                        </div>
                    </div>
'''

# Copy the 8 products loop 4 times to fill the grid further (32 products total)
html_grid = ""
for _ in range(4):
    html_grid += html_products

new_layout = f'''
        <!-- CATEGORY MAIN SECTION -->
    <main class="category-page" style="background-color: #f5f5f5; min-height: 80vh; padding-bottom: 50px;">
        <div class="container" style="padding-top:16px;">
            <div style="display:flex;grid-template-columns:240px 1fr;gap:20px;align-items:start;">
                <!-- ═══ SIDEBAR ═══ -->
                <aside class="cat-sidebar" style="width:240px;flex-shrink:0;">
                    {html_filters}
                </aside>
                
                <!-- Main Products Area -->
                <div class="cat-main" style="flex:1;min-width:0;">
                    <div class="sort-bar" style="display:flex; justify-content: space-between; align-items: center; background: white; padding: 12px 16px; border-radius: 8px; margin-bottom: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                        <div class="sort-left" style="display:flex; align-items: center; gap: 16px;">
                            <span class="sort-label" style="font-weight: bold; font-size: 16px;">Sản Phẩm Bán Chạy <span style="color:#888; font-weight: normal; font-size: 13px;">(292 sản phẩm)</span></span>
                            <button class="sort-btn" style="border:none; background:none; cursor:pointer; font-size: 13px; color: #555;">Mới nhất</button>
                            <button class="sort-btn active" style="border:none; background:none; cursor:pointer; font-size: 13px; color: #e74c3c; font-weight: 800; border-bottom: 2px solid #e74c3c; padding-bottom: 2px;">Bán chạy</button>
                            <button class="sort-btn" style="border:none; background:none; cursor:pointer; font-size: 13px; color: #555;">Giá thấp đến cao</button>
                            <button class="sort-btn" style="border:none; background:none; cursor:pointer; font-size: 13px; color: #555;">Giá cao đến thấp</button>
                        </div>
                        <div class="sort-right" style="font-size: 13px; color: #555; cursor: pointer;">
                            Hiển thị 40 <i class="fas fa-angle-down"></i>
                        </div>
                    </div>
                    
                    <div class="products-grid" style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px;">
                        {html_grid}
                    </div>
                </div>
            </div>
        </div>
    </main>
'''

with codecs.open('c:/xampp/htdocs/hasaki/ban-chay.html', 'r', 'utf-8-sig') as f:
    html = f.read()

# Try to find the section between <nav class="main-nav"> and FOOTER
match = re.search(r'(</nav>\s*)(.*?)(\s*<!-- FOOTER -->)', html, re.DOTALL)
if match:
    new_html = html[:match.start(2)] + new_layout + html[match.end(2):]
    with codecs.open('c:/xampp/htdocs/hasaki/ban-chay.html', 'w', 'utf-8-sig') as f:
        f.write(new_html)
    print("Successfully rebuilt ban-chay.html")
else:
    print("Could not find delimiters to inject into ban-chay.html")
