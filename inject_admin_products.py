import re
import codecs
import pandas as pd
import random

def fmt(n):
    return f"{int(n):,}".replace(',', '.')

try:
    df = pd.read_excel(r'C:\xampp\htdocs\hasaki\DanhSachSanPham_hoang.xlsx')
    
    # Process products
    tr_html = ""
    for idx, row in df.iterrows():
        if idx >= 60:  # Only top 60 to prevent massive memory lockup on frontend
            break
            
        ten = str(row.get('Tên hàng', ''))
        if not ten or ten == 'nan': continue
        
        nhom = str(row.get('Nhóm hàng(3 Cấp)', '')).split('>>')[-1]
        ma = str(row.get('Mã hàng', 'SP100'))
        gia_ban = int(row.get('Giá bán', 0))
        gia_von = int(row.get('Giá vốn', 0))
        ton = int(row.get('Tồn kho', 0))
        img_urls = str(row.get('Hình ảnh (url1,url2...)', ''))
        img = img_urls.split(',')[0].strip() if img_urls and img_urls != 'nan' else 'https://picsum.photos/40'
        
        # Determine status
        if ton > 50:
            status = '<span style="color:#27ae60;font-weight:600;"><i class="fas fa-circle" style="font-size:8px;margin-right:4px;"></i>Hoạt động</span>'
        elif ton > 0:
            status = '<span style="color:#f39c12;font-weight:600;"><i class="fas fa-circle" style="font-size:8px;margin-right:4px;"></i>Ít hàng</span>'
        else:
            status = '<span style="color:#e74c3c;font-weight:600;"><i class="fas fa-circle" style="font-size:8px;margin-right:4px;"></i>Hết hàng</span>'
            
        tr_html += f'''
                        <tr style="border-bottom:1px solid #f1f2f6; transition:background 0.2s;" onmouseover="this.style.background='#fafafa'" onmouseout="this.style.background='transparent'">
                            <td style="padding:16px;text-align:center;"><input type="checkbox"></td>
                            <td style="padding:16px;">
                                <div style="display:flex;align-items:center;gap:12px;">
                                    <img src="{img}" alt="img" style="width:40px;height:40px;border-radius:6px;object-fit:cover;border:1px solid #eee;">
                                    <div>
                                        <div style="font-weight:700;color:#2c3e50;">{ma}</div>
                                        <div style="font-size:13px;color:#7f8c8d;margin-top:4px;max-width:240px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{ten}</div>
                                    </div>
                                </div>
                            </td>
                            <td style="padding:16px;color:#34495e;">{nhom}</td>
                            <td style="padding:16px;font-weight:600;color:#2980b9;">{fmt(gia_ban)}</td>
                            <td style="padding:16px;color:#7f8c8d;">{fmt(gia_von)}</td>
                            <td style="padding:16px;font-weight:700;color:#e74c3c;text-align:center;">{fmt(ton)}</td>
                            <td style="padding:16px;">{status}</td>
                            <td style="padding:16px;text-align:right;">
                                <button style="background:transparent;border:none;color:#3498db;cursor:pointer;padding:6px;"><i class="fas fa-edit"></i></button>
                            </td>
                        </tr>'''

    # Build entire Products Page Markup
    page_html = f'''
        <div id="page-products" class="content-page" style="display: none; padding: 30px; background: #f896b0; min-height: 100vh;">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">
                <h1 style="font-size:24px;font-weight:800;color:#fff;">Hàng hoá</h1>
                <div style="display:flex;gap:12px;">
                    <button style="background:#fff;border:none;padding:10px 20px;border-radius:6px;font-weight:600;color:#2c3e50;cursor:pointer;display:flex;align-items:center;gap:8px;box-shadow:0 2px 5px rgba(0,0,0,0.1);"><i class="fas fa-file-export"></i> Xuất file</button>
                    <button style="background:#521422;border:none;padding:10px 20px;border-radius:6px;font-weight:600;color:#fff;cursor:pointer;display:flex;align-items:center;gap:8px;box-shadow:0 2px 5px rgba(0,0,0,0.1);"><i class="fas fa-plus"></i> Thêm mới</button>
                </div>
            </div>

            <div style="background:#fff;border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,0.05);overflow:hidden;">
                <!-- Filter Bar -->
                <div style="padding:20px;border-bottom:1px solid #f1f2f6;display:flex;gap:16px;background:#fafbfc;">
                    <div style="flex:1;position:relative;">
                        <i class="fas fa-search" style="position:absolute;left:16px;top:50%;transform:translateY(-50%);color:#bdc3c7;"></i>
                        <input type="text" placeholder="Tìm theo mã hàng, tên hàng, mã vạch..." style="width:100%;height:44px;padding-left:44px;border:1px solid #e0e6ed;border-radius:6px;outline:none;font-size:14px;">
                    </div>
                    <select style="height:44px;padding:0 16px;border:1px solid #e0e6ed;border-radius:6px;outline:none;background:#fff;font-size:14px;color:#2c3e50;">
                        <option>Tất cả nhóm hàng</option>
                    </select>
                    <select style="height:44px;padding:0 16px;border:1px solid #e0e6ed;border-radius:6px;outline:none;background:#fff;font-size:14px;color:#2c3e50;">
                        <option>Tồn kho</option>
                        <option>Hết hàng</option>
                    </select>
                </div>

                <!-- Table -->
                <div style="overflow-x:auto;">
                    <table style="width:100%;border-collapse:collapse;font-size:14px;">
                        <thead>
                            <tr style="background:#f4f6f8;color:#34495e;text-align:left;">
                                <th style="padding:16px;width:40px;text-align:center;"><input type="checkbox"></th>
                                <th style="padding:16px;">Mã / Tên SP</th>
                                <th style="padding:16px;">Nhóm hàng</th>
                                <th style="padding:16px;">Giá bán</th>
                                <th style="padding:16px;">Giá vốn</th>
                                <th style="padding:16px;text-align:center;">Tồn kho</th>
                                <th style="padding:16px;">Trạng thái</th>
                                <th style="padding:16px;"></th>
                            </tr>
                        </thead>
                        <tbody>{tr_html}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
'''

    # Parse and edit admin.html
    path = r'C:\\xampp\\htdocs\\hasaki\\admin.html'
    with codecs.open(path, 'r', 'utf-8') as f:
        html = f.read()

    # 1. Inject Menu Item if not exists
    if "Hàng hoá" not in html and "switchPage('products')" not in html:
        menu_pat = r'(<div class="menu-item"[^>]*onclick="switchPage\(\'dashboard\'\)"[^>]*>[\s\S]*?</div>)'
        new_menu = r'\1\n            <div class="menu-item" onclick="switchPage(\'products\')">\n                <i class="fas fa-box"></i> Hàng hoá\n            </div>'
        html = re.sub(menu_pat, new_menu, html, count=1)
        
    # 2. Inject Page if not exists (or replace if it does)
    if "id=\"page-products\"" in html:
        # replace old
        page_pat = r'<div id="page-products"[^>]*class="content-page"[\s\S]*?(?=<div id="page-)'
        html = re.sub(page_pat, page_html, html, count=1)
    else:
        # insert before first page
        page_insert = r'(<div class="main-content">)'
        html = re.sub(page_insert, r'\1\n' + page_html, html, count=1)

    with codecs.open(path, 'w', 'utf-8') as f:
        f.write(html)
        
    print("Successfully built Admin Products Data Sync.")

except Exception as e:
    import traceback
    print("Error:", traceback.format_exc())
