# -*- coding: utf-8 -*-
import re

path = r'c:\xampp\htdocs\hasaki\ban-chay.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Rút gọn block CSS page-specific (xóa toàn bộ .bc-*)
old_css = re.search(
    r'    <style>\n        /\* ---- BÁN CHẠY PAGE ---- \*/.*?</style>',
    content,
    re.DOTALL,
)
MINIMAL_CSS = '''    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', Arial, sans-serif; }
        body { background-color: #f5f5f5; }
        a { text-decoration: none; color: inherit; }
        ul { list-style: none; }
        .container { max-width: 1200px; margin: 0 auto; width: 100%; padding: 0 12px; }
        img { max-width: 100%; display: block; }
    </style>'''
if old_css:
    content = content[:old_css.start()] + MINIMAL_CSS + content[old_css.end():]

PRODUCTS = [
    ('CeraVe', 'Sữa Rửa Mặt CeraVe Foaming Facial Cleanser Cho Da Dầu Mụn 236ml', '360.000', '495.000', '27', '4.9', '8420', '1.4k', '50', 'Bill CeraVe từ 399k...'),
    ('Cocoon', 'Nước Cân Bằng Cocoon Sen Hậu Giang 310ml Giảm Dầu, Se Khít Lỗ Chân Lông', '260.000', '590.000', '56', '4.9', '3240', '980', '29', ''),
    ('La Roche-Posay', 'Kem Chống Nắng La Roche-Posay Anthelios UVMune 400 SPF50+ 50ml', '389.000', '490.000', '21', '4.8', '12450', '892', '45', ''),
    ('Eucerin', 'Serum Eucerin Even Pigment Perfector Diminish Dark Spots 30ml', '499.000', '720.000', '31', '4.7', '2105', '562', '35', 'Tặng: Mặt nạ...'),
    ('Bioderma', 'Nước Tẩy Trang Bioderma Sensibio H2O 500ml', '336.000', '560.000', '40', '4.9', '8900', '2.1k', '60', ''),
    ('Klairs', 'Toner Klairs Supple Preparation Facial Toner 180ml', '340.000', '415.000', '18', '4.7', '7190', '756', '40', ''),
    ('Cosrx', 'Tinh Chất Ốc Sên Cosrx Advanced Snail 96 Mucin 100ml', '290.000', '360.000', '19', '4.8', '9320', '1.8k', '55', ''),
    ('Naris Cosmetics', 'Mặt Nạ Naris Up Collagen Mask Cấp Ẩm 30 miếng', '185.000', '265.000', '30', '4.8', '1240', '420', '28', ''),
    ('L\'Oreal', 'Kem Dưỡng L\'Oreal Revitalift Laser X3 Ngày SPF15 50ml', '279.000', '399.000', '30', '4.6', '5600', '1.2k', '38', ''),
    ('Mediheal', 'Mặt Nạ Mediheal Intensive Hydrating N.M.F Aquaring Ampoule 10 miếng', '165.000', '220.000', '25', '4.8', '3420', '890', '42', ''),
    ('Innisfree', 'Mặt Nạ Đất Sét Innisfree Super Volcanic Pore Clay 100ml', '245.000', '320.000', '23', '4.7', '4560', '670', '33', ''),
    ('Some By Mi', 'Toner Some By Mi AHA BHA PHA 30 Days Miracle 150ml', '235.000', '285.000', '18', '4.6', '6120', '990', '48', ''),
    ('Obagi', 'Serum Vitamin C Obagi Professional-C 15% 30ml', '1.250.000', '1.450.000', '14', '4.9', '890', '156', '22', ''),
    ('Vichy', 'Kem Chống Nắng Vichy Capital Soleil Dry Touch SPF50 50ml', '315.000', '420.000', '25', '4.8', '2340', '445', '36', ''),
    ('Skin1004', 'Toner Skin1004 Centella Ampoule 210ml', '259.000', '329.000', '21', '4.7', '1890', '512', '31', ''),
    ('Laneige', 'Mặt Nạ Ngủ Laneige Water Sleeping Mask 70ml', '420.000', '560.000', '25', '4.8', '6780', '1.5k', '52', ''),
]


