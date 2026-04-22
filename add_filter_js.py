import codecs
import re

js_snippet = """
<!-- CUSTOM FILTER LOGIC -->
<script id="filter-logic">
document.addEventListener('DOMContentLoaded', function() {
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    
    // Function to find the product container for both pages
    // In ban-chay it's .product-card, in hmv it's the <a> wrappers inside the grid
    function getProducts() {
        let prods1 = document.querySelectorAll('.product-card');
        let prods2 = document.querySelectorAll('div[style*="grid-template-columns"] > a[href="san-pham.html"]');
        return Array.from(prods1).concat(Array.from(prods2));
    }

    function filterProducts() {
        const products = getProducts();
        
        // Get active brands
        const activeBrands = Array.from(checkboxes)
                                  .filter(cb => cb.checked)
                                  .map(cb => cb.parentElement.textContent.trim().toLowerCase());
                                  
        if (activeBrands.length === 0) {
            products.forEach(p => p.style.display = '');
            return;
        }

        products.forEach(p => {
            // Find brand text
            const brandDiv = p.querySelector('.product-card-brand, div[style*="color:#326e51"]');
            if (brandDiv) {
                const productBrand = brandDiv.textContent.trim().toLowerCase();
                const matches = activeBrands.some(b => productBrand.includes(b) || b.includes(productBrand));
                p.style.display = matches ? '' : 'none';
            } else {
                p.style.display = 'none'; // hide if no brand found
            }
        });
    }

    checkboxes.forEach(cb => cb.addEventListener('change', filterProducts));
});
</script>
"""

files_to_update = ['hang-moi-ve.html', 'san-pham-ban-chay.html', 'hasaki_deals.html']

for fpath in files_to_update:
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()
            
        if '<script id="filter-logic">' in html:
            print(f"Filter script already exists in {fpath}")
            # Replace old logic if it exists
            html = re.sub(r'<!-- CUSTOM FILTER LOGIC -->.*?</script>', js_snippet, html, flags=re.DOTALL)
        else:
            html = html.replace('</body>', js_snippet + '\n</body>')
            
        with codecs.open(fpath, 'w', 'utf-8') as f:
            f.write(html)
        print(f"Successfully injected filter JS into {fpath}")
    except Exception as e:
        print(f"Error touching {fpath}: {e}")
