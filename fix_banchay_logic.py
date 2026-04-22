import codecs
import re

logic_script = """
<script>
    // Define global filter map specifically for ban-chay.html
    window.filterProducts = function() {
        const checkboxes = document.querySelectorAll('aside input[type="checkbox"]');
        const activeCbs = Array.from(checkboxes).filter(cb => cb.checked);
        const products = document.querySelectorAll('.product-card');
        
        if (activeCbs.length === 0) {
            products.forEach(p => p.style.display = '');
            return;
        }

        // Get the active filter string (e.g. "HAZELINE(3)" -> "HAZELINE")
        const rawText = activeCbs[0].parentElement.textContent.trim().toUpperCase();
        // Remove the count e.g. "(3)"
        const filterStr = rawText.replace(/\(\d+\)$/, '').trim();

        products.forEach(p => {
            const brandEl = p.querySelector('div[style*="font-weight: 800; font-size: 13px;"]');
            const nameEl = p.querySelector('div[style*="font-size: 12px; color: #333; line-height: 1.4;"]');
            
            let brand = brandEl ? brandEl.textContent.trim().toUpperCase() : '';
            let name = nameEl ? nameEl.textContent.trim().toUpperCase() : '';
            
            // For general category clicks (like "Thực phẩm khác"), we'll do a simple includes check
            // on the name or brand.
            if (brand.includes(filterStr) || name.includes(filterStr)) {
                p.style.display = '';
            } else {
                // Heuristics for Types since they don't explicitly exist on the card
                if (filterStr === "BÁNH KẸO" && (name.includes("BÁNH") || name.includes("KẸO") || name.includes("SNACK"))) {
                    p.style.display = '';
                } else if (filterStr === "SNACK" && name.includes("SNACK")) {
                    p.style.display = '';
                } else if (filterStr === "SỮA UỐNG & SỮA RỬA MẶT" && name.includes("SỮA")) {
                    p.style.display = '';
                } else if (filterStr === "MÌ & BÚN PHỞ" && (name.includes("MÌ") || name.includes("MỲ") || name.includes("PHỞ"))) {
                    p.style.display = '';
                } else if (filterStr === "HẠT CÁC LOẠI" && name.includes("HẠT")) {
                    p.style.display = '';
                } else if (filterStr === "CHĂM SÓC CƠ THỂ" && (name.includes("TẮM") || name.includes("GỘI"))) {
                    p.style.display = ''; 
                } else if (filterStr === "THỰC PHẨM KHÁC" && !["BÁNH","KẸO","SNACK","SỮA","MÌ","MỲ","PHỞ","HẠT","TẮM","GỘI"].some(k => name.includes(k))) {
                    p.style.display = '';
                } else {
                    p.style.display = 'none';
                }
            }
        });
    };
</script>
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
    html = f.read()

# Add scrollbars to .filter-check-list
# The user's screenshot showed a custom scrollbar for long lists.
# We will inject inline style into 'filter-check-list' so it mimics the scrollbar
html = html.replace('<div class="filter-check-list">', '<div class="filter-check-list" style="max-height: 260px; overflow-y: auto; padding-right: 5px;">')

# Inject script logic
if 'window.filterProducts =' not in html:
    html = html.replace('</body>', logic_script + '\n</body>')

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
    f.write(html)
    
print("Updated filter logic and layout scrollbars.")
