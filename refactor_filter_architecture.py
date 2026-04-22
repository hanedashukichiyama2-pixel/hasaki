import glob
import codecs
import re

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)

new_filter_logic = """<script id="filter-logic">
document.addEventListener('DOMContentLoaded', function() {
    // ----------------------------------------------------
    // DATA AND DOM ELEMENTS
    // ----------------------------------------------------
    const checkboxes = document.querySelectorAll('.cat-sidebar input[type="checkbox"], aside input[type="checkbox"]');
    const categoryLinks = document.querySelectorAll('aside ul li a, .filter-list a');
    const priceLinks = document.querySelectorAll('.price-options a');
    const sortBtns = document.querySelectorAll('.sort-btn, button[onclick*="setHMVSort"], div[style*="sort-bar"] button');
    
    // Find the master grid container for appending sorted elements
    let productsGrid = document.querySelector('.products-grid');
    if (!productsGrid) {
        const allGrids = Array.from(document.querySelectorAll('div[style*="grid-template-columns:repeat"]')).filter(g => {
            return g.querySelector('a[href="san-pham.html"]'); // Must contain actual product cards
        });
        if (allGrids.length > 0) {
            productsGrid = allGrids[0]; 
        }
    }

    // STATE VARIABLES
    let currentCategory = ''; // Layer 1
    let currentMinPrice = 0;  // Layer 2
    let currentMaxPrice = Infinity; // Layer 2
    let currentSort = ''; // Layer 2

    // DOM RETRIEVAL AND METADATA INJECTION
    function getProducts() {
        if (productsGrid) {
            let prods1 = productsGrid.querySelectorAll('.product-card');
            let prods2 = productsGrid.querySelectorAll(':scope > a[href="san-pham.html"], :scope > a');
            let prods3 = productsGrid.querySelectorAll(':scope > div.product-card'); 
            let combined = Array.from(prods1).concat(Array.from(prods2)).concat(Array.from(prods3));
            return [...new Set(combined)];
        } else {
            let prods1 = document.querySelectorAll('.product-card');
            let prods2 = document.querySelectorAll('div[style*="grid-template-columns:repeat"] > a[href="san-pham.html"]');
            return Array.from(prods1).concat(Array.from(prods2));
        }
    }
    
    // Capturing original default order for resetting the list cleanly later
    let initialProducts = getProducts();
    initialProducts.forEach((p, index) => {
        if (!p.hasAttribute('data-original-index')) {
            p.setAttribute('data-original-index', index);
        }
    });

    function parsePrice(text) {
        const match = text.match(/[\\d\\.]+/);
        if (!match) return 0;
        return parseInt(match[0].replace(/\\./g, ''));
    }

    // ----------------------------------------------------
    // THE CORE FILTERING ENGINE
    // ----------------------------------------------------
    function runFilters() {
        const products = getProducts();
        if (products.length === 0) return; 
        
        // Multi-condition bounds
        const activeBrands = Array.from(checkboxes).filter(cb => cb.checked).map(cb => cb.parentElement.textContent.trim().toLowerCase());
        let visibleProducts = [];

        products.forEach(p => {
            const text = p.textContent.trim().toLowerCase();
            const priceEl = p.querySelector('.price-current, div[style*="color:#e74c3c"]');
            const priceText = priceEl ? priceEl.textContent : '';
            const price = parsePrice(priceText);
            
            let show = true;

            // 1. LAYER 2 - BRANDS (Multi-Filter Context)
            if (activeBrands.length > 0) {
                const matchesBrand = activeBrands.some(b => text.includes(b));
                if (!matchesBrand) show = false;
            }

            // 2. LAYER 1 - CATEGORY (Hierarchical context)
            if (show && currentCategory) {
                const c_match = currentCategory.toLowerCase();
                if (!text.includes(c_match)) show = false;
            }

            // 3. LAYER 2 - PRICE
            if (show) {
                if (price < currentMinPrice || price > currentMaxPrice) show = false;
            }

            // Execution
            if (show) {
                p.style.display = '';
                visibleProducts.push({ el: p, price: price });
            } else {
                p.style.display = 'none';
            }
        });

        // 4. LAYER 2 - SORTING OVERLAY
        if (productsGrid) {
            if (currentSort === 'asc') {
                visibleProducts.sort((a, b) => a.price - b.price);
            } else if (currentSort === 'desc') {
                visibleProducts.sort((a, b) => b.price - a.price);
            } else {
                // Restoration mapping for "Bán chạy / Mới nhất"
                visibleProducts.sort((a, b) => {
                    let idxA = parseInt(a.el.getAttribute('data-original-index')) || 0;
                    let idxB = parseInt(b.el.getAttribute('data-original-index')) || 0;
                    return idxA - idxB;
                });
            }
            
            visibleProducts.forEach(vp => productsGrid.appendChild(vp.el));
        }
    }

    // ----------------------------------------------------
    // INTERACTIVITY BINDINGS (Layer architectural separation)
    // ----------------------------------------------------

    // LAYER 1: Category. Navigating scope. Clears all other Layer 2 variants to narrow focus.
    categoryLinks.forEach(a => {
        if(a.href.includes('.html') && !a.href.endsWith('#')) return; // Avoid real linking hijack
        a.addEventListener('click', e => {
            e.preventDefault();
            // Clear Layer 2 
            checkboxes.forEach(cb => cb.checked = false);
            priceLinks.forEach(l => { l.style.fontWeight = 'normal'; l.style.color = '#333'; });
            currentMinPrice = 0; currentMaxPrice = Infinity;
            sortBtns.forEach(b => {
                b.classList.remove('active');
                b.style.color = '#555';
                b.style.borderBottom = 'none';
                b.style.fontWeight = 'normal';
            });
            currentSort = '';

            // Assign Layer 1 Context
            categoryLinks.forEach(l => { l.classList.remove('active'); l.style.fontWeight = 'normal'; l.style.color = '#333'; });
            a.classList.add('active');
            a.style.fontWeight = '800';
            a.style.color = '#326e51';
            let cat = a.textContent.trim();
            currentCategory = cat.toLowerCase().includes('tất cả') ? '' : cat;
            
            runFilters();
        });
    });

    // LAYER 2: Price. Excludes other prices, COMBINES with Brands & Categories.
    priceLinks.forEach(a => {
        if(a.href.includes('.html') && !a.href.endsWith('#')) return;
        a.addEventListener('click', e => {
            e.preventDefault();
            priceLinks.forEach(l => { l.style.fontWeight = 'normal'; l.style.color = '#333'; });
            a.style.fontWeight = 'bold';
            a.style.color = '#e74c3c';
            let txt = a.textContent.trim().toLowerCase();
            currentMinPrice = 0; currentMaxPrice = Infinity;
            if (txt.includes('dưới 100')) currentMaxPrice = 100000;
            else if (txt.includes('100') && txt.includes('300')) { currentMinPrice = 100000; currentMaxPrice = 300000; }
            else if (txt.includes('300') && txt.includes('500')) { currentMinPrice = 300000; currentMaxPrice = 500000; }
            else if (txt.includes('trên 500')) currentMinPrice = 500000;
            
            runFilters();
        });
    });

    // LAYER 2: Sorting. Excludes other sorts, COMBINES with Brands & Categories.
    sortBtns.forEach(btn => {
        if(btn.hasAttribute('onclick')) btn.removeAttribute('onclick');
        btn.addEventListener('click', e => {
            e.preventDefault();
            sortBtns.forEach(b => {
                b.classList.remove('active');
                b.style.color = '#555';
                b.style.borderBottom = 'none';
                b.style.fontWeight = 'normal';
            });
            btn.classList.add('active');
            if(btn.style.color !== undefined) {
                btn.style.color = '#e74c3c';
                btn.style.borderBottom = '2px solid #e74c3c';
                btn.style.fontWeight = '600';
            }
            let txt = btn.textContent.trim().toLowerCase();
            if (txt.includes('tăng dần') || txt.includes('thấp đến cao')) currentSort = 'asc';
            else if (txt.includes('giảm dần') || txt.includes('cao đến thấp')) currentSort = 'desc';
            else currentSort = '';
            
            runFilters();
        });
    });

    // LAYER 2: Checkboxes. Combines with OTHER Checkboxes! (Multi-filter)
    checkboxes.forEach(cb => {
        cb.addEventListener('change', function() {
            runFilters();
        });
    });
});
</script>"""

count = 0
pat = re.compile(r'<script id="filter-logic">[\s\S]*?</script>', re.MULTILINE)

for filepath in html_files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
            
        match = pat.search(content)
        if match:
            content = content.replace(match.group(0), new_filter_logic)
            
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
            
    except Exception as e:
        print(f"Error on {filepath}: {e}")

print(f"Refactored filter architecture in {count} HTML files.")
