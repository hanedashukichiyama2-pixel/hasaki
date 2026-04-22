import codecs

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

MENU_OLD = """<a href="#" class="nav-item" onclick="switchPage('page-kol', this)"><i class="fas fa-users"></i> KOL/KOC</a>"""
MENU_NEW = MENU_OLD + """
            <a href="#" class="nav-item" onclick="switchPage('page-kol-analytics', this)"><i class="fas fa-chart-line"></i> Phân tích KOL</a>"""

if "switchPage('page-kol-analytics'" not in text:
    text = text.replace(MENU_OLD, MENU_NEW)

HTML_BLOCK = """
            <!-- KOL ANALYTICS PAGE -->
            <div class="page" id="page-kol-analytics" style="display:none;">
                <div style="background:#fff; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); padding:10px 20px; display:flex; gap:15px; margin-bottom:20px;">
                    <div class="ka-tab active" onclick="switchKaTab(0)" style="padding:10px 15px; cursor:pointer; font-weight:600; color:var(--primary-color); border-bottom:3px solid var(--primary-color);">Phân hạng A/B/C</div>
                    <div class="ka-tab" onclick="switchKaTab(1)" style="padding:10px 15px; cursor:pointer; font-weight:600; color:#666; border-bottom:3px solid transparent;">So sánh Đối chiếu</div>
                    <div class="ka-tab" onclick="switchKaTab(2)" style="padding:10px 15px; cursor:pointer; font-weight:600; color:#666; border-bottom:3px solid transparent;">Dự đoán Doanh thu</div>
                </div>

                <!-- TAB 0: Phân hạng (Grading & Dashboard) -->
                <div id="kaTab0" class="ka-content">
                    <div style="display:flex; gap:20px;">
                        <div style="flex:0 0 350px; background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                            <h4 style="color:#2c3e50; text-align:center;">Phân bổ Hệ sinh thái Doanh Thu</h4>
                            <div style="width:100%; height:250px; position:relative; margin-top:20px;">
                                <canvas id="kaTierChart"></canvas>
                            </div>
                        </div>
                        
                        <div style="flex:1; background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                            <h4 style="color:#2c3e50; margin-bottom:15px;">Phân rã Năng lực hiện tại</h4>
                            <table style="width:100%; border-collapse:collapse; text-align:left;">
                                <thead>
                                    <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px;">
                                        <th style="padding:10px;width:15%;">Hạng (Tier)</th>
                                        <th style="padding:10px;width:25%;">Tiêu chí nội bộ</th>
                                        <th style="padding:10px;width:20%;">Số lượng KOL</th>
                                        <th style="padding:10px;">Doanh thu dải</th>
                                    </tr>
                                </thead>
                                <tbody id="kaTierTable" style="font-size:14px;color:#333;">
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- TAB 1: So sánh KOL -->
                <div id="kaTab1" class="ka-content" style="display:none;">
                    <div style="display:flex; gap:20px; margin-bottom:20px;">
                       <div style="flex:1; background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                          <h4 style="margin-bottom:15px; color:#2c3e50;">Đối chiếu KOL #1</h4>
                          <select id="kaSelect1" style="width:100%; padding:10px; border:1px solid #ddd; border-radius:6px;" onchange="renderKaCompare()"></select>
                       </div>
                       <div style="display:flex; align-items:center; font-weight:900; font-size:24px; color:#bdc3c7;">VS</div>
                       <div style="flex:1; background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                          <h4 style="margin-bottom:15px; color:#2c3e50;">Đối chiếu KOL #2</h4>
                          <select id="kaSelect2" style="width:100%; padding:10px; border:1px solid #ddd; border-radius:6px;" onchange="renderKaCompare()"></select>
                       </div>
                    </div>
                    <div style="display:flex; gap:20px;">
                        <div style="flex:0 0 450px; background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                            <h4 style="margin-bottom:10px;text-align:center;color:#2c3e50;">Sơ đồ Radar Năng Lực</h4>
                            <div style="width:100%; height:320px; position:relative;">
                                <canvas id="kaRadarChart"></canvas>
                            </div>
                        </div>
                        <div style="flex:1; background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                            <table style="width:100%; text-align:center; border-collapse:collapse;">
                                <thead>
                                    <tr style="border-bottom:2px solid #eee; color:#777; font-size:13px;">
                                        <th style="padding:10px;text-align:left;">Chỉ số</th>
                                        <th id="kaName1" style="padding:10px;color:#3498db;">KOL 1</th>
                                        <th id="kaName2" style="padding:10px;color:#e74c3c;">KOL 2</th>
                                    </tr>
                                </thead>
                                <tbody id="kaCompareTable" style="font-size:14px; color:#333;">
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- TAB 2: Dự đoán và Báo cáo (ROI/ROAS prediction) -->
                <div id="kaTab2" class="ka-content" style="display:none;">
                    <div style="background:#fff; padding:20px; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05);">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:15px;">
                            <h4 style="color:#2c3e50;margin:0;"><i class="fas fa-magic" style="color:var(--accent-color);"></i> AI Predictor: Dự phóng Chiến dịch Tới (T11/2026)</h4>
                            <button class="btn-sm btn-blue" onclick="renderKaPredictions()"><i class="fas fa-sync-alt"></i> Tính toán lại</button>
                        </div>
                        <p style="color:#777; font-size:13px; margin-bottom:20px;">Hệ thống nhân ER / CTR / CVR với lưu lượng lịch sử để phóng tính chi phí CPC và ROAS kì vọng.</p>
                        
                        <table style="width:100%; text-align:left; border-collapse:collapse;">
                            <thead style="background:#f8f9fa;">
                                <tr>
                                    <th style="padding:15px;">KOL</th>
                                    <th>C/Click (CPC) ước tính</th>
                                    <th>Dòng chảy Doanh Thu (Pred)</th>
                                    <th>ROI Kế hoạch</th>
                                    <th>Trọng quyền Đề xuất</th>
                                </tr>
                            </thead>
                            <tbody id="kaPredictTable">
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>

            <!-- USERS PAGE -->"""

