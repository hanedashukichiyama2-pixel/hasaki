import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Inject the modalKolRankConfig HTML right before </body>
RANK_MODAL = """
    <!-- KOL RANK CONFIG MODAL -->
    <div class="modal-overlay" id="modalKolRankConfig">
        <div class="modal-content" style="max-width:400px;">
            <div class="modal-header">
                <h3 id="rankModalTitle">Cấu hình Hoa hồng theo Hạng (Rank)</h3>
                <span class="modal-close" onclick="closeModal('modalKolRankConfig')">&times;</span>
            </div>
            <div class="modal-body">
                <form id="rankForm">
                    <div class="form-row">
                        <label>Hạng Basic (%)</label>
                        <input type="number" id="rankBasic" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;" min="0" max="100">
                    </div>
                    <div class="form-row">
                        <label>Hạng Silver (%)</label>
                        <input type="number" id="rankSilver" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;" min="0" max="100">
                    </div>
                    <div class="form-row">
                        <label>Hạng Gold (%)</label>
                        <input type="number" id="rankGold" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;" min="0" max="100">
                    </div>
                    <div class="form-row">
                        <label>Hạng Diamond (%)</label>
                        <input type="number" id="rankDiamond" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;" min="0" max="100">
                    </div>
                </form>
            </div>
            <div class="modal-footer" style="display:flex;justify-content:flex-end;gap:10px;margin-top:20px;">
                <button class="btn-sm" style="background:#eee;color:#333;border:none;padding:8px 16px;border-radius:6px;cursor:pointer;" onclick="closeModal('modalKolRankConfig')">Hủy</button>
                <button class="btn-sm btn-success" style="padding:8px 16px;" onclick="saveKolRanks()">Lưu cấu hình</button>
            </div>
        </div>
    </div>
"""

if 'modalKolRankConfig' not in text:
    text = text.replace('</body>', RANK_MODAL + '\n</body>')

# 2. Add the JS logic to load/save ranks and modify KOL rendering
JS_LOGIC = """
        // ===== KOL RANKS & CONFIG =====
        var defaultRanks = {
            'Basic': 5,
            'Silver': 8,
            'Gold': 12,
            'Diamond': 20
        };
        var kolRanks = JSON.parse(localStorage.getItem('adminKolRanks')) || defaultRanks;

        window.openRankConfig = function() {
            document.getElementById('rankBasic').value = kolRanks['Basic'] || 5;
            document.getElementById('rankSilver').value = kolRanks['Silver'] || 8;
            document.getElementById('rankGold').value = kolRanks['Gold'] || 12;
            document.getElementById('rankDiamond').value = kolRanks['Diamond'] || 20;
            openModal('modalKolRankConfig');
        };

        window.saveKolRanks = function() {
            kolRanks['Basic'] = parseFloat(document.getElementById('rankBasic').value) || 0;
            kolRanks['Silver'] = parseFloat(document.getElementById('rankSilver').value) || 0;
            kolRanks['Gold'] = parseFloat(document.getElementById('rankGold').value) || 0;
            kolRanks['Diamond'] = parseFloat(document.getElementById('rankDiamond').value) || 0;
            
            localStorage.setItem('adminKolRanks', JSON.stringify(kolRanks));
            showToast('Đã lưu thiết lập hoa hồng!');
            closeModal('modalKolRankConfig');
            
            // Re-render KOL table if a dedicated render function applies.
            // Since kolGrid mapping is in renderData(), we will re-render exactly that part manually
            renderKols();
        };
        
        function getRankColor(rank) {
            switch(rank) {
                case 'Basic': return '#95a5a6';
                case 'Silver': return '#bdc3c7';
                case 'Gold': return '#f1c40f';
                case 'Diamond': return '#9b59b6';
                default: return '#888';
            }
        }
"""

if 'var kolRanks = JSON.parse' not in text:
    text = text.replace('    </script>\n</body>', JS_LOGIC + '    </script>\n</body>')
    text = text.replace('    </script>\r\n</body>', JS_LOGIC + '    </script>\r\n</body>')

# 3. Update the KOL Data to have rank instead of predefined commission strings
text = re.sub(r"commission:\s*'10%'", "rank: 'Gold'", text)
text = re.sub(r"commission:\s*'8%'", "rank: 'Silver'", text)
text = re.sub(r"commission:\s*'12%'", "rank: 'Gold'", text)
text = re.sub(r"commission:\s*'7%'", "rank: 'Basic'", text)
text = re.sub(r"commission:\s*'15%'", "rank: 'Diamond'", text)
text = re.sub(r"commission:\s*'6%'", "rank: 'Basic'", text)

# 4. Modify 'kolData.map' inner code to pull `kolRanks[k.rank]` instead of `k.commission`
# Also add `renderKols()` function.
# Wait, currently the code to render KOLs is embedded directly in `renderData()`! 
# Let's extract the KOL rendering into its own `renderKols()` similar to what we did for `renderProducts()`.

