import codecs
text = codecs.open(r'c:\xampp\htdocs\hasaki\admin.html', 'r', 'utf-8').read()
import re
camp = re.search(r'<div class=\"page\" id=\"page-kol-campaign\".*?</div>\s*</div>', text, re.DOTALL)
if camp: print(camp.group(0)[:1500])
