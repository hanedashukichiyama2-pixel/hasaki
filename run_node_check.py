import re
import subprocess

html = open(r'c:\xampp\htdocs\hasaki\admin.html', encoding='utf-8').read()
js_blocks = re.findall(r'<script.*?>(.*?)</script>', html, re.DOTALL)
js = '\n'.join(js_blocks)
open('test.js', 'w', encoding='utf-8').write(js)

print("Syntx check result:")
subprocess.run(['node', '-c', 'test.js'])
