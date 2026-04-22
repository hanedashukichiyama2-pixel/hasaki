import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. HTML MODAL
MODAL_HTML = """
    <!-- KOL PROFILE FULLSCREEN MODAL -->
    <div class="modal-overlay" id="modalKolProfile">
        <div class="modal-content" style="max-width:900px; width:95%; height:90vh; display:flex; flex-direction:column; padding:0; overflow:hidden;">
            <div class="modal-header" style="padding:15px 25px; background:var(--primary-color); color:white; border-radius:8px 8px 0 0;">
                <h3 id="kpTitle" style="color:white;margin:0;">Chi tiết KOL/KOC</h3>
                <span class="modal-close" style="color:white;opacity:0.8;" onclick="closeModal('modalKolProfile')">&times;</span>
            </div>
            
            <div style="background:#fff; border-bottom:1px solid #eee; display:flex; padding:0 25px;">
                <div class="kp-tab active" onclick="switchKpTab(0)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid var(--primary-color); color:var(--primary-color);">Tổng quan Hợp tác</div>
                <div class="kp-tab" onclick="switchKpTab(1)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid transparent; color:#666;">Thống kê Hiệu suất</div>
                <div class="kp-tab" onclick="switchKpTab(2)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid transparent; color:#666;">Lịch sử Thanh toán</div>
            </div>

            <div class="modal-body" style="flex:1; overflow-y:auto; padding:25px; background:#f4f6f8;">
                <!-- TAB 1: OVERVIEW -->
                <div class="kp-content" id="kpTab0">
                    <div style="display:flex; gap:25px;">
                        <!-- Left sidebar: Bio -->
                        <div style="flex:0 0 250px; background:#fff; padding:25px; border-radius:12px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.05); height:fit-content;">
                            <img id="kpAvatar" src="" style="width:110px;height:110px;border-radius:50%;object-fit:cover;border:3px solid #eee;margin-bottom:15px;">
                            <h3 id="kpName" style="font-size:22px;margin-bottom:5px;color:#2c3e50;"></h3>
                            <div id="kpId" style="color:#7f8c8d;font-size:13px;margin-bottom:10px;"></div>
                            <div id="kpPlatform" style="background:#f1f2f6; display:inline-block; padding:5px 12px; border-radius:20px; font-size:12px; font-weight:600; color:#333; margin-bottom:15px;"></div>
                            <p style="font-size:13px;color:#2980b9;word-break:break-all;margin-bottom:20px;"><i class="fas fa-link"></i> <a href="#" target="_blank" id="kpLinkA" style="color:#2980b9;"></a></p>
                            <div id="kpStatusBdg" style="margin-bottom:20px;"></div>
                            <div style="text-align:left; border-top:1px solid #eee; padding-top:15px; font-size:13px; color:#555; line-height:1.6;">
                                <div><b style="color:#333;">Ngày bắt đầu:</b> <span id="kpDate"></span></div>
                                <div><b style="color:#333;">Ngành hàng:</b> <span id="kpTag"></span></div>
                                <div style="margin-top:10px;"><b style="color:#333;">Ghi chú nội bộ:</b><br><i id="kpNote"></i></div>
                            </div>
                        </div>

                        <!-- Right area -->
                        <div style="flex:1; display:flex; flex-direction:column; gap:20px;">
                            <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px;">
                                <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #3498db;">
                                    <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Followers (Cộng đồng)</div>
                                    <div id="kpFol" style="font-size:30px; font-weight:800; color:#2c3e50;"></div>
                                </div>
                                <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #e74c3c;">
                                    <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Tổng doanh thu mang lại</div>
                                    <div id="kpRev" style="font-size:30px; font-weight:800; color:#2c3e50;"></div>
                                </div>
                                <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #f1c40f;">
                                    <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Engagement Rate (ER)</div>
                                    <div id="kpEr" style="font-size:30px; font-weight:800; color:#2c3e50;"></div>
                                </div>
                                <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #2ecc71;">
                                    <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Lượt Clicks liên kết</div>
                                    <div id="kpClk" style="font-size:30px; font-weight:800; color:#2c3e50;"></div>
                                </div>
                            </div>

                            <div style="background:#fff; padding:25px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                                <h4 style="margin-bottom:15px; color:#2c3e50;"><i class="fas fa-list-alt"></i> Lịch sử Campaign</h4>
                                <table style="width:100%; text-align:left; border-collapse:collapse;">
                                    <thead>
                                        <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px;">
                                            <th style="padding-bottom:10px;">Tên Campaign</th>
                                            <th style="padding-bottom:10px;">Thời gian</th>
                                            <th style="padding-bottom:10px;">Format (Nội dung)</th>
                                            <th style="padding-bottom:10px;">Thành tích</th>
                                        </tr>
                                    </thead>
                                    <tbody id="kpCamTable" style="font-size:14px; color:#333;">
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- TAB 2: CHART -->
                <div class="kp-content" id="kpTab1" style="display:none;">
                    <div style="background:#fff; padding:25px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                        <h4 style="margin-bottom:20px; color:#2c3e50;">Biểu đồ Lượt Click & Tỷ lệ chuyển đổi (6 tháng)</h4>
                        <div style="position:relative; height:400px; width:100%;">
                            <canvas id="kpChart"></canvas>
                        </div>
                    </div>
                </div>

                <!-- TAB 3: BILLING -->
                <div class="kp-content" id="kpTab2" style="display:none;">
                    <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:20px; margin-bottom:20px;">
                         <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); text-align:center;">
                            <div style="color:#777;">Chi phí Tiêu chuẩn (Post/Video)</div>
                            <div id="kpCostPost" style="font-size:22px; font-weight:700; color:#e67e22; margin-top:5px;"></div>
                         </div>
                         <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); text-align:center;">
                            <div style="color:#777;">Tổng đã Giải ngân (VNĐ)</div>
                            <div id="kpCostTotal" style="font-size:22px; font-weight:700; color:#c0392b; margin-top:5px;"></div>
                         </div>
                         <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); text-align:center;">
                            <div style="color:#777;">Công nợ Tồn đọng</div>
                            <div style="font-size:22px; font-weight:700; color:#27ae60; margin-top:5px;">0 Tr</div>
                         </div>
                    </div>
                    <div style="background:#fff; padding:25px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                        <h4 style="margin-bottom:15px; color:#2c3e50;"><i class="fas fa-file-invoice-dollar"></i> Lịch sử Giao dịch</h4>
                        <table style="width:100%; text-align:left; border-collapse:collapse;">
                            <thead>
                                <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px;">
                                    <th style="padding-bottom:10px;">ID Giao dịch</th>
                                    <th style="padding-bottom:10px;">Ngày TT</th>
                                    <th style="padding-bottom:10px;">Ghi chú</th>
                                    <th style="padding-bottom:10px;">Số tiền</th>
                                    <th style="padding-bottom:10px;">Trạng thái</th>
                                </tr>
                            </thead>
                            <tbody id="kpBillTable" style="font-size:14px; color:#333;">
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </div>
    </div>
"""