KOL_RENDER_JS = """
        function renderKols() {
            var kg = document.getElementById('kolGrid');
            if (!kg) return;
            kg.innerHTML = kolData.map(function(k) {
                var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
                var init = k.name.split(' ').pop()[0];
                var linkText = k.link ? ('<div style="background:#f9f9f9;padding:6px 10px;border-radius:4px;font-size:11px;color:#555;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;">' + 
                  '<span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-right:8px;"><i class="fas fa-link" style="color:var(--primary-color);margin-right:5px;"></i>' + k.link + '</span>' +
                  '<i class="far fa-copy" style="cursor:pointer;color:#888;" onclick="showToast(\\\'Đã chép link: ' + k.link + '\\\')" title="Copy Link"></i></div>') : '';

                var rankBadge = '<span style="background:' + getRankColor(k.rank) + ';color:white;font-size:10px;padding:2px 6px;border-radius:10px;margin-left:6px;"><i class="fas fa-gem" style="margin-right:3px;"></i>' + (k.rank||'Basic') + '</span>';
                var currentCommission = kolRanks[k.rank || 'Basic'] || 0;

                return '<div class="kol-card"><div class="kol-avatar">' + init + '</div><h4 style="display:flex;align-items:center;justify-content:center;">' + k.name + rankBadge + '</h4>' +
                    '<p><i class="' + ic + '" style="margin-right:4px;"></i>' + k.platform + ' &middot; ' + k.type + ' &middot; ' + k.followers + ' followers</p>' +
                    linkText +
                    '<div class="kol-stats"><div><div class="val">' + k.orders + '</div><div class="lbl">Đơn hàng</div></div>' +
                    '<div><div class="val" style="color:#e74c3c;">' + currentCommission + '%</div><div class="lbl">Hoa hồng</div></div></div>' +
                    statusBadge(k.status) +
                    '<div class="kol-actions" style="margin-top:10px;"><button class="btn-sm btn-blue" style="font-size:12px;padding:6px 12px;"><i class="fas fa-edit"></i> Sửa</button>' +
                    '<button class="btn-sm" style="background:#eee;font-size:12px;padding:6px 12px;"><i class="fas fa-chart-bar"></i> Thống kê</button></div></div>';
            }).join('');
        }
"""
if 'function renderKols()' not in text:
    text = text.replace('    </script>\n</body>', KOL_RENDER_JS + '    </script>\n</body>')
    text = text.replace('    </script>\r\n</body>', KOL_RENDER_JS + '    </script>\r\n</body>')


# We also need to remove the old kolGrid logic from renderData() and replace it with renderKols()
# Wait, I previously injected the kolGrid logic entirely using a regex in inject_kol_links.py!
# Let's cleanly replace the old embedded map block inside renderData
start_kg = text.find("var kg = document.getElementById('kolGrid');")
end_kg = text.find("var ub = document.getElementById('usersBody');")

if start_kg != -1 and end_kg != -1:
    text = text[:start_kg] + "renderKols();\n            " + text[end_kg:]

# Finally, inject the button in the UI for configuring ranks.
# We'll put it right next to "Thêm KOL/KOC"
# <button class="btn-sm btn-blue" style="margin-left:auto;" onclick="openModal('modalAddKOL')"><i class="fas fa-plus"></i> Thêm KOL/KOC</button>
# We will inject a new "Cấu hình Hạng" button there.
kol_btn_target = '<button class="btn-sm btn-blue" style="margin-left:auto;" onclick="openModal(\'modalAddKOL\')"><i'
new_buttons = """<button class="btn-sm btn-warning" style="margin-left:auto;margin-right:10px;" onclick="openRankConfig()"><i class="fas fa-cog"></i> Cấu hình Mức Hạng</button>
                    <button class="btn-sm btn-blue" onclick="openModal('modalAddKOL')"><i"""

if kol_btn_target in text:
    text = text.replace(kol_btn_target, new_buttons)
else:
    # Handle possible whitespace discrepancies
    pattern = r'<button class="btn-sm btn-blue" style="margin-left:auto;" onclick="openModal\(\'modalAddKOL\'\)"><i\s*class="fas fa-plus"></i> Thêm KOL/KOC</button>'
    replacement = r'''<div style="margin-left:auto;display:flex;gap:10px;">
                        <button class="btn-sm btn-warning" onclick="openRankConfig()"><i class="fas fa-cog"></i> Cấu hình Hạng</button>
                        <button class="btn-sm btn-blue" onclick="openModal('modalAddKOL')"><i class="fas fa-plus"></i> Thêm KOL/KOC</button>
                      </div>'''
    text = re.sub(pattern, replacement, text)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: KOL Ranks configured")
