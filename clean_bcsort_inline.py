import glob
import codecs
import re

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)

# Regex to find the broken inline script block
bcsort_pat = re.compile(r'function bcSort\(btn\)\s*\{[\s\S]*?border-bottom: 2px solid #f58220;.*?\}', re.MULTILINE)
bcsort_pat2 = re.compile(r'function bcSort\(btn\)\s*\{[\s\S]*?borderBottom = \'2px solid #f58220\';\s*\}', re.MULTILINE)

count = 0

for filepath in html_files:
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
            
        changed = False
        
        # Remove broken script if exists
        if bcsort_pat.search(content):
            content = bcsort_pat.sub('', content)
            changed = True
        elif bcsort_pat2.search(content):
            content = bcsort_pat2.sub('', content)
            changed = True
            
        if changed:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(content)
            count += 1
            
    except Exception as e:
        print(f"Error on {filepath}: {e}")

print(f"Cleaned up bcSort inline scripts in {count} HTML files.")
