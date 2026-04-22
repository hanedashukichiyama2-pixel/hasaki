import codecs
import re

new_script = """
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

        const rawText = activeCbs[0].parentElement.textContent.trim().toUpperCase();
        const filterStr = rawText.replace(/\\(\\d+\\)$/, '').trim();

        products.forEach(p => {
            const brandEl = p.querySelector('div[style*="font-weight: 800; font-size: 13px;"]');
            const nameEl = p.querySelector('div[style*="font-size: 12px; color: #333; line-height: 1.4;"]');
            
            let brand = brandEl ? brandEl.textContent.trim().toUpperCase() : '';
            let name = nameEl ? nameEl.textContent.trim().toUpperCase() : '';
            
            if (brand.includes(filterStr) || name.includes(filterStr)) {
                p.style.display = '';
                return;
            }
            
            let show = false;
            if (filterStr === "BÁNH KẸO" && (name.includes("BÁNH") || name.includes("KẸO") || name.includes("SNACK"))) {
                show = true;
            } else if (filterStr === "SNACK" && name.includes("SNACK")) {
                show = true;
            } else if (filterStr === "SỮA UỐNG & SỮA RỬA MẶT" && name.includes("SỮA")) {
                show = true;
            } else if (filterStr === "MÌ & BÚN PHỞ" && (name.includes("MÌ") || name.includes("MỲ") || name.includes("PHỞ"))) {
                show = true;
            } else if (filterStr === "HẠT CÁC LOẠI" && name.includes("HẠT")) {
                show = true;
            } else if (filterStr === "CHĂM SÓC CƠ THỂ" && (name.includes("TẮM") || name.includes("GỘI"))) {
                show = true; 
            } else if (filterStr === "THỰC PHẨM KHÁC" && !["BÁNH","KẸO","SNACK","SỮA","MÌ","MỲ","PHỞ","HẠT","TẮM","GỘI"].some(k => name.includes(k))) {
                show = true;
            } else if (filterStr === "GIA VỊ" && (name.includes("HẠT NÊM") || name.includes("MẮM") || name.includes("XỐT") || name.includes("TƯƠNG") || name.includes("MUỐI"))) {
                show = true;
            } else if (filterStr === "LÀM SẠCH" && (name.includes("RỬA MẶT") || name.includes("TẮM") || name.includes("GỘI") || name.includes("GIẶT") || name.includes("RỬA CHÉN") || name.includes("TẨY TRANG"))) {
                show = true;
            } else if (filterStr === "ĂN VẶT" && (name.includes("SNACK") || name.includes("CHÂN") || name.includes("KẸO") || name.includes("TRÁI CÂY") || name.includes("KHÔ") || name.includes("HẠT"))) {
                show = true;
            } else if (filterStr === "DINH DƯỠNG" && (name.includes("SỮA") || name.includes("YẾN") || name.includes("CÀ PHÊ") || name.includes("NƯỚC"))) {
                show = true;
            }

            p.style.display = show ? '' : 'none';
        });
    };
</script>
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
    html = f.read()

# Replace the existing script with the updated one
start_marker = '<script>\n    // Define global filter map specifically for ban-chay.html'

if start_marker in html:
    # Find start and end
    start_idx = html.find(start_marker)
    end_idx = html.find('</script>', start_idx) + 9
    html = html[:start_idx] + new_script + html[end_idx:]
else:
    html = html.replace('</body>', new_script + '\n</body>')

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
    f.write(html)
    
print("Updated JS logic in ban-chay.html")
