import codecs
import re

try:
    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8') as f:
        html = f.read()

    # Extract all brand names from the injected cards
    brands = re.findall(r'<div style="font-size:12px;font-weight:700;color:#306346;margin-top:6px;">(.*?)</div>', html)

    brand_counts = {}
    for b in brands:
        brand = b.strip()
        if brand.upper() in ["BRAND", ""]:
            continue
        brand_counts[brand] = brand_counts.get(brand, 0) + 1

    sorted_brands = sorted(brand_counts.items(), key=lambda x: (-x[1], x[0]))

    # Build Sidebar UI mapping exactly to these brands
    brand_html = '<ul style="margin-bottom:20px;">\n'
    for i, (b, c) in enumerate(sorted_brands):
        display_style = "" if i < 15 else ' style="display:none;" class="hidden-brand"'
        brand_html += f'                        <li{display_style} style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="bc-b{i}"><label for="bc-b{i}">{b}({c})</label></li>\n'
    
    if len(sorted_brands) > 15:
        brand_html += '                        <li style="padding:5px 0;cursor:pointer;color:#f58220;font-size:12px;" onclick="document.querySelectorAll(\'.hidden-brand\').forEach(e=>{e.style.display=\'flex\';e.classList.remove(\'hidden-brand\');});this.style.display=\'none\';">Xem thêm <i class="fas fa-chevron-down"></i></li>\n'
    
    brand_html += '                    </ul>'

    pat_sidebar = r'(<div style="font-weight:800;font-size:14px;color:#222;margin-bottom:12px;">THƯƠNG HIỆU</div>\s*)<ul.*?</ul>(\s*<div style="font-weight:800;font-size:14px;color:#222;margin-bottom:12px;">TÌNH TRẠNG TÓC</div>)'
    html = re.sub(pat_sidebar, rf'\1{brand_html}\2', html, flags=re.DOTALL)

    js_snippet = """
<!-- CUSTOM FILTER LOGIC -->
<script id="filter-logic">
document.addEventListener('DOMContentLoaded', function() {
    const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');
    
    function filterProducts() {
        const products = document.querySelectorAll('div[style*="grid-template-columns"] > a[href="san-pham.html"]');
        
        let activeBrands = [];
        checkboxes.forEach(cb => {
            if (cb.checked) {
                let lbl = cb.parentElement.textContent.trim();
                let lastParenthesis = lbl.lastIndexOf('(');
                if (lastParenthesis > 0) {
                    activeBrands.push(lbl.substring(0, lastParenthesis).trim().toLowerCase());
                } else {
                    activeBrands.push(lbl.toLowerCase());
                }
            }
        });
                                  
        if (activeBrands.length === 0) {
            products.forEach(p => p.style.display = '');
            return;
        }

        products.forEach(p => {
            const brandDiv = p.querySelector('div[style*="color:#306346"]');
            if (brandDiv) {
                const productBrand = brandDiv.textContent.trim().toLowerCase();
                const matches = activeBrands.some(b => productBrand === b || productBrand.includes(b) || b.includes(productBrand));
                p.style.display = matches ? '' : 'none';
            } else {
                p.style.display = 'none';
            }
        });
    }

    checkboxes.forEach(cb => cb.addEventListener('change', filterProducts));
});
</script>
"""

    if '<script id="filter-logic">' in html:
        html = re.sub(r'<!-- CUSTOM FILTER LOGIC -->.*?</script>', js_snippet, html, flags=re.DOTALL)
    else:
        html = html.replace('</body>', js_snippet + '\n</body>')

    with codecs.open(r'C:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8') as f:
        f.write(html)
        
    print("Successfully built and injected dynamic filter logic for ban-chay.html!")

except Exception as e:
    print(f"Exception fixing sidebar: {e}")
