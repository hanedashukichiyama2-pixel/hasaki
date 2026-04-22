import glob
import codecs
import re

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)

# Regex to find the broken inline script block
broken_script_pat = re.compile(r'<script>\s*function setHMVSort[^<]+</script>', re.MULTILINE)

# Also check for js inclusion
js_include = r'<script src="assets/js/main.js"></script>'

count = 0
for filepath in html_files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
            
        changed = False
        
        # Remove broken script if exists
        if broken_script_pat.search(content):
            content = broken_script_pat.sub('', content)
            changed = True
            
        # Ensure main.js is loaded
        if js_include not in content and '<script src="../assets/js/main.js"></script>' not in content:
            if "</body>" in content:
                # Need to consider relative path for subfolders like ban-giao-hoan-chinh
                if "ban-giao-hoan-chinh" in filepath:
                    content = content.replace("</body>", '<script src="../assets/js/main.js"></script>\n</body>')
                else:
                    content = content.replace("</body>", '<script src="assets/js/main.js"></script>\n</body>')
                changed = True
                
        if changed:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
            
    except Exception as e:
        print(f"Error on {filepath}: {e}")

print(f"Cleaned up scripts in {count} HTML files.")
