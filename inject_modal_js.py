import codecs

js_content = """
// Login Modal Functions
window.openLoginModal = function() {
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.style.display = 'flex';
    }
    
    // Close dropdown if open (since hover is CSS-based, clicking button triggers this)
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) {
        dropdown.style.display = 'none';
        setTimeout(() => dropdown.style.display = '', 100); // restore hover behavior
    }
};

window.closeLoginModal = function() {
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.style.display = 'none';
    }
};

// Close modal when clicking outside the content
document.addEventListener('DOMContentLoaded', function() {
    var modal = document.getElementById('loginModal');
    if (modal) {
        modal.addEventListener('click', function(e) {
            if (e.target === modal) {
                closeLoginModal();
            }
        });
    }
});
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\js\main.js', 'a', 'utf-8') as f:
    f.write(js_content)

print("JS appended to main.js")
