import glob
import codecs
import re

pat = r'function setHMVSort\(btn, key\)\s*\{[\s\S]*?\}'
    
new_func = '''function setHMVSort(btn, key) {
        document.querySelectorAll('[onclick^="setHMVSort"]').forEach(b => {
            b.style.color = '#555';
            b.style.borderBottom = 'none';
            b.style.fontWeight = '400';
        });
        btn.style.color = '#e74c3c';
        btn.style.borderBottom = '2px solid #e74c3c';
        btn.style.fontWeight = '600';
        
        // Custom sort filters could be applied here if data relies on JS
    }'''

for filepath in glob.glob(r'c:\xampp\htdocs\hasaki\*.html'):
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            html = f.read()

        new_html = re.sub(pat, new_func, html)

        if new_html != html:
            with codecs.open(filepath, 'w', 'utf-8') as f:
                f.write(new_html)
            print(f'Fixed JS sort in {filepath}')
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
print('DONE')
