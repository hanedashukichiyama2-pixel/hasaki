import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Provide massive realistic mock data for camData
NEW_CAMDATA = """var camData = [
            { id:'C26-01', name: 'Tết Nguyên Đán rộn ràng 2026', time: '10/01/2026 - 28/01/2026', count: 42, cost: 850, rev: 4100, status: 'Hoàn thành' },
            { id:'C26-02', name: 'Lễ Tình Nhân 14/2 - Yêu Thương Gấp Đôi', time: '05/02/2026 - 14/02/2026', count: 18, cost: 200, rev: 890, status: 'Hoàn thành' },
            { id:'C26-03', name: 'Quốc Tế Phụ Nữ 8/3 - Tôn vinh phái đẹp', time: '01/03/2026 - 08/03/2026', count: 35, cost: 420, rev: 1850, status: 'Hoàn thành' },
            { id:'C26-04', name: 'Tháng Ba Rực Rỡ - Xả Kho Cuối Quý 1', time: '20/03/2026 - 31/03/2026', count: 10, cost: 120, rev: 450, status: 'Hoàn thành' },
            { id:'C26-05', name: 'Flash Sale 4.4 - Sinh Nhật KiotViet', time: '01/04/2026 - 05/04/2026', count: 25, cost: 300, rev: 1400, status: 'Hoàn thành' },
            { id:'C26-06', name: 'Chào Hè Bùng Nổ - Đón Nắng Rực Rỡ', time: '15/04/2026 - 15/05/2026', count: 15, cost: 250, rev: 670, status: 'Đang diễn ra' },
            { id:'C26-07', name: 'Mega Sale 5.5 - Mua Sắm Xuyên Lễ', time: '01/05/2026 - 05/05/2026', count: 30, cost: 500, rev: 1200, status: 'Đang diễn ra' },
            { id:'C26-08', name: 'Quốc Tế Thiếu Nhi 1/6 - Bé Vui Khỏe', time: '25/05/2026 - 02/06/2026', count: 8, cost: 100, rev: 0, status: 'Sắp tới' },
            { id:'C26-09', name: 'Flash Sale 6.6 - Chào Đoan Ngọ', time: '01/06/2026 - 07/06/2026', count: 20, cost: 350, rev: 0, status: 'Sắp tới' },
            { id:'C26-10', name: 'Lễ Hội Trăng Rằm - Trung Thu Đoàn Viên', time: '15/08/2026 - 25/08/2026', count: 45, cost: 900, rev: 0, status: 'Sắp tới' },
            { id:'C26-11', name: 'Back to School - Học Giỏi Xinh Tươi', time: '20/08/2026 - 10/09/2026', count: 28, cost: 450, rev: 0, status: 'Sắp tới' },
            { id:'C26-12', name: 'Mega Sale 9.9 - Sale Hết Cỡ', time: '01/09/2026 - 10/09/2026', count: 50, cost: 1100, rev: 0, status: 'Sắp tới' },
            { id:'C26-13', name: 'Black Friday 11.11 - Cơn Lốc Đen', time: '05/11/2026 - 12/11/2026', count: 60, cost: 1500, rev: 0, status: 'Sắp tới' },
            { id:'C26-14', name: 'Siêu Hội Mua Sắm Cuối Năm 12.12', time: '05/12/2026 - 15/12/2026', count: 75, cost: 2000, rev: 0, status: 'Sắp tới' },
            { id:'C26-15', name: 'Giáng Sinh Ấm Áp - Sale Sập Sàn', time: '18/12/2026 - 25/12/2026', count: 25, cost: 400, rev: 0, status: 'Sắp tới' }
        ];"""

cam_idx1 = text.find('var camData = [')
if cam_idx1 != -1:
    cam_idx2 = text.find('];', cam_idx1)
    text = text[:cam_idx1] + NEW_CAMDATA + text[cam_idx2+2:]
else:
    print('Failed to find var camData')


# 2. Update renderCampaigns and ensure it is globally accessible!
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
                
                return '<tr style="border-bottom:1px solid #f1f2f6; transition: background 0.2s;" onmouseover="this.style.background=\\'#fafafa\\'" onmouseout="this.style.background=\\'transparent\\'" >' +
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

# Actually we should also rename the old function to not conflict. Or replace it.
ren_idx1 = text.find('function renderCampaigns() {')
if ren_idx1 != -1:
    old_end = text.find(' // End renderCampaigns')
    if old_end == -1: 
        old_end = text.find('function renderKols', ren_idx1)
    if old_end != -1:
        text = text[:ren_idx1] + NEW_RENDER + '\n\n        ' + text[old_end:]

# Forcefully link window.camData and add an execution trigger safely at the bottom script
if 'window.camData = camData;' not in text:
    text = text.replace('var camData = [', 'window.camData = [')
    # wait, if I used NEW_CAMDATA which has var camData, I should just map 'var camData =' to 'window.camData =' there
    text = text.replace('var camData = [', 'window.camData = [')

# Safely inject the robust timeout executor so it ALWAYS builds the UI on load.
if 'setTimeout(window.renderCampaigns, 200)' not in text:
    # Just append it before the final </script>
    script_end = text.rfind('</script>')
    text = text[:script_end] + '\n        setTimeout(function(){ if(window.renderCampaigns) window.renderCampaigns(); }, 200);\n    ' + text[script_end:]


with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed Rich Campaign Mock Data to VPS!')
