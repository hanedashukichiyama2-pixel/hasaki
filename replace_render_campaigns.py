import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

NEW_RENDER = """window.renderCampaigns = function() {
            var cb = document.getElementById('camBodyList');
            if(!cb) return;
            
            cb.innerHTML = window.camData.map(function(c) {
                var roas = c.cost > 0 && c.rev > 0 ? (c.rev / c.cost).toFixed(2) + 'x' : '--';
                var roasColor = (c.cost > 0 && c.rev > 0 && (c.rev / c.cost) >= 4) ? '#e67e22' : '#8e44ad';
                var roasIcon = (c.cost > 0 && c.rev > 0 && (c.rev / c.cost) >= 4) ? '<i class="fas fa-fire" style="color:#e74c3c;"></i> ' : '';
                
                var stColor = c.status === 'Hoàn thành' ? '#27ae60' : (c.status === 'Đang diễn ra' ? '#f39c12' : '#34495e');
                var stBg = c.status === 'Hoàn thành' ? '#e8f8f5' : (c.status === 'Đang diễn ra' ? '#fef5e7' : '#f2f4f4');
                var bdg = '<span style="background:'+stBg+';color:'+stColor+';padding:6px 12px;border-radius:20px;font-weight:700;font-size:11px;letter-spacing:0.5px;">' + c.status + '</span>';
                
                return '<tr style="border-bottom:1px solid #f1f2f6; transition: background 0.2s;" onmouseover="this.style.background=\\'#fafafa\\'\" onmouseout="this.style.background=\\'transparent\\'" >' +
                       '<td style="padding:15px; vertical-align:middle;">' +
                           '<div style="display:flex; align-items:center;">' +
                               '<div style="width:40px;height:40px;background:linear-gradient(135deg, #e0eafc, #cfdef3);border-radius:8px;display:flex;align-items:center;justify-content:center;color:#2980b9;margin-right:12px;font-size:16px;flex-shrink:0;"><i class="fas fa-bullhorn"></i></div>' +
                               '<div><strong style="color:#2c3e50;font-size:14px;display:block;margin-bottom:2px;">' + c.name + '</strong>' +
                               '<span style="color:#7f8c8d;font-size:11px;font-weight:600;letter-spacing:0.5px;">#'+c.id+'</span></div>' +
                           '</div>' +
                       '</td>' +
                       '<td style="padding:15px;color:#666;font-size:13px;vertical-align:middle;"><i class="far fa-calendar-alt" style="margin-right:5px;color:#95a5a6;"></i>' + c.time + '</td>' +
                       '<td style="padding:15px;text-align:center;vertical-align:middle;"><span style="background:#f4f6f8;color:#2c3e50;padding:4px 10px;border-radius:6px;font-weight:700;font-size:13px;"><i class="fas fa-users" style="color:#bdc3c7;margin-right:5px;"></i>' + c.count + ' KOLs</span></td>' +
                       '<td style="padding:15px;color:#e74c3c;font-weight:700;font-size:14px;vertical-align:middle;"><i class="fas fa-money-check-alt" style="margin-right:5px;opacity:0.6;"></i>' + c.cost.toLocaleString() + ' Tr</td>' +
                       '<td style="padding:15px;color:#27ae60;font-weight:800;font-size:15px;vertical-align:middle;"><i class="fas fa-wallet" style="margin-right:5px;opacity:0.6;"></i>' + c.rev.toLocaleString() + ' Tr</td>' +
                       '<td style="padding:15px;color:'+roasColor+';font-weight:800;font-size:14px;vertical-align:middle;">' + roasIcon + roas + '</td>' +
                       '<td style="padding:15px;vertical-align:middle;">' + bdg + '</td>' +
                       '<td style="padding:15px;text-align:right;vertical-align:middle;">' +
                           '<div style="display:flex;gap:5px;justify-content:flex-end;">' +
                               '<button class="btn-sm btn-blue" style="padding:6px 10px;border-radius:6px;background:#f0f5ff;color:#3498db;border:none;cursor:pointer;" title="Chỉnh sửa"><i class="fas fa-edit"></i></button>' +
                               '<button class="btn-sm" style="padding:6px 10px;border-radius:6px;background:#fef5e7;color:#e67e22;border:none;cursor:pointer;font-weight:600;"><i class="fas fa-chart-pie" style="margin-right:4px;"></i> Báo cáo</button>' +
                           '</div>' +
                       '</td></tr>';
            }).join('');
        }"""

match = re.search(r'function renderCampaigns\(\) \{.*?\n        \}', text, re.DOTALL)
if match:
    text = text[:match.start()] + NEW_RENDER + text[match.end():]

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Forcefully overwrote renderCampaigns and pushed to VPS!')
