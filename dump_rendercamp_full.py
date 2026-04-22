import codecs
import re

text = codecs.open(r'c:\xampp\htdocs\hasaki\admin.html', 'r', 'utf-8').read()

m = re.search(r'function renderCampaigns\(\)\s*\{.*?\n        \}', text, re.DOTALL)
if m:
    with codecs.open(r'c:\xampp\htdocs\hasaki\dump_rendercamp.txt', 'w', 'utf-8') as f:
        f.write(m.group(0))
