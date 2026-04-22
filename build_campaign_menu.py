import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Update MENU
MENU_OLD = """<a href="#" class="nav-item" onclick="switchPage('page-kol', this)"><i class="fas fa-users"></i> KOL/KOC</a>"""
MENU_NEW = """<a href="#" class="nav-item" onclick="switchPage('page-kol', this)"><i class="fas fa-users"></i> Danh sách KOL/KOC</a>
            <a href="#" class="nav-item" onclick="switchPage('page-kol-campaign', this)"><i class="fas fa-bullhorn"></i> Chiến dịch KOL</a>"""

if MENU_OLD in text:
    text = text.replace(MENU_OLD, MENU_NEW)

# Change "Phân tích KOL" to "Hiệu quả KOL (Analytics)"
ANALYTICS_MENU = """<a href="#" class="nav-item" onclick="switchPage('page-kol-analytics', this)"><i class="fas fa-chart-line"></i> Phân tích KOL</a>"""
if ANALYTICS_MENU in text:
    text = text.replace(ANALYTICS_MENU, """<a href="#" class="nav-item" onclick="switchPage('page-kol-analytics', this)"><i class="fas fa-chart-line"></i> Hiệu quả KOL</a>""")

# 2. Add #page-kol-campaign
CAMPAIGN_HTML = """
            <!-- KOL CAMPAIGN PAGE -->
            <div class="page" id="page-kol-campaign" style="display:none;">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
                    <h2 style="color:#2c3e50;"><i class="fas fa-bullhorn" style="margin-right:8px;"></i>Quản lý Chiến dịch KOL</h2>
                    <button class="btn-sm btn-success" style="padding:10px 15px; font-weight:600;"><i class="fas fa-plus"></i> Tạo Chiến Dịch Mới</button>
                </div>
                
                <div style="background:#fff; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); padding:25px;">
                    <table style="width:100%; border-collapse:collapse; text-align:left;">
                        <thead>
                            <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px; text-transform:uppercase;">
                                <th style="padding:15px 10px;">ID & Tên Chiến Dịch</th>
                                <th style="padding:15px 10px;">Khung thời gian</th>
                                <th style="padding:15px 10px;text-align:center;">Số lượng KOL</th>
                                <th style="padding:15px 10px;">Tổng chi phí (Phân bổ)</th>
                                <th style="padding:15px 10px;">Doanh thu Thu về</th>
                                <th style="padding:15px 10px;">ROAS</th>
                                <th style="padding:15px 10px;">Trạng thái</th>
                                <th style="padding:15px 10px;text-align:right;">Hành động</th>
                            </tr>
                        </thead>
                        <tbody id="camBodyList" style="font-size:14px; color:#333;">
                        </tbody>
                    </table>
                </div>
            </div>
"""

# Insert before `<!-- USERS PAGE -->`
if 'id="page-kol-campaign"' not in text:
    text = text.replace('<!-- USERS PAGE -->', CAMPAIGN_HTML + '\n            <!-- USERS PAGE -->')

# 3. Add JS Logic 
CAMPAIGN_JS = """
        // ===== KOL CAMPAIGN MANAGEMENT LOGIC =====
        var camData = [
            { id:'C01', name: 'Mega Sale 12.12 Cuối Năm', time: '12/12/2025 - 15/12/2025', count: 12, cost: 180, rev: 1450, status: 'Hoàn thành' },
            { id:'C02', name: 'Tết Nguyên Đán rộn ràng 2026', time: '10/01/2026 - 28/01/2026', count: 15, cost: 350, rev: 2100, status: 'Hoàn thành' },
            { id:'C03', name: 'Quốc Tế Phụ Nữ 8/3', time: '01/03/2026 - 08/03/2026', count: 9, cost: 125, rev: 450, status: 'Hoàn thành' },
            { id:'C04', name: 'Bùng Nổ Mùa Hè', time: '01/05/2026 - 31/05/2026', count: 5, cost: 80, rev: 150, status: 'Đang diễn ra' },
            { id:'C05', name: 'Lễ Hội Sắc Đẹp Back to School', time: '15/08/2026 - 05/09/2026', count: 20, cost: 400, rev: 0, status: 'Sắp tới' }
        ];

        function renderCampaigns() {
            var cb = document.getElementById('camBodyList');
            if(!cb) return;
            
            cb.innerHTML = camData.map(function(c) {
                var roas = c.cost > 0 && c.rev > 0 ? (c.rev / c.cost).toFixed(1) + 'x' : '--';
                
                var stColor = c.status === 'Hoàn thành' ? '#27ae60' : (c.status === 'Đang diễn ra' ? '#f39c12' : '#888');
                var stBg = c.status === 'Hoàn thành' ? '#e8f8f5' : (c.status === 'Đang diễn ra' ? '#fef5e7' : '#f9f9f9');
                var bdg = '<span style="background:'+stBg+';color:'+stColor+';padding:4px 10px;border-radius:12px;font-weight:600;font-size:12px;">' + c.status + '</span>';
                
                return '<tr style="border-bottom:1px solid #f1f2f6;">' +
                       '<td style="padding:15px 10px;"><strong style="color:#2c3e50;font-size:15px;">' + c.name + '</strong><br><span style="color:#888;font-size:11px;">#'+c.id+'</span></td>' +
                       '<td style="padding:15px 10px;color:#666;">' + c.time + '</td>' +
                       '<td style="padding:15px 10px;text-align:center;"><span style="background:#e8eff5;color:#2980b9;padding:4px 10px;border-radius:20px;font-weight:bold;">' + c.count + ' KOLs</span></td>' +
                       '<td style="padding:15px 10px;color:#e74c3c;font-weight:600;">' + c.cost + ' Tr</td>' +
                       '<td style="padding:15px 10px;color:#27ae60;font-weight:800;font-size:15px;">' + c.rev + ' Tr</td>' +
                       '<td style="padding:15px 10px;color:#8e44ad;font-weight:700;">' + roas + '</td>' +
                       '<td style="padding:15px 10px;">' + bdg + '</td>' +
                       '<td style="padding:15px 10px;text-align:right;">' +
                       '<button class="btn-sm btn-blue" style="padding:5px 8px;font-size:11px;"><i class="fas fa-edit"></i></button>' +
                       '<button class="btn-sm btn-warning" style="padding:5px 8px;font-size:11px;margin-left:5px;"><i class="fas fa-chart-line"></i> Report</button>' +
                       '</td></tr>';
            }).join('');
        }
"""
if 'var camData =' not in text:
    idx = text.rfind('</script>')
    if idx != -1:
        text = text[:idx] + CAMPAIGN_JS + '\n' + text[idx:]

# Need to make sure `renderCampaigns()` is called when DOM loads.
rx_domload = re.compile(r'document\.addEventListener\(\'DOMContentLoaded\', function\(\) \{.*?(?=setTimeout\(renderKols)', re.DOTALL)
if rx_domload.search(text):
    text = rx_domload.sub(rx_domload.search(text).group(0) + '            setTimeout(renderCampaigns, 100);\n', text)
else:
    # Backup
    text = text.replace('setTimeout(renderKols, 100);', 'setTimeout(renderKols, 100);\n            setTimeout(renderCampaigns, 100);')

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print('SUCCESS')
