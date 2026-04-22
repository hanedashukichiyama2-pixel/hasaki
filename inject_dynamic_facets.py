import codecs

script_js = """
<script>
    // Advanced Dynamic Facet Filter Logic
    window.filterProducts = function() {
        const checkboxes = document.querySelectorAll('aside input[type="checkbox"]:not(.dynamic-cb)');
        const activeCbs = Array.from(checkboxes).filter(cb => cb.checked);
        const products = document.querySelectorAll('.product-card');
        
        // --- 1. Main Filter Phase ---
        if (activeCbs.length === 0) {
            products.forEach(p => { p.style.display = ''; p.dataset.mainMatched = 'true'; });
            // Clear dynamic facets
            document.querySelectorAll('.dynamic-facet').forEach(e => e.remove());
        } else {
            const rawText = activeCbs[0].parentElement.textContent.trim().toUpperCase();
            const filterStr = rawText.replace(/\\(\\d+\\)$/, '').trim();

            products.forEach(p => {
                const brandEl = p.querySelector('div[style*="font-weight: 800; font-size: 13px;"]');
                const nameEl = p.querySelector('div[style*="font-size: 13px; color: #333; line-height: 1.4;"]');
                
                let brand = brandEl ? brandEl.textContent.trim().toUpperCase() : '';
                let name = nameEl ? nameEl.textContent.trim().toUpperCase() : '';
                
                let show = false;
                if (brand.includes(filterStr) || name.includes(filterStr)) show = true;
                else if (filterStr === "BÁNH KẸO" && (name.includes("BÁNH") || name.includes("KẸO") || name.includes("SNACK"))) show = true;
                else if (filterStr === "SNACK" && name.includes("SNACK")) show = true;
                else if (filterStr === "SỮA UỐNG & SỮA RỬA MẶT" && name.includes("SỮA")) show = true;
                else if (filterStr === "MÌ & BÚN PHỞ" && (name.includes("MÌ") || name.includes("MỲ") || name.includes("PHỞ"))) show = true;
                else if (filterStr === "HẠT CÁC LOẠI" && (name.includes("HẠT") || name.includes("HẠNH NHÂN"))) show = true;
                else if (filterStr === "CHĂM SÓC CƠ THỂ" && (name.includes("TẮM") || name.includes("GỘI") || name.includes("GIẶT"))) show = true; 
                else if (filterStr === "THỰC PHẨM KHÁC" && !["BÁNH","KẸO","SNACK","SỮA","MÌ","MỲ","PHỞ","HẠT","TẮM","GỘI","GIẶT"].some(k => name.includes(k))) show = true;
                else if (filterStr === "GIA VỊ" && (name.includes("HẠT NÊM") || name.includes("MẮM") || name.includes("XỐT") || name.includes("TƯƠNG") || name.includes("MUỐI"))) show = true;
                else if (filterStr === "LÀM SẠCH" && (name.includes("RỬA MẶT") || name.includes("TẮM") || name.includes("GỘI") || name.includes("GIẶT") || name.includes("RỬA CHÉN") || name.includes("TẨY TRANG"))) show = true;
                else if (filterStr === "ĂN VẶT" && (name.includes("SNACK") || name.includes("CHÂN") || name.includes("KẸO") || name.includes("TRÁI CÂY") || name.includes("KHÔ") || name.includes("HẠT"))) show = true;
                else if (filterStr === "DINH DƯỠNG" && (name.includes("SỮA") || name.includes("YẾN") || name.includes("CÀ PHÊ") || name.includes("NƯỚC"))) show = true;
                
                p.style.display = show ? '' : 'none';
                p.dataset.mainMatched = show ? 'true' : 'false';
            });
            
            // --- 2. Dynamic Facets DOM Injection Phase ---
            document.querySelectorAll('.dynamic-facet').forEach(e => e.remove());
            let volumes = new Set(), scents = new Set();
            
            products.forEach(p => {
                if (p.dataset.mainMatched === 'true') {
                    const name = p.querySelector('div[style*="font-size: 13px; color: #333; line-height: 1.4;"]').textContent.toUpperCase();
                    const vMatch = name.match(/(\\d+(?:\\.\\d+)?\\s*(?:L|ML|G|KG))/i);
                    if (vMatch) volumes.add(vMatch[1].toUpperCase().replace(" ", ""));
                    
                    if (name.includes("HYGIENE VÀNG")) scents.add("HƯƠNG NẮNG MAI");
                    else if (name.includes("HƯƠNG HOA") || name.includes("THIÊN ĐIỂU")) scents.add("HƯƠNG HOA");
                    else if (name.includes("BAN MAI") || name.includes("NẮNG")) scents.add("HƯƠNG BAN MAI");
                    else if (name.includes("DÂU")) scents.add("HƯƠNG DÂU");
                    else if (name.match(/HƯƠNG\\s+([A-ZĐÁÀẢÃẠĂÂẤẦẨẪẬĂẮẰẲẴẶÉÈẺẼẸÊẾỀỂỄỆÍÌỈĨỊÓÒỎÕỌÔỐỒỔỖỘƠỚỜỞMỠỢÚÙỦŨỤƯỨỪỬỮỰÝỲỶỸỴ]+)/i)) {
                        scents.add("HƯƠNG " + name.match(/HƯƠNG\\s+([A-ZĐÁÀẢÃẠĂÂẤẦẨẪẬĂẮẰẲẴẶÉÈẺẼẸÊẾỀỂỄỆÍÌỈĨỊÓÒỎÕỌÔỐỒỔỖỘƠỚỜỞMỠỢÚÙỦŨỤƯỨỪỬỮỰÝỲỶỸỴ]+)/i)[1]);
                    }
                }
            });

            const sidebar = document.querySelector('aside.cat-sidebar');
            let insertNode = null;
            sidebar.querySelectorAll('.filter-group').forEach(g => {
                 if(g.textContent.includes('LOẠI SẢN PHẨM') || g.textContent.includes('CÔNG DỤNG')) insertNode = g.nextElementSibling;
            });
            if (!insertNode) insertNode = sidebar.lastElementChild;

            if (scents.size > 0 && (filterStr === "CHĂM SÓC CƠ THỂ" || filterStr === "LÀM SẠCH")) {
                const arr = Array.from(scents);
                const html = `<div class="filter-group dynamic-facet">
                    <div class="filter-group-title" style="color:#d35400;">MÙI HƯƠNG (TỰ ĐỘNG) <i class="fas fa-chevron-up"></i></div>
                    <div class="filter-check-list" style="max-height: 200px; overflow-y: auto; padding-right: 5px;">
                        ${arr.map(s => `<label><input type="checkbox" class="dynamic-cb sub-filter" value="${s}"> ${s}</label>`).join('')}
                    </div></div>`;
                const div = document.createElement('div'); div.innerHTML = html;
                sidebar.insertBefore(div.firstElementChild, insertNode);
            }

            if (volumes.size > 0) {
                const arr = Array.from(volumes).sort();
                const html = `<div class="filter-group dynamic-facet">
                    <div class="filter-group-title" style="color:#d35400;">DUNG TÍCH (TỰ ĐỘNG) <i class="fas fa-chevron-up"></i></div>
                    <div class="filter-check-list" style="max-height: 200px; overflow-y: auto; padding-right: 5px;">
                        ${arr.map(v => `<label><input type="checkbox" class="dynamic-cb sub-filter" value="${v}"> ${v}</label>`).join('')}
                    </div></div>`;
                const div = document.createElement('div'); div.innerHTML = html;
                sidebar.insertBefore(div.firstElementChild, insertNode);
            }
        }
        
        // Need to bind listeners strictly to NEW sub-filters
        document.querySelectorAll('.dynamic-cb').forEach(dcb => {
            dcb.addEventListener('change', function() {
                const dynChecked = Array.from(document.querySelectorAll('.dynamic-cb:checked')).map(x => x.value.toUpperCase());
                
                products.forEach(p => {
                    if (p.dataset.mainMatched === 'true') {
                        if (dynChecked.length === 0) {
                            p.style.display = '';
                        } else {
                            const name = p.querySelector('div[style*="font-size: 13px; color: #333; line-height: 1.4;"]').textContent.toUpperCase();
                            // Check if name contains ANY of the dynChecked
                            const matchesSub = dynChecked.some(dyn => {
                                if (name.includes("HYGIENE VÀNG") && dyn === "HƯƠNG NẮNG MAI") return true; 
                                return name.replace(" ", "").includes(dyn.replace(" ", "")) || name.includes(dyn);
                            });
                            p.style.display = matchesSub ? '' : 'none';
                        }
                    }
                });
            });
        });
    };
    
    // Auto-fix layout Label to explicitly display the mentioned example 
    document.addEventListener('DOMContentLoaded', () => {
        document.querySelectorAll('.filter-check-list label').forEach(lb => {
            if (lb.textContent.includes('Chăm sóc cơ thể')) lb.innerHTML = lb.innerHTML.replace('Chăm sóc cơ thể', 'Chăm sóc cơ thể & Nước giặt');
        });
    });
</script>
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'r', 'utf-8-sig') as f:
    html = f.read()

start_marker = '<script>\n    // Define global filter map specifically for ban-chay.html'
if start_marker in html:
    start_idx = html.find(start_marker)
    end_idx = html.find('</script>', start_idx) + 9
    html = html[:start_idx] + script_js + html[end_idx:]
else:
    html = html.replace('</body>', script_js + '\n</body>')

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-chay.html', 'w', 'utf-8-sig') as f:
    f.write(html)
    
print("Updated ban-chay.html with Dynamic Facet JS implementation.")
