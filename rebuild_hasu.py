# rebuild_hasu.py — Master script to regenerate all HASU category pages
# Reads DanhSachSanPham_hoang.xlsx and generates 9 category pages + hang-moi-ve.html
# Preserves 100% of the UI layout from the existing template

import codecs, re, os, math, urllib.parse
import pandas as pd
from collections import Counter

EXCEL_FILE = r'c:\xampp\htdocs\hasaki\DanhSachSanPham_hoang.xlsx'
TEMPLATE_FILE = r'c:\xampp\htdocs\hasaki\hang-moi-ve.html'
BASE_DIR = r'c:\xampp\htdocs\hasaki'

# ═══════════════════════════════════════════
# 1. LOAD DATA
# ═══════════════════════════════════════════
print("Loading Excel data...")
df = pd.read_excel(EXCEL_FILE)
df = df.dropna(subset=['Tên hàng'])
print(f"  Loaded {len(df)} products")

# Parse Level-1 category from 'Nhóm hàng(3 Cấp)'
def get_level1(nhom):
    if pd.isna(nhom): return 'Khác'
    return str(nhom).split('>>')[0].strip()

def get_level2(nhom):
    if pd.isna(nhom): return ''
    parts = str(nhom).split('>>')
    return parts[1].strip() if len(parts) >= 2 else ''

df['Level1'] = df['Nhóm hàng(3 Cấp)'].apply(get_level1)
df['Level2'] = df['Nhóm hàng(3 Cấp)'].apply(get_level2)

# ═══════════════════════════════════════════
# 2. CATEGORY DEFINITIONS
# ═══════════════════════════════════════════
CATEGORIES = {
    'banh-keo-snack.html': {
        'name': 'Bánh, Kẹo & Snack',
        'level1': 'Bánh, kẹo, snack',
        'icon': 'fa-cookie-bite',
        'color': '#e67e22'
    },
    'do-uong-giai-khat.html': {
        'name': 'Đồ Uống & Giải Khát',
        'level1': 'Đồ uống',
        'icon': 'fa-glass-water',
        'color': '#3498db'
    },
    'gia-vi-do-kho.html': {
        'name': 'Dầu Ăn, Nước Chấm & Gia Vị',
        'level1': 'Dầu ăn, nước chấm, gia vị',
        'icon': 'fa-pepper-hot',
        'color': '#e74c3c'
    },
    'cham-soc-gia-dinh.html': {
        'name': 'Chăm Sóc Nhà Cửa',
        'level1': 'Chăm sóc nhà cửa',
        'icon': 'fa-house-chimney',
        'color': '#27ae60'
    },
    'cham-soc-ca-nhan.html': {
        'name': 'Chăm Sóc Cá Nhân',
        'level1': 'Chăm sóc cá nhân',
        'icon': 'fa-pump-soap',
        'color': '#9b59b6'
    },
    'gao-bot-thuc-pham.html': {
        'name': 'Gạo, Bột & Thực Phẩm Khô',
        'level1': 'Gạo, bột và thực phẩm khô',
        'icon': 'fa-wheat-awn',
        'color': '#f39c12'
    },
    'sua-san-pham-tu-sua.html': {
        'name': 'Sữa & Sản Phẩm Từ Sữa',
        'level1': 'Sữa, sản phẩm từ sữa',
        'icon': 'fa-cow',
        'color': '#1abc9c'
    },
    'thuc-pham-dong-mat.html': {
        'name': 'Thực Phẩm Đông Mát',
        'level1': 'Thực phẩm đông mát',
        'icon': 'fa-snowflake',
        'color': '#2980b9'
    },
    'nha-cua-doi-song.html': {
        'name': 'Nhà Cửa & Đời Sống',
        'level1': 'Nhà cửa và đời sống',
        'icon': 'fa-couch',
        'color': '#8e44ad'
    },
}

