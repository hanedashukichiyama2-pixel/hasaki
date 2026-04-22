import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

print("PAGES:")
for match in re.finditer(r'<div[^>]*class="[^"]*page[^"]*"[^>]*id="([^"]+)"', text):
    print(" -", match.group(1))

print("SWITCHPAGE ACTIONS:")
for match in re.finditer(r"switchPage\('([^']+)'", text):
    print(" -", match.group(1))
