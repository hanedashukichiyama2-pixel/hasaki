import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Update the base tierSettings initialization to include `icon`
old_tiers_init = """window.tierSettings = [
            { id: 't1', name: 'Kim Cương', minRev: 200, reward: 'Thưởng 10 Triệu', color: '#9b59b6' },
            { id: 't2', name: 'Vàng', minRev: 100, reward: 'Thưởng 5 Triệu', color: '#f1c40f' },
            { id: 't3', name: 'Bạc', minRev: 50, reward: 'Thưởng 2 Triệu', color: '#bdc3c7' },
            { id: 't4', name: 'Đồng', minRev: 0, reward: 'Không có (0)', color: '#cd7f32' }
        ];"""
        
new_tiers_init = """window.tierSettings = [
            { id: 't1', name: 'Kim Cương', minRev: 200, reward: 'Thưởng 10 Triệu', color: '#9b59b6', icon: 'fas fa-gem' },
            { id: 't2', name: 'Vàng', minRev: 100, reward: 'Thưởng 5 Triệu', color: '#f1c40f', icon: 'fas fa-crown' },
            { id: 't3', name: 'Bạc', minRev: 50, reward: 'Thưởng 2 Triệu', color: '#bdc3c7', icon: 'fas fa-medal' },
            { id: 't4', name: 'Đồng', minRev: 0, reward: 'Không có (0)', color: '#cd7f32', icon: 'fas fa-star' }
        ];"""
if "icon: 'fas fa-gem'" not in text:
    text = text.replace(old_tiers_init, new_tiers_init)


