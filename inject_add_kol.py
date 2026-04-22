import codecs

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# Inject the Add KOL modal HTML
ADD_KOL_MODAL = """
    <!-- ADD KOL MODAL -->
    <div class="modal-overlay" id="modalAddKOL">
        <div class="modal-content" style="max-width:500px;">
            <div class="modal-header">
                <h3 id="kolModalTitle">Thêm thẻ KOL/KOC mới</h3>
                <span class="modal-close" onclick="closeModal('modalAddKOL'); document.getElementById('kolForm').reset();">&times;</span>
            </div>
            <div class="modal-body">
                <form id="kolForm">
                    <input type="hidden" id="editKolIndex" value="-1">
                    <div class="form-row">
                        <label>Tên KOL / KOC</label>
                        <input type="text" id="kName" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                    </div>
                    <div style="display:flex;gap:15px;margin-bottom:15px;">
                        <div class="form-row" style="flex:1;">
                            <label>Loại</label>
                            <select id="kType" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                                <option>KOL</option>
                                <option>KOC</option>
                            </select>
                        </div>
                        <div class="form-row" style="flex:1;">
                            <label>Nền tảng</label>
                            <select id="kPlatform" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                                <option>TikTok</option>
                                <option>YouTube</option>
                                <option>Instagram</option>
                                <option>Facebook</option>
                            </select>
                        </div>
                    </div>
                    <div style="display:flex;gap:15px;margin-bottom:15px;">
                        <div class="form-row" style="flex:1;">
                            <label>Followers (VD: 1.2M)</label>
                            <input type="text" id="kFollowers" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                        </div>
                        <div class="form-row" style="flex:1;">
                            <label>Xếp Hạng (Rank)</label>
                            <select id="kRank" required style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                                <option value="Basic">Basic (Mặc định)</option>
                                <option value="Silver">Silver</option>
                                <option value="Gold">Gold</option>
                                <option value="Diamond">Diamond (V.I.P)</option>
                            </select>
                        </div>
                    </div>
                     <div class="form-row">
                        <label>Link Tiếp thị (Tùy chọn)</label>
                        <input type="text" id="kLink" placeholder="hasaki.vn/aff/..." style="width:100%;padding:10px;border:1px solid #ddd;border-radius:6px;">
                    </div>
                </form>
            </div>
            <div class="modal-footer" style="display:flex;justify-content:flex-end;gap:10px;margin-top:20px;">
                <button class="btn-sm" style="background:#eee;color:#333;border:none;padding:8px 16px;border-radius:6px;cursor:pointer;" onclick="closeModal('modalAddKOL'); document.getElementById('kolForm').reset();">Hủy</button>
                <button class="btn-sm btn-success" style="padding:8px 16px;" onclick="saveKol()">Thêm KOL</button>
            </div>
        </div>
    </div>
"""

if 'modalAddKOL' not in text:
    text = text.replace('</body>', ADD_KOL_MODAL + '\n</body>')


# Inject saveKol logic
SAVE_KOL_JS = """
        window.saveKol = function() {
            var name = document.getElementById('kName').value.trim();
            var type = document.getElementById('kType').value;
            var platform = document.getElementById('kPlatform').value;
            var followers = document.getElementById('kFollowers').value.trim();
            var rank = document.getElementById('kRank').value;
            var link = document.getElementById('kLink').value.trim();

            if(!name) {
                alert("Vui lòng điền tên KOL/KOC!");
                return;
            }

            var newKol = { 
                name: name, type: type, platform: platform, 
                followers: followers, orders: 0, rank: rank, 
                link: link || ('hasaki.vn/aff/' + name.toLowerCase().replace(/\\s+/g, '')), 
                status: 'active' 
            };
            
            kolData.unshift(newKol);
            showToast('Đã thêm KOL thành công!');
            
            closeModal('modalAddKOL');
            document.getElementById('kolForm').reset();
            renderKols();
        };
"""

if 'window.saveKol =' not in text:
    text = text.replace('    </script>\n\n    <!-- VIEW ORDER MODAL -->', SAVE_KOL_JS + '    </script>\n\n    <!-- VIEW ORDER MODAL -->')
    text = text.replace('    </script>\r\n\r\n    <!-- VIEW ORDER MODAL -->', SAVE_KOL_JS + '    </script>\r\n\r\n    <!-- VIEW ORDER MODAL -->')

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Added modalAddKOL and saveKol JS")
