import glob
import codecs

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)
count = 0

for filepath in html_files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
            
        changed = False
        
        # Replace unversioned or v2.x with v3.0
        if 'src="assets/js/main.js' in content:
            # First clean any existing version
            content = content.replace('src="assets/js/main.js?v=2.1"', 'src="assets/js/main.js"')
            content = content.replace('src="assets/js/main.js"', 'src="assets/js/main.js?v=3.0"')
            changed = True
        
        if 'src="../assets/js/main.js' in content:
            content = content.replace('src="../assets/js/main.js?v=2.1"', 'src="../assets/js/main.js"')
            content = content.replace('src="../assets/js/main.js"', 'src="../assets/js/main.js?v=3.0"')
            changed = True
            
        if changed:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
            
    except Exception as e:
        print(f"Error on {filepath}: {e}")

print(f"Updated JS cache busting to v3.0 in {count} HTML files.")