# 2. JS LOGIC
JS_LOGIC = """
        // ===== KOL DEEP PROFILE LOGIC =====
        var currentKpChart = null;
        
        window.switchKpTab = function(idx) {
            var tabs = document.querySelectorAll('.kp-tab');
            var contents = document.querySelectorAll('.kp-content');
            for(var i=0; i<tabs.length; i++) {
                tabs[i].classList.remove('active');
                tabs[i].style.borderBottomColor = 'transparent';
                tabs[i].style.color = '#666';
                if(contents[i]) contents[i].style.display = 'none';
            }
            tabs[idx].classList.add('active');
            tabs[idx].style.borderBottomColor = 'var(--primary-color)';
            tabs[idx].style.color = 'var(--primary-color)';
            if(contents[idx]) contents[idx].style.display = 'block';
        };

        window.openKolProfile = function(idx) {
            var k = kolData[idx];
            
            document.getElementById('kpTitle').textContent = 'Quản trị Hồ sơ: ' + k.name;
            document.getElementById('kpAvatar').src = k.avatar || '#';
            document.getElementById('kpName').textContent = k.name;
            document.getElementById('kpId').textContent = 'ID: ' + (k.id||'--');
            
            var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
            document.getElementById('kpPlatform').innerHTML = '<i class="' + ic + '"></i> ' + k.platform + ' - ' + k.rank;
            
            document.getElementById('kpLinkA').href = 'https://' + k.link;
            document.getElementById('kpLinkA').textContent = k.link;
            
            document.getElementById('kpStatusBdg').innerHTML = statusBadge(k.status);
            document.getElementById('kpDate').textContent = k.startDate || 'Chưa xác định';
            document.getElementById('kpTag').textContent = k.tags || '--';
            document.getElementById('kpNote').textContent = k.note || 'Không có ghi chú';
            
            document.getElementById('kpFol').textContent = k.followers;
            document.getElementById('kpRev').textContent = (k.revenue||0) + ' Tr';
            document.getElementById('kpEr').textContent = k.er || '--';
            document.getElementById('kpClk').textContent = (k.clicks||0).toLocaleString();
            
            // Generate Fake Campaign History based on campaigns count
            var camHtml = '';
            var camCount = k.campaigns || 0;
            if(camCount===0) {
                camHtml = '<tr><td colspan="4" style="padding:15px 0;color:#999;font-style:italic;">Chưa tham gia chiến dịch nào.</td></tr>';
            } else {
                for(var c=1; c<=camCount; c++) {
                    camHtml += '<tr style="border-bottom:1px solid #f9f9f9;">' +
                               '<td style="padding:12px 0;"><strong>Mega Sale ' + c + '/' + (2025 + Math.floor(Math.random()*2)) + '</strong></td>' +
                               '<td style="padding:12px 0;color:#666;">Tháng ' + (Math.floor(Math.random()*12)+1) + '</td>' +
                               '<td style="padding:12px 0;"><span style="background:#eee;padding:3px 8px;border-radius:10px;font-size:12px;">Review Video</span></td>' +
                               '<td style="padding:12px 0;color:#27ae60;font-weight:600;">+ ' + Math.floor((k.revenue||0)/camCount) + ' Tr</td></tr>';
                }
            }
            document.getElementById('kpCamTable').innerHTML = camHtml;
            
            // Tab 3 Billing
            document.getElementById('kpCostPost').textContent = (k.costPerPost||0) + ' Tr';
            document.getElementById('kpCostTotal').textContent = (k.totalPaid||0) + ' Tr';
            
            var billHtml = '';
            if(!k.totalPaid) {
                billHtml='<tr><td colspan="5" style="padding:15px 0;color:#999;font-style:italic;">Chưa có giao dịch.</td></tr>';
            }else{
                var tp = k.totalPaid || 0;
                var chunks = Math.ceil(tp / 10); // fake chunks
                for(var c=1; c<=chunks; c++){
                    var amt = (c===chunks) ? (tp - (chunks-1)*10) : 10;
                    billHtml += '<tr style="border-bottom:1px solid #f9f9f9;">' +
                               '<td style="padding:12px 0;">#TXN2600' + Math.floor(Math.random()*900+100) + '</td>' +
                               '<td style="padding:12px 0;color:#666;">T1/' + (2025 + Math.floor(Math.random()*2)) + '</td>' +
                               '<td style="padding:12px 0;">Thanh toán lượt booking</td>' +
                               '<td style="padding:12px 0;color:#e74c3c;">- ' + amt.toFixed(1) + ' Tr</td>' +
                               '<td style="padding:12px 0;"><span style="color:#27ae60;font-weight:600;"><i class="fas fa-check-circle"></i> Đã CK</span></td></tr>';
                }
            }
            document.getElementById('kpBillTable').innerHTML = billHtml;
            
            switchKpTab(0);
            openModal('modalKolProfile');
            
            // Draw Chart.js randomly based on KOL
            if(currentKpChart) { currentKpChart.destroy(); }
            
            var ctx = document.getElementById('kpChart').getContext('2d');
            var fakeViews = [0, 0, 0, 0, 0, 0];
            var fakeClicks= [0, 0, 0, 0, 0, 0];
            var baseClicks = (k.clicks||100)/6;
            
            for(var i=0; i<6; i++) {
                fakeClicks[i] = Math.floor(baseClicks * (0.5 + Math.random()));
                fakeViews[i] = Math.floor(fakeClicks[i] * 12 * (1 + Math.random()));
            }
            
            currentKpChart = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: ['T10', 'T11', 'T12', 'T1', 'T2', 'Nay'],
                    datasets: [
                        {
                            label: 'Lượt Clicks liên kết',
                            data: fakeClicks,
                            borderColor: '#3498db',
                            backgroundColor: 'rgba(52,152,219,0.1)',
                            borderWidth: 2,
                            fill: true,
                            tension: 0.4
                        },
                        {
                            label: 'Lượt Views/Impression (x10)',
                            data: fakeViews.map(function(v){ return v/10; }),
                            borderColor: '#95a5a6',
                            borderDash: [5, 5],
                            borderWidth: 2,
                            fill: false,
                            tension: 0.4
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { position: 'top' } },
                    scales: {
                        y: { beginAtZero: true }
                    }
                }
            });
        };
"""

if 'modalKolProfile' not in text:
    text = text.replace('</body>', MODAL_HTML + '\n</body>')
if 'window.switchKpTab = function' not in text:
    text = text.replace('    </script>\n\n    <!-- VIEW ORDER MODAL -->', JS_LOGIC + '    </script>\n\n    <!-- VIEW ORDER MODAL -->')

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Deep Profile Modal Injection Done")

