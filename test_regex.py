import codecs
import re
import glob

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\*.html')
for f in html_files:
    if 'ban-giao-hoan-chinh' in f: continue
    content = codecs.open(f, 'r', 'utf-8-sig').read()
    
    cat_grid_pattern = r'(<section style="background:#f0f0f0;padding:30px 0;border-top:1px solid #ddd;">.*?<h4[^>]*>DANH MỤC SẢN PHẨM</h4>.*?</section>)'
    match = re.search(cat_grid_pattern, content, re.DOTALL)
    if match:
        print(f"MATCHED: {f} -> length {len(match.group(1))}")
    else:
        print(f"FAILED TO MATCH: {f}")
