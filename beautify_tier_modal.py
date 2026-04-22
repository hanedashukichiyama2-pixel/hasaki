import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

# 1. Replace the entire Modal HTML
old_modal_start = text.find('<!-- TIER CONFIG MODAL -->')
if old_modal_start != -1:
    # Find its ending. It's a `<div class="modal-overlay" id="modalTierConfig">` -> it closes right before `<!-- KOL PROFILE FULLSCREEN MODAL -->` or `</body>`
    # We can just use string matching for the closing tags.
    # Actually, previous script appended it right before </body>, so it's the last modal.
    # Let's just use regex to extract everything from `<!-- TIER CONFIG MODAL -->` to `<div class="modal-overlay" id="modalKolProfile">` OR `</body>`
    
    # Wait, in patch_admin_final.py it was `<!-- KOL PROFILE FULLSCREEN MODAL -->` at the very end.
    # Let's find the end of modalTierConfig confidently.
    # It has `<div class="modal-content"` ... `</div></div>`
    match = re.search(r'<!-- TIER CONFIG MODAL -->.*?<div class="modal-footer".*?</div>\s*</div>\s*</div>', text, re.DOTALL)
    if match:
        BEAUTIFUL_MODAL = """<!-- TIER CONFIG MODAL -->
    <div class="modal-overlay" id="modalTierConfig">
        <div class="modal-content" style="max-width:650px; padding:0; overflow:hidden; border-radius:12px; box-shadow:0 10px 30px rgba(0,0,0,0.2);">
            <div class="modal-header" style="padding:20px 25px; background:linear-gradient(135deg, var(--sidebar-color) 0%, var(--primary-color) 100%); color:white; display:flex; justify-content:space-between; align-items:center;">
                <h3 id="tierModalTitle" style="margin:0; font-size:18px; font-weight:700; color:white;"><i class="fas fa-sliders-h" style="margin-right:10px; color:#f1c40f;"></i>Thiết lập Trọng số Phân hạng</h3>
                <span class="modal-close" style="color:white; opacity:0.8; font-size:24px; cursor:pointer;" onclick="closeModal('modalTierConfig')">&times;</span>
            </div>
            
            <div class="modal-body" style="padding:25px; background:#f4f6f8;">
                <div style="background:#e8f4f8; border-left:4px solid #3498db; padding:15px; border-radius:8px; margin-bottom:20px; font-size:13px; color:#2c3e50; line-height:1.5;">
                    <i class="fas fa-info-circle" style="color:#3498db; margin-right:5px;"></i> <b>Hướng dẫn cấu hình:</b> Tuỳ chỉnh tên cấp bậc, thay đổi mốc doanh thu tối thiểu và thiết lập mức thưởng tương ứng. Dữ liệu sẽ <b>cập nhật realtime toàn bộ hệ thống</b>!
                </div>
                <form id="tierForm">
                    <div id="tierConfigRows">
                        <!-- JS renders config rows here -->
                    </div>
                </form>
            </div>
            
            <div class="modal-footer" style="padding:20px 25px; background:#fff; border-top:1px solid #eee; display:flex; justify-content:flex-end; gap:12px;">
                <button class="btn-sm" type="button" style="background:#f1f2f6; color:#555; border:none; padding:10px 20px; font-weight:600; cursor:pointer;" onclick="closeModal('modalTierConfig')">Hủy thao tác</button>
                <button class="btn-sm btn-success" type="button" style="background:var(--primary-color); color:#fff; border:none; padding:10px 20px; font-weight:600; cursor:pointer; box-shadow:0 4px 10px rgba(45,106,79,0.3);" onclick="saveTierConfig()"><i class="fas fa-save" style="margin-right:6px;"></i> Lưu cấu hình hạng</button>
            </div>
        </div>
    </div>"""
        text = text[:match.start()] + BEAUTIFUL_MODAL + text[match.end():]

# 2. Modify openTierConfig logic
old_js_match = re.search(r'window\.openTierConfig = function\(\) \{.*?openModal\(\'modalTierConfig\'\);\s*\};', text, re.DOTALL)
if old_js_match:
    BEAUTIFUL_JS = """window.openTierConfig = function() {
            var html = '<div style="display:grid; grid-template-columns: 36px 1fr 100px 1.5fr; gap:12px; margin-bottom:8px; font-weight:700; font-size:11px; color:#7f8c8d; text-align:center; text-transform:uppercase;">' +
                       '<div>Màu</div><div>Tên Cấp Bậc</div><div>Mốc DT (Tr)</div><div>Hoa Hồng / Trợ Cấp</div></div>';
            
            window.tierSettings.forEach(function(t, i) {
                html += '<div style="display:flex;gap:12px;margin-bottom:12px;align-items:center;background:#fff;padding:12px;border-radius:10px;box-shadow:0 2px 5px rgba(0,0,0,0.02);border:1px solid #eaeaea;">' +
                        '<div style="width:36px;height:36px;border-radius:8px;background:'+t.color+';flex-shrink:0;box-shadow:inset 0 0 0 2px rgba(0,0,0,0.05);display:flex;align-items:center;justify-content:center;color:#fff;"><i class="fas fa-gem" style="font-size:14px;opacity:0.8;"></i></div>' +
                        '<input type="text" id="tcName'+i+'" value="'+t.name+'" placeholder="Tên bậc" style="width:25%;padding:10px 12px;border:1px solid #ddd;border-radius:8px;font-size:14px;font-weight:700;color:'+t.color+';outline:none;background:#fcfcfc;">' +
                        
                        '<div style="display:flex;align-items:center;width:25%;border:1px solid #ddd;border-radius:8px;background:#fcfcfc;overflow:hidden;">' + 
                        '<strong style="padding:0 12px;color:#888;background:#f1f2f6;height:100%;display:flex;align-items:center;border-right:1px solid #ddd;">></strong>' + 
                        '<input type="number" id="tcRev'+i+'" value="'+t.minRev+'" style="width:100%;padding:10px;border:none;font-size:14px;font-weight:800;color:#2c3e50;outline:none;background:transparent;text-align:center;">' +
                        '</div>' +
                        
                        '<input type="text" id="tcRew'+i+'" value="'+t.reward+'" placeholder="Mức Thưởng" style="flex:1;padding:10px 12px;border:1px solid #ddd;border-radius:8px;font-size:14px;color:#27ae60;font-weight:700;outline:none;background:#fcfcfc;">' +
                        '</div>';
            });
            document.getElementById('tierConfigRows').innerHTML = html;
            openModal('modalTierConfig');
        };"""
    text = text[:old_js_match.start()] + BEAUTIFUL_JS + text[old_js_match.end():]

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

import paramiko
HOST='45.119.83.233'; PORT=22; USER='root'; PASS='nSmaPGEY39'
client=paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST,port=PORT,username=USER,password=PASS,timeout=30)
client.open_sftp().put(fp, '/var/www/kiotviet.test9.io.vn/admin.html')
client.exec_command('nginx -s reload')
print('Deployed Beautiful Modal to VPS!')
