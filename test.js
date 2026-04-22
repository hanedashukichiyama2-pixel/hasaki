

        function showAdmin() {
            localStorage.setItem('adminSession', 'admin');
            document.getElementById('loginOverlay').style.display = 'none';
            document.getElementById('adminApp').style.display = 'block';
            setTimeout(function () { try { initCharts(); } catch (e) { } }, 500);
            try { renderData(); } catch (e) { }
        }
        window.doLogin = function () {
            var u = (document.getElementById('loginUser') || { value: '' }).value.trim();
            var passEl = document.getElementById('loginPassField') || document.getElementById('loginPass');
            var p = passEl ? passEl.value.trim() : '';
            if (u === 'admin' && p === 'admin123') {
                showAdmin();
            } else {
                var err = document.getElementById('loginError');
                if (err) err.style.display = 'block';
            }
        };
        window.doLogout = function () {
            localStorage.removeItem('adminSession');
            document.getElementById('adminApp').style.display = 'none';
            document.getElementById('loginOverlay').style.display = 'flex';
            var pf = document.getElementById('loginPassField') || document.getElementById('loginPass');
            if (pf) pf.value = '';
        };
        document.addEventListener('DOMContentLoaded', function () {
            // Auto-login via saved session
            if (localStorage.getItem('adminSession') === 'admin') { showAdmin(); return; }
            // Bind login button
            var btn = document.getElementById('loginBtn');
            if (btn) btn.addEventListener('click', window.doLogin);
            var pf = document.getElementById('loginPassField');
            if (pf) pf.addEventListener('keydown', function (e) { if (e.key === 'Enter') window.doLogin(); });
        });
    

        (function () {
            try {
                var prefs = JSON.parse(localStorage.getItem('adminUiSettings'));
                if (prefs) {
                    var r = document.documentElement;
                    if (prefs.primary) r.style.setProperty('--primary-color', prefs.primary);
                    if (prefs.accent) r.style.setProperty('--accent-color', prefs.accent);
                    if (prefs.bg) r.style.setProperty('--bg-color', prefs.bg);
                }
            } catch (e) { }
        })();
    

        // ============================================================
        // ADMIN PANEL - COMPLETE JS ENGINE (single clean block)
        // ============================================================

        // ===== AUTH =====
        (function () {
            function tryLogin() {
                var u = (document.getElementById('loginUser') || { value: '' }).value.trim();
                var p = (document.getElementById('loginPassField') || { value: '' }).value.trim();
                if (u === 'admin' && p === 'admin123') {
                    document.getElementById('loginOverlay').style.display = 'none';
                    document.getElementById('adminApp').style.display = 'flex';
                    renderData();
                    if (typeof Chart !== 'undefined') {
                        initCharts();
                    } else {
                        var t = setInterval(function () {
                            if (typeof Chart !== 'undefined') { clearInterval(t); initCharts(); }
                        }, 100);
                    }
                } else {
                    var err = document.getElementById('loginError');
                    if (err) err.style.display = 'block';
                }
            }
            window.doLogin = tryLogin;

            document.addEventListener('DOMContentLoaded', function () {
                var btn = document.getElementById('loginBtn');
                if (btn) btn.addEventListener('click', tryLogin);
                var pf = document.getElementById('loginPassField');
                if (pf) pf.addEventListener('keydown', function (e) {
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
            document.querySelectorAll('.page').forEach(function (p) { p.classList.remove('active'); });
            document.querySelectorAll('.menu-item').forEach(function (m) { m.classList.remove('active'); });
            var page = document.getElementById('page-' + id);
            if (page) page.classList.add('active');
            if (el) el.classList.add('active');
            var titles = {
                dashboard: 'Dashboard', orders: 'Quan ly don hang', products: 'Quan ly san pham',
                kol: 'KOL / KOC', users: 'Quan ly tai khoan', uieditor: 'Chinh sua giao dien', settings: 'Cai dat he thong'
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
        document.addEventListener('click', function (e) {
            if (e.target.classList.contains('modal-overlay')) e.target.classList.remove('open');
        });

        // ===== TOAST =====
        function showToast(msg) {
            var t = document.getElementById('toast');
            if (!t) return;
            t.textContent = msg;
            t.style.display = 'block';
            setTimeout(function () { t.style.display = 'none'; }, 3000);
        }

        // ===== CLOCK =====
        setInterval(function () {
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
                    labels: ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'],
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
                        y: { ticks: { callback: function (v) { return v + 'M'; } }, grid: { color: '#f0f0f0' } },
                        x: { grid: { display: false } }
                    }
                }
            });
            new Chart(c2.getContext('2d'), {
                type: 'doughnut',
                data: {
                    labels: ['Banh keo', 'Do uong', 'Gia vi', 'Cham soc', 'Khac'],
                    datasets: [{ data: [35, 25, 18, 14, 8], backgroundColor: ['#2d6a4f', '#f58220', '#3498db', '#9b59b6', '#e74c3c'], borderWidth: 0 }]
                },
                options: { responsive: true, plugins: { legend: { position: 'bottom' } }, cutout: '65%' }
            });
        }

        // ===== DATA =====
        var ordersData = [
            ['#HS001', 'Nguyen Thi An', '0901111222', 'Nuoc giat OMO 3kg', '125.000 d', 'Hoan thanh'],
            ['#HS002', 'Tran Minh Bac', '0912345678', 'Mi Hao Hao x30 goi', '87.000 d', 'Dang xu ly'],
            ['#HS003', 'Le Thi Cuc', '0909876543', 'Nuoc mam Phu Quoc 1L', '52.000 d', 'Cho xac nhan'],
            ['#HS004', 'Pham Tien Dung', '0888654321', 'Dau goi Clear 420ml', '78.000 d', 'Hoan thanh'],
            ['#HS005', 'Hoang Yen', '0977111888', 'Sua Vinamilk 180ml x10', '65.000 d', 'Huy'],
            ['#HS006', 'Bui Thu Tra', '0914254396', 'Son Mac Ruby Woo', '289.000 d', 'Dang xu ly'],
            ['#HS007', 'Pham Huy', '0984706105', 'Serum B5 GoodnDoc', '102.000 d', 'Dang xu ly'],
            ['#HS008', 'Le Quoc Toan', '0935986142', 'Kem duong am Neutrogena', '56.000 d', 'Hoan thanh'],
            ['#HS009', 'Pham Huy', '0883363536', 'Son Mac Ruby Woo', '223.000 d', 'Dang xu ly'],
            ['#HS010', 'Le Quoc Toan', '0908440982', 'Xit khoang Vichy 300ml', '197.000 d', 'Cho xac nhan'],
            ['#HS011', 'Pham Huy', '0349601560', 'Son Mac Ruby Woo', '66.000 d', 'Hoan thanh'],
            ['#HS012', 'Tran Van Binh', '0935550654', 'Xit khoang Vichy 300ml', '76.000 d', 'Dang xu ly'],
            ['#HS013', 'Dinh Tuan Anh', '0348544799', 'Mascara Maybelline', '119.000 d', 'Dang xu ly'],
            ['#HS014', 'Ngo Thanh Tu', '0905017159', 'Kem chong nang La Roche Posay', '57.000 d', 'Cho xac nhan'],
            ['#HS015', 'Bui Thu Tra', '0937013843', 'Sua rua mat Cerave 236ml', '174.000 d', 'Cho xac nhan'],
            ['#HS016', 'Ngo Thanh Tu', '0909438443', 'Mascara Maybelline', '278.000 d', 'Hoan thanh'],
            ['#HS017', 'Nguyen Ngoc Anh', '0919374462', 'Mascara Maybelline', '379.000 d', 'Cho xac nhan'],
            ['#HS018', 'Bui Thu Tra', '0905301502', 'Kem chong nang La Roche Posay', '306.000 d', 'Hoan thanh'],
            ['#HS019', 'Ngo Thanh Tu', '0908032237', 'Kem chong nang La Roche Posay', '97.000 d', 'Hoan thanh'],
            ['#HS020', 'Nguyen Ngoc Anh', '0903356162', 'Chi ke may Innisfree', '317.000 d', 'Dang xu ly'],
            ['#HS021', 'Ngo Thanh Tu', '0912233160', 'Serum B5 GoodnDoc', '366.000 d', 'Hoan thanh'],
            ['#HS022', 'Nguyen Ngoc Anh', '0917621615', 'Nuoc tay trang Bioderma 500ml', '115.000 d', 'Cho xac nhan'],
            ['#HS023', 'Pham Huy', '0932493980', 'Kem chong nang La Roche Posay', '57.000 d', 'Dang xu ly'],
            ['#HS024', 'Bui Thu Tra', '0883551125', 'Son Mac Ruby Woo', '261.000 d', 'Cho xac nhan'],
            ['#HS025', 'Vu Thi Mai', '0982596338', 'Xit khoang Vichy 300ml', '307.000 d', 'Dang xu ly'],
        ];

        var productsData = [
            ['Nuoc giat OMO Comfort 3kg', 'Cham soc nha cua', '125.000 d', 48, 'active'],
            ['Mi Hao Hao tom chua cay 75g', 'Gao, Bot & Thuc pham', '3.500 d', 200, 'active'],
            ['Nuoc tuong Maggi 700ml', 'Dau an & Gia vi', '32.000 d', 5, 'pending'],
            ['Sua tuoi TH True Milk 1L', 'Sua & San pham tu sua', '28.000 d', 73, 'active'],
            ['Banh Oreo vi socola 133g', 'Banh, Keo & Snack', '18.000 d', 0, 'inactive'],
        ];

                var kolData = [
            { id:'K01', name: 'Linh Barbie', type: 'KOL', platform: 'TikTok', followers: '2.8M', er: '8.5%', avgView: '1.2M', clicks: 14500, status: 'Đang hợp tác', startDate: '12/01/2026', campaigns: 4, tags: 'Beauty', revenue: 152.5, orders: 450, rank: 'Diamond', bookingCost: 20.0, costPerPost: 5.0, totalPaid: 80.0, rating: 4.9, note: 'Ra đơn cực tốt, fan trung thành', link: 'hasaki.vn/aff/linhbarbie', avatar: 'https://i.pravatar.cc/150?u=1' },
            { id:'K02', name: 'Trọng Hiếu', type: 'KOC', platform: 'YouTube', followers: '890K', er: '5.2%', avgView: '300K', clicks: 8200, status: 'Đang hợp tác', startDate: '05/02/2026', campaigns: 2, tags: 'Tech & Beauty', revenue: 65.2, orders: 210, rank: 'Gold', bookingCost: 8.0, costPerPost: 2.5, totalPaid: 16.0, rating: 4.5, note: 'Review chân thực, nam tính', link: 'hasaki.vn/aff/tronghieu95', avatar: 'https://i.pravatar.cc/150?u=2' },
            { id:'K03', name: 'Ami Phạm', type: 'KOL', platform: 'Instagram', followers: '1.2M', er: '7.8%', avgView: '450K', clicks: 11200, status: 'Tiềm năng', startDate: '', campaigns: 0, tags: 'Fashion & Beauty', revenue: 0, orders: 0, rank: 'Silver', bookingCost: 15.0, costPerPost: 5.0, totalPaid: 0, rating: 4.0, note: 'Mới liên hệ, hình ảnh đẹp', link: 'hasaki.vn/aff/amipham', avatar: 'https://i.pravatar.cc/150?u=3' },
            { id:'K04', name: 'Hà Trúc', type: 'KOC', platform: 'TikTok', followers: '450K', er: '6.0%', avgView: '150K', clicks: 3100, status: 'Ngừng', startDate: '10/11/2025', campaigns: 1, tags: 'Lifestyle', revenue: 18.5, orders: 67, rank: 'Basic', bookingCost: 4.0, costPerPost: 1.5, totalPaid: 4.0, rating: 3.5, note: 'Tương tác đang giảm', link: 'hasaki.vn/aff/hatructik', avatar: 'https://i.pravatar.cc/150?u=4' },
            { id:'K05', name: 'Khánh Vy', type: 'KOL', platform: 'Facebook', followers: '3.1M', er: '9.2%', avgView: '800K', clicks: 22000, status: 'Đang hợp tác', startDate: '20/03/2026', campaigns: 3, tags: 'Education & Beauty', revenue: 215.0, orders: 511, rank: 'Diamond', bookingCost: 35.0, costPerPost: 10.0, totalPaid: 35.0, rating: 5.0, note: 'KOL chiến lược Mega Sale', link: 'hasaki.vn/aff/khanhvyoffical', avatar: 'https://i.pravatar.cc/150?u=5' },
            { id:'K06', name: 'Quốc Anh', type: 'KOC', platform: 'YouTube', followers: '220K', er: '4.1%', avgView: '80K', clicks: 1200, status: 'Tiềm năng', startDate: '', campaigns: 0, tags: 'Skincare Men', revenue: 0, orders: 0, rank: 'Basic', bookingCost: 3.0, costPerPost: 1.0, totalPaid: 0, rating: 3.8, note: 'Đang deal giá', link: 'hasaki.vn/aff/quocanhvlogs', avatar: 'https://i.pravatar.cc/150?u=6' },
            { id:'K07', name: 'Trinh Phạm', type: 'KOL', platform: 'YouTube', followers: '2.5M', er: '6.5%', avgView: '500K', clicks: 18500, status: 'Đang hợp tác', startDate: '15/01/2025', campaigns: 8, tags: 'Beauty Review', revenue: 320.5, orders: 1250, rank: 'Diamond', bookingCost: 25.0, costPerPost: 8.0, totalPaid: 150.0, rating: 4.8, note: 'Rất uy tín mảng skincare', link: 'hasaki.vn/aff/trinhpham', avatar: 'https://i.pravatar.cc/150?u=7' },
            { id:'K08', name: 'Call Me Duy', type: 'KOC', platform: 'TikTok', followers: '680K', er: '11.0%', avgView: '400K', clicks: 9600, status: 'Đang hợp tác', startDate: '01/04/2026', campaigns: 1, tags: 'Skincare', revenue: 85.0, orders: 310, rank: 'Gold', bookingCost: 12.0, costPerPost: 4.0, totalPaid: 12.0, rating: 4.6, note: 'Chuyên soi bảng thành phần', link: 'hasaki.vn/aff/callmeduy', avatar: 'https://i.pravatar.cc/150?u=8' },
            { id:'K09', name: 'Châu Bùi', type: 'KOL', platform: 'Instagram', followers: '3.5M', er: '5.8%', avgView: '1.5M', clicks: 25000, status: 'Ngừng', startDate: '10/06/2025', campaigns: 2, tags: 'Fashion', revenue: 110.0, orders: 420, rank: 'Diamond', bookingCost: 50.0, costPerPost: 20.0, totalPaid: 100.0, rating: 4.2, note: 'Chi phí quá cao so với ROI', link: 'hasaki.vn/aff/chaubui', avatar: 'https://i.pravatar.cc/150?u=9' },
            { id:'K10', name: 'Đào Bá Lộc', type: 'KOC', platform: 'YouTube', followers: '950K', er: '7.2%', avgView: '250K', clicks: 5400, status: 'Đang hợp tác', startDate: '11/02/2026', campaigns: 2, tags: 'Makeup', revenue: 45.2, orders: 150, rank: 'Gold', bookingCost: 10.0, costPerPost: 3.5, totalPaid: 20.0, rating: 4.7, note: 'Review son rất tốt', link: 'hasaki.vn/aff/daobaloc', avatar: 'https://i.pravatar.cc/150?u=10' },
            { id:'K11', name: 'Quỳnh Anh Shyn', type: 'KOL', platform: 'Instagram', followers: '2.9M', er: '6.1%', avgView: '850K', clicks: 13000, status: 'Tiềm năng', startDate: '', campaigns: 0, tags: 'Fashion', revenue: 0, orders: 0, rank: 'Diamond', bookingCost: 40.0, costPerPost: 15.0, totalPaid: 0, rating: 4.1, note: 'Phù hợp dòng highend', link: 'hasaki.vn/aff/qashyn', avatar: 'https://i.pravatar.cc/150?u=12' },
            { id:'K12', name: 'Phạm Thoại', type: 'KOC', platform: 'TikTok', followers: '4.2M', er: '14.5%', avgView: '2.5M', clicks: 45000, status: 'Đang hợp tác', startDate: '01/01/2026', campaigns: 5, tags: 'Livestream', revenue: 560.8, orders: 3500, rank: 'Diamond', bookingCost: 30.0, costPerPost: 15.0, totalPaid: 120.0, rating: 4.4, note: 'Vua chốt đơn livestream', link: 'hasaki.vn/aff/phamthoai', avatar: 'https://i.pravatar.cc/150?u=13' },
            { id:'K13', name: 'Hương Witch', type: 'KOC', platform: 'YouTube', followers: '1.1M', er: '5.5%', avgView: '180K', clicks: 4200, status: 'Ngừng', startDate: '05/05/2025', campaigns: 3, tags: 'Makeup & Skincare', revenue: 32.5, orders: 95, rank: 'Silver', bookingCost: 6.0, costPerPost: 2.0, totalPaid: 18.0, rating: 3.9, note: 'Chưa có chiến dịch mới', link: 'hasaki.vn/aff/huongwitch', avatar: 'https://i.pravatar.cc/150?u=14' }
        ];

        var usersData = [
            ['Nguyen Admin', 'admin@hasustore.vn', 'Admin', 'Vua xong', 'active'],
            ['Tran Thi Quan Ly', 'ql@hasustore.vn', 'Quan ly', '2 gio truoc', 'active'],
            ['Le Nhan Vien A', 'nva@hasustore.vn', 'Nhan vien', 'Hom qua', 'active'],
            ['Pham Nhan Vien B', 'nvb@hasustore.vn', 'Nhan vien', '3 ngay truoc', 'inactive'],
        ];

        function statusBadge(s) {
            var map = {
                'active': '<span class="status-badge status-active">Hoat dong</span>',
                'inactive': '<span class="status-badge status-inactive">Tam ngung</span>',
                'pending': '<span class="status-badge status-pending">Cho duyet</span>',
                'Hoan thanh': '<span class="status-badge status-active">Hoan thanh</span>',
                'Dang xu ly': '<span class="status-badge status-pending">Dang xu ly</span>',
                'Cho xac nhan': '<span class="status-badge status-pending">Cho xac nhan</span>',
                'Huy': '<span class="status-badge status-inactive">Huy</span>'
            };
            return map[s] || s;
        }

        function renderData() {
            var ob = document.getElementById('ordersBody');
            if (ob) ob.innerHTML = ordersData.map(function (r, i) {
                return '<tr><td>' + (i + 1) + '</td><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] +
                    '</td><td style="max-width:180px;">' + r[3] + '</td><td><b>' + r[4] + '</b></td><td>' +
                    statusBadge(r[5]) + '</td><td><button class="btn-sm btn-blue" style="font-size:11px;padding:4px 8px;" onclick="viewOrder(\' + i + \')">Xem</button></td></tr>';
            }).join('');

            renderProducts();
            renderKols();
            var ub = document.getElementById('usersBody');
            if (ub) ub.innerHTML = usersData.map(function (r) {
                var roleCls = r[2] === 'Admin' ? 'status-inactive' : r[2] === 'Quan ly' ? 'status-pending' : 'status-active';
                return '<tr><td><b>' + r[0] + '</b></td><td>' + r[1] + '</td>' +
                    '<td><span class="status-badge ' + roleCls + '">' + r[2] + '</span></td>' +
                    '<td>' + r[3] + '</td><td>' + statusBadge(r[4]) + '</td>' +
                    '<td><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;"><i class="fas fa-edit"></i></button></td></tr>';
            }).join('');
        }
        // ===== COLOR PICKERS =====
        document.addEventListener('DOMContentLoaded', function () {
            ['colorPrimary', 'colorAccent', 'colorBg'].forEach(function (id) {
                var el = document.getElementById(id);
                if (el) el.addEventListener('input', function () {
                    var valEl = document.getElementById(id + 'Val');
                    if (valEl) valEl.textContent = this.value;
                });
            });
        });

        // ===== UI EDITOR ======
        document.addEventListener('DOMContentLoaded', function () {
            var cp = document.getElementById('colorPrimary');
            var ca = document.getElementById('colorAccent');
            var cb = document.getElementById('colorBg');

            var prefs = JSON.parse(localStorage.getItem('adminUiSettings')) || {};

            if (cp && prefs.primary) cp.value = prefs.primary;
            if (ca && prefs.accent) ca.value = prefs.accent;
            if (cb && prefs.bg) cb.value = prefs.bg;

            function liveUpdate() {
                var r = document.documentElement;
                if (cp) r.style.setProperty('--primary-color', cp.value);
                if (ca) r.style.setProperty('--accent-color', ca.value);
                if (cb) r.style.setProperty('--bg-color', cb.value);
            }

            if (cp) cp.addEventListener('input', liveUpdate);
            if (ca) ca.addEventListener('input', liveUpdate);
            if (cb) cb.addEventListener('input', liveUpdate);

            // Override the save button
            window.saveUiSettings = function () {
                var newPrefs = {
                    primary: cp ? cp.value : '#2d6a4f',
                    accent: ca ? ca.value : '#f58220',
                    bg: cb ? cb.value : '#f0f2f5'
                };
                localStorage.setItem('adminUiSettings', JSON.stringify(newPrefs));
                showToast('✅ Đã lưu cài đặt giao diện thành công!');
            };
        });


        // ===== PRODUCT CRUD & FILTER =====
        var currentProductCat = 'Tất cả danh mục';
        var currentProductSearch = '';

        function renderProducts() {
            var pb = document.getElementById('productsBody');
            if (!pb) return;
            
            var filtered = productsData.map(function(r, i) {
                return { row: r, originalIndex: i };
            }).filter(function(item) {
                var r = item.row;
                var matchCat = (currentProductCat === 'Tất cả danh mục' || r[1] === currentProductCat);
                var matchSearch = r[0].toLowerCase().indexOf(currentProductSearch.toLowerCase()) !== -1;
                return matchCat && matchSearch;
            });

            pb.innerHTML = filtered.map(function (item) {
                var r = item.row;
                var idx = item.originalIndex;
                return '<tr><td><div style="width:40px;height:40px;background:var(--bg-color);border-radius:8px;display:flex;align-items:center;justify-content:center;"><i class="fas fa-box" style="color:#aaa;"></i></div></td>' +
                    '<td>' + r[0] + '</td><td>' + r[1] + '</td><td><b style="color:#e74c3c;">' + r[2] + '</b></td>' +
                    '<td>' + (r[3] == 0 ? '<span style="color:#e74c3c;font-weight:700;">Hết hàng</span>' : r[3]) + '</td>' +
                    '<td>' + statusBadge(r[4]) + '</td>' +
                    '<td><div style="display:flex;gap:6px;align-items:center;"><button class="btn-sm btn-warning" style="font-size:11px;padding:4px 8px;" onclick="editProduct(' + idx + ')"><i class="fas fa-edit"></i></button>' +
                    '<button class="btn-sm btn-danger" style="font-size:11px;padding:4px 8px;" onclick="deleteProduct(' + idx + ')"><i class="fas fa-trash"></i></button></div></td></tr>';
            }).join('');
            
            if (filtered.length === 0) {
                pb.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:20px;color:#888;">Không tìm thấy sản phẩm nào phù hợp!</td></tr>';
            }
        }

        function saveProduct() {
            var name = document.getElementById('pName').value.trim();
            var cat = document.getElementById('pCat').value;
            var price = document.getElementById('pPrice').value.trim();
            var stock = parseInt(document.getElementById('pStock').value) || 0;
            var status = document.getElementById('pStatus').value;

            if(!name || !price) {
                alert("Vui lòng điền đủ Tên và Giá!");
                return;
            }

            var idx = parseInt(document.getElementById('editProductIndex').value);
            if (idx >= 0) {
                // Edit
                productsData[idx] = [name, cat, price, stock, status];
                showToast('Đã cập nhật sản phẩm thành công!');
            } else {
                // Add
                productsData.unshift([name, cat, price, stock, status]);
                showToast('Đã thêm sản phẩm thành công!');
            }
            
            closeModal('modalAddProduct');
            document.getElementById('productForm').reset();
            renderProducts();
        }

        function editProduct(idx) {
            var r = productsData[idx];
            document.getElementById('editProductIndex').value = idx;
            document.getElementById('pName').value = r[0];
            
            // Handle select
            var catOptions = document.getElementById('pCat').options;
            for(var i=0; i<catOptions.length; i++) {
                if(catOptions[i].value === r[1]) catOptions[i].selected = true;
            }
            
            document.getElementById('pPrice').value = r[2];
            document.getElementById('pStock').value = r[3];
            document.getElementById('pStatus').value = r[4];
            
            document.getElementById('productModalTitle').textContent = 'Chỉnh sửa sản phẩm';
            openModal('modalAddProduct');
        }

        function deleteProduct(idx) {
            if (confirm("Chắc chắn muốn xóa sản phẩm này?")) {
                productsData.splice(idx, 1);
                showToast('Đã xóa sản phẩm!');
                renderProducts();
            }
        }
        
        document.addEventListener('DOMContentLoaded', function() {
            var productSearch = document.querySelector('#page-products .filter-bar input[type="text"]');
            if (productSearch) {
                productSearch.addEventListener('keyup', function(e) {
                    currentProductSearch = e.target.value;
                    renderProducts();
                });
            }
            
            var productCat = document.querySelector('#page-products .filter-bar select');
            if (productCat) {
                productCat.addEventListener('change', function(e) {
                    currentProductCat = e.target.value;
                    renderProducts();
                });
            }
        });
    