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
    
    # Replace href pointing to the hotro link to include target="_blank"
    search_str = 'href="https://hotro.hasaki.vn/he-thong-cua-hang.html?is_spa=0&is_dermahair=0&district_id=0&province_id=0"'
    replace_str = search_str + ' target="_blank"'
    
    # In case it already has target="_blank", avoid duplicating
    if search_str in html and replace_str not in html:
        new_html = html.replace(search_str, replace_str)
        with codecs.open(filename, 'w', 'utf-8') as f:
            f.write(new_html)
        count += 1
        print(f"Added target_blank in {filename}")

print(f"Total files updated: {count}")
