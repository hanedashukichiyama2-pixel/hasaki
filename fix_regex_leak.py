import glob
import codecs
import re

count = 0
for fpath in glob.glob(r'C:\xampp\htdocs\hasaki\*.html'):
    try:
        with codecs.open(fpath, 'r', 'utf-8') as f:
            html = f.read()
        
        orig_html = html
        
        # Replace the literal regex groups that leaked
        html = html.replace('\\g<1>\\n', '')
        html = html.replace('\\g<1>\n', '')
        html = html.replace('\\g<3>', '')
        # Also catch just \g<1>
        html = html.replace('\\g<1>', '')
        
        if html != orig_html:
            with codecs.open(fpath, 'w', 'utf-8') as f:
                f.write(html)
            count += 1
            print(f"Cleaned {fpath}")
    except Exception as e:
        pass

print(f"Successfully cleaned {count} files of regex artifact leaks!")
