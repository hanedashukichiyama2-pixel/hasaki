import glob
import codecs
import re

count = 0
for fpath in glob.glob(r'C:\xampp\htdocs\hasaki\*.html'):
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()
        
        orig_html = html
        
        # 1. Fix double quotes
        html = html.replace('"" class="active"', '" class="active"')
        
        # 2. Fix missing <ul> and <div class="filter-group-title">Danh Mục</div>
        # Find the start of the first filter-group in cat-sidebar
        pat_start = r'(<aside class="cat-sidebar">\s*<div class="filter-group">\s*)(<li>)'
        html = re.sub(pat_start, r'\g<1><div class="filter-group-title">Danh Mục <i class="fas fa-chevron-up"></i></div>\n                        <ul class="filter-list">\n                            \g<2>', html)
        
        # 3. Find where that list ends (the next </div> after the <li>s) and close the </ul>
        # It's usually followed by <div class="filter-group"> for Thương Hiệu
        if '<ul class="filter-list">' in html and '</ul>' not in html.split('<div class="filter-group-title">Danh Mục')[1].split('<div class="filter-group">')[0]:
            # This means we added the <ul> but didn't close it before the next filter-group.
            # Usually the block looks like:
            # <li>...</li>
            # 
            # </div>
            pat_end = r'(</li>\s*)(</div>\s*<div class="filter-group">\s*<div class="filter-group-title">Thương Hiệu)'
            html = re.sub(pat_end, r'\g<1></ul>\n                    \g<2>', html)
            
            # What if that didn't match perfectly? Let's just find the closing </div> of the first filter-group.
            # We can use a simpler approach if the regex above fails:
            if '</ul>' not in html.split('<div class="filter-group-title">Thương Hiệu')[0][-200:]:
                # Fallback: find the first </div> after the injected <ul class="filter-list">
                pat_fallback = r'(<ul class="filter-list">.*?</li>\s*)(</div>)'
                html = re.sub(pat_fallback, r'\g<1></ul>\n                    \g<2>', html, flags=re.DOTALL)
        
        if html != orig_html:
            with codecs.open(fpath, 'w', 'utf-8') as f:
                f.write(html)
            count += 1
            print(f"Fixed layout in {fpath}")
    except Exception as e:
        print(f"Error {fpath}: {e}")

print(f"Successfully fixed {count} files!")
