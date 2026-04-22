import glob
import codecs

html_pattern = r'<a href="dang-nhap.html" style="text-decoration:none;color:inherit; display:flex; align-items:center; gap:8px;">'
new_html = r'<a href="javascript:void(0)" onclick="toggleAuthDropdown(event)" style="text-decoration:none;color:inherit; display:flex; align-items:center; gap:8px;">'

files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)
count = 0
for filepath in files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
        
        if html_pattern in content:
            content = content.replace(html_pattern, new_html)
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
    except Exception as e:
        pass
print(f"Fixed link in {count} HTML files.")
