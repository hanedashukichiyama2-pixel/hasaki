import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

ROBUST_JS = """        // --- START DYNAMIC TIER EDITING ---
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
                }
            });
        };

        window.addTierRow = function() {
            window.syncTempTiers();
            window.tempTiers.push({ id: 't'+Date.now(), name: 'Bậc mới', minRev: 0, reward: '', color: '#3498db' });
            window.tempTiers.sort(function(a,b){ return b.minRev - a.minRev; });
            window.renderTierRows();
        };

        window.removeTierRow = function(idx) {
            window.syncTempTiers();
            window.tempTiers.splice(idx, 1);
            window.renderTierRows();
        };

        window.renderTierRows = function() {
            var html = '<div style="display:grid; grid-template-columns: 36px 1fr 100px 1.5fr 36px; gap:12px; margin-bottom:8px; font-weight:700; font-size:11px; color:#7f8c8d; text-align:center; text-transform:uppercase;">' +
                       '<div>Màu</div><div>Tên Cấp Bậc</div><div>Mốc DT (Tr)</div><div>Hoa Hồng / Trợ Cấp</div><div>Xóa</div></div>';
            
            window.tempTiers.forEach(function(t, i) {
                html += '<div style="display:flex;gap:12px;margin-bottom:12px;align-items:center;background:#fff;padding:12px;border-radius:10px;box-shadow:0 2px 5px rgba(0,0,0,0.02);border:1px solid #eaeaea;">' +
                        '<input type="color" id="tcColor'+i+'" value="'+t.color+'" style="width:36px;height:36px;padding:0;border:none;border-radius:8px;cursor:pointer;flex-shrink:0;box-shadow:inset 0 0 0 2px rgba(0,0,0,0.05);">' +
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

# Use regex to find everything from `window.openTierConfig = function() {` down to the end of `window.saveTierConfig`
# Since I replaced it before, I know what it looks like.
old_js_match = re.search(r'window\.openTierConfig = function\(\) \{.*?window\.saveTierConfig = function\(\) \{.*?\n        \};', text, re.DOTALL)
if old_js_match:
    text = text[:old_js_match.start()] + ROBUST_JS + text[old_js_match.end():]
else:
    print('COULD NOT MATCH openTierConfig / saveTierConfig block')
    exit()

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed ADD/DELETE TR tính năng to VPS!')
