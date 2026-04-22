import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Add Configuration Button to the Header
old_header = 'Cơ cấu Cấp bậc KOL</h4>'
new_header = 'Cơ cấu Cấp bậc KOL <button class="btn-sm btn-blue" onclick="openTierConfig()" style="float:right;font-size:11px;padding:4px 8px;margin-top:-4px;"><i class="fas fa-cog"></i> Cấu hình</button></h4>'
text = text.replace(old_header, new_header)

# 2. Modify the Table Headers
old_thead = """<tr style="background:#f8f9fa;">
                                        <th style="padding:12px;text-align:left;">Phân loại Hạng</th>
                                        <th style="padding:12px;text-align:left;">Cột mốc Doanh thu</th>
                                        <th style="padding:12px;text-align:left;">Số KOL</th>
                                        <th style="padding:12px;text-align:left;">Sản lượng</th>
                                    </tr>"""
new_thead = """<tr style="background:#f8f9fa;">
                                        <th style="padding:12px;text-align:left;">Hạng (Tier)</th>
                                        <th style="padding:12px;text-align:left;">Tiêu chí nội bộ</th>
                                        <th style="padding:12px;text-align:left;">Số lượng KOL</th>
                                        <th style="padding:12px;text-align:left;">Phần Thưởng</th>
                                    </tr>"""
text = text.replace(old_thead, new_thead)
# Just in case the spaces didn't match perfectly
if new_thead not in text:
    # fallback
    text = re.sub(r'<th[^>]*>Phân loại Hạng</th>', '<th style="padding:12px;text-align:left;">Hạng (Tier)</th>', text)
    text = re.sub(r'<th[^>]*>Cột mốc Doanh thu</th>', '<th style="padding:12px;text-align:left;">Tiêu chí nội bộ</th>', text)
    text = re.sub(r'<th[^>]*>Số KOL</th>', '<th style="padding:12px;text-align:left;">Số lượng KOL</th>', text)
    text = re.sub(r'<th[^>]*>Sản lượng</th>', '<th style="padding:12px;text-align:left;">Phần Thưởng</th>', text)


# 3. Create the Modal HTML
MODAL_HTML = """
    <!-- TIER CONFIG MODAL -->
    <div class="modal-overlay" id="modalTierConfig">
        <div class="modal-content" style="max-width:500px;">
            <div class="modal-header">
                <h3 id="tierModalTitle"><i class="fas fa-cogs" style="color:#3498db;margin-right:8px;"></i> Quản lý Tiêu chí & Phần thưởng Hạng</h3>
                <span class="modal-close" onclick="closeModal('modalTierConfig')">&times;</span>
            </div>
            <div class="modal-body">
                <div style="background:#f9f9f9;padding:12px;border-radius:8px;margin-bottom:15px;font-size:13px;color:#666;">
                    Bạn có thể tùy chỉnh tên các cấp bậc (Kim Cương, Vàng, Bạc, Đồng), thay đổi các mốc doanh thu và thiết lập mức thưởng tương ứng. Dữ liệu sẽ update toàn hệ thống tự động!
                </div>
                <form id="tierForm">
                    <div id="tierConfigRows">
                        <!-- JS renders config rows here -->
                    </div>
                </form>
            </div>
            <div class="modal-footer" style="display:flex;justify-content:flex-end;gap:10px;margin-top:20px;">
                <button class="btn-sm" style="background:#eee;color:#333;border:none;padding:8px 16px;border-radius:6px;cursor:pointer;" onclick="closeModal('modalTierConfig')">Hủy</button>
                <button class="btn-sm btn-success" style="padding:8px 16px;" onclick="saveTierConfig()"><i class="fas fa-save" style="margin-right:6px;"></i> Lưu thiết lập</button>
            </div>
        </div>
    </div>
"""

idx_body = text.rfind('</body>')
text = text[:idx_body] + MODAL_HTML + '\n' + text[idx_body:]

# 4. Replace `renderKaDashboard` JS entirely!
# Find the bounds of renderKaDashboard function
js_match = re.search(r'function renderKaDashboard\(\) {.*?}\s+window\.renderKaCompare', text, re.DOTALL)

