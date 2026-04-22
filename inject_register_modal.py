import glob
import codecs
import re

register_html = r'''
<!-- REGISTER MODAL -->
<div class="login-modal-overlay" id="registerModal" style="display:none;">
    <div class="login-modal-content" style="max-height: 90vh; overflow-y: auto;">
        <span class="login-modal-close" onclick="closeRegisterModal()"><i class="fas fa-times"></i></span>
        <div class="auth-dropdown-header" style="margin-bottom:20px; font-size:16px;">Đăng ký tài khoản</div>
        <div class="login-form-inputs">
            <input type="text" placeholder="Nhập email hoặc số điện thoại" class="login-input">
            
            <div style="display:flex; gap:10px; margin-bottom:20px;">
                <input type="text" placeholder="Nhập mã captcha" class="login-input" style="margin-bottom:0; flex:1;">
                <div style="background:#466c54; color:#fff; font-family:serif; font-size:24px; font-style:italic; letter-spacing:5px; padding:10px 20px; border-radius:4px; display:flex; align-items:center; justify-content:center;">6 6 2 h</div>
            </div>
            
            <div style="display:flex; gap:10px; margin-bottom:10px;">
                <input type="text" placeholder="Nhập mã xác thực 6 số" class="login-input" style="margin-bottom:0; flex:1;">
                <button style="background:#ccc; color:#fff; border:none; padding:0 20px; border-radius:25px; font-size:14px; font-weight:bold; cursor:pointer;">lấy mã</button>
            </div>
            <div style="text-align:right; margin-bottom:20px;">
                <a href="#" style="color:#3b5998; text-decoration:underline; font-size:13px;">Xem hướng dẫn nhận OTP</a>
            </div>
            
            <input type="password" placeholder="Nhập mật khẩu từ 6 - 32 ký tự" class="login-input">
            <input type="text" placeholder="Họ tên" class="login-input">
            
            <div style="display:flex; gap:20px; margin-bottom:20px; font-size:15px; color:#333;">
                <label style="display:flex; align-items:center; gap:8px; cursor:pointer;"><input type="radio" name="gender" value="nam" style="width:18px;height:18px;accent-color:#466c54;"> Nam</label>
                <label style="display:flex; align-items:center; gap:8px; cursor:pointer;"><input type="radio" name="gender" value="nu" checked style="width:18px;height:18px;accent-color:#466c54;"> Nữ</label>
            </div>
            
            <div style="margin-bottom:20px;">
                <div style="font-size:15px; color:#333; margin-bottom:10px;">Ngày sinh:</div>
                <div style="display:flex; gap:10px;">
                    <select class="login-input" style="margin-bottom:0; flex:1; padding:12px 20px; color:#333;"><option>Năm</option></select>
                    <select class="login-input" style="margin-bottom:0; flex:1; padding:12px 20px; color:#333;"><option>Tháng</option></select>
                    <select class="login-input" style="margin-bottom:0; flex:1; padding:12px 20px; color:#333;"><option>Ngày</option></select>
                </div>
            </div>
            
            <div style="display:flex; flex-direction:column; gap:15px; margin-bottom:20px;">
                <label style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:#333; cursor:pointer; line-height:1.4;">
                    <input type="checkbox" checked style="margin-top:3px; width:16px; height:16px; accent-color:#466c54; flex-shrink:0;">
                    <span>Tôi đã đọc và đồng ý với <a href="#" style="color:#3b5998;">Điều kiện giao dịch chung</a> và <a href="#" style="color:#3b5998;">Chính sách bảo mật thông tin</a> của Hasaki</span>
                </label>
                <label style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:#333; cursor:pointer; line-height:1.4;">
                    <input type="checkbox" checked style="margin-top:3px; width:16px; height:16px; accent-color:#466c54; flex-shrink:0;">
                    <span>Nhận thông tin khuyến mãi qua e-mail</span>
                </label>
                <label style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:#333; cursor:pointer; line-height:1.4;">
                    <input type="checkbox" checked style="margin-top:3px; width:16px; height:16px; accent-color:#466c54; flex-shrink:0;">
                    <span>Tôi đồng ý với <a href="#" style="color:#3b5998;">Chính sách xử lý dữ liệu cá nhân</a> của Hasaki</span>
                </label>
            </div>
            
            <button class="btn-hasaki-login" style="width:100%; border:none; cursor:pointer; font-size:18px; padding:15px;">Đăng ký</button>
        </div>
        
        <div style="margin-top:20px; padding-top:20px; border-top:1px solid #eee;">
            <div style="font-size:15px; color:#333; margin-bottom:10px;">Bạn đã có tài khoản? <a href="#" onclick="event.preventDefault(); openLoginModal()" style="color:#466c54; font-weight:bold;">ĐĂNG NHẬP</a></div>
            <div style="font-size:15px; color:#333; margin-bottom:15px;">Hoặc đăng nhập với:</div>
            
            <div class="auth-dropdown-social" style="flex-direction:row; gap:15px;">
                <button class="social-btn facebook-btn-dd" style="flex:1; justify-content:center; padding:10px;"><i class="fab fa-facebook-f"></i> <span style="font-size:15px;">Facebook</span></button>
                <button class="social-btn google-btn-dd" style="flex:1; justify-content:center; padding:10px;"><img src="https://upload.wikimedia.org/wikipedia/commons/c/c1/Google_%22G%22_logo.svg" alt="Google"> <span style="font-size:15px;">Đăng nhập bằng Google</span></button>
            </div>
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
        
        if "id=\"registerModal\"" not in content and "</body>" in content:
            content = content.replace("</body>", register_html + "\n</body>")
            changed = True
            
        # Also fix links to trigger the register modal
        # old dropdown footer:
        old_link_1 = r'<a href="dang-nhap.html">ĐĂNG KÝ NGAY</a>'
        new_link_1 = r'<a href="#" onclick="event.preventDefault(); openRegisterModal()">ĐĂNG KÝ NGAY</a>'
        old_link_2 = r'<a href="dang-ky.html" style="color:#466c54;">ĐĂNG KÝ NGAY</a>'
        new_link_2 = r'<a href="#" onclick="event.preventDefault(); openRegisterModal()" style="color:#466c54;">ĐĂNG KÝ NGAY</a>'
        # if any others:
        old_link_3 = r'<a href="dang-nhap.html" style="color:#326e51;font-weight:bold;">ĐĂNG KÝ NGAY</a>'
        new_link_3 = r'<a href="#" onclick="event.preventDefault(); openRegisterModal()" style="color:#326e51;font-weight:bold;">ĐĂNG KÝ NGAY</a>'
        old_link_4 = r'<a href="dang-ky.html">ĐĂNG KÝ NGAY</a>'
        
        for old_l, new_l in [(old_link_1, new_link_1), (old_link_2, new_link_2), (old_link_3, new_link_3), (old_link_4, new_link_1)]:
            if old_l in content:
                content = content.replace(old_l, new_l)
                changed = True
                
        if changed:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
    except Exception as e:
        print("Error", filepath, e)

print(f"Injected register modal in {count} HTML files.")