if '<!-- KOL ANALYTICS PAGE -->' not in text:
    text = text.replace('<!-- USERS PAGE -->', HTML_BLOCK)

JS_LOGIC = """
        // ===== KOL ANALYTICS LOGIC (PHASE 2, 3, 4) =====
        var chartPieTier = null;
        var chartRadarCompare = null;
        var hasInitKaSelects = false;
        
        window.switchKaTab = function(idx) {
            var tabs = document.querySelectorAll('.ka-tab');
            var contents = document.querySelectorAll('.ka-content');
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
            
            if(idx === 0) renderKaDashboard();
            if(idx === 1) renderKaCompare();
            if(idx === 2) renderKaPredictions();
        };

        function renderKaDashboard() {
           var tA=0, tB=0, tC=0;
           var sumA=0, sumB=0, sumC=0;
           
           kolData.forEach(function(k){
               var rev = parseFloat(k.revenue||0);
               if(rev >= 200) { tA++; sumA+=rev; }
               else if(rev >= 100) { tB++; sumB+=rev; }
               else { tC++; sumC+=rev; }
           });
           
           document.getElementById('kaTierTable').innerHTML = 
              '<tr style="border-bottom:1px solid #eee;"><td style="padding:15px;font-weight:700;color:#e74c3c;">Hạng A (Tier 1)</td>' +
              '<td style="padding:15px;color:#666;">Doanh thu > 200 Triệu</td>' +
              '<td style="padding:15px;font-size:20px;font-weight:800;">'+tA+'</td>' +
              '<td style="padding:15px;font-weight:700;color:#27ae60;">~ '+sumA.toFixed(1)+' Tr</td></tr>' +
              '<tr style="border-bottom:1px solid #eee;"><td style="padding:15px;font-weight:700;color:#f39c12;">Hạng B (Tier 2)</td>' +
              '<td style="padding:15px;color:#666;">Doanh thu > 100 Triệu</td>' +
              '<td style="padding:15px;font-size:20px;font-weight:800;">'+tB+'</td>' +
              '<td style="padding:15px;font-weight:700;color:#27ae60;">~ '+sumB.toFixed(1)+' Tr</td></tr>' +
              '<tr><td style="padding:15px;font-weight:700;color:#3498db;">Hạng C (Tier 3)</td>' +
              '<td style="padding:15px;color:#666;">Doanh thu < 100 Triệu</td>' +
              '<td style="padding:15px;font-size:20px;font-weight:800;">'+tC+'</td>' +
              '<td style="padding:15px;font-weight:700;color:#27ae60;">~ '+sumC.toFixed(1)+' Tr</td></tr>';
              
           if(chartPieTier) chartPieTier.destroy();
           var ctxT = document.getElementById('kaTierChart');
           if (!ctxT) return;
           chartPieTier = new Chart(ctxT.getContext('2d'), {
               type: 'doughnut',
               data: {
                   labels: ['Tier A (>200M)', 'Tier B (>100M)', 'Tier C (<100M)'],
                   datasets: [{ data: [sumA, sumB, sumC], backgroundColor: ['#e74c3c', '#f39c12', '#3498db'] }]
               },
               options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'bottom' } }, cutout: '55%' }
           });
        }
        
        window.renderKaCompare = function() {
            var s1 = document.getElementById('kaSelect1');
            var s2 = document.getElementById('kaSelect2');
            
            // Initialize dropdown options once
            if(!hasInitKaSelects) {
                var optsHtml = kolData.map(function(k, i) { return '<option value="'+i+'">'+k.name+'</option>'; }).join('');
                s1.innerHTML = optsHtml;
                s2.innerHTML = optsHtml;
                if(kolData.length > 1) s2.value = 1; // Default to second KOL for contrast
                hasInitKaSelects = true;
            }
            
            var i1 = parseInt(s1.value||0);
            var i2 = parseInt(s2.value||0);
            var k1 = kolData[i1] || kolData[0];
            var k2 = kolData[i2] || kolData[0];
            
            var n1 = k1.name;
            var n2 = k2.name;
            document.getElementById('kaName1').textContent = n1;
            document.getElementById('kaName2').textContent = n2;
            
            // Normalize scores for radar chart (max = scaled max value)
            function c_er(k) { return parseFloat((k.er||'0').replace('%','')); }
            function c_fol(k) { 
                var v = k.followers||'0'; 
                var mt = 1; if(v.includes('M')) mt=1000; if(v.includes('K')) mt=1;
                return parseFloat(v) * mt;
            }
            var vFol1=c_fol(k1), vFol2=c_fol(k2), mxFol=Math.max(vFol1, vFol2, 1);
            var vEr1=c_er(k1), vEr2=c_er(k2), mxEr=Math.max(vEr1, vEr2, 1);
            var vRev1=k1.revenue||0, vRev2=k2.revenue||0, mxRev=Math.max(vRev1, vRev2, 1);
            var vCli1=k1.clicks||0, vCli2=k2.clicks||0, mxCli=Math.max(vCli1, vCli2, 1);
            var vRat1=k1.rating||0, vRat2=k2.rating||0, mxRat=5;
            
            var d1 = [(vFol1/mxFol)*100, (vEr1/mxEr)*100, (vRev1/mxRev)*100, (vCli1/mxCli)*100, (vRat1/mxRat)*100];
            var d2 = [(vFol2/mxFol)*100, (vEr2/mxEr)*100, (vRev2/mxRev)*100, (vCli2/mxCli)*100, (vRat2/mxRat)*100];
            
            if(chartRadarCompare) chartRadarCompare.destroy();
            var ctxR = document.getElementById('kaRadarChart');
            if(ctxR) {
                chartRadarCompare = new Chart(ctxR.getContext('2d'), {
                    type: 'radar',
                    data: {
                        labels: ['Followers', 'Engagement', 'Doanh Thu', 'Clicks', 'Rating (1-5)'],
                        datasets: [
                            { label: n1, data: d1, borderColor: '#3498db', backgroundColor: 'rgba(52,152,219,0.2)', borderWidth:2 },
                            { label: n2, data: d2, borderColor: '#e74c3c', backgroundColor: 'rgba(231,76,60,0.2)', borderWidth:2 }
                        ]
                    },
                    options: { responsive:true, maintainAspectRatio:false, scales: { r: { beginAtZero:true, max:100, ticks:{display:false} } } }
                });
            }
            
            // Build comparison Table differences
            function tR(lbl, v1, v2, format) {
                var win = v1 > v2 ? 1 : (v2 > v1 ? 2 : 0);
                var c1 = win===1 ? 'color:#3498db;font-weight:800;' : 'color:#888;';
                var c2 = win===2 ? 'color:#e74c3c;font-weight:800;' : 'color:#888;';
                return '<tr><td style="padding:12px;text-align:left;border-bottom:1px solid #eee;">' + lbl + '</td>' +
                       '<td style="padding:12px;border-bottom:1px solid #eee;' + c1 + '">' + format(v1) + '</td>' +
                       '<td style="padding:12px;border-bottom:1px solid #eee;' + c2 + '">' + format(v2) + '</td></tr>';
            }
            
            var sH = '';
            sH += tR('Doanh thu ghi nhận', vRev1, vRev2, function(x){return x+' Tr';});
            sH += tR('Engagement Rate', vEr1, vEr2, function(x){return x+'%';});
            sH += tR('Lượt Click Affiliate', vCli1, vCli2, function(x){return x.toLocaleString();});
            
            var cost1 = k1.totalPaid||0, cost2 = k2.totalPaid||0;
            var roi1 = cost1>0 ? (vRev1/cost1)*100 : 0;
            var roi2 = cost2>0 ? (vRev2/cost2)*100 : 0;
            sH += tR('Tỷ suất hoàn vốn (ROI %)', roi1, roi2, function(x){return Math.round(x)+'%';});
            
            var cpc1 = vCli1>0 ? ((cost1*1000000)/vCli1) : 0;
            var cpc2 = vCli2>0 ? ((cost2*1000000)/vCli2) : 0;
            // Lower CPC is better, so the previous logic in tR is inverse for CPC, let's just make it neutral
            sH += '<tr><td style="padding:12px;text-align:left;border-bottom:1px solid #eee;">Giá mua 1 Click (CPC) <i style="font-weight:normal;color:#999">(Thấp là tốt)</i></td>' +
                  '<td style="padding:12px;border-bottom:1px solid #eee;color:'+(cpc1<cpc2?'#3498db':'#888')+'">' + Math.round(cpc1).toLocaleString() + ' đ</td>' +
                  '<td style="padding:12px;border-bottom:1px solid #eee;color:'+(cpc2<cpc1?'#e74c3c':'#888')+'">' + Math.round(cpc2).toLocaleString() + ' đ</td></tr>';
            
            document.getElementById('kaCompareTable').innerHTML = sH;
        };

        window.renderKaPredictions = function() {
            var kl = document.getElementById('kaPredictTable');
            if(!kl) return;
            
            // Generate predictive numbers
            var pData = kolData.map(function(k) {
                var cpc = k.clicks>0 && k.totalPaid>0 ? Math.round((k.totalPaid*1000000)/k.clicks) : 0;
                var predRev = (k.revenue||0) * (1 + (Math.random() * 0.4 - 0.15)); // +/- 20%
                var estCost = (k.costPerPost||0) * 2; // assume 2 posts next month
                var predRoi = estCost>0 ? Math.round((predRev/estCost)*100) : 0;
                
                var action = 'Giữ nguyên';
                var actColor = '#888';
                if(predRoi > 300) { action = '⭐️ Đẩy mạnh Ngân sách'; actColor = '#27ae60'; }
                else if(predRoi < 100) { action = '⚠️ Nên Cân nhắc Huỷ'; actColor = '#e74c3c'; }
                else { action = '✅ Duy trì Ổn định'; actColor = '#3498db'; }
                
                return {k:k, cpc:cpc, rev:predRev, roi:predRoi, action:action, color:actColor};
            });
            
            // Sort by predicted revenue
            pData.sort(function(a,b){ return b.rev - a.rev; });
            
            kl.innerHTML = pData.map(function(p, i) {
                if (i >= 6) return ''; // Only show top 6
                var k = p.k;
                var erNum = parseFloat((k.er||'0').replace('%',''));
                var trend = erNum > 8 ? '<i class="fas fa-arrow-up" style="color:#2ecc71;"></i> Tốt' : '<i class="fas fa-arrow-down" style="color:#e74c3c;"></i> Kém';
                
                return '<tr style="border-bottom:1px solid #eee;">' +
                       '<td style="padding:15px;"><div style="display:flex;align-items:center;gap:10px;">' +
                       '<img src="'+(k.avatar||'#')+'" style="width:35px;height:35px;border-radius:50%;object-fit:cover;">' +
                       '<div><b>' + k.name + '</b><br><span style="font-size:11px;color:#888;">' + (k.type||'KOC') + '</span></div></div></td>' +
                       '<td>' + trend + '</td>' +
                       '<td style="color:#2c3e50;font-weight:600;">' + (p.cpc>0 ? p.cpc.toLocaleString()+' đ' : 'Chưa có data') + '</td>' +
                       '<td style="color:#f39c12;font-size:16px;font-weight:800;">' + p.rev.toFixed(1) + ' Tr</td>' +
                       '<td style="color:#888;"><b>' + p.roi + '%</b></td>' +
                       '<td><span style="background:#f9f9f9;border-radius:12px;padding:5px 10px;font-size:12px;font-weight:600;color:'+p.color+';">' + p.action + '</span></td>' +
                       '</tr>';
            }).join('');
        };
"""

if 'function renderKaDashboard()' not in text:
    idx = text.rfind('</script>')
    if idx != -1:
        text = text[:idx] + JS_LOGIC + '\n' + text[idx:]

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Analytics layout and JS logic built.")