def product_card(p):
    brand, name, price, old, disc, rating, reviews, sold_k, prog, promo = p
    safe = brand.replace('+', ' ').replace(' ', '+')[:20]
    img = f"https://placehold.co/220x220/f8faf9/306346?text={safe}"
    promo_html = ''
    if promo:
        promo_html = f'<div style="margin-top:6px;border:1px dashed #f58220;color:#c65d12;font-size:11px;padding:3px 8px;border-radius:4px;line-height:1.3;">{promo}</div>'
    return f'''                    <a href="san-pham.html" style="display:block;text-decoration:none;background:#fff;border:1px solid #eee;border-radius:10px;overflow:hidden;transition:box-shadow .2s;color:inherit;" onmouseover="this.style.boxShadow='0 4px 14px rgba(0,0,0,0.1)'" onmouseout="this.style.boxShadow='none'">
                        <div style="position:relative;background:#fafafa;">
                            <img src="{img}" alt="{name}" style="width:100%;height:200px;object-fit:cover;">
                            <div style="position:absolute;top:8px;right:8px;background:#f58220;color:#fff;font-size:11px;font-weight:800;padding:4px 9px;border-radius:4px;">-{disc}%</div>
                        </div>
                        <div style="padding:10px 12px 14px;">
                            <div style="font-size:16px;font-weight:800;color:#f58220;">{price} <span style="font-weight:600;font-size:13px;text-decoration:underline;text-underline-offset:2px;">đ</span> <span style="font-size:12px;font-weight:400;color:#999;text-decoration:line-through;">{old} đ</span></div>
                            <div style="font-size:12px;font-weight:700;color:#306346;margin-top:6px;">{brand}</div>
                            <div style="font-size:13px;color:#222;margin-top:4px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{name}</div>
                            <div style="display:flex;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap;">
                                <span style="display:inline-flex;align-items:center;gap:4px;background:#fff5f0;color:#f58220;font-size:12px;font-weight:700;padding:2px 8px;border-radius:4px;"><i class="fas fa-star" style="font-size:10px;"></i>{rating}</span>
                                <span style="font-size:12px;color:#888;">({reviews})</span>
                                <span style="font-size:12px;color:#666;"><i class="fas fa-shopping-cart" style="margin-right:4px;color:#888;"></i>{sold_k}</span>
                            </div>
                            <div style="margin-top:8px;">
                                <div style="background:#eee;border-radius:4px;height:5px;overflow:hidden;">
                                    <div style="background:linear-gradient(90deg,#f58220,#ffb366);width:{prog}%;height:100%;border-radius:4px;"></div>
                                </div>
                            </div>
                            {promo_html}
                        </div>
                    </a>'''

grid = '\n'.join(product_card(p) for p in PRODUCTS)

