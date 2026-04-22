import glob
import codecs
import re

modal_html = r'''
<!-- LOGIN MODAL -->
<div class="login-modal-overlay" id="loginModal" style="display:none;">
    <div class="login-modal-content">
        <span class="login-modal-close" onclick="closeLoginModal()"><i class="fas fa-times"></i></span>
        <div class="auth-dropdown-header" style="margin-bottom:20px; font-size:16px;">Đăng nhập với</div>
        <div class="auth-dropdown-social" style="flex-direction:row; gap:15px; margin-bottom:25px;">
            <button class="social-btn facebook-btn-dd" style="flex:1; justify-content:center; padding:12px;"><i class="fab fa-facebook-f"></i> <span style="font-size:16px;">Facebook</span></button>
            <button class="social-btn google-btn-dd" style="flex:1; justify-content:center; padding:12px;"><img src="https://upload.wikimedia.org/wikipedia/commons/c/c1/Google_%22G%22_logo.svg" alt="Google"> <span style="font-size:16px;">Đăng nhập bằng Google</span></button>
        </div>
        <div class="auth-divider" style="margin:20px 0;">
            <span style="font-size:16px;">Hoặc đăng nhập với Hasaki.vn</span>
        </div>
        <div class="login-form-inputs">
            <input type="text" placeholder="Nhập email hoặc số điện thoại" class="login-input">
            <input type="password" placeholder="Nhập password" class="login-input">
            <div class="login-options">
                <label style="display:flex; align-items:center; gap:8px; font-size:16px; color:#333; cursor:pointer;"><input type="checkbox" style="width:18px;height:18px;"> Nhớ mật khẩu</label>
                <a href="#" style="color:#466c54; text-decoration:none; font-size:16px;">Quên mật khẩu</a>
            </div>
            <button class="btn-hasaki-login" style="width:100%; border:none; cursor:pointer; font-size:18px; padding:15px; margin-top:20px;">Đăng nhập</button>
        </div>
        <div class="auth-dropdown-footer" style="text-align:left; font-size:16px; margin-top:15px;">
            Bạn chưa có tài khoản? <a href="dang-ky.html" style="color:#466c54;">ĐĂNG KÝ NGAY</a>
        </div>
    </div>
</div>
'''

files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)
count = 0
for filepath in files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
        
        changed = False
        
        # Inject Modal just before </body>
        if "id=\"loginModal\"" not in content and "</body>" in content:
            content = content.replace("</body>", modal_html + "\n</body>")
            changed = True
            
        # Replace the `a` tag `btn-hasaki-login` in dropdown to button
        old_btn = r'<a href="dang-nhap.html" class="btn-hasaki-login">Đăng nhập</a>'
        new_btn = r'<button class="btn-hasaki-login" onclick="event.preventDefault(); openLoginModal()" style="border:none; cursor:pointer;">Đăng nhập</button>'
        if old_btn in content:
            content = content.replace(old_btn, new_btn)
            changed = True
            
        if changed:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
    except Exception as e:
        print("Error", filepath, e)

print(f"Injected modal in {count} HTML files.")