# 2. Re-write the Dynamic Tier Editing block
NEW_DYNAMIC_LOGIC = """// --- START DYNAMIC TIER EDITING ---
        window.openTierConfig = function() {
            window.tempTiers = JSON.parse(JSON.stringify(window.tierSettings));
            window.renderTierRows();
            openModal('modalTierConfig');
        };

        window.syncTempTiers = function() {
            window.tempTiers.forEach(function(t, i) {
                var elName = document.getElementById('tcName'+i);
                if(elName) {
                    t.name = elName.value;
                    t.minRev = parseFloat(document.getElementById('tcRev'+i).value || 0);
                    t.reward = document.getElementById('tcRew'+i).value;
                    t.color = document.getElementById('tcColor'+i).value;
                    t.icon = document.getElementById('tcIcon'+i).value;
                }
            });
        };

        window.addTierRow = function() {
            window.syncTempTiers();
            window.tempTiers.push({ id: 't'+Date.now(), name: 'Bậc mới', minRev: 0, reward: '', color: '#3498db', icon: 'fas fa-star' });
            window.tempTiers.sort(function(a,b){ return b.minRev - a.minRev; });
            window.renderTierRows();
        };

        window.removeTierRow = function(idx) {
            window.syncTempTiers();
            window.tempTiers.splice(idx, 1);
            window.renderTierRows();
        };

        window.renderTierRows = function() {
            var html = '<div style="display:grid; grid-template-columns: 110px 1fr 100px 1.5fr 36px; gap:12px; margin-bottom:8px; font-weight:700; font-size:11px; color:#7f8c8d; text-align:center; text-transform:uppercase;">' +
                       '<div>Màu & Biểu tượng</div><div>Tên Cấp Bậc</div><div>Mốc DT (Tr)</div><div>Hoa Hồng / Trợ Cấp</div><div>Xóa</div></div>';
            
            var icons = [
                {v:'fas fa-gem', t:'💎 Gem'}, {v:'fas fa-crown', t:'👑 Crown'}, {v:'fas fa-star', t:'⭐ Star'}, 
                {v:'fas fa-medal', t:'🏅 Medal'}, {v:'fas fa-trophy', t:'🏆 Trophy'}, {v:'fas fa-fire', t:'🔥 Fire'},
                {v:'fas fa-heart', t:'❤️ Heart'}, {v:'fas fa-bolt', t:'⚡ Bolt'}, {v:'fas fa-chess-queen', t:'♛ Queen'}
            ];

            window.tempTiers.forEach(function(t, i) {
                var iconOpts = '';
                icons.forEach(function(ic){
                    iconOpts += '<option value="'+ic.v+'" '+(t.icon==ic.v?'selected':'')+'>'+ic.t+'</option>';
                });

                html += '<div style="display:flex;gap:12px;margin-bottom:12px;align-items:center;background:#fff;padding:12px;border-radius:10px;box-shadow:0 2px 5px rgba(0,0,0,0.02);border:1px solid #eaeaea;">' +
                        
                        '<div style="display:flex; gap:6px; flex-shrink:0;">' +
                            '<label style="cursor:pointer; width:36px; height:36px; background:'+t.color+'; border-radius:8px; display:flex; align-items:center; justify-content:center; color:#fff; box-shadow:inset 0 0 0 2px rgba(0,0,0,0.05);" title="Nhấn để đổi màu">' +
                                '<i class="'+(t.icon||'fas fa-star')+'" id="tcIconPreview'+i+'" style="font-size:14px; text-shadow:0 1px 2px rgba(0,0,0,0.2);"></i>' +
                                '<input type="color" id="tcColor'+i+'" value="'+t.color+'" style="visibility:hidden; position:absolute; width:0; height:0;" onchange="document.getElementById(\\'tcIconPreview'+i+'\\').parentNode.style.background=this.value;">' +
                            '</label>' +
                            '<select id="tcIcon'+i+'" style="width:70px;height:36px;border:1px solid #ddd;border-radius:8px;background:#fcfcfc;outline:none;font-size:12px;padding:4px;cursor:pointer;" onchange="document.getElementById(\\'tcIconPreview'+i+'\\').className=this.value;">' +
                                iconOpts +
                            '</select>' +
                        '</div>' +
                        
                        '<input type="text" id="tcName'+i+'" value="'+t.name+'" placeholder="Tên bậc" style="width:25%;padding:10px 12px;border:1px solid #ddd;border-radius:8px;font-size:14px;font-weight:700;color:'+t.color+';outline:none;background:#fcfcfc;">' +
                        '<div style="display:flex;align-items:center;width:25%;border:1px solid #ddd;border-radius:8px;background:#fcfcfc;overflow:hidden;">' + 
                        '<strong style="padding:0 12px;color:#888;background:#f1f2f6;height:100%;display:flex;align-items:center;border-right:1px solid #ddd;">></strong>' + 
                        '<input type="number" id="tcRev'+i+'" value="'+t.minRev+'" style="width:100%;padding:10px;border:none;font-size:14px;font-weight:800;color:#2c3e50;outline:none;background:transparent;text-align:center;">' +
                        '</div>' +
                        '<input type="text" id="tcRew'+i+'" value="'+t.reward+'" placeholder="Mức Thưởng" style="flex:1;padding:10px 12px;border:1px solid #ddd;border-radius:8px;font-size:14px;color:#27ae60;font-weight:700;outline:none;background:#fcfcfc;">' +
                        '<button type="button" onclick="removeTierRow('+i+')" style="width:36px;height:36px;border-radius:8px;background:#ffeaea;color:#e74c3c;border:none;cursor:pointer;flex-shrink:0;box-shadow:0 2px 4px rgba(231,76,60,0.1);"><i class="fas fa-trash"></i></button>' +
                        '</div>';
            });
            
            html += '<button type="button" onclick="addTierRow()" style="width:100%;padding:12px;border:2px dashed #99c2ff;background:#f0f5ff;color:#3498db;font-weight:700;font-size:14px;border-radius:8px;cursor:pointer;margin-top:10px;box-shadow:0 2px 4px rgba(52,152,219,0.05);"><i class="fas fa-plus"></i> Thêm cấp bậc mới</button>';
            
            document.getElementById('tierConfigRows').innerHTML = html;
        };

        window.saveTierConfig = function() {
            window.syncTempTiers();
            window.tierSettings = JSON.parse(JSON.stringify(window.tempTiers));
            window.tierSettings.sort(function(a,b){ return b.minRev - a.minRev; });
            closeModal('modalTierConfig');
            if(window.renderKaDashboard) renderKaDashboard();
            if(window.renderKols) renderKols();
            try { showToast('Cập nhật cấp bậc thành công!'); } catch(e){}
        };"""

# Replace the old Dynamic logic block
old_logic_match = re.search(r'// --- START DYNAMIC TIER EDITING ---.*?window\.saveTierConfig = function\(\) \{.*?\n        \};', text, re.DOTALL)
if old_logic_match:
    text = text[:old_logic_match.start()] + NEW_DYNAMIC_LOGIC + text[old_logic_match.end():]
else:
    print('Failed to match dynamic logic bounds.')

# 3. Update renderKaDashboard to natively respect `t.icon`
text = re.sub(r'<i class=\"fas fa-gem\" style=\"margin-right:6px;\"></i>', r'<i class="\'+(t.icon||"fas fa-star")+\'" style="margin-right:6px;"></i>', text)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed Icon & Hidden Color selectors to VPS!')
