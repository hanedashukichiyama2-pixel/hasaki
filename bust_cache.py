import glob
import re
import codecs

html_files = glob.glob(r'c:\xampp\htdocs\hasaki\**\*.html', recursive=True)
count = 0

for filepath in html_files:
    try:
        with codecs.open(filepath, 'r', 'utf-8-sig') as f:
            content = f.read()

        new_content = re.sub(r'href="assets/css/style\.css(\?v=[\d\.]+)?\"', 'href="assets/css/style.css?v=4.0"', content)
        
        if new_content != content:
            with codecs.open(filepath, 'w', 'utf-8-sig') as f:
                f.write(new_content)
            count += 1
    except Exception as e:
        print(f'Error on {filepath}: {e}')

print(f'Added CSS cache buster in {count} HTML files.')
