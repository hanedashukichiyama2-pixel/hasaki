import re
import codecs

fpaths = [r'c:\xampp\htdocs\hasaki\hang-moi-ve.html']

for fpath in fpaths:
    with codecs.open(fpath, 'r', 'utf-8') as f:
        html = f.read()

    html = html.replace('margin-top:3px;">XÀ</div>', 'margin-top:3px;">Xà Bông</div>')
    html = html.replace('margin-top:3px;">SỮA</div>', 'margin-top:3px;">Sữa Tắm</div>')

    with codecs.open(fpath, 'w', 'utf-8') as f:
        f.write(html)
        print(f"Updated {fpath}")
