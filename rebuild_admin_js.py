import codecs
import re

filepath = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Find where the first <script> tag (after the CSS/style section) begins in the JS section
# We'll replace from the first standalone <script> at the main content area (around line 1260)
# to the closing </body> with one clean replacement

# Detect the boundary: the start of the first large script block (after modals)
# It starts right after the toast div closing </div>
SCRIPT_START_MARKER = '\n    <script>\r\n        // ===== AUTH ====='
SCRIPT_END_MARKER = '\n</body>'

idx_start = content.find(SCRIPT_START_MARKER)
idx_end = content.find(SCRIPT_END_MARKER)

if idx_start == -1 or idx_end == -1:
    print(f"ERROR: markers not found. start={idx_start}, end={idx_end}")
    exit(1)

NEW_SCRIPT = r"""
    <script>
    // ============================================================
    // ADMIN PANEL - COMPLETE JS ENGINE (single clean block)
    // ============================================================

    // ===== AUTH =====
    (function() {
        function tryLogin() {
            var u = (document.getElementById('loginUser') || {value:''}).value.trim();
            var p = (document.getElementById('loginPassField') || {value:''}).value.trim();
            if (u === 'admin' && p === 'admin123') {
                document.getElementById('loginOverlay').style.display = 'none';
                document.getElementById('adminApp').style.display = 'flex';
                renderData();
                if (typeof Chart !== 'undefined') {
                    initCharts();
                } else {
                    var t = setInterval(function() {
                        if (typeof Chart !== 'undefined') { clearInterval(t); initCharts(); }
                    }, 100);
                }
            } else {
                var err = document.getElementById('loginError');
                if (err) err.style.display = 'block';
            }
        }
        window.doLogin = tryLogin;

        document.addEventListener('DOMContentLoaded', function() {
            var btn = document.getElementById('loginBtn');
            if (btn) btn.addEventListener('click', tryLogin);
            var pf = document.getElementById('loginPassField');
            if (pf) pf.addEventListener('keydown', function(e) {
                if (e.key === 'Enter') tryLogin();
            });
        });
    })();

    function doLogout() {
        document.getElementById('adminApp').style.display = 'none';
        document.getElementById('loginOverlay').style.display = 'flex';
        var pf = document.getElementById('loginPassField');
        if (pf) pf.value = '';
    }

    // ===== PAGE NAV =====
    function switchPage(id, el) {
        document.querySelectorAll('.page').forEach(function(p) { p.classList.remove('active'); });
        document.querySelectorAll('.menu-item').forEach(function(m) { m.classList.remove('active'); });
        var page = document.getElementById('page-' + id);
        if (page) page.classList.add('active');
        if (el) el.classList.add('active');
        var titles = {
            dashboard:'Dashboard', orders:'Quan ly don hang', products:'Quan ly san pham',
            kol:'KOL / KOC', users:'Quan ly tai khoan', uieditor:'Chinh sua giao dien', settings:'Cai dat he thong'
        };
        var titleEl = document.getElementById('pageTitle');
        if (titleEl) titleEl.textContent = titles[id] || id;
        var saveBar = document.getElementById('saveBar');
        if (saveBar) saveBar.style.display = (id === 'uieditor') ? 'flex' : 'none';
    }

    // ===== MODAL =====
    function openModal(id) {
        var el = document.getElementById(id);
        if (el) el.classList.add('open');
    }
    function closeModal(id) {
        var el = document.getElementById(id);
        if (el) el.classList.remove('open');
    }
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('modal-overlay')) e.target.classList.remove('open');
    });

    // ===== TOAST =====
    function showToast(msg) {
        var t = document.getElementById('toast');
        if (!t) return;
        t.textContent = msg;
        t.style.display = 'block';
        setTimeout(function() { t.style.display = 'none'; }, 3000);
    }

    // ===== CLOCK =====
    setInterval(function() {
        var el = document.getElementById('currentTime');
        if (el) el.textContent = new Date().toLocaleTimeString('vi-VN');
    }, 1000);

    // ===== CHARTS =====
    var _chartsInited = false;
    function initCharts() {
        if (_chartsInited) return;
        var c1 = document.getElementById('revenueChart');
        var c2 = document.getElementById('categoryChart');
        if (!c1 || !c2) return;
        _chartsInited = true;
        new Chart(c1.getContext('2d'), {
            type: 'line',
            data: {
                labels: ['T2','T3','T4','T5','T6','T7','CN'],
                datasets: [{
                    label: 'Doanh thu',
                    data: [22.4, 18.6, 31.2, 25.8, 28.1, 42.3, 15.9],
                    borderColor: '#2d6a4f',
                    backgroundColor: 'rgba(45,106,79,0.1)',
                    borderWidth: 2.5,
                    pointBackgroundColor: '#2d6a4f',
                    pointRadius: 5,
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                plugins: { legend: { display: false } },
                scales: {
                    y: { ticks: { callback: function(v) { return v + 'M'; } }, grid: { color: '#f0f0f0' } },
                    x: { grid: { display: false } }
                }
            }
        });
        new Chart(c2.getContext('2d'), {
            type: 'doughnut',
            data: {
                labels: ['Banh keo', 'Do uong', 'Gia vi', 'Cham soc', 'Khac'],
                datasets: [{ data: [35, 25, 18, 14, 8], backgroundColor: ['#2d6a4f','#f58220','#3498db','#9b59b6','#e74c3c'], borderWidth: 0 }]
            },
            options: { responsive: true, plugins: { legend: { position: 'bottom' } }, cutout: '65%' }
        });
    }

    // ===== DATA =====
    var ordersData = [
        ['#HS001','Nguyen Thi An','0901111222','Nuoc giat OMO 3kg','125.000 d','Hoan thanh'],
        ['#HS002','Tran Minh Bac','0912345678','Mi Hao Hao x30 goi','87.000 d','Dang xu ly'],
        ['#HS003','Le Thi Cuc','0909876543','Nuoc mam Phu Quoc 1L','52.000 d','Cho xac nhan'],
        ['#HS004','Pham Tien Dung','0888654321','Dau goi Clear 420ml','78.000 d','Hoan thanh'],
        ['#HS005','Hoang Yen','0977111888','Sua Vinamilk 180ml x10','65.000 d','Huy'],
    ];

    var productsData = [
        ['Nuoc giat OMO Comfort 3kg','Cham soc nha cua','125.000 d',48,'active'],
        ['Mi Hao Hao tom chua cay 75g','Gao, Bot & Thuc pham','3.500 d',200,'active'],
        ['Nuoc tuong Maggi 700ml','Dau an & Gia vi','32.000 d',5,'pending'],
        ['Sua tuoi TH True Milk 1L','Sua & San pham tu sua','28.000 d',73,'active'],
        ['Banh Oreo vi socola 133g','Banh, Keo & Snack','18.000 d',0,'inactive'],
    ];

    var kolData = [
        {name:'Linh Barbie',type:'KOL',platform:'TikTok',followers:'2.8M',orders:342,commission:'10%',status:'active'},
        {name:'Trong Hieu',type:'KOC',platform:'YouTube',followers:'890K',orders:128,commission:'8%',status:'active'},
        {name:'Ami Pham',type:'KOL',platform:'Instagram',followers:'1.2M',orders:215,commission:'12%',status:'active'},
        {name:'Ha Truc',type:'KOC',platform:'TikTok',followers:'450K',orders:67,commission:'7%',status:'inactive'},
        {name:'Khanh Vy',type:'KOL',platform:'Facebook',followers:'3.1M',orders:511,commission:'15%',status:'active'},
        {name:'Quoc Anh',type:'KOC',platform:'YouTube',followers:'220K',orders:41,commission:'6%',status:'pending'},
    ];

    var usersData = [
        ['Nguyen Admin','admin@hasustore.vn','Admin','Vua xong','active'],
        ['Tran Thi Quan Ly','ql@hasustore.vn','Quan ly','2 gio truoc','active'],
        ['Le Nhan Vien A','nva@hasustore.vn','Nhan vien','Hom qua','active'],
        ['Pham Nhan Vien B','nvb@hasustore.vn','Nhan vien','3 ngay truoc','inactive'],
    ];

    function statusBadge(s) {
        var map = {
            'active':'<span class="status-badge status-active">Hoat dong</span>',
            'inactive':'<span class="status-badge status-inactive">Tam ngung</span>',
            'pending':'<span class="status-badge status-pending">Cho duyet</span>',
            'Hoan thanh':'<span class="status-badge status-active">Hoan thanh</span>',
            'Dang xu ly':'<span class="status-badge status-pending">Dang xu ly</span>',
            'Cho xac nhan':'<span class="status-badge status-pending">Cho xac nhan</span>',
            'Huy':'<span class="status-badge status-inactive">Huy</span>'
        };
        return map[s] || s;
    }

    function renderData() {
        var ob = document.getElementById('ordersBody');
        if (ob) ob.innerHTML = ordersData.map(function(r, i) {
            return '<tr><td>' + (i+1) + '</td><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] +
                '</td><td style="max-width:180px;">' + r[3] + '</td><td><b>' + r[4] + '</b></td><td>' +
                statusBadge(r[5]) + '</td><td><button class="btn-sm btn-blue" style="font-size:11px;padding:4px 8px;" onclick="showToast(\'Xem don hang ' + r[0] + '\')">Xem</button></td></tr>';
        }).join('');

        var pb = document.getElementById('productsBody');
        if (pb) pb.innerHTML = productsData.map(function(r) {
            return '<tr><td><div style="width:40px;height:40px;background:#f5f5f5;border-radius:8px;display:flex;align-items:center;justify-content:center;"><i class="fas fa-box" style="color:#aaa;"></i></div></td>' +
                '<td>' + r[0] + '</td><td>' + r[1] + '</td><td><b style="color:#e74c3c;">' + r[2] + '</b></td>' +
                '<td>' + (r[3] == 0 ? '<span style="color:#e74c3c;font-weight:700;">Het hang</span>' : r[3]) + '</td>' +
                '<td>' + statusBadge(r[4]) + '</td>' +
                '<td style="display:flex;gap:6px;"><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;"><i class="fas fa-edit"></i></button>' +
                '<button class="btn-sm btn-danger" style="font-size:11px;padding:4px 8px;"><i class="fas fa-trash"></i></button></td></tr>';
        }).join('');

        var kg = document.getElementById('kolGrid');
        if (kg) kg.innerHTML = kolData.map(function(k) {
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
        if (ub) ub.innerHTML = usersData.map(function(r) {
            var roleCls = r[2] === 'Admin' ? 'status-inactive' : r[2] === 'Quan ly' ? 'status-pending' : 'status-active';
            return '<tr><td><b>' + r[0] + '</b></td><td>' + r[1] + '</td>' +
                '<td><span class="status-badge ' + roleCls + '">' + r[2] + '</span></td>' +
                '<td>' + r[3] + '</td><td>' + statusBadge(r[4]) + '</td>' +
                '<td><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;"><i class="fas fa-edit"></i></button></td></tr>';
        }).join('');
    }

    // ===== COLOR PICKERS =====
    document.addEventListener('DOMContentLoaded', function() {
        ['colorPrimary', 'colorAccent', 'colorBg'].forEach(function(id) {
            var el = document.getElementById(id);
            if (el) el.addEventListener('input', function() {
                var valEl = document.getElementById(id + 'Val');
                if (valEl) valEl.textContent = this.value;
            });
        });
    });
    </script>
</body>"""

# Replace everything from the first big script block to </body>
new_content = content[:idx_start] + NEW_SCRIPT + '\n</html>'

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(new_content)

# Verify
with codecs.open(filepath, 'r', 'utf-8') as f:
    check = f.read()

count_init = check.count('function initCharts')
count_login = check.count('function tryLogin')
count_switch = check.count('function switchPage')
print(f"initCharts: {count_init}, tryLogin: {count_login}, switchPage: {count_switch}")
if count_init == 1 and count_switch == 1:
    print("SUCCESS: Single clean JS block!")
else:
    print("WARNING: Check for remaining duplicates")