# ═══════════════════════════════════════════
# 3. HELPER FUNCTIONS
# ═══════════════════════════════════════════
def format_price(price):
    if pd.isna(price) or price == 0:
        return "Liên hệ"
    val = int(price)
    return "{:,.0f}".format(val).replace(',', '.')

def make_product_card(row):
    name = str(row.get('Tên hàng', 'Sản phẩm'))
    price_current = row.get('Giá bán', 0)
    if pd.isna(price_current): price_current = 0
    
    # Image
    img_val = str(row.get('Hình ảnh (url1,url2...)', ''))
    if img_val and img_val != 'nan' and img_val.startswith('http'):
        img = img_val.split(',')[0].strip()
    else:
        safe_text = urllib.parse.quote(name[:20])
        img = f"https://placehold.co/220x220/f0f4f8/2d3436?text={safe_text}"
    
    # Price display
    price_old = int(price_current * 1.12) if price_current > 0 else 0
    discount_pct = 10 if price_current > 0 else 0
    
    # Brand from Level2 or first word
    l2 = row.get('Level2', '')
    brand = l2 if l2 else name.split()[0] if name.split() else 'HASU'
    
    # Stock
    stock = row.get('Tồn kho', 0)
    if pd.isna(stock): stock = 0
    stock = int(stock)
    stock_pct = min(95, max(5, int(stock / max(stock, 1) * 100)))
    
    card = f'''                        <a href="san-pham.html" data-category="{row.get('Level2','')}" data-brand="{brand}"
                            style="display:block;text-decoration:none;background:white;border:1px solid #eee;border-radius:10px;overflow:hidden;transition:box-shadow .2s;"
                            onmouseover="this.style.boxShadow='0 4px 16px rgba(0,0,0,0.12)'"
                            onmouseout="this.style.boxShadow='none'">
                            <div style="position:relative;">
                                <img src="{img}" alt="{name}"
                                    loading="lazy" style="width:100%;height:200px;object-fit:cover;display:block;"
                                    onerror="this.style.background='#f5f5f5';this.src=''">'''
    
    if discount_pct > 0:
        card += f'''
                                <div
                                    style="position:absolute;top:8px;left:8px;background:#e74c3c;color:white;font-size:11px;font-weight:800;padding:3px 8px;border-radius:4px;">
                                    -{discount_pct} %</div>'''
    
    card += f'''
                                <div
                                    style="position:absolute;top:8px;right:8px;background:white;border-radius:50%;width:28px;height:28px;display:flex;align-items:center;justify-content:center;box-shadow:0 1px 4px rgba(0,0,0,0.15);">
                                    <i class="fas fa-check" style="font-size:10px;color:#326e51;"></i>
                                </div>
                            </div>
                            <div style="padding:10px 12px 12px;">'''
    
    if price_current > 0:
        card += f'''
                                <div style="font-size:15px;font-weight:800;color:#e74c3c;">{format_price(price_current)} <u>đ</u> <span
                                        style="font-size:12px;font-weight:400;color:#aaa;text-decoration:line-through;">{format_price(price_old)}
                                        đ</span></div>'''
    else:
        card += f'''
                                <div style="font-size:15px;font-weight:800;color:#e74c3c;">Liên hệ</div>'''
    
    card += f'''
                                <div style="font-size:12px;font-weight:700;color:#326e51;margin-top:3px;">{brand[:20]}</div>
                                <div
                                    style="font-size:13px;color:#333;margin-top:3px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">
                                    {name}</div>
                                <div style="margin-top:6px;">
                                    <div style="background:#eee;border-radius:3px;height:4px;overflow:hidden;">
                                        <div style="background:#e74c3c;width:{stock_pct}%;height:100%;border-radius:3px;"></div>
                                    </div>
                                    <div style="font-size:11px;color:#999;margin-top:2px;">Còn {stock} sản phẩm</div>
                                </div>
                            </div>
                        </a>
'''
    return card

