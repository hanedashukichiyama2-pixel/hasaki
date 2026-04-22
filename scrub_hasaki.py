import codecs
import re

files_to_scrub = [
    r'c:\xampp\htdocs\hasaki\clinic-spa.html',
    r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\clinic-spa.html'
]

replacements = {
    'Hasaki Clinic & SPA': 'Clinic & SPA',
    'Hasaki Clinic &amp; Spa': 'Clinic &amp; Spa',
    'Hasaki Clinic - ': 'Chi nhánh ',
    'Hasaki Clinic': 'Clinic',
    'Hasaki.vn': 'Hệ thống',
    'Hoặc đăng nhập với Hệ thống': 'Hoặc đăng nhập',
    'Hoặc đăng nhập với Hasaki.vn': 'Hoặc đăng nhập',
    'Hệ thống Hasaki': 'Hệ thống cửa hàng',
    'Hasaki cẩm nang': 'Cẩm nang',
    'VỀ HASAKI.VN': 'VỀ CHÚNG TÔI',
    'Giới thiệu Hasaki.vn': 'Giới thiệu',
    'Công Ty cổ phần HASAKI BEAUTY &amp; CLINIC': 'Công Ty cổ phần BEAUTY &amp; CLINIC',
    'Bản quyền © 2016 Hasaki.vn': 'Bản quyền © 2016',
    'HASAKI DEALS': 'DEALS',
    'của Hasaki': 'của Hệ thống'
}

for filepath in files_to_scrub:
    try:
        with codecs.open(filepath, 'r', 'utf-8-sig') as f:
            html = f.read()

        # Perform string replacements
        for old, new in replacements.items():
            html = html.replace(old, new)
            
        # Empty out specific marketing paragraphs dynamically
        # Look for the massive text blocks matching the "Hasaki.vn là hệ thống..." or "Với phương châm..."
        # They are usually embedded in <p>...</p> tags under a specific heading <h4>HASAKI.VN - CHẤT LƯỢNG THẬT - GIÁ TRỊ THẬT</h4>
        html = re.sub(r'<h4>HASAKI\.VN - CHẤT LƯỢNG THẬT - GIÁ TRỊ THẬT</h4>(.*?)<p><strong>Bản quyền', 
                      r'<h4>CHẤT LƯỢNG THẬT - GIÁ TRỊ THẬT</h4>\n                    <p></p>\n                    <p></p>\n                    <p></p>\n                    <p></p>\n                    <p></p>\n                    <p><strong>Bản quyền', html, flags=re.DOTALL)
                      
        # Also clean up the first file's <h4> if it doesn't match the exact block above
        if '<h4>Hệ thống - CHẤT LƯỢNG THẬT - GIÁ TRỊ THẬT</h4>' in html:
            html = html.replace('<h4>Hệ thống - CHẤT LƯỢNG THẬT - GIÁ TRỊ THẬT</h4>', '<h4>CHẤT LƯỢNG THẬT - GIÁ TRỊ THẬT</h4>')

        # Also scrub the <div class="desc">Ở ĐÂU RẺ<br>HASAKI RẺ HƠN</div>
        html = html.replace('HASAKI RẺ HƠN', 'CHÚNG TÔI RẺ HƠN')
        html = html.replace('HASU RẺ HƠN', 'CHÚNG TÔI RẺ HƠN')

        with codecs.open(filepath, 'w', 'utf-8-sig') as f:
            f.write(html)
            
        print(f"Successfully scrubbed {filepath}")

    except Exception as e:
        print(f"Error scrubbing {filepath}: {e}")
