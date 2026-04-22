import codecs

js_path = r'c:\xampp\htdocs\hasaki\assets\js\main.js'
with codecs.open(js_path, 'r', 'utf-8') as f:
    js_content = f.read()

# Add generateNewCaptcha function
append_js = """
window.generateNewCaptcha = function() {
    var chars = '0123456789abcdefghijklmnopqrstuvwxyz';
    var result = '';
    for (var i = 0; i < 4; i++) {
        result += chars.charAt(Math.floor(Math.random() * chars.length)) + ' ';
    }
    result = result.trim();
    var captchaDivs = document.querySelectorAll('.captcha-display');
    captchaDivs.forEach(function(div) {
        div.innerText = result;
    });
};
"""

# Modify openRegisterModal to call generateNewCaptcha
old_str = r"""window.openRegisterModal = function() {
    // Close login if open
    closeLoginModal();
    // Close dropdown 
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) dropdown.classList.remove('show');
    
    var modal = document.getElementById('registerModal');
    if (modal) {
        modal.style.display = 'flex';
    }
};"""

new_str = r"""window.openRegisterModal = function() {
    // Close login if open
    if(window.closeLoginModal) closeLoginModal();
    // Close dropdown 
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) dropdown.classList.remove('show');
    
    var modal = document.getElementById('registerModal');
    if (modal) {
        modal.style.display = 'flex';
        // Generate new captcha on open
        if(window.generateNewCaptcha) generateNewCaptcha();
    }
};"""

if old_str in js_content:
    js_content = js_content.replace(old_str, new_str)
    
if "window.generateNewCaptcha =" not in js_content:
    js_content += append_js

with codecs.open(js_path, 'w', 'utf-8') as f:
    f.write(js_content)

print("Injected logic into main.js")