def make_sidebar_html(cat_key, cat_data, cat_df):
    """Generate sidebar HTML for a category page"""
    cat_name = cat_data['name']
    total = len(cat_df)
    
    # === DANH MỤC section ===
    sidebar = '''                <aside class="cat-sidebar">
                    <div class="filter-group">
                        <div class="filter-group-title">DANH MỤC <i class="fas fa-chevron-up"></i></div>
                        <ul class="filter-list">
'''
    for fpath, data in CATEGORIES.items():
        is_active = (fpath == cat_key)
        active_cls = ' class="active"' if is_active else ''
        count = len(df[df['Level1'] == data['level1']])
        sidebar += f'                            <li><a href="{fpath}"{active_cls}>{data["name"]}({count})</a></li>\n'
    
    sidebar += '''                        </ul>
                    </div>
'''
    
    # === THƯƠNG HIỆU section ===
    # Extract Level2 subcategories as "brands" for this category
    l2_counts = cat_df['Level2'].value_counts()
    top_brands = [(k, v) for k, v in l2_counts.items() if k and len(str(k)) > 1][:40]
    
    sidebar += '''                    <div class="filter-group">
                        <div class="filter-group-title">PHÂN LOẠI <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-search-input">
                            <input id="brand-search-input" oninput="filterBrandList(this.value)"
                                placeholder="Tìm phân loại" type="text" />
                            <i class="fas fa-search"></i>
                        </div>
                        <div class="filter-check-list" id="brand-check-list">
'''
    for i, (brand, count) in enumerate(top_brands):
        hidden = ' class="hidden-brand" style="display:none;"' if i >= 6 else ''
        sidebar += f'                            <label{hidden}><input type="checkbox" value="{brand}"> {brand}({count})</label>\n'
    
    sidebar += '''                        </div>
                        <div class="filter-show-more">Xem thêm <i class="fas fa-angle-down"></i></div>
                    </div>
'''
    
    # === MỨC GIÁ section ===
    sidebar += '''                    <div class="filter-group">
                        <div class="filter-group-title">MỨC GIÁ <i class="fas fa-chevron-up"></i></div>
                        <div class="price-inputs">
                            <input id="price-from" oninput="applyPriceFilter()" placeholder="Từ đ" type="text" />
                            <span>—</span>
                            <input id="price-to" oninput="applyPriceFilter()" placeholder="Đến đ" type="text" />
                        </div>
                        <ul class="price-options">
                            <li><a href="javascript:void(0)" onclick="quickPrice(0,50000)">Dưới 50.000đ</a></li>
                            <li><a href="javascript:void(0)" onclick="quickPrice(50000,200000)">50.000đ - 200.000đ</a></li>
                            <li><a href="javascript:void(0)" onclick="quickPrice(200000,500000)">200.000đ - 500.000đ</a></li>
                            <li><a href="javascript:void(0)" onclick="quickPrice(500000,99999999)">Trên 500.000đ</a></li>
                        </ul>
                    </div>
                </aside>
'''
    return sidebar

