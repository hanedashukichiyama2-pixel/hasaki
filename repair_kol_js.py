import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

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

        function renderKols() {
            var kg = document.getElementById('kolGrid');
            if (!kg) return;
            kg.innerHTML = kolData.map(function(k) {
                var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
                var init = k.name.split(' ').pop()[0];
                var linkText = k.link ? ('<div style="background:#f9f9f9;padding:6px 10px;border-radius:4px;font-size:11px;color:#555;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;">' + 
                  '<span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-right:8px;"><i class="fas fa-link" style="color:#2d6a4f;margin-right:5px;"></i>' + k.link + '</span>' +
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

if 'window.openRankConfig =' not in text:
    # Safely insert before the final </script> tag
    text = text.replace('    </script>\n\n    <!-- VIEW ORDER MODAL -->', JS_LOGIC + '    </script>\n\n    <!-- VIEW ORDER MODAL -->')
    text = text.replace('    </script>\r\n\r\n    <!-- VIEW ORDER MODAL -->', JS_LOGIC + '    </script>\r\n\r\n    <!-- VIEW ORDER MODAL -->')

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Missing JS logic repaired and injected")
