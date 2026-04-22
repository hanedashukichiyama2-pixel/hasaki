import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Update the 'Sửa' button to call editKol(idx) and fix the Escaped slashes in showToast
# The previous string was: '<button class="btn-sm btn-blue" style="font-size:11px;padding:5px 8px;"><i class="fas fa-edit"></i> Sửa</button>'

# Replace the HTML generation side
text = text.replace(
    "'<button class=\"btn-sm btn-blue\" style=\"font-size:11px;padding:5px 8px;\"><i class=\"fas fa-edit\"></i> Sửa</button></div>' +",
    "'<button class=\"btn-sm btn-blue\" style=\"font-size:11px;padding:5px 8px;\" onclick=\"editKol('+idx+')\"><i class=\"fas fa-edit\"></i> Sửa</button></div>' +"
)

# Also fix the copy link quotes. Because it's inside a string mapped in JS:
# old: onclick="showToast(\\'Đã chép link: '+(k.link||'hasaki.vn/aff')+'\\')"
text = text.replace(
    """onclick="showToast(\\\\'Đã chép link: '+(k.link||'hasaki.vn/aff')+'\\\\')" """,
    """onclick="showToast('Đã chép link: '+(k.link||'hasaki.vn/aff'))" """
)

text = text.replace(
    """onclick="showToast(\\'Đã chép link: '+(k.link||'hasaki.vn/aff')+'\\')" """,
    """onclick="showToast('Đã chép link: '+(k.link||'hasaki.vn/aff'))" """
)

# 2. Inject editKOL and update saveKol logic in JS
EDIT_LOGIC = """
        window.editKol = function(idx) {
            var k = kolData[idx];
            document.getElementById('kolModalTitle').textContent = 'Chỉnh sửa KOL/KOC';
            document.getElementById('editKolIndex').value = idx;
            document.getElementById('kName').value = k.name;
            document.getElementById('kType').value = k.type;
            document.getElementById('kPlatform').value = k.platform;
            document.getElementById('kFollowers').value = k.followers;
            document.getElementById('kRank').value = k.rank || 'Basic';
            document.getElementById('kLink').value = k.link || '';
            
            openModal('modalAddKOL');
        };

        // Redefine saveKol to handle both Edit and Add
        window.saveKol = function() {
            var name = document.getElementById('kName').value.trim();
            var type = document.getElementById('kType').value;
            var platform = document.getElementById('kPlatform').value;
            var followers = document.getElementById('kFollowers').value.trim();
            var rank = document.getElementById('kRank').value;
            var link = document.getElementById('kLink').value.trim();
            var editIdx = document.getElementById('editKolIndex').value;

            if(!name) {
                alert("Vui lòng điền tên KOL/KOC!");
                return;
            }

            var newLink = link || ('hasaki.vn/aff/' + name.toLowerCase().replace(/\\s+/g, ''));

            if(editIdx && parseInt(editIdx) >= 0) {
                // Sửa
                var idx = parseInt(editIdx);
                kolData[idx].name = name;
                kolData[idx].type = type;
                kolData[idx].platform = platform;
                kolData[idx].followers = followers;
                kolData[idx].rank = rank;
                kolData[idx].link = newLink;
                showToast('Đã cập nhật KOL thành công!');
            } else {
                // Thêm mới
                var newKol = { 
                    name: name, type: type, platform: platform, 
                    followers: followers, orders: 0, rank: rank, 
                    link: newLink, 
                    status: 'Tiềm năng',
                    campaigns: 0,
                    revenue: 0,
                    totalPaid: 0,
                    er: 'N/A'
                };
                kolData.unshift(newKol);
                showToast('Đã lưu KOL mới thành công!');
            }
            
            closeModal('modalAddKOL');
            document.getElementById('kolForm').reset();
            document.getElementById('editKolIndex').value = '-1';
            document.getElementById('kolModalTitle').textContent = 'Thêm thẻ KOL/KOC mới';
            renderKols();
        };
"""

# Override window.saveKol existing definition
savekol_pattern = re.compile(r'window\.saveKol = function\(\) \{.*?\n        \};', re.DOTALL)
if savekol_pattern.search(text):
    text = savekol_pattern.sub(EDIT_LOGIC.strip(), text)
else:
    # insert before </script> if not found
    idx = text.rfind('</script>')
    text = text[:idx] + EDIT_LOGIC + '\n' + text[idx:]

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Action buttons fixed.")
