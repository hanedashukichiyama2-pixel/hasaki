import codecs
from bs4 import BeautifulSoup

paths = [
    r'c:\xampp\htdocs\hasaki\hang-moi-ve.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\hang-moi-ve.html'
]

JS_LOGIC = """
<!-- DYNAMIC CATEGORY & BRAND FILTER LOGIC -->
<script>
document.addEventListener('DOMContentLoaded', function() {
    window.filterByCategory = function(btn, categoryName) {
        // 1. Update UI active state
        document.querySelectorAll('ul.filter-list a').forEach(a => {
            a.classList.remove('active');
            a.style.color = '#555';
            a.style.fontWeight = 'normal';
        });
        btn.classList.add('active');
        btn.style.color = '#326e51';
        btn.style.fontWeight = '800';

        // 2. Filter Products
        let products = document.querySelectorAll('div[style*="grid-template-columns"] > a[href="san-pham.html"]');
        let uniqueBrands = new Set();
        let uniqueLines = new Set();
        let visibleCount = 0;

        products.forEach(p => {
            let cat = p.getAttribute('data-category');
            let bName = p.querySelector('div[style*="color:#326e51"]') || p.querySelector('.hmv-product-brand');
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

        // Update Products count header
        let countSpan = document.querySelector('h1').nextElementSibling;
        if (countSpan && countSpan.textContent.includes('sản phẩm')) {
            countSpan.textContent = `(${visibleCount} sản phẩm)`;
        }

        // 3. Update Brands Sidebar
        let brandContainer = document.querySelector('.filter-check-list') || document.querySelector('ul[style*="list-style:none;margin-bottom:20px;"]');
        if (brandContainer) {
            let html = '';
            let idx = 0;
            uniqueBrands.forEach(b => {
                let display = idx >= 6 ? 'style="display:none;" class="hidden-brand"' : '';
                if (brandContainer.tagName.toLowerCase() === 'ul') {
                   html += `<li style="padding:5px 0;display:flex;align-items:center;gap:8px;" ${display}><input type="checkbox"> <span>${b}</span></li>`;
                } else {
                   html += `<label ${display}><input type="checkbox"> ${b}</label>\\n`;
                }
                idx++;
            });
            brandContainer.innerHTML = html || 'Không phân loại thương hiệu';
        }

        // 4. Update Product Lines Sidebar
        let lineTitleNodes = Array.from(document.querySelectorAll('div')).filter(el => el.textContent && el.textContent.includes('DÒNG SẢN PHẨM'));
        if (lineTitleNodes.length > 0) {
            let lineTitle = lineTitleNodes[0];
            let lineContainer = lineTitle.nextElementSibling;
            if (lineContainer && lineContainer.tagName.toLowerCase() === 'ul') {
                let html = '';
                uniqueLines.forEach(l => {
                    html += `<li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox"> <span>${l}</span></li>`;
                });
                lineContainer.innerHTML = html || '<li style="padding:5px 0;color:#888;font-size:12px;">Không có dòng sản phẩm cụ thể</li>';
            }
        }
    };
});
</script>
"""

def get_category(name):
    name = name.lower()
    if 'dầu gội' in name or 'dầu xả' in name or 'kem xả' in name: return 'Dầu Gội'
    if 'sữa tắm' in name or 'xà bông' in name or 'bloom' in name: return 'Sữa Tắm'
    if 'sữa rửa mặt' in name or 'tẩy trang' in name: return 'Sữa Rửa Mặt'
    if 'serum' in name or 'tinh chất' in name or 'ampoule' in name: return 'Serum'
    if 'son' in name or 'trang điểm' in name: return 'Son Môi'
    if 'mặt nạ' in name or 'chống nắng' in name: return 'Chăm Sóc Da Khác'
    return 'Khác'

def get_line(name, cat):
    name = name.lower()
    # ban-giao-hoan-chinh specific
    if 'derladie' in name: return 'Derladie Hỗ Trợ'
    if 'thuần chay' in name: return 'Vegan Mỹ Phẩm Chay'
    if 'cetaphil' in name or 'dịu lành' in name: return 'Da Dầu Mụn'
    
    # base specific
    if cat == 'Dầu Gội':
        if 'sunsilk' in name: return 'Sunsilk Dưỡng'
        if 'clear' in name: return 'Clear Bạc Hà'
        if 'dove' in name: return 'Dove Phục Hồi Hư Tổn'
    if cat == 'Sữa Tắm':
        if 'lifebuoy' in name or 'lfb' in name: return 'Bảo Vệ Vượt Trội'
        if 'hazeline' in name: return 'Dưỡng Sáng Da'
        if 'bloom' in name: return 'Bloom Nước Hoa'
    
    return 'Dòng Phổ Thông'

for path in paths:
    print(f"Processing {path}...")
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()
    
    soup = BeautifulSoup(html, 'html.parser')
    modified = False

    # 1. Update Category Links
    ul_cats = soup.find('ul', class_='filter-list')
    if ul_cats:
        for a in ul_cats.find_all('a'):
            cat_name = a.get_text(strip=True)
            if cat_name == 'Tất cả sản phẩm bán chạy':
                a['href'] = "javascript:void(0)"
                a['onclick'] = "filterByCategory(this, 'All')"
            else:
                a['href'] = "javascript:void(0)"
                a['onclick'] = f"filterByCategory(this, '{cat_name}')"
            modified = True

    # 2. Inject dataset into products
    products = soup.select('div[style*="grid-template-columns"] > a[href="san-pham.html"]')
    for p in products:
        img = p.find('img')
        name = img['alt'] if img else ''
        cat = get_category(name)
        line = get_line(name, cat)
        
        p['data-category'] = cat
        p['data-line'] = line
        modified = True

    # 3. Add Line Container to base if missing
    if 'ban-giao-hoan-chinh' not in path and not soup.find(string=lambda t: t and 'DÒNG SẢN PHẨM' in t):
        # find filter-check-list 'Xem thêm'
        show_more = soup.find('div', class_='filter-show-more')
        if show_more and show_more.parent:
            new_div = soup.new_tag('div', style="font-weight:800;font-size:14px;color:#333;margin-bottom:12px;margin-top:20px;")
            new_div.string = "DÒNG SẢN PHẨM"
            new_ul = soup.new_tag('ul', style="list-style:none;margin-bottom:20px;")
            show_more.parent.insert_after(new_ul)
            show_more.parent.insert_after(new_div)
            modified = True

    if modified:
        new_html = str(soup)
        if 'DYNAMIC CATEGORY & BRAND FILTER LOGIC' not in new_html:
            new_html = new_html.replace('</body>', JS_LOGIC + '\n</body>')
        
        with codecs.open(path, 'w', 'utf-8') as f:
            f.write(new_html)
        print("-> Saved modifications.")
    else:
        print("-> No modifications needed.")
