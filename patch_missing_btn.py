import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Inject the settings button exactly after the heading text
if 'openTierConfig()' not in text.split('<!-- KOL ANALYTICS PAGE -->')[1]:
    text = text.replace('Phân rã Năng lực hiện tại', 'Phân rã Năng lực hiện tại <button class="btn-sm btn-blue" onclick="openTierConfig()" style="float:right;font-size:11px;padding:4px 8px;margin-top:-2px;cursor:pointer;"><i class="fas fa-cog"></i> Cấu hình Bậc</button>')
    text = text.replace('Cơ cấu Cấp bậc KOL</h4>', 'Cơ cấu Cấp bậc KOL <button class="btn-sm btn-blue" onclick="openTierConfig()" style="float:right;font-size:11px;padding:4px 8px;margin-top:-4px;cursor:pointer;"><i class="fas fa-cog"></i> Cấu hình</button></h4>')

# 2. Rename the columns
text = text.replace('Doanh thu dải', 'Phần Thưởng')
text = text.replace('>Sản lượng<', '>Phần Thưởng<')

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed button patch to VPS!')