def make_mega_menu_html():
    """Generate the updated mega-menu HTML for HASU categories"""
    menu = '''                            <div class="mega-sidebar">
'''
    menu_ids = {
        'banh-keo-snack.html': 'banhkeo',
        'do-uong-giai-khat.html': 'douong',
        'gia-vi-do-kho.html': 'giavi',
        'cham-soc-gia-dinh.html': 'nhacua',
        'cham-soc-ca-nhan.html': 'canhan',
        'gao-bot-thuc-pham.html': 'gaothucpham',
        'sua-san-pham-tu-sua.html': 'sua',
        'thuc-pham-dong-mat.html': 'dongmat',
        'nha-cua-doi-song.html': 'doisong',
    }
    
    first = True
    for fpath, data in CATEGORIES.items():
        mid = menu_ids.get(fpath, 'other')
        menu += f'''                                <div class="mega-sidebar-item" onclick="window.location.href='{fpath}'"
                                    onmouseenter="showMegaSubmenu('{mid}')" style="cursor:pointer;">{data['name']}
                                    <i class="fas fa-chevron-right"></i></div>
'''
    menu += '''                            </div>
'''
    
    # Submenus with Level2 items
    for fpath, data in CATEGORIES.items():
        mid = menu_ids.get(fpath, 'other')
        active = ' active' if fpath == 'banh-keo-snack.html' else ''
        cat_df = df[df['Level1'] == data['level1']]
        l2_vals = cat_df['Level2'].dropna().unique()[:8]
        
        menu += f'                            <div class="mega-submenu{active}" id="mega-{mid}">\n'
        menu += '                                <div class="mega-col">\n'
        menu += f'                                    <div class="mega-col-title">{data["name"]}</div>\n'
        for l2 in l2_vals[:4]:
            menu += f'                                    <a href="{fpath}">{l2}</a>\n'
        menu += '                                </div>\n'
        if len(l2_vals) > 4:
            menu += '                                <div class="mega-col">\n'
            menu += f'                                    <div class="mega-col-title">Thêm</div>\n'
            for l2 in l2_vals[4:8]:
                menu += f'                                    <a href="{fpath}">{l2}</a>\n'
            menu += '                                </div>\n'
        menu += '                            </div>\n'
    
    return menu

def make_filter_js():
    """Generate the unified filter JS for all category pages"""
    return '''
<!-- CUSTOM FILTER LOGIC -->
<script id="filter-logic">
document.addEventListener('DOMContentLoaded', function() {
    const checkboxes = document.querySelectorAll('.cat-sidebar input[type="checkbox"]');
    const sortBtns = document.querySelectorAll('.sort-btn, button[onclick*="setHMVSort"]');
    
    let productsGrid = document.querySelector('div[style*="grid-template-columns:repeat"]');
    const allGrids = document.querySelectorAll('div[style*="grid-template-columns:repeat(4"]');
    if (allGrids.length > 0) productsGrid = allGrids[allGrids.length - 1];

    let currentMinPrice = 0;
    let currentMaxPrice = Infinity;
    let currentSort = '';

    function getProducts() {
        return Array.from(document.querySelectorAll('div[style*="grid-template-columns:repeat(4"] > a[href="san-pham.html"]'));
    }

    function parsePrice(text) {
        const match = text.match(/[\\d\\.]+/);
        if (!match) return 0;
        return parseInt(match[0].replace(/\\./g, ''));
    }

    window.filterBrandList = function(query) {
        const list = document.getElementById('brand-check-list');
        if (!list) return;
        const labels = list.querySelectorAll('label');
        labels.forEach(label => {
            const text = label.textContent.toLowerCase();
            label.style.display = text.includes(query.toLowerCase()) ? '' : 'none';
        });
    };

    window.applyPriceFilter = function() {
        const fromEl = document.getElementById('price-from');
        const toEl = document.getElementById('price-to');
        currentMinPrice = fromEl && fromEl.value ? parseInt(fromEl.value.replace(/\\D/g,'')) : 0;
        currentMaxPrice = toEl && toEl.value ? parseInt(toEl.value.replace(/\\D/g,'')) : Infinity;
        runFilters();
    };

    window.quickPrice = function(min, max) {
        currentMinPrice = min;
        currentMaxPrice = max;
        const fromEl = document.getElementById('price-from');
        const toEl = document.getElementById('price-to');
        if (fromEl) fromEl.value = min > 0 ? min.toLocaleString('vi-VN') : '';
        if (toEl) toEl.value = max < 99999999 ? max.toLocaleString('vi-VN') : '';
        runFilters();
    };

    function runFilters() {
        const products = getProducts();
        const activeBrands = Array.from(checkboxes).filter(cb => cb.checked).map(cb => {
            return cb.value.toLowerCase();
        });
        
        let visibleProducts = [];
        products.forEach(p => {
            const text = p.textContent.trim().toLowerCase();
            const brand = (p.getAttribute('data-brand') || '').toLowerCase();
            const cat = (p.getAttribute('data-category') || '').toLowerCase();
            const priceEl = p.querySelector('div[style*="color:#e74c3c"]');
            const priceText = priceEl ? priceEl.textContent : '';
            const price = parsePrice(priceText);
            
            let show = true;
            if (activeBrands.length > 0) {
                const matchesBrand = activeBrands.some(b => cat.includes(b) || brand.includes(b) || text.includes(b));
                if (!matchesBrand) show = false;
            }
            if (show && price > 0) {
                if (price < currentMinPrice || price > currentMaxPrice) show = false;
            }
            p.style.display = show ? '' : 'none';
            if (show) visibleProducts.push({ el: p, price: price });
        });

        if (currentSort && productsGrid) {
            if (currentSort === 'asc') visibleProducts.sort((a, b) => a.price - b.price);
            else if (currentSort === 'desc') visibleProducts.sort((a, b) => b.price - a.price);
            visibleProducts.forEach(vp => productsGrid.appendChild(vp.el));
        }
        
        // Update count
        const countEl = document.querySelector('span[style*="color:#888"]');
        if (countEl) countEl.textContent = '(' + visibleProducts.length + ' sản phẩm)';
    }

    window.setHMVSort = function(btn, type) {
        document.querySelectorAll('button[onclick*="setHMVSort"]').forEach(b => {
            b.style.color = '#555';
            b.style.borderBottom = 'none';
            b.style.fontWeight = 'normal';
        });
        btn.style.color = '#e74c3c';
        btn.style.borderBottom = '2px solid #e74c3c';
        btn.style.fontWeight = '600';
        if (type === 'thap') currentSort = 'asc';
        else if (type === 'cao') currentSort = 'desc';
        else currentSort = '';
        runFilters();
    };

    checkboxes.forEach(cb => {
        cb.addEventListener('change', function() {
            runFilters();
        });
    });
});
});
</script>
'''

