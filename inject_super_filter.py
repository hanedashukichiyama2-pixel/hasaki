import codecs
import re

super_js = """
<!-- CUSTOM FILTER LOGIC -->
<script id="filter-logic">
document.addEventListener('DOMContentLoaded', function() {
    // 1. DOM Elements
    const checkboxes = document.querySelectorAll('.cat-sidebar input[type="checkbox"], aside input[type="checkbox"]');
    const categoryLinks = document.querySelectorAll('aside ul li a, .filter-list a');
    const priceLinks = document.querySelectorAll('.price-options a');
    const sortBtns = document.querySelectorAll('.sort-btn, button[onclick*="setHMVSort"], div[style*="sort-bar"] button');
    
    // Attempt to locate grid container for sorting re-append
    let productsGrid = document.querySelector('.products-grid');
    if (!productsGrid) {
        // Fallback for hang-moi-ve which uses an inline style grid immediately after the sort bar
        const allGrids = document.querySelectorAll('div[style*="grid-template-columns:repeat(4"]');
        if (allGrids.length > 0) productsGrid = allGrids[0];
    }

    // 2. URL State
    const urlParams = new URLSearchParams(window.location.search);
    const filterBrandStr = urlParams.get('filter_brand') || '';
    const urlBrands = filterBrandStr ? filterBrandStr.toLowerCase().split(',') : [];
    
    // Apply initial checkbox state
    checkboxes.forEach(cb => {
        const brandName = cb.parentElement.textContent.trim().toLowerCase();
        if (urlBrands.includes(brandName)) cb.checked = true;
    });

    let currentCategory = '';
    let currentMinPrice = 0;
    let currentMaxPrice = Infinity;
    let currentSort = '';

    // Helpers
    function getProducts() {
        let prods1 = document.querySelectorAll('.product-card');
        let prods2 = document.querySelectorAll('div[style*="grid-template-columns:repeat"] > a[href="san-pham.html"]'); // From hang-moi-ve
        return Array.from(prods1).concat(Array.from(prods2));
    }

    function parsePrice(text) {
        const match = text.match(/[\d\.]+/);
        if (!match) return 0;
        return parseInt(match[0].replace(/\./g, ''));
    }

    // 3. Main Filter Execution Engine
    function runFilters() {
        const products = getProducts();
        
        const activeBrands = Array.from(checkboxes)
                                  .filter(cb => cb.checked)
                                  .map(cb => cb.parentElement.textContent.trim().toLowerCase());
        
        // Update URL for brands
        const newUrl = new URL(window.location);
        if (activeBrands.length > 0) Object.assign(newUrl.searchParams, newUrl.searchParams.set('filter_brand', activeBrands.join(',')));
        else newUrl.searchParams.delete('filter_brand');
        window.history.replaceState({}, '', newUrl);

        let visibleProducts = [];

        products.forEach(p => {
            const text = p.textContent.trim().toLowerCase();
            const priceEl = p.querySelector('.price-current, div[style*="color:#e74c3c"]');
            const priceText = priceEl ? priceEl.textContent : '';
            const price = parsePrice(priceText);
            
            let show = true;

            // Brand Match
            if (activeBrands.length > 0) {
                const matchesBrand = activeBrands.some(b => text.includes(b));
                if (!matchesBrand) show = false;
            }

            // Category Match
            if (show && currentCategory) {
                const c_match = currentCategory.toLowerCase();
                // Special check for "Tất cả" to avoid accidental mismatch
                if (!text.includes(c_match)) show = false;
            }

            // Price Match
            if (show) {
                if (price < currentMinPrice || price > currentMaxPrice) show = false;
            }

            if (show) {
                p.style.display = '';
                visibleProducts.push({ el: p, price: price });
            } else {
                p.style.display = 'none';
            }
        });

        // 4. Handle Sorting
        if (currentSort && productsGrid) {
            if (currentSort === 'asc') {
                visibleProducts.sort((a, b) => a.price - b.price);
            } else if (currentSort === 'desc') {
                visibleProducts.sort((a, b) => b.price - a.price);
            }
            // Re-append sorted elements to the end of the container
            visibleProducts.forEach(vp => productsGrid.appendChild(vp.el));
        }
    }

    // Bind Category
    categoryLinks.forEach(a => {
        // Skip links that aren't purely category filters (e.g. DermaHair or Clinic that redirect)
        if(a.href.includes('.html') && !a.href.endsWith('#')) return;
        
        a.addEventListener('click', e => {
            e.preventDefault();
            categoryLinks.forEach(l => { l.classList.remove('active'); l.style.fontWeight = 'normal'; l.style.color = '#333'; });
            a.classList.add('active');
            a.style.fontWeight = '800';
            a.style.color = '#326e51'; // Highlight green for Hasaki
            
            let cat = a.textContent.trim();
            if (cat.toLowerCase().includes('tất cả')) {
                currentCategory = '';
            } else {
                currentCategory = cat;
            }
            runFilters();
        });
    });

    // Bind Price
    priceLinks.forEach(a => {
        if(a.href.includes('.html') && !a.href.endsWith('#')) return;
        
        a.addEventListener('click', e => {
            e.preventDefault();
            priceLinks.forEach(l => { l.style.fontWeight = 'normal'; l.style.color = '#333'; });
            a.style.fontWeight = 'bold';
            a.style.color = '#e74c3c';
            
            let txt = a.textContent.trim().toLowerCase();
            currentMinPrice = 0; currentMaxPrice = Infinity;
            
            if (txt.includes('dưới 100')) {
                currentMaxPrice = 100000;
            } else if (txt.includes('100') && txt.includes('300')) {
                currentMinPrice = 100000; currentMaxPrice = 300000;
            } else if (txt.includes('300') && txt.includes('500')) {
                currentMinPrice = 300000; currentMaxPrice = 500000;
            } else if (txt.includes('trên 500')) {
                currentMinPrice = 500000;
            }
            runFilters();
        });
    });

    // Bind Sorting
    sortBtns.forEach(btn => {
        // Clear native onlicks if exist (for hmv)
        if(btn.hasAttribute('onclick')) btn.removeAttribute('onclick');
        
        btn.addEventListener('click', e => {
            e.preventDefault();
            sortBtns.forEach(b => {
                b.classList.remove('active');
                if(b.style.color && b.style.color.includes('e74c3c')) {
                    b.style.color = '#555';
                    b.style.borderBottom = 'none';
                    b.style.fontWeight = 'normal';
                }
            });
            
            btn.classList.add('active');
            // If it's a bare inline-styled button (hang-moi-ve)
            if(btn.style.color !== undefined) {
                btn.style.color = '#e74c3c';
                btn.style.borderBottom = '2px solid #e74c3c';
                btn.style.fontWeight = '600';
            }
            
            let txt = btn.textContent.trim().toLowerCase();
            if (txt.includes('tăng dần') || txt.includes('thấp đến cao')) {
                currentSort = 'asc';
            } else if (txt.includes('giảm dần') || txt.includes('cao đến thấp')) {
                currentSort = 'desc';
            } else {
                currentSort = ''; // For Bán Chạy / Mới Nhất
            }
            runFilters();
        });
    });

    // Bind Checkboxes
    checkboxes.forEach(cb => cb.addEventListener('change', runFilters));

    // Initial Trigger
    runFilters();
});
</script>
"""

files_to_update = ['hang-moi-ve.html', 'san-pham-ban-chay.html', 'hasaki_deals.html']

for fpath in files_to_update:
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()
            
        if '<!-- CUSTOM FILTER LOGIC -->' in html:
            parts = html.split('<!-- CUSTOM FILTER LOGIC -->')
            sub_parts = parts[1].split('</script>', 1)
            html = parts[0] + super_js + sub_parts[1]
            
            with codecs.open(fpath, 'w', 'utf-8') as f:
                f.write(html)
            print(f"Successfully injected Omni-Filter JS centrally in {fpath}")
        else:
            print(f"No existing script in {fpath}")
    except Exception as e:
        print(f"Error touching {fpath}: {e}")
