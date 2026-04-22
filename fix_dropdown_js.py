import codecs

js_content = """
// Click mechanism for the dropdown
window.toggleAuthDropdown = function(event) {
    if (event) {
        event.preventDefault();
        event.stopPropagation();
    }
    var dropdown = document.querySelector('.auth-dropdown');
    if (dropdown) {
        dropdown.classList.toggle('show');
    }
};

document.addEventListener('click', function(e) {
    var trigger = document.querySelector('.has-dropdown');
    var dropdown = document.querySelector('.auth-dropdown');
    // If the click is outside both trigger and dropdown itself, close the dropdown
    if (trigger && dropdown && !trigger.contains(e.target)) {
        dropdown.classList.remove('show');
    }
});
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\js\main.js', 'a', 'utf-8') as f:
    f.write(js_content)

print("JS appended to main.js for click interaction")