# ═══════════════════════════════════════════
# 4. READ TEMPLATE
# ═══════════════════════════════════════════
print("Reading template...")
with codecs.open(TEMPLATE_FILE, 'r', 'utf-8-sig') as f:
    template = f.read()

# Extract sections by markers
# HEAD: everything from start to <main>
head_match = re.search(r'^(.*?<main[^>]*>)', template, re.DOTALL)
head_section = head_match.group(1) if head_match else ''

# Load index.html to get the complete, full footer (including SEO and Copyright sections)
with codecs.open(os.path.join(BASE_DIR, 'index.html'), 'r', 'utf-8-sig') as f:
    index_template = f.read()

# FOOTER: everything from <footer to end, taken from index.html
footer_match = re.search(r'(<footer.*$)', index_template, re.DOTALL)
footer_section = footer_match.group(1) if footer_match else ''

# Clean old filter JS from footer
footer_section = re.sub(r'<!-- CUSTOM FILTER LOGIC -->.*?</script>\s*<script>.*?</script>', '', footer_section, flags=re.DOTALL)

# ═══════════════════════════════════════════
# 5. UPDATE HEADER (mega-menu)
# ═══════════════════════════════════════════
print("Updating mega-menu in header...")
new_mega = make_mega_menu_html()
head_section = re.sub(
    r'<div class="mega-sidebar">.*?</div>\s*</div>\s*</li>',
    new_mega + '                        </div>\n                    </li>',
    head_section, flags=re.DOTALL
)

