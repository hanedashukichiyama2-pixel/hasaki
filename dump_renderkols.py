import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

idx = text.find('function renderKols() {')
if idx != -1:
    with codecs.open(r'c:\xampp\htdocs\hasaki\dump_renderkols.txt', 'w', 'utf-8') as f:
        f.write(text[idx:idx+3000])
