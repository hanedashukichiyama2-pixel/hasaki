import codecs
fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

text = text.replace('<div class="page" id="page-kol-campaign" style="display:none;">', '<div class="page" id="page-kol-campaign">')
text = text.replace('<div class="page" id="page-kol-analytics" style="display:none;">', '<div class="page" id="page-kol-analytics">')

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed to VPS!')
