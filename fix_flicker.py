import codecs
import re

css_path = r'c:\xampp\htdocs\hasaki\assets\css\style.css'

with codecs.open(css_path, 'r', 'utf-8') as f:
    css_content = f.read()

# Replace the problematic CSS block
old_css = """/* Override hover logic for dropdown to make it click-based */
.has-dropdown:hover .auth-dropdown {
    display: none !important;
}
.auth-dropdown.show {
    display: block !important;
}"""

new_css = """/* Override hover logic for dropdown to make it click-based */
.has-dropdown:hover .auth-dropdown {
    display: none; /* override the default hover safely */
}
.has-dropdown .auth-dropdown.show,
.has-dropdown:hover .auth-dropdown.show {
    display: block !important;
}"""

if old_css in css_content:
    css_content = css_content.replace(old_css, new_css)
    with codecs.open(css_path, 'w', 'utf-8') as f:
        f.write(css_content)
    print("Fixed CSS in style.css directly via exact replace")
else:
    # If indentation is different, append it
    append_css = """
/* Fix specificity for dropdown */
.has-dropdown:hover .auth-dropdown { display: none; }
.has-dropdown .auth-dropdown.show, .has-dropdown:hover .auth-dropdown.show { display: block !important; }
"""
    with codecs.open(css_path, 'a', 'utf-8') as f:
        f.write(append_css)
    print("Appended CSS fix to style.css")
