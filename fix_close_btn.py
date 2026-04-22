import codecs
import re

css_path = r'c:\xampp\htdocs\hasaki\assets\css\style.css'

with codecs.open(css_path, 'r', 'utf-8') as f:
    css_content = f.read()

# Replace the problematic CSS block
old_css = """.login-modal-close {
    position: absolute;
    top: -15px;
    right: -15px;
    background: #666;
    color: #fff;
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    cursor: pointer;
    font-size: 18px;
}"""

new_css = """.login-modal-close {
    position: absolute;
    top: 15px;
    right: 15px;
    background: #f4f5f5;
    color: #666;
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    cursor: pointer;
    font-size: 16px;
    z-index: 10;
}
.login-modal-close:hover {
    background: #e0e0e0;
    color: #333;
}"""

# Since I appended `.login-modal-close:hover` earlier, I need to check if we can cleanly replace everything.
# Just to be safe, I'll use regex to overwrite the close class CSS.
pattern = r'\.login-modal-close\s*\{[^}]+\}\s*\.login-modal-close:hover\s*\{[^}]+\}'

if re.search(pattern, css_content):
    css_content = re.sub(pattern, new_css, css_content)
    with codecs.open(css_path, 'w', 'utf-8') as f:
        f.write(css_content)
    print("Fixed CSS in style.css via regex replace")
elif old_css in css_content:
    # Manual replace if hover wasn't adjacent
    css_content = css_content.replace(old_css, new_css)
    with codecs.open(css_path, 'w', 'utf-8') as f:
        f.write(css_content)
    print("Fixed CSS in style.css via exact string replace")
else:
    print("CSS block not found, appending to fix")
    with codecs.open(css_path, 'a', 'utf-8') as f:
        f.write("\n" + new_css)
