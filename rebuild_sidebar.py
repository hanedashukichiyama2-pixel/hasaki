import codecs
import re
from bs4 import BeautifulSoup, NavigableString

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

NEW_SIDEBAR = """<aside class="cat-sidebar">

    <!-- DANH MỤC -->
    <div class="filter-group">
        <div class="filter-group-title">DANH MỤC <i class="fas fa-chevron-up"></i></div>
        <ul class="filter-list">
            <li class="cat-parent"><a href="javascript:void(0)" onclick="filterByCategory(this,'All')" class="active" style="font-weight:800;color:#326e51;">Tất cả sản phẩm</a></li>
            <li class="cat-parent">
                <a href="javascript:void(0)" onclick="filterByCategory(this,'Chăm Sóc Tóc')" class="cat-toggle"><i class="fas fa-chevron-right cat-arrow"></i> Chăm Sóc Tóc</a>
                <ul class="cat-children" style="display:none;padding-left:14px;list-style:none;margin-top:4px;">
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Dầu Gội')">Dầu gội</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Dầu Xả')">Dầu xả & Kem ủ</a></li>
                </ul>
            </li>
            <li class="cat-parent">
                <a href="javascript:void(0)" onclick="filterByCategory(this,'Chăm Sóc Da Mặt')" class="cat-toggle"><i class="fas fa-chevron-right cat-arrow"></i> Chăm Sóc Da Mặt</a>
                <ul class="cat-children" style="display:none;padding-left:14px;list-style:none;margin-top:4px;">
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Sữa Rửa Mặt')">Sữa rửa mặt</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Serum')">Serum & Tinh chất</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Kem Dưỡng')">Kem dưỡng da</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Nước Tẩy Trang')">Nước tẩy trang</a></li>
                </ul>
            </li>
            <li class="cat-parent">
                <a href="javascript:void(0)" onclick="filterByCategory(this,'Chăm Sóc Cơ Thể')" class="cat-toggle"><i class="fas fa-chevron-right cat-arrow"></i> Chăm Sóc Cơ Thể</a>
                <ul class="cat-children" style="display:none;padding-left:14px;list-style:none;margin-top:4px;">
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Sữa Tắm')">Sữa tắm</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Xà Bông')">Xà bông</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Sữa Dưỡng Thể')">Sữa dưỡng thể</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Khử Mùi')">Lăn & Xịt khử mùi</a></li>
                </ul>
            </li>
            <li class="cat-parent">
                <a href="javascript:void(0)" onclick="filterByCategory(this,'Vệ Sinh Nhà Cửa')" class="cat-toggle"><i class="fas fa-chevron-right cat-arrow"></i> Vệ Sinh Nhà Cửa</a>
                <ul class="cat-children" style="display:none;padding-left:14px;list-style:none;margin-top:4px;">
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Giặt Giũ')">Giặt giũ</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Rửa Chén')">Rửa chén & Lau sàn</a></li>
                    <li><a href="javascript:void(0)" onclick="filterByCategory(this,'Tẩy Rửa')">Tẩy rửa đa năng</a></li>
                </ul>
            </li>
        </ul>
    </div>

    <!-- THƯƠNG HIỆU -->
    <div class="filter-group">
        <div class="filter-group-title">THƯƠNG HIỆU <i class="fas fa-chevron-up"></i></div>
        <div class="filter-search-input">
            <input type="text" id="brand-search-input" placeholder="Tìm thương hiệu" oninput="filterBrandList(this.value)">
            <i class="fas fa-search"></i>
        </div>
        <div class="filter-check-list" id="brand-check-list">
            <label><input type="checkbox" value="Dove"> Dove</label>
            <label><input type="checkbox" value="Clear"> Clear / Clear Men</label>
            <label><input type="checkbox" value="Sunsilk"> Sunsilk</label>
            <label><input type="checkbox" value="Hazeline"> Hazeline</label>
            <label><input type="checkbox" value="107LFB"> Lifebuoy</label>
            <label><input type="checkbox" value="Lux"> Lux</label>
            <label class="hidden-brand" style="display:none;"><input type="checkbox" value="Vaseline"> Vaseline</label>
            <label class="hidden-brand" style="display:none;"><input type="checkbox" value="Pond's"> Pond's</label>
            <label class="hidden-brand" style="display:none;"><input type="checkbox" value="OMO"> OMO / Comfort</label>
            <label class="hidden-brand" style="display:none;"><input type="checkbox" value="Sunlight"> Sunlight / Cif</label>
            <label class="hidden-brand" style="display:none;"><input type="checkbox" value="Pons"> P/S / CloseUp</label>
            <label class="hidden-brand" style="display:none;"><input type="checkbox" value="Michiru"> Michiru</label>
        </div>
        <div class="filter-show-more">Xem thêm <i class="fas fa-angle-down"></i></div>
    </div>

    <!-- MỨC GIÁ -->
    <div class="filter-group">
        <div class="filter-group-title">MỨC GIÁ <i class="fas fa-chevron-up"></i></div>
        <div class="price-inputs">
            <input type="text" id="price-from" placeholder="Từ đ" oninput="applyPriceFilter()">
            <span>—</span>
            <input type="text" id="price-to" placeholder="Đến đ" oninput="applyPriceFilter()">
        </div>
        <ul class="price-options">
            <li><a href="javascript:void(0)" onclick="quickPrice(0,50000)">Dưới 50.000đ</a></li>
            <li><a href="javascript:void(0)" onclick="quickPrice(50000,150000)">50.000đ - 150.000đ</a></li>
            <li><a href="javascript:void(0)" onclick="quickPrice(150000,300000)">150.000đ - 300.000đ</a></li>
            <li><a href="javascript:void(0)" onclick="quickPrice(300000,99999999)">Trên 300.000đ</a></li>
        </ul>
    </div>

    <!-- ĐẶC TÍNH SẢN PHẨM -->
    <div class="filter-group">
        <div class="filter-group-title">CÔNG DỤNG NỔI BẬT <i class="fas fa-chevron-up"></i></div>
        <div class="filter-check-list" id="feature-check-list">
            <label><input type="checkbox" value="tri-gau"> Trị gàu / Ngừa rụng tóc</label>
            <label><input type="checkbox" value="duong-trang"> Dưỡng trắng / Sáng da</label>
            <label><input type="checkbox" value="diet-khuan"> Diệt khuẩn / Sạch sâu</label>
            <label><input type="checkbox" value="lao-hoa"> Ngừa lão hóa</label>
        </div>
    </div>

    <!-- QCÁCH -->
    <div class="filter-group">
        <div class="filter-group-title">DUNG TÍCH / QUY CÁCH <i class="fas fa-chevron-up"></i></div>
        <div class="filter-check-list">
            <label><input type="checkbox" value="chai"> Dạng chai (Pump/Cap)</label>
            <label><input type="checkbox" value="tui"> Dạng túi (Refill - Tiết kiệm)</label>
            <label><input type="checkbox" value="tuyp"> Dạng tuýp / Thỏi</label>
            <label><input type="checkbox" value="combo"> Combo / Bộ quà tặng</label>
        </div>
    </div>

</aside>"""

