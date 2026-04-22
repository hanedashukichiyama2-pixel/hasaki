import glob
import codecs
import re
import os

# Define the complete taxonomy tree
taxonomy = [
    {
        'href': 'do-uong-giai-khat.html',
        'name': 'Đồ Uống & Giải Khát',
        'sub': [
            ('nuoc-ngot.html', 'Nước Ngọt / Có Gas'),
            ('sua.html', 'Sữa Tươi & Sữa Chua'),
            ('bia.html', 'Bia'),
            ('tra-ca-phe.html', 'Trà & Cà Phê'),
            ('nuoc-yen.html', 'Nước Yến')
        ]
    },
    {
        'href': 'banh-keo-snack.html',
        'name': 'Bánh Kẹo & Snack',
        'sub': [
            ('banh.html', 'Bánh & Bánh Quy'),
            ('keo.html', 'Kẹo Dẻo / Kẹo Mút'),
            ('snack.html', 'Snack & Khoai Tây'),
            ('thach.html', 'Thạch & Rau Câu')
        ]
    },
    {
        'href': 'gia-vi-do-kho.html',
        'name': 'Gia Vị & Đồ Khô',
        'sub': [
            ('chat-bot-gao.html', 'Gạo / Mì / Phở'),
            ('dau-an.html', 'Dầu Ăn'),
            ('nuoc-mam.html', 'Nước Mắm'),
            ('gia-vi-tam-uop.html', 'Gia vị tẩm ướp'),
            ('xot-tuong.html', 'Xốt / Tương')
        ]
    },
    {
        'href': 'cham-soc-gia-dinh.html',
        'name': 'Chăm Sóc Gia Đình',
        'sub': [
            ('nuoc-rua-chen.html', 'Nước Rửa Chén'),
            ('nuoc-giat-xa.html', 'Nước Giặt / Xả'),
            ('giay-tam-goi.html', 'Giấy Vệ Sinh'),
            ('tay-rua.html', 'Tẩy Rửa / Tiện ích bếp')
        ]
    },
    {
        'href': 'cham-soc-ca-nhan.html',
        'name': 'Chăm Sóc Cá Nhân',
        'sub': [
            ('sua-tam.html', 'Sữa Tắm / Xà bông'),
            ('dau-goi-xa.html', 'Dầu Gội / Dầu Xả'),
            ('sua-rua-mat.html', 'Sữa Rửa Mặt'),
            ('tay-trang.html', 'Nước Tẩy Trang')
        ]
    }
]

# Create a flat list of all relevant files so we only process category pages
all_files = []
for t in taxonomy:
    all_files.append(t['href'])
    for sub in t['sub']:
        all_files.append(sub[0])

# CSS template for building the HTML
def build_html_for_file(current_file):
    html = '<ul class="filter-list">\n'
    
    for t in taxonomy:
        # Check if the current file falls under this parent branch
        is_parent_active = False
        is_child_active = False
        
        if current_file == t['href']:
            is_parent_active = True
        else:
            for sub in t['sub']:
                if current_file == sub[0]:
                    is_parent_active = True
                    is_child_active = True
                    break
                    
        # Render the Parent node
        if is_parent_active:
            # Active parent has bold font and Hasaki green text (like the screenshot red)
            # Actually, the user's screenshot uses red box, we'll use #e74c3c for active just like Hasaki cosmetics: #326e51 (green) or #c83b3b
            html += f'                            <li><a href="{t["href"]}" class="active" style="font-weight: 800; color: #326e51;">{t["name"]}</a></li>\n'
            
            # Render ALL children since parent is active
            for sub in t['sub']:
                if current_file == sub[0]:
                    html += f'                            <li><a href="{sub[0]}" style="font-weight: 700; color: #e74c3c; padding-left: 14px;">- {sub[1]}</a></li>\n'
                else:
                    html += f'                            <li><a href="{sub[0]}" style="padding-left: 14px; font-size: 13px;">{sub[1]}</a></li>\n'
        else:
            # Not active parent, just show it normally, no children
            html += f'                            <li><a href="{t["href"]}" style="font-weight: 600; color: #333;">{t["name"]}</a></li>\n'
            
    html += '                        </ul>'
    return html

# Process files
for current_file in all_files:
    filepath = os.path.join(r'C:\xampp\htdocs\hasaki', current_file)
    if not os.path.exists(filepath):
        continue
        
    with codecs.open(filepath, 'r', 'utf-8') as f:
        content = f.read()
        
    # We want to replace the exact block:
    # <div class="filter-group-title">Danh Mục <i class="fas fa-chevron-up"></i></div>
    # <ul class="filter-list"> ... </ul>
    
    pat = r'(<div class="filter-group-title">Danh Mục <i class="fas fa-chevron-up"></i></div>\s*)<ul class="filter-list">[\s\S]*?</ul>'
    
    new_ul = build_html_for_file(current_file)
    new_content = re.sub(pat, r'\1' + new_ul, content)
    
    if new_content != content:
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.write(new_content)
        print(f"Updated sidebar for {current_file}")
    else:
        print(f"No match for {current_file}")
        
print("DONE")
