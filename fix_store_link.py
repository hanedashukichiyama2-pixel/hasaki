import glob
import codecs
import os
from pathlib import Path

# recursively find html files
files = list(Path(r'C:\xampp\htdocs\hasaki').rglob('*.html'))
count = 0
for filepath in files:
    filename = str(filepath)
    with codecs.open(filename, 'r', 'utf-8') as f:
        html = f.read()
    
    # Replace href pointing to he-thong-cua-hang.html
    new_html = html.replace(
        'href="he-thong-cua-hang.html"', 
        'href="https://hotro.hasaki.vn/he-thong-cua-hang.html?is_spa=0&is_dermahair=0&district_id=0&province_id=0"'
    )
    
    if new_html != html:
        with codecs.open(filename, 'w', 'utf-8') as f:
            f.write(new_html)
        count += 1
        print(f"Fixed {filename}")

print(f"Total files fixed: {count}")
