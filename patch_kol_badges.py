import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Update renderKaDashboard to assign k.rankIcon
old_assign = 'k.rankColor = window.tierSettings[i].color;'
new_assign = 'k.rankColor = window.tierSettings[i].color; k.rankIcon = window.tierSettings[i].icon;'
if 'k.rankIcon = ' not in text:
    text = text.replace(old_assign, new_assign)

# 2. Update renderKols to use k.rankColor and k.rankIcon
old_badge = r"var bg = k\.rank==='Diamond[^;]+;"
new_badge = "var bg = k.rankColor || '#bdc3c7';"
text = re.sub(old_badge, new_badge, text)

old_badge_span = r"var rankBadge = '<span style=\"background:' \+ bg \+ ';color:white;font-size:10px;padding:2px 6px;border-radius:10px;display:inline-block;margin-top:4px;\">' \+ \(k\.rank\|\|'Basic'\) \+ '</span>';"
new_badge_span = "var rnIcon = k.rankIcon ? '<i class=\"'+k.rankIcon+'\" style=\"margin-right:4px;font-size:9px;\"></i>' : '';\n                var rankBadge = '<span style=\"background:' + bg + ';color:white;font-size:10px;padding:3px 8px;border-radius:12px;display:inline-block;margin-top:4px;box-shadow:0 1px 2px rgba(0,0,0,0.1);font-weight:600;\">' + rnIcon + (k.rank||'Basic') + '</span>';"

text = re.sub(old_badge_span, new_badge_span, text)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed Global Badge Sync to VPS!')
