import glob
import codecs

html_old = r'<div style="background:#466c54; color:#fff; font-family:serif; font-size:24px; font-style:italic; letter-spacing:5px; padding:10px 20px; border-radius:4px; display:flex; align-items:center; justify-content:center;">6 6 2 h</div>'
html_new = r'<div class="captcha-display" onclick="generateNewCaptcha()" style="background:#466c54; color:#fff; font-family:serif; font-size:24px; font-style:italic; letter-spacing:5px; padding:10px 20px; border-radius:4px; display:flex; align-items:center; justify-content:center; cursor:pointer;" title="Nhấn để lấy mã mới">6 6 2 h</div>'

files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)
count = 0
for filepath in files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
        
        if html_old in content:
            content = content.replace(html_old, html_new)
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
    except Exception as e:
        pass
print(f"Fixed captcha HTML in {count} files.")
