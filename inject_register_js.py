import codecs

js_content = """
// Registration Modal Functions
window.openRegisterModal = function() {
    // Close login if open
    closeLoginModal();
    // Close dropdown 
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) dropdown.classList.remove('show');
    
    var modal = document.getElementById('registerModal');
    if (modal) {
        modal.style.display = 'flex';
    }
};

window.closeRegisterModal = function() {
    var modal = document.getElementById('registerModal');
    if (modal) {
        modal.style.display = 'none';
    }
};

document.addEventListener('DOMContentLoaded', function() {
    var rmodal = document.getElementById('registerModal');
    if (rmodal) {
        rmodal.addEventListener('click', function(e) {
            if (e.target === rmodal) {
                closeRegisterModal();
            }
        });
    }
});
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\js\main.js', 'a', 'utf-8') as f:
    f.write(js_content)

print("JS appended to main.js for Register Modal")

# Let's also modify `openLoginModal` to close Register Modal just in case
with codecs.open(r'c:\xampp\htdocs\hasaki\assets\js\main.js', 'r', 'utf-8') as f:
    js_all = f.read()

# Replace openLoginModal logic
old_fn = r"""window.openLoginModal = function() {
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.style.display = 'flex';
    }"""
new_fn = r"""window.openLoginModal = function() {
    if(window.closeRegisterModal) closeRegisterModal();
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.style.display = 'flex';
    }"""

if old_fn in js_all:
    js_all = js_all.replace(old_fn, new_fn)
    with codecs.open(r'c:\xampp\htdocs\hasaki\assets\js\main.js', 'w', 'utf-8') as f:
        f.write(js_all)