NEW_JS = """
        // --- DYNAMIC TIER LOGIC ---
        window.tierSettings = [
            { id: 't1', name: 'Kim Cương', minRev: 200, reward: 'Thưởng 10 Triệu', color: '#9b59b6' },
            { id: 't2', name: 'Vàng', minRev: 100, reward: 'Thưởng 5 Triệu', color: '#f1c40f' },
            { id: 't3', name: 'Bạc', minRev: 50, reward: 'Thưởng 2 Triệu', color: '#bdc3c7' },
            { id: 't4', name: 'Đồng', minRev: 0, reward: 'Không có (0)', color: '#cd7f32' }
        ];

        window.openTierConfig = function() {
            var html = '';
            window.tierSettings.forEach(function(t, i) {
                html += '<div style="display:flex;gap:10px;margin-bottom:10px;align-items:center;">' +
                        '<div style="width:20px;height:20px;border-radius:4px;background:'+t.color+';flex-shrink:0;"></div>' +
                        '<input type="text" id="tcName'+i+'" value="'+t.name+'" placeholder="Tên hạng" style="width:30%;padding:8px;border:1px solid #ddd;border-radius:6px;font-size:13px;">' +
                        '<input type="number" id="tcRev'+i+'" value="'+t.minRev+'" placeholder="Mốc DT (Tr)" style="width:20%;padding:8px;border:1px solid #ddd;border-radius:6px;font-size:13px;">' +
                        '<input type="text" id="tcRew'+i+'" value="'+t.reward+'" placeholder="Mức Thưởng" style="flex:1;padding:8px;border:1px solid #ddd;border-radius:6px;font-size:13px;">' +
                        '</div>';
            });
            document.getElementById('tierConfigRows').innerHTML = html;
            openModal('modalTierConfig');
        };

        window.saveTierConfig = function() {
            window.tierSettings.forEach(function(t, i) {
                t.name = document.getElementById('tcName'+i).value || t.name;
                t.minRev = parseFloat(document.getElementById('tcRev'+i).value || 0);
                t.reward = document.getElementById('tcRew'+i).value || '';
            });
            window.tierSettings.sort(function(a,b){ return b.minRev - a.minRev; });
            closeModal('modalTierConfig');
            if(window.renderKaDashboard) renderKaDashboard();
            if(window.renderKols) renderKols();
            try { showToast('Cập nhật cấp bậc thành công!'); } catch(e){}
        };

        function renderKaDashboard() {
            var counts = new Array(window.tierSettings.length).fill(0);
            var sums = new Array(window.tierSettings.length).fill(0);
            
            // Assign KOL to Tiers dynamically & count
            kolData.forEach(function(k){
                var rev = parseFloat(k.revenue||0);
                for(var i=0; i<window.tierSettings.length; i++) {
                    if(rev >= window.tierSettings[i].minRev) {
                        counts[i]++;
                        sums[i] += rev;
                        k.rank = window.tierSettings[i].name; // Update Rank!
                        k.rankColor = window.tierSettings[i].color;
                        break;
                    }
                }
            });
            
            var h = '';
            var pieLabels = [];
            var pieData = [];
            var pieColors = [];
            
            window.tierSettings.forEach(function(t, i) {
                var prev = window.tierSettings[i-1];
                var lblRev = t.minRev === 0 ? (prev ? '< ' + prev.minRev + ' Tr' : 'Mọi Mốc') : ('> ' + t.minRev + ' Tr');
                
                h += '<tr style="border-bottom:1px solid #eee;">' +
                     '<td style="padding:15px;font-weight:700;color:'+t.color+';"><i class="fas fa-gem" style="margin-right:6px;"></i> '+t.name+'</td>' +
                     '<td style="padding:15px;color:#666;"><span style="background:#f1f2f6;padding:4px 8px;border-radius:6px;font-size:12px;font-weight:600;">'+lblRev+'</span></td>' +
                     '<td style="padding:15px;font-size:20px;font-weight:800;color:#2c3e50;">'+counts[i]+'<span style="font-size:12px;font-weight:normal;color:#888;margin-left:4px;">KOLs</span></td>' +
                     '<td style="padding:15px;font-weight:700;color:#27ae60;font-size:14px;letter-spacing:0.5px;">'+t.reward+'</td></tr>';
                     
                pieLabels.push(t.name);
                pieData.push(sums[i] > 0 ? sums[i] : (counts[i]+0.1));
                pieColors.push(t.color);
            });
            
            var tbl = document.getElementById('kaTierTable');
            if(tbl) tbl.innerHTML = h;
            
            // Re-render chart
            if(window.chartPieTier) window.chartPieTier.destroy();
            var ctxT = document.getElementById('kaTierChart');
            if (!ctxT) return;
            window.chartPieTier = new Chart(ctxT.getContext('2d'), {
                type: 'doughnut',
                data: {
                    labels: pieLabels,
                    datasets: [{ data: pieData, backgroundColor: pieColors }]
                },
                options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'right' } }, cutout: '65%' }
            });
        }
        
        window.renderKaCompare = function"""

if js_match:
    text = text[:js_match.start()] + NEW_JS + text[js_match.end() - len('window.renderKaCompare'):]
else:
    print('Failed to find JS function block! Injecting at the bottom...')
    idx_script = text.rfind('</script>')
    text = text[:idx_script] + NEW_JS + text[idx_script:]
    

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Dynamic Tier Config injected!")
