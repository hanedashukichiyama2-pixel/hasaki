import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Update switchPage to save state
if 'localStorage.setItem(\'adminActivePage\'' not in text:
    text = re.sub(r'function switchPage\(id, el\) \{', r"function switchPage(id, el) {\n            localStorage.setItem('adminActivePage', id);", text, count=1)

# 2. Update showAdmin to load state
new_show = '''try { renderData(); } catch (e) { }
            setTimeout(function() {
                var saved = localStorage.getItem('adminActivePage');
                if(saved && saved !== 'dashboard') {
                    var menus = document.querySelectorAll('.menu-item');
                    var target = null;
                    menus.forEach(function(m) {
                        if(m.getAttribute('onclick') && m.getAttribute('onclick').indexOf("'" + saved + "'") !== -1) {
                            target = m;
                        }
                    });
                    if(target) switchPage(saved, target);
                    else switchPage(saved, null);
                }
            }, 600);
        }'''

if 'localStorage.getItem(\'adminActivePage\')' not in text:
    text = re.sub(r'try \{ renderData\(\); \} catch \(e\) \{ \}\s*\}', new_show, text, count=1)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed UI persistence to VPS!')
