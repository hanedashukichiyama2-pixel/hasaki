import glob
import codecs
import re

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)

new_filter_logic = """<script id="filter-logic">
document.addEventListener('DOMContentLoaded', function() {
    const checkboxes = document.querySelectorAll('.cat-sidebar input[type="checkbox"], aside input[type="checkbox"]');
    const categoryLinks = document.querySelectorAll('aside ul li a, .filter-list a');
    const priceLinks = document.querySelectorAll('.price-options a');
    const sortBtns = document.querySelectorAll('.sort-btn, button[onclick*="setHMVSort"], div[style*="sort-bar"] button');
    
    let productsGrid = document.querySelector('.products-grid');
    if (!productsGrid) {
        const allGrids = document.querySelectorAll('div[style*="grid-template-columns:repeat"]');
        if (allGrids.length > 0) productsGrid = allGrids[allGrids.length - 1]; // usually the last one is the product grid
    }

    let currentCategory = '';
    let currentMinPrice = 0;
    let currentMaxPrice = Infinity;
    let currentSort = '';

    function getProducts() {
        let prods1 = document.querySelectorAll('.product-card');
        let prods2 = document.querySelectorAll('div[style*="grid-template-columns:repeat"] > a[href="san-pham.html"]');
        return Array.from(prods1).concat(Array.from(prods2));
    }

    function parsePrice(text) {
        const match = text.match(/[\\d\\.]+/);
        if (!match) return 0;
        return parseInt(match[0].replace(/\\./g, ''));
    }

    function clearAllFiltersExcept(type) {
        if (type !== 'checkbox') {
            checkboxes.forEach(cb => cb.checked = false);
        }
        if (type !== 'category') {
            categoryLinks.forEach(l => { 
                l.classList.remove('active'); 
                l.style.fontWeight = 'normal'; 
                l.style.color = '#333'; 
            });
            currentCategory = '';
        }
        if (type !== 'price') {
            priceLinks.forEach(l => { 
                l.style.fontWeight = 'normal'; 
                l.style.color = '#333'; 
            });
            currentMinPrice = 0;
            currentMaxPrice = Infinity;
        }
        if (type !== 'sort') {
            sortBtns.forEach(b => {
                b.classList.remove('active');
                b.style.color = '#555';
                b.style.borderBottom = 'none';
                b.style.fontWeight = 'normal';
            });
            currentSort = '';
        }
    }

    function runFilters() {
        const products = getProducts();
        const activeBrands = Array.from(checkboxes).filter(cb => cb.checked).map(cb => {
            let t = cb.parentElement.textContent.trim().toLowerCase();
            return t.replace(/\(\d+\)/g, '').trim();
        });
        
        let visibleProducts = [];

        products.forEach(p => {
            const text = p.textContent.trim().toLowerCase();
            const priceEl = p.querySelector('.price-current, div[style*="color:#e74c3c"]');
            const priceText = priceEl ? priceEl.textContent : '';
            const price = parsePrice(priceText);
            
            let show = true;

            if (activeBrands.length > 0) {
                const matchesBrand = activeBrands.some(b => text.includes(b));
                if (!matchesBrand) show = false;
            }

            if (show && currentCategory) {
                const c_match = currentCategory.toLowerCase();
                if (!text.includes(c_match)) show = false;
            }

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

        if (currentSort && productsGrid) {
            if (currentSort === 'asc') visibleProducts.sort((a, b) => a.price - b.price);
            else if (currentSort === 'desc') visibleProducts.sort((a, b) => b.price - a.price);
            
            visibleProducts.forEach(vp => productsGrid.appendChild(vp.el));
        }
    }

    categoryLinks.forEach(a => {
        if(a.href.includes('.html') && !a.href.endsWith('#')) return;
        a.addEventListener('click', e => {
            e.preventDefault();
            clearAllFiltersExcept('category');
            categoryLinks.forEach(l => { l.classList.remove('active'); l.style.fontWeight = 'normal'; l.style.color = '#333'; });
            a.classList.add('active');
            a.style.fontWeight = '800';
            a.style.color = '#326e51';
            let cat = a.textContent.trim();
            currentCategory = cat.toLowerCase().includes('tất cả') ? '' : cat;
            runFilters();
        });
    });

    priceLinks.forEach(a => {
        if(a.href.includes('.html') && !a.href.endsWith('#')) return;
        a.addEventListener('click', e => {
            e.preventDefault();
            clearAllFiltersExcept('price');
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

    sortBtns.forEach(btn => {
        if(btn.hasAttribute('onclick')) btn.removeAttribute('onclick');
        btn.addEventListener('click', e => {
            e.preventDefault();
            clearAllFiltersExcept('sort');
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

    checkboxes.forEach(cb => {
        cb.addEventListener('change', function() {
            if (this.checked) {
                clearAllFiltersExcept('checkbox');
                checkboxes.forEach(other => { if (other !== this) other.checked = false; });
            }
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
            # Safely replace using string replace on the matched text to avoid re.sub string replacement bugs
            content = content.replace(match.group(0), new_filter_logic)
            
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
            
    except Exception as e:
        print(f"Error on {filepath}: {e}")

print(f"Replaced filter-logic in {count} HTML files.")