JS_FILTER = """
<script id="sidebar-filter-v2">
(function() {
    // ── accordion for parent categories ──
    document.addEventListener('DOMContentLoaded', function() {
        document.querySelectorAll('.cat-toggle').forEach(function(btn) {
            btn.addEventListener('click', function(e) {
                e.stopPropagation();
                let text = btn.textContent.trim().replace(/^[^a-zA-ZÀ-ỹ]+/, '').trim();
                let sub = btn.nextElementSibling;
                if (sub) {
                    let open = sub.style.display !== 'none';
                    sub.style.display = open ? 'none' : 'block';
                    btn.querySelector('.cat-arrow').style.transform = open ? '' : 'rotate(90deg)';
                }
            });
        });

        // Brand search
        window.filterBrandList = function(val) {
            document.querySelectorAll('#brand-check-list label').forEach(function(lbl) {
                lbl.style.display = lbl.textContent.toLowerCase().includes(val.toLowerCase()) ? '' : 'none';
            });
        };

        // Quick price select
        window.quickPrice = function(min, max) {
            document.getElementById('price-from').value = min > 0 ? min.toLocaleString('vi-VN') : '';
            document.getElementById('price-to').value = max < 99999998 ? max.toLocaleString('vi-VN') : '';
            document.querySelectorAll('.price-options a').forEach(a => a.style.color = '#555');
            event.target.style.color = '#326e51';
            event.target.style.fontWeight = '800';
            applyAllFilters();
        };

        window.applyPriceFilter = function() { applyAllFilters(); };

        // ── Main combined filter ──
        window.filterByCategory = function(btn, cat) {
            document.querySelectorAll('.filter-list a').forEach(a => {
                a.classList.remove('active');
                a.style.color = '';
                a.style.fontWeight = '';
            });
            btn.classList.add('active');
            btn.style.color = '#326e51';
            btn.style.fontWeight = '800';
            applyAllFilters();
        };

        function parsePrice(el) {
            let priceEl = el.querySelector('div[style*="font-weight:800;color:#e74c3c"], .hmv-price-current, div[style*="font-size:16px;font-weight:800;color:#e74c3c"]');
            if (!priceEl) return 0;
            let raw = priceEl.textContent.replace(/[^\\d]/g, '');
            return parseInt(raw) || 0;
        }

        window.applyAllFilters = function() {
            let products = document.querySelectorAll('div[style*="grid-template-columns"] > a[href="san-pham.html"]');

            // Active category
            let activeCat = document.querySelector('.filter-list a.active');
            let catVal = activeCat ? (activeCat.getAttribute('onclick') || '').match(/'([^']+)'/)?.[1] : 'All';

            // Active brands
            let activeBrands = Array.from(document.querySelectorAll('#brand-check-list input:checked')).map(i => i.value.toLowerCase());

            // Price range
            let fromRaw = (document.getElementById('price-from')?.value || '').replace(/[^\\d]/g, '');
            let toRaw = (document.getElementById('price-to')?.value || '').replace(/[^\\d]/g, '');
            let priceFrom = fromRaw ? parseInt(fromRaw) : 0;
            let priceTo = toRaw ? parseInt(toRaw) : 99999999;

            let visible = 0;
            let brands = new Set();

            products.forEach(function(p) {
                let pCat = p.getAttribute('data-category') || 'Khác';
                let bEl = p.querySelector('div[style*="color:#326e51"]') || p.querySelector('.hmv-product-brand');
                let bText = bEl ? bEl.textContent.trim().toLowerCase() : '';
                let price = parsePrice(p);

                let catOk = catVal === 'All' || pCat === catVal;
                let brandOk = activeBrands.length === 0 || activeBrands.some(b => bText.includes(b) || b.includes(bText));
                let priceOk = (price === 0) || (price >= priceFrom && price <= priceTo);

                if (catOk && brandOk && priceOk) {
                    p.style.display = '';
                    visible++;
                    if (bEl) brands.add(bEl.textContent.trim());
                } else {
                    p.style.display = 'none';
                }
            });

            let countSpan = document.querySelector('h1 + span, h1 ~ span');
            if (countSpan) countSpan.textContent = '(' + visible + ' sản phẩm)';
        };
    });
})();
</script>
"""

for path in paths:
    print(f"Processing {path}...")
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()

    # Remove old dynamic category filter script if present
    html = re.sub(r'<!-- DYNAMIC CATEGORY & BRAND FILTER LOGIC -->.*?</script>', '', html, flags=re.DOTALL)
    html = re.sub(r'<!-- CUSTOM FILTER LOGIC -->.*?</script>', '', html, flags=re.DOTALL)

    # Replace the entire <aside> block
    soup = BeautifulSoup(html, 'html.parser')
    aside = soup.find('aside', class_='cat-sidebar')
    if not aside:
        aside = soup.find('aside')
    
    if aside:
        new_aside = BeautifulSoup(NEW_SIDEBAR, 'html.parser')
        aside.replace_with(new_aside)
        print("  -> Replaced aside with new sidebar")
    else:
        print("  -> WARNING: aside not found!")

    # Inject JS before </body>
    new_html = str(soup)
    if 'sidebar-filter-v2' in new_html:
        new_html = re.sub(r'<script id="sidebar-filter-v2">.*?</script>', JS_FILTER, new_html, flags=re.DOTALL)
    else:
        new_html = new_html.replace('</body>', JS_FILTER + '\n</body>')
    
    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(new_html)
    print(f"  -> Saved {path}")
