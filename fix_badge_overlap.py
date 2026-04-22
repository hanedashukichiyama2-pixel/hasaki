import glob
import codecs

for filepath in glob.glob(r'c:\xampp\htdocs\hasaki\*.html'):
    with codecs.open(filepath, 'r', 'utf-8') as f:
        html = f.read()

    new_html = html.replace('class="product-badge"', 'class="product-badge-discount"')

    if new_html != html:
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.write(new_html)
        print(f'Fixed {filepath}')
print('All files updated.')