# ═══════════════════════════════════════════
# 6. GENERATE EACH CATEGORY PAGE
# ═══════════════════════════════════════════
for cat_file, cat_data in CATEGORIES.items():
    print(f"\nGenerating {cat_file}...")
    cat_df = df[df['Level1'] == cat_data['level1']].copy()
    total = len(cat_df)
    print(f"  Found {total} products for '{cat_data['level1']}'")
    
    # Take top 40 products (sorted by price desc for variety)
    display_df = cat_df.sort_values('Giá bán', ascending=False).head(40)
    
    # Build page-specific head (update title)
    page_head = head_section
    page_head = re.sub(r'<title>.*?</title>', f'<title>{cat_data["name"]} | HASU Store</title>', page_head)
    
    # Build sidebar
    sidebar_html = make_sidebar_html(cat_file, cat_data, cat_df)
    
    # Build product cards
    cards_html = ''
    for _, row in display_df.iterrows():
        cards_html += make_product_card(row)
    
    # Build the main content area
    main_content = f'''
        <div class="container" style="padding:16px 0 50px;">
            <!-- BREADCRUMB -->
            <div style="font-size:13px;color:#888;margin-bottom:16px;">
                <a href="index.html" style="color:#888;">Trang chủ</a>
                <i class="fas fa-chevron-right" style="font-size:9px;margin:0 6px;"></i>
                <span style="color:#333;">{cat_data['name']}</span>
            </div>
            <div style="display:grid;grid-template-columns:240px 1fr;gap:20px;align-items:start;">
                <!-- ═══ SIDEBAR ═══ -->
{sidebar_html}
                <!-- ═══ MAIN PRODUCT AREA ═══ -->
                <div>
                    <!-- Title + count -->
                    <div style="display:flex;align-items:baseline;gap:12px;margin-bottom:12px;">
                        <h1 style="font-size:20px;font-weight:800;color:#333;">{cat_data['name']}</h1>
                        <span style="font-size:13px;color:#888;">({total} sản phẩm)</span>
                    </div>
                    <!-- Sort bar -->
                    <div
                        style="background:white;border-radius:8px;padding:10px 16px;display:flex;align-items:center;gap:4px;margin-bottom:16px;flex-wrap:wrap;">
                        <button onclick="setHMVSort(this,'moi')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;font-weight:600;color:#e74c3c;border-bottom:2px solid #e74c3c;cursor:pointer;">Mới
                            nhất</button>
                        <button onclick="setHMVSort(this,'ban')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Bán
                            chạy</button>
                        <button onclick="setHMVSort(this,'thap')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Giá
                            thấp đến cao</button>
                        <button onclick="setHMVSort(this,'cao')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Giá
                            cao đến thấp</button>
                    </div>
                    <!-- Product Grid -->
                    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;">
{cards_html}
                    </div>
                    <!-- Pagination -->
                    <div style="display:flex;justify-content:center;gap:6px;margin-top:28px;">
                        <button style="width:36px;height:36px;border:1px solid #326e51;background:#326e51;color:white;border-radius:6px;font-size:13px;cursor:pointer;">1</button>
                        <button style="width:36px;height:36px;border:1px solid #ddd;background:white;color:#555;border-radius:6px;font-size:13px;cursor:pointer;">2</button>
                        <button style="width:36px;height:36px;border:1px solid #ddd;background:white;color:#555;border-radius:6px;font-size:13px;cursor:pointer;">3</button>
                        <button style="padding:0 12px;height:36px;border:1px solid #ddd;background:white;color:#555;border-radius:6px;font-size:13px;cursor:pointer;">›</button>
                    </div>
                </div>
            </div>
        </div>
'''
    
    # Assemble full page
    filter_js = make_filter_js()
    
    # Remove old login/register modals from footer, we'll re-add clean ones
    clean_footer = footer_section
    clean_footer = clean_footer.replace('</body>', filter_js + '\n</body>')
    
    full_html = page_head + '\n' + main_content + '\n\n' + clean_footer
    
    # Write file
    filepath = os.path.join(BASE_DIR, cat_file)
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(full_html)
    print(f"  Written {cat_file} ({len(display_df)} products displayed)")

