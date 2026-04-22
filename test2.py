import codecs
import re

content = codecs.open('thuong-hieu.html', 'r', 'utf-8-sig').read()
new_c = re.sub(r'<section style="background:#f0f0f0;padding:30px 0;border-top:1px solid #ddd;">.*?<h4[^>]*>DANH MỤC SẢN PHẨM</h4>.*?</section>', "==REPLACED==", content, flags=re.DOTALL)
if "==REPLACED==" in new_c:
    print("SUCCESS: REPLACED")
    if "Nước Hoa" in new_c:
        print("FAIL: Nước Hoa still present")
else:
    print("FAIL: NO REPLACEMENT")
