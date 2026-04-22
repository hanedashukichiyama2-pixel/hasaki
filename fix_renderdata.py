import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# Let's extract everything from function renderData() { to its closing brace }
# and replace it completely with a clean version.
start_str = "        function renderData() {"
end_str = "            }).join('');\n        }"

# If standard search fails, we'll try a regex
match = re.search(r'function renderData\(\)\s*\{.*?(?=\n        // ===== UI EDITOR ======|\n        // ===== COLOR PICKERS =====)', text, flags=re.DOTALL)

CLEAN_RENDERJSON = r"""function renderData() {
            var ob = document.getElementById('ordersBody');
            if (ob) ob.innerHTML = ordersData.map(function (r, i) {
                return '<tr><td>' + (i + 1) + '</td><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] +
                    '</td><td style="max-width:180px;">' + r[3] + '</td><td><b>' + r[4] + '</b></td><td>' +
                    statusBadge(r[5]) + '</td><td><button class="btn-sm btn-blue" style="font-size:11px;padding:4px 8px;" onclick="showToast(\'Xem don hang ' + r[0] + '\')">Xem</button></td></tr>';
            }).join('');

            var pb = document.getElementById('productsBody');
            if (pb) pb.innerHTML = productsData.map(function (r) {
                return '<tr><td><div style="width:40px;height:40px;background:#f5f5f5;border-radius:8px;display:flex;align-items:center;justify-content:center;"><i class="fas fa-box" style="color:#aaa;"></i></div></td>' +
                    '<td>' + r[0] + '</td><td>' + r[1] + '</td><td><b style="color:#e74c3c;">' + r[2] + '</b></td>' +
                    '<td>' + (r[3] == 0 ? '<span style="color:#e74c3c;font-weight:700;">Het hang</span>' : r[3]) + '</td>' +
                    '<td>' + statusBadge(r[4]) + '</td>' +
                    '<td><div style="display:flex;gap:6px;align-items:center;"><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;"><i class="fas fa-edit"></i></button>' +
                    '<button class="btn-sm btn-danger" style="font-size:11px;padding:4px 8px;"><i class="fas fa-trash"></i></button></div></td></tr>';
            }).join('');

            var kg = document.getElementById('kolGrid');
            if (kg) kg.innerHTML = kolData.map(function (k) {
                var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
                var init = k.name.split(' ').pop()[0];
                return '<div class="kol-card"><div class="kol-avatar">' + init + '</div><h4>' + k.name + '</h4>' +
                    '<p><i class="' + ic + '" style="margin-right:4px;"></i>' + k.platform + ' &middot; ' + k.type + ' &middot; ' + k.followers + ' followers</p>' +
                    '<div class="kol-stats"><div><div class="val">' + k.orders + '</div><div class="lbl">Don hang</div></div>' +
                    '<div><div class="val">' + k.commission + '</div><div class="lbl">Hoa hong</div></div></div>' +
                    statusBadge(k.status) +
                    '<div class="kol-actions" style="margin-top:10px;"><button class="btn-sm btn-blue" style="font-size:12px;padding:6px 12px;"><i class="fas fa-edit"></i> Sua</button>' +
                    '<button class="btn-sm" style="background:#eee;font-size:12px;padding:6px 12px;"><i class="fas fa-chart-bar"></i> Thong ke</button></div></div>';
            }).join('');

            var ub = document.getElementById('usersBody');
            if (ub) ub.innerHTML = usersData.map(function (r) {
                var roleCls = r[2] === 'Admin' ? 'status-inactive' : r[2] === 'Quan ly' ? 'status-pending' : 'status-active';
                return '<tr><td><b>' + r[0] + '</b></td><td>' + r[1] + '</td>' +
                    '<td><span class="status-badge ' + roleCls + '">' + r[2] + '</span></td>' +
                    '<td>' + r[3] + '</td><td>' + statusBadge(r[4]) + '</td>' +
                    '<td><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;"><i class="fas fa-edit"></i></button></td></tr>';
            }).join('');
        }"""

if match:
    text = text[:match.start()] + CLEAN_RENDERJSON + text[match.end():]
    with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)
    print("SUCCESS: renderData restored and fixed")
else:
    print("FAILED: Could not find renderData block")