# ═══════════════════════════════════════════
# 7. REGENERATE hang-moi-ve.html (ALL PRODUCTS)
# ═══════════════════════════════════════════
print("\nRegenerating hang-moi-ve.html...")
# Use latest 40 products across all categories
hmv_df = df.sort_values('Thời gian tạo', ascending=False).head(40) if 'Thời gian tạo' in df.columns else df.tail(40)

hmv_sidebar = make_sidebar_html('hang-moi-ve.html', {'name': 'Hàng Mới Về', 'level1': '__all__'}, df)
# For hang-moi-ve, sidebar shows ALL categories
hmv_sidebar_fixed = hmv_sidebar  # Already includes all categories

hmv_cards = ''
for _, row in hmv_df.iterrows():
    hmv_cards += make_product_card(row)

hmv_main = f'''
        <div class="container" style="padding:16px 0 50px;">
            <div style="font-size:13px;color:#888;margin-bottom:16px;">
                <a href="index.html" style="color:#888;">Trang chủ</a>
                <i class="fas fa-chevron-right" style="font-size:9px;margin:0 6px;"></i>
                <span style="color:#333;">Hàng Mới Về</span>
            </div>
            <div style="display:grid;grid-template-columns:240px 1fr;gap:20px;align-items:start;">
{hmv_sidebar_fixed}
                <div>
                    <div style="display:flex;align-items:baseline;gap:12px;margin-bottom:12px;">
                        <h1 style="font-size:20px;font-weight:800;color:#333;">Hàng Mới Về</h1>
                        <span style="font-size:13px;color:#888;">({len(df)} sản phẩm)</span>
                    </div>
                    <div
                        style="background:white;border-radius:8px;padding:10px 16px;display:flex;align-items:center;gap:4px;margin-bottom:16px;flex-wrap:wrap;">
                        <button onclick="setHMVSort(this,'moi')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;font-weight:600;color:#e74c3c;border-bottom:2px solid #e74c3c;cursor:pointer;">Mới nhất</button>
                        <button onclick="setHMVSort(this,'ban')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Bán chạy</button>
                        <button onclick="setHMVSort(this,'thap')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Giá thấp đến cao</button>
                        <button onclick="setHMVSort(this,'cao')"
                            style="padding:7px 16px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Giá cao đến thấp</button>
                    </div>
                    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;">
{hmv_cards}
                    </div>
                    <div style="display:flex;justify-content:center;gap:6px;margin-top:28px;">
                        <button style="width:36px;height:36px;border:1px solid #326e51;background:#326e51;color:white;border-radius:6px;font-size:13px;cursor:pointer;">1</button>
                        <button style="width:36px;height:36px;border:1px solid #ddd;background:white;color:#555;border-radius:6px;font-size:13px;cursor:pointer;">2</button>
                        <button style="width:36px;height:36px;border:1px solid #ddd;background:white;color:#555;border-radius:6px;font-size:13px;cursor:pointer;">3</button>
                        <button style="padding:0 12px;height:36px;border:1px solid #ddd;background:white;color:#555;border-radius:6px;font-size:13px;cursor:pointer;">›</button>
                    </div>
                </div>
            </div>
        </div>
'''

filter_js = make_filter_js()
clean_footer = footer_section
hmv_page_head = head_section
hmv_page_head = re.sub(r'<title>.*?</title>', '<title>Hàng Mới Về | HASU Store</title>', hmv_page_head)

clean_footer = clean_footer.replace('</body>', filter_js + '\n</body>')
hmv_full = hmv_page_head + '\n' + hmv_main + '\n\n' + clean_footer

with codecs.open(os.path.join(BASE_DIR, 'hang-moi-ve.html'), 'w', 'utf-8') as f:
    f.write(hmv_full)
print(f"  Written hang-moi-ve.html ({len(hmv_df)} products)")

print("\n═══ ALL CATEGORY PAGES GENERATED SUCCESSFULLY ═══")