NEW_MAIN = f'''    <main style="background:#f5f5f5;min-height:70vh;">
        <div class="container" style="padding:16px 0 48px;">

            <div style="font-size:13px;color:#888;margin-bottom:14px;">
                <a href="index.html" style="color:#888;">Trang chủ</a>
                <i class="fas fa-chevron-right" style="font-size:9px;margin:0 6px;"></i>
                <span style="color:#333;">Sản Phẩm Bán Chạy</span>
            </div>

            <div style="display:grid;grid-template-columns:240px 1fr;gap:20px;align-items:start;">

                <aside style="background:#fff;border-radius:10px;padding:16px;font-size:13px;box-shadow:0 1px 3px rgba(0,0,0,0.06);">

                    <div style="font-weight:800;font-size:14px;color:#222;margin-bottom:12px;">KHOẢNG GIÁ</div>
                    <div style="display:flex;gap:8px;align-items:center;margin-bottom:10px;">
                        <input type="number" placeholder="đ TỪ" style="flex:1;padding:8px 10px;border:1px solid #ddd;border-radius:6px;font-size:12px;width:0;">
                        <span style="color:#ccc;">—</span>
                        <input type="number" placeholder="đ ĐẾN" style="flex:1;padding:8px 10px;border:1px solid #ddd;border-radius:6px;font-size:12px;width:0;">
                    </div>
                    <button type="button" style="width:100%;padding:10px;background:#306346;color:#fff;border:none;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer;margin-bottom:22px;">Áp dụng</button>

                    <div style="font-weight:800;font-size:14px;color:#222;margin-bottom:12px;">THƯƠNG HIỆU</div>
                    <ul style="margin-bottom:20px;">
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b1"><label for="b1">Eucerin (18)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b2"><label for="b2">Naris Cosmetics (18)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b3"><label for="b3">Cocoon (16)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b4"><label for="b4">L'Oreal (15)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b5"><label for="b5">La Roche-Posay (13)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b6"><label for="b6">CeraVe (12)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b7"><label for="b7">Bioderma (11)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="b8"><label for="b8">Mediheal (10)</label></li>
                    </ul>

                    <div style="font-weight:800;font-size:14px;color:#222;margin-bottom:12px;">TÌNH TRẠNG TÓC</div>
                    <ul style="margin-bottom:20px;">
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="t1"><label for="t1">Tóc dễ gãy rụng, mỏng và xẹp (8)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="t2"><label for="t2">Tóc dầu bết (6)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="t3"><label for="t3">Tóc khô xơ và hư tổn (5)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="t4"><label for="t4">Tóc xơ rối và khó vào nếp (4)</label></li>
                    </ul>

                    <div style="font-weight:800;font-size:14px;color:#222;margin-bottom:12px;">DÒNG SẢN PHẨM</div>
                    <ul>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="d1"><label for="d1">Dưỡng ẩm sâu (24)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="d2"><label for="d2">Chống lão hóa (18)</label></li>
                        <li style="padding:5px 0;display:flex;align-items:center;gap:8px;"><input type="checkbox" id="d3"><label for="d3">Làm sáng da (15)</label></li>
                    </ul>
                </aside>

                <div>
                    <div style="display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:12px;">
                        <h1 style="font-size:20px;font-weight:800;color:#222;">Sản Phẩm Bán Chạy</h1>
                        <span style="font-size:13px;color:#888;">(292 sản phẩm)</span>
                    </div>

                    <div style="background:#fff;border-radius:8px;padding:10px 14px;display:flex;align-items:center;gap:2px;margin-bottom:16px;flex-wrap:wrap;box-shadow:0 1px 3px rgba(0,0,0,0.06);">
                        <button type="button" onclick="bcSort(this)" style="padding:8px 14px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Mới nhất</button>
                        <button type="button" onclick="bcSort(this)" style="padding:8px 14px;border:none;background:transparent;font-size:13px;font-weight:700;color:#f58220;border-bottom:2px solid #f58220;cursor:pointer;">Bán chạy</button>
                        <button type="button" onclick="bcSort(this)" style="padding:8px 14px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Giá thấp đến cao</button>
                        <button type="button" onclick="bcSort(this)" style="padding:8px 14px;border:none;background:transparent;font-size:13px;color:#555;cursor:pointer;">Giá cao đến thấp</button>
                        <div style="margin-left:auto;display:flex;align-items:center;gap:6px;font-size:13px;color:#555;">
                            <span>Hiển thị</span>
                            <select style="padding:5px 10px;border:1px solid #ddd;border-radius:4px;font-size:13px;">
                                <option>40</option><option>60</option><option>80</option><option>100</option>
                            </select>
                        </div>
                    </div>

                    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;">
{grid}
                    </div>

                    <div style="display:flex;justify-content:center;gap:8px;margin-top:28px;">
                        <button type="button" style="min-width:38px;height:38px;border:1px solid #306346;background:#306346;color:#fff;border-radius:6px;font-size:13px;font-weight:700;cursor:pointer;">1</button>
                        <button type="button" style="min-width:38px;height:38px;border:1px solid #ddd;background:#fff;color:#444;border-radius:6px;font-size:13px;cursor:pointer;">2</button>
                        <button type="button" style="min-width:38px;height:38px;border:1px solid #ddd;background:#fff;color:#444;border-radius:6px;font-size:13px;cursor:pointer;">3</button>
                        <button type="button" style="min-width:38px;height:38px;border:1px solid #ddd;background:#fff;color:#444;border-radius:6px;font-size:13px;cursor:pointer;">4</button>
                        <button type="button" style="padding:0 14px;height:38px;border:1px solid #ddd;background:#fff;color:#444;border-radius:6px;font-size:13px;cursor:pointer;">›</button>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <script>
    function bcSort(btn) {{
        var bar = btn.parentElement;
        bar.querySelectorAll('button').forEach(function(b) {{
            b.style.color = '#555';
            b.style.fontWeight = '400';
            b.style.borderBottom = 'none';
        }});
        btn.style.color = '#f58220';
        btn.style.fontWeight = '700';
        btn.style.borderBottom = '2px solid #f58220';
    }}
    function showMegaSubmenu(key) {{
        document.querySelectorAll('.mega-submenu').forEach(function(el) {{ el.classList.remove('active'); }});
        var el = document.getElementById('mega-' + key);
        if (el) el.classList.add('active');
    }}
    </script>'''

# Replace từ HERO BANNER đến trước FOOTER
pat = re.compile(
    r'    <!-- HERO BANNER -->.*?(\n        <!-- FOOTER -->)',
    re.DOTALL,
)
m = pat.search(content)
if m:
    content = content[:m.start()] + NEW_MAIN + m.group(1) + content[m.end():]
else:
    print('ERROR: block not found')
    raise SystemExit(1)

# Cập nhật title
content = re.sub(
    r'<title>.*?</title>',
    '<title>Mỹ Phẩm Bán Chạy, Mỹ Phẩm Best seller Giá Tốt | Hasaki.vn</title>',
    content,
    count=1,
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('OK:', path)
