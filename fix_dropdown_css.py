import codecs

css_content = """
/* Override hover logic for dropdown to make it click-based */
.has-dropdown:hover .auth-dropdown {
    display: none !important;
}
.auth-dropdown.show {
    display: block !important;
}
"""

with codecs.open(r'c:\xampp\htdocs\hasaki\assets\css\style.css', 'a', 'utf-8') as f:
    f.write(css_content)

print("CSS appended to style.css for click interaction")
