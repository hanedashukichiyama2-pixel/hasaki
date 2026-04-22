import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

HTML_MODAL = """
    <!-- KOL PROFILE FULLSCREEN MODAL -->
    <div class="modal-overlay" id="modalKolProfile">
        <div class="modal-content" style="max-width:900px; width:95%; height:90vh; display:flex; flex-direction:column; padding:0; overflow:hidden;">
            <div class="modal-header" style="padding:15px 25px; background:var(--primary-color); color:white; border-radius:8px 8px 0 0;">
                <h3 id="kpTitle" style="color:white;margin:0;">Chi tiết KOL/KOC</h3>
                <span class="modal-close" style="color:white;opacity:0.8;" onclick="closeModal('modalKolProfile')">&times;</span>
            </div>
            
            <div style="background:#fff; border-bottom:1px solid #eee; display:flex; padding:0 25px;">
                <div class="kp-tab active" onclick="switchKpTab(0)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid var(--primary-color); color:var(--primary-color);">Thông tin KOL</div>
                <div class="kp-tab" onclick="switchKpTab(1)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid transparent; color:#666;">Chiến dịch</div>
                <div class="kp-tab" onclick="switchKpTab(2)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid transparent; color:#666;">Hiệu quả</div>
                <div class="kp-tab" onclick="switchKpTab(3)" style="padding:15px 20px; font-weight:600; cursor:pointer; border-bottom:3px solid transparent; color:#666;">Thanh toán</div>
            </div>

            <div class="modal-body" style="flex:1; overflow-y:auto; padding:25px; background:#f4f6f8;">
                <!-- TAB 0: PROFILE OVERVIEW -->
                <div class="kp-content" id="kpTab0">
                    <div style="display:flex; justify-content:center;">
                        <div style="width:100%; max-width:600px; background:#fff; padding:30px; border-radius:12px; text-align:center; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                            <img id="kpAvatar" src="" style="width:120px;height:120px;border-radius:50%;object-fit:cover;border:4px solid #eee;margin-bottom:15px;">
                            <h3 id="kpName" style="font-size:24px;margin-bottom:5px;color:#2c3e50;"></h3>
                            <div id="kpId" style="color:#7f8c8d;font-size:14px;margin-bottom:10px;"></div>
                            <div id="kpPlatform" style="background:#f1f2f6; display:inline-block; padding:6px 15px; border-radius:20px; font-size:13px; font-weight:600; color:#333; margin-bottom:15px;"></div>
                            <p style="font-size:14px;color:#2980b9;word-break:break-all;margin-bottom:20px;"><i class="fas fa-link"></i> Mạng xã hội: <a href="#" target="_blank" id="kpLinkA" style="color:#2980b9;"></a></p>
                            <div id="kpStatusBdg" style="margin-bottom:20px;"></div>
                            
                            <div style="display:grid; grid-template-columns:1fr 1fr; gap:15px; text-align:left; border-top:1px solid #eee; padding-top:20px; font-size:14px; color:#555; line-height:1.6;">
                                <div><b style="color:#333;">Ngày gia nhập:</b> <span id="kpDate"></span></div>
                                <div><b style="color:#333;">Ngành hàng:</b> <span id="kpTag"></span></div>
                                <div style="grid-column: span 2;"><b style="color:#333;">Ghi chú nội bộ:</b><br><i id="kpNote"></i></div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- TAB 1: CAMPAIGNS -->
                <div class="kp-content" id="kpTab1" style="display:none;">
                    <div style="background:#fff; padding:25px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                        <h4 style="margin-bottom:15px; color:#2c3e50;"><i class="fas fa-list-alt"></i> Danh sách chiến dịch đã tham gia</h4>
                        <table style="width:100%; text-align:left; border-collapse:collapse;">
                            <thead>
                                <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px;">
                                    <th style="padding-bottom:10px;">Tên Chiến dịch</th>
                                    <th style="padding-bottom:10px;">Thời gian</th>
                                    <th style="padding-bottom:10px;">Vai trò</th>
                                    <th style="padding-bottom:10px;">Doanh thu Thu về</th>
                                </tr>
                            </thead>
                            <tbody id="kpCamTable" style="font-size:14px; color:#333;">
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- TAB 2: EFFICIENCY (CHART & ROI) -->
                <div class="kp-content" id="kpTab2" style="display:none;">
                    <div style="display:grid; grid-template-columns:1fr 1fr 1fr 1fr; gap:20px; margin-bottom:20px;">
                        <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #3498db;">
                            <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Followers Hiện Tại</div>
                            <div id="kpFol" style="font-size:24px; font-weight:800; color:#2c3e50;"></div>
                        </div>
                        <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #e74c3c;">
                            <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Tổng Doanh thu</div>
                            <div id="kpRev" style="font-size:24px; font-weight:800; color:#e74c3c;"></div>
                        </div>
                        <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #f1c40f;">
                            <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Tỷ suất ROI (Lợi nhuận)</div>
                            <div id="kpRoiBadge" style="font-size:24px; font-weight:800; color:#f39c12;"></div>
                        </div>
                        <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); border-left:4px solid #2ecc71;">
                            <div style="color:#7f8c8d; font-size:13px; margin-bottom:5px;">Lượt Clicks liên kết</div>
                            <div id="kpClk" style="font-size:24px; font-weight:800; color:#2ecc71;"></div>
                        </div>
                    </div>
                
                    <div style="background:#fff; padding:25px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                        <h4 style="margin-bottom:20px; color:#2c3e50;">Biểu đồ Lượt Click & Tỷ lệ chuyển đổi (6 tháng)</h4>
                        <div style="position:relative; height:350px; width:100%;">
                            <canvas id="kpChart"></canvas>
                        </div>
                    </div>
                </div>

                <!-- TAB 3: BILLING -->
                <div class="kp-content" id="kpTab3" style="display:none;">
                    <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; margin-bottom:20px;">
                         <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); text-align:center;">
                            <div style="color:#777;">Đã Thanh Toán (Giải ngân)</div>
                            <div id="kpCostTotal" style="font-size:24px; font-weight:700; color:#27ae60; margin-top:5px;"></div>
                         </div>
                         <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); text-align:center;">
                            <div style="color:#777;">Công nợ (Chưa trả)</div>
                            <div id="kpDebt" style="font-size:24px; font-weight:700; color:#e74c3c; margin-top:5px;">0 Tr</div>
                         </div>
                    </div>
                    <div style="background:#fff; padding:25px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                        <h4 style="margin-bottom:15px; color:#2c3e50;"><i class="fas fa-file-invoice-dollar"></i> Lịch sử Giao dịch</h4>
                        <table style="width:100%; text-align:left; border-collapse:collapse;">
                            <thead>
                                <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px;">
                                    <th style="padding-bottom:10px;">Số Chứng từ</th>
                                    <th style="padding-bottom:10px;">Ngày xác nhận</th>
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

JS_LOGIC = """
        // ===== KOL DEEP PROFILE 4-TAB LOGIC =====
        var currentKpChart = null;
        
        window.switchKpTab = function(idx) {
            var tabs = document.querySelectorAll('.kp-tab');
            var contents = document.querySelectorAll('.kp-content');
            for(var i=0; i<tabs.length; i++) {
                if(tabs[i]) {
                    tabs[i].classList.remove('active');
                    tabs[i].style.borderBottomColor = 'transparent';
                    tabs[i].style.color = '#666';
                }
                if(contents[i]) contents[i].style.display = 'none';
            }
            if(tabs[idx]) {
                tabs[idx].classList.add('active');
                tabs[idx].style.borderBottomColor = 'var(--primary-color)';
                tabs[idx].style.color = 'var(--primary-color)';
            }
            if(contents[idx]) contents[idx].style.display = 'block';
        };

        window.openKolProfile = function(idx) {
            var k = kolData[idx];
            
            document.getElementById('kpTitle').textContent = 'Hồ sơ chuyên sâu: ' + k.name;
            document.getElementById('kpAvatar').src = k.avatar || '#';
            document.getElementById('kpName').textContent = k.name;
            document.getElementById('kpId').textContent = 'ID: ' + (k.id||'--');
            
            var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
            document.getElementById('kpPlatform').innerHTML = '<i class="' + ic + '"></i> ' + k.platform + ' - (Hạng '+ (k.revenue>=200?'A':(k.revenue>=100?'B':'C')) +')';
            
            var linkEl = document.getElementById('kpLinkA');
            if(linkEl) {
                linkEl.href = 'https://' + (k.link||'hasaki.vn/aff');
                linkEl.textContent = k.link||'hasaki.vn/aff';
            }
            
            document.getElementById('kpStatusBdg').innerHTML = statusBadge(k.status||'Tiềm năng');
            document.getElementById('kpDate').textContent = k.startDate || 'Chưa xác định';
            document.getElementById('kpTag').textContent = k.tags || '--';
            document.getElementById('kpNote').textContent = k.note || 'Không có ghi chú';
            
            // Tab 2: Efficiency Base
            document.getElementById('kpFol').textContent = k.followers||0;
            document.getElementById('kpRev').textContent = (k.revenue||0) + ' Tr';
            document.getElementById('kpClk').textContent = (k.clicks||0).toLocaleString();
            
            var cp = k.totalPaid || 0;
            var roi = cp > 0 ? Math.round((k.revenue||0)/cp*100) : 0;
            var roiColor = roi > 300 ? '#27ae60' : (roi > 100 ? '#f39c12' : '#e74c3c');
            document.getElementById('kpRoiBadge').textContent = roi>0 ? roi+'%' : 'N/A';
            document.getElementById('kpRoiBadge').style.color = roiColor;
            
            // Tab 1: Fake Campaign History
            var camHtml = '';
            var camCount = k.campaigns || 0;
            if(camCount===0) {
                camHtml = '<tr><td colspan="4" style="padding:15px 0;text-align:center;color:#999;font-style:italic;">Chưa tham gia chiến dịch nào.</td></tr>';
            } else {
                for(var c=1; c<=camCount; c++) {
                    camHtml += '<tr style="border-bottom:1px solid #f9f9f9;">' +
                               '<td style="padding:12px 0;"><strong>Mega Sale ' + c + '/' + (2025 + Math.floor(Math.random()*2)) + '</strong></td>' +
                               '<td style="padding:12px 0;color:#666;">Tháng ' + (Math.floor(Math.random()*12)+1) + '</td>' +
                               '<td style="padding:12px 0;"><span style="background:#eee;padding:4px 10px;border-radius:12px;font-size:12px;">Đăng Bài/Video</span></td>' +
                               '<td style="padding:12px 0;color:#27ae60;font-weight:600;">+ ' + Math.floor((k.revenue||0)/camCount) + ' Tr</td></tr>';
                }
            }
            document.getElementById('kpCamTable').innerHTML = camHtml;
            
            // Tab 3: Billing
            document.getElementById('kpCostTotal').textContent = (k.totalPaid||0) + ' Tr';
            document.getElementById('kpDebt').textContent = k.revenue>0 && Math.random()>0.5 ? Math.floor(Math.random()*15+5) + ' Tr' : '0 Tr'; // random debt
            
            var billHtml = '';
            if(!k.totalPaid) {
                billHtml='<tr><td colspan="5" style="padding:15px 0;text-align:center;color:#999;font-style:italic;">Không có dữ liệu giao dịch.</td></tr>';
            }else{
                var tp = k.totalPaid || 0;
                var chunks = Math.ceil(tp / 10);
                for(var c=1; c<=chunks; c++){
                    var amt = (c===chunks) ? (tp - (chunks-1)*10) : 10;
                    billHtml += '<tr style="border-bottom:1px solid #f9f9f9;">' +
                               '<td style="padding:12px 0;font-weight:bold;">#TXN2600' + Math.floor(Math.random()*900+100) + '</td>' +
                               '<td style="padding:12px 0;color:#666;">T1/' + (2025 + Math.floor(Math.random()*2)) + '</td>' +
                               '<td style="padding:12px 0;">Thanh toán Booking phí</td>' +
                               '<td style="padding:12px 0;color:#e74c3c;font-weight:bold;">- ' + amt.toFixed(1) + ' Tr</td>' +
                               '<td style="padding:12px 0;"><span style="color:#27ae60;font-weight:600;"><i class="fas fa-check-circle"></i> Xong</span></td></tr>';
                }
            }
            document.getElementById('kpBillTable').innerHTML = billHtml;
            
            switchKpTab(0);
            openModal('modalKolProfile');
            
            // Draw Chart.js in Tab 2
            if(currentKpChart) { currentKpChart.destroy(); }
            
            var ctx = document.getElementById('kpChart').getContext('2d');
            var fakeViews = [0, 0, 0, 0, 0, 0];
            var fakeClicks= [0, 0, 0, 0, 0, 0];
            var baseClicks = (k.clicks||100)/6;
            
            for(var i=0; i<6; i++) {
                fakeClicks[i] = Math.floor(baseClicks * (0.5 + Math.random()*0.8));
                fakeViews[i] = Math.floor(fakeClicks[i] * 12 * (1 + Math.random()*0.5));
            }
            
            currentKpChart = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: ['T9', 'T10', 'T11', 'T12', 'T1', 'Hiên tại'],
                    datasets: [
                        {
                            label: 'Lượt Clicks ghi nhận',
                            data: fakeClicks,
                            borderColor: '#e74c3c',
                            backgroundColor: 'rgba(231,76,60,0.1)',
                            borderWidth: 2.5,
                            fill: true,
                            tension: 0.4
                        },
                        {
                            label: 'Lượt Tracking Reach (x10)',
                            data: fakeViews.map(function(v){ return v/10; }),
                            borderColor: '#3498db',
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
                    scales: { y: { beginAtZero: true } }
                }
            });
        };
"""

# Replace in file.
# We completely drop the old <!-- KOL PROFILE FULLSCREEN MODAL --> ... <!-- KOL RANK CONFIG MODAL -->
rx_modal = re.compile(r'<!-- KOL PROFILE FULLSCREEN MODAL -->.*?<!-- KOL RANK CONFIG MODAL -->', re.DOTALL)
if rx_modal.search(text):
    text = rx_modal.sub(HTML_MODAL + '\n    <!-- KOL RANK CONFIG MODAL -->', text)

rx_js = re.compile(r'// ===== KOL DEEP PROFILE LOGIC =====.*?window\.renderKaCompare = function', re.DOTALL)
if rx_js.search(text):
    text = rx_js.sub(JS_LOGIC.strip() + '\n\n        window.renderKaCompare = function', text)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print('SUCCESS')
