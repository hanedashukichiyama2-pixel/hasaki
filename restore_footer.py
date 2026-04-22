import codecs

with codecs.open(r'c:\xampp\htdocs\hasaki\ban-giao-hoan-chinh\index.html', 'r', 'utf-8') as f:
    backup_html = f.read()

# Find the exact start and end in backup_html
start_idx = backup_html.find('<!-- FOOTER -->')
end_idx = backup_html.find('<!-- DANH MỤC SẢN PHẨM -->')

if start_idx != -1 and end_idx != -1:
    footer_block = backup_html[start_idx:end_idx]
    
    with codecs.open(r'c:\xampp\htdocs\hasaki\index.html', 'r', 'utf-8') as f:
        target_html = f.read()
        
    start_target = target_html.find('<!-- DANH MỤC SẢN PHẨM -->')
    if start_target != -1:
        new_html = target_html[:start_target] + footer_block + target_html[start_target:]
        
        with codecs.open(r'c:\xampp\htdocs\hasaki\index.html', 'w', 'utf-8') as f:
            f.write(new_html)
        print("Restored footer perfectly via string slicing.")
    else:
        print("Could not find DANH MUC SAN PHAM in target.")
else:
    print(f"Could not find bounds: start={start_idx}, end={end_idx}")
