import codecs
import re

fpaths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

JS_LOGIC = """
<!-- DYNAMIC CATEGORY & BRAND FILTER LOGIC -->
<script>
document.addEventListener('DOMContentLoaded', function() {
    window.filterByCategory = function(btn, categoryName) {
        // 1. Update UI active state
        document.querySelectorAll('.filter-list a').forEach(a => {
            a.classList.remove('active');
            a.style.color = '#555';
            a.style.fontWeight = 'normal';
        });
        btn.classList.add('active');
        btn.style.color = '#326e51';
        btn.style.fontWeight = '800';

        // 2. Filter Products
        let products = document.querySelectorAll('div[style*="grid-template-columns"] > a[href="san-pham.html"]');
        let visibleCount = 0;
        
        let uniqueBrands = new Set();
        let uniqueLines = new Set();

        products.forEach(p => {
            let cat = p.getAttribute('data-category') || 'Khác';
            let bName = p.querySelector('div[style*="font-size:12px;font-weight:700;color:#326e51"]') || p.querySelector('.hmv-product-brand');
            let bText = bName ? bName.textContent.trim() : '';
            let lText = p.getAttribute('data-line') || '';

            if (categoryName === 'All' || cat === categoryName) {
                p.style.display = '';
                visibleCount++;
                if (bText) uniqueBrands.add(bText);
                if (lText) uniqueLines.add(lText);
            } else {
                p.style.display = 'none';
            }
        });

        // 3. Update Brands Sidebar
        let brandContainer = document.querySelector('.filter-check-list') || document.querySelector('ul[style*="list-style:none;margin-bottom:20px;"]');
        if (brandContainer) {
            let html = '';
            let idx = 0;
            uniqueBrands.forEach(b => {
                let display = idx >= 6 ? 'style="display:none;" class="hidden-brand"' : '';
                // Handle different HTML structures between base and ban-giao-hoan-chinh
                if (brandContainer.tagName.toLowerCase() === 'ul') {
                   html += `<li style="padding:5px 0;display:flex;align-items:center;gap:8px;" ${display}><input type="checkbox"> <span>${b}</span></li>`;
                } else {
                   html += `<label ${display}><input type="checkbox"> ${b}</label>\\n`;
                }
                idx++;
            });
            brandContainer.innerHTML = html;
        }

        // 4. Update Product Lines Sidebar
        // Find the title for Dòng Sản Phẩm
        let lineTitle = Array.from(document.querySelectorAll('div')).find(el => el.textContent.includes('DÒNG SẢN PHẨM'));
        if (lineTitle) {
            let lineContainer = lineTitle.nextElementSibling;
            if (lineContainer && lineContainer.tagName.toLowerCase() === 'ul') {
                let html = '';
                uniqueLines.forEach(l => {
                    html += `<li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox"> <span>${l}</span></li>`;
                });
                lineContainer.innerHTML = html || '<li style="padding:5px 0;color:#888;font-size:12px;">Không có</li>';
            }
        }
    };
});
</script>
"""

def get_category(name):
    name = name.lower()
    if 'dầu gội' in name or 'dầu xả' in name or 'kem xả' in name: return 'Dầu Gội'
    if 'sữa tắm' in name or 'xà bông' in name or 'st ' in name: return 'Sữa Tắm'
    if 'sữa rửa mặt' in name or 'tẩy trang' in name: return 'Sữa Rửa Mặt'
    if 'serum' in name or 'tinh chất' in name: return 'Serum'
    if 'son' in name or 'trang điểm' in name: return 'Son Môi'
    if 'mặt nạ' in name or 'chống nắng' in name: return 'Chăm Sóc Da Khác'
    return 'Khác'

def get_line(name, cat):
    name = name.lower()
    if cat == 'Dầu Gội':
        if 'sunsilk' in name: return 'Sunsilk Mượt Mà'
        if 'clear' in name: return 'Clear Bạc Hà'
        if 'dove' in name: return 'Dove Phục Hồi'
    if cat == 'Sữa Tắm':
        if 'lifebuoy' in name or 'lfb' in name: return 'Bảo Vệ Vượt Trội'
        if 'hazeline' in name: return 'Dưỡng Sáng Da'
    if 'derladie' in name: return 'Trị Mụn Derladie'
    if 'thuần chay' in name: return 'Thuần Chay Vegan'
    return 'Dòng Phổ Thông'

for fpath in fpaths:
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()

        # Inject onclick handlers to the category links
        html = re.sub(
            r'<li><a href="#" class="active">Tất cả sản phẩm bán chạy</a></li>',
            r'<li><a href="javascript:void(0)" onclick="filterByCategory(this, \'All\')" class="active" style="color:#326e51;font-weight:800;">Tất cả sản phẩm bán chạy</a></li>',
            html
        )
        html = re.sub(
            r'<li><a href="#">(Chăm Sóc Da Khác|Dầu Gội|Sữa Tắm|Son Môi|Sữa Rửa Mặt|Serum)</a></li>',
            r'<li><a href="javascript:void(0)" onclick="filterByCategory(this, \'\g<1>\')">\g<1></a></li>',
            html
        )

        # Process products to inject data attributes
        def inject_data(match):
            block = match.group(0)
            # Try to grab the product name
            name_match = re.search(r'alt="([^"]+)"', block) or re.search(r'-webkit-line-clamp:2[^>]*>([^<]+)</div>', block)
            if name_match:
                name = name_match.group(1)
                cat = get_category(name)
                line = get_line(name, cat)
                # Inject just before style="
                block = block.replace('style="display:block;', f'data-category="{cat}" data-line="{line}" style="display:block;')
            return block

        html = re.sub(r'<a href="san-pham\.html" style="display:block;[^>]+>([\s\S]*?)</a>(?=\s*<a href="san-pham\.html"|\s*</div>)', inject_data, html)
        
        # Inject the JS logic
        if 'DYNAMIC CATEGORY & BRAND FILTER LOGIC' not in html:
            html = html.replace('</body>', JS_LOGIC + '\n</body>')

        # Provide a dummy DÒNG SẢN PHẨM container if it's missing (for the base file)
        if 'DÒNG SẢN PHẨM' not in html:
            lines_html = """
                    <div style="font-weight:800;font-size:14px;color:#333;margin-bottom:12px;">DÒNG SẢN PHẨM</div>
                    <ul style="list-style:none;margin-bottom:20px;">
                    </ul>
            """
            html = html.replace('<div class="filter-show-more">Xem thêm <i class="fas fa-angle-down"></i></div>\n                    </div>', 
                                '<div class="filter-show-more">Xem thêm <i class="fas fa-angle-down"></i></div>\n                    </div>\n' + lines_html)


        with codecs.open(fpath, 'w', 'utf-8') as f:
            f.write(html)
        print(f"Updated JS logic in {fpath}")

    except Exception as e:
        print(f"Error on {fpath}: {e}")
