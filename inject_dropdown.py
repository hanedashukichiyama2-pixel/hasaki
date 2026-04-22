import glob
import codecs
import re
import os

html_pattern = r'''<a href="dang-nhap.html" class="action-item has-dropdown" style="text-decoration:none;color:inherit;">\s*<div class="icon-circle"><i class="far fa-user"></i></div>\s*<div class="action-text">\s*<span>Đăng nhập / Đăng ký</span>\s*<b>Tài khoản <i class="fas fa-caret-down"></i></b>\s*</div>\s*</a>'''

new_html = r'''<div class="action-item has-dropdown" style="text-decoration:none;color:inherit; position:relative; cursor:pointer;">
                    <a href="dang-nhap.html" style="text-decoration:none;color:inherit; display:flex; align-items:center; gap:8px;">
                        <div class="icon-circle"><i class="far fa-user"></i></div>
                        <div class="action-text">
                            <span>Đăng nhập / Đăng ký</span>
                            <b>Tài khoản <i class="fas fa-caret-down"></i></b>
                        </div>
                    </a>
                    <div class="auth-dropdown">
                        <div class="auth-dropdown-header">Đăng nhập với</div>
                        <div class="auth-dropdown-social">
                            <button class="social-btn facebook-btn-dd"><i class="fab fa-facebook-f"></i> <span>Facebook</span></button>
                            <button class="social-btn google-btn-dd"><img src="https://upload.wikimedia.org/wikipedia/commons/c/c1/Google_%22G%22_logo.svg" alt="Google"> <span>Đăng nhập bằng Google</span></button>
                        </div>
                        <div class="auth-divider">
                            <span>Hoặc đăng nhập với Hasaki.vn</span>
                        </div>
                        <a href="dang-nhap.html" class="btn-hasaki-login">Đăng nhập</a>
                        <div class="auth-dropdown-footer">
                            Bạn chưa có tài khoản? <a href="dang-nhap.html">ĐĂNG KÝ NGAY</a>
                        </div>
                    </div>
                </div>'''

files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)
count = 0
for filepath in files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
        
        if re.search(html_pattern, content):
            new_content = re.sub(html_pattern, new_html, content)
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(new_content)
            count += 1
    except Exception as e:
        print("Error processing", filepath, e)

print(f"Replaced in {count} HTML files.")
