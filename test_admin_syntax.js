
function showAdmin() {
            localStorage.setItem('adminSession', 'admin');
            document.getElementById('loginOverlay').style.display = 'none';
            document.getElementById('adminApp').style.display = 'block';
            setTimeout(function () { try { initCharts(); } catch (e) { } }, 500);
            try { renderData(); } catch (e) { }
            setTimeout(function() {
                var saved = localStorage.getItem('adminActivePage');
                if(saved && saved !== 'dashboard') {
                    var menus = document.querySelectorAll('.menu-item');
                    var target = null;
                    menus.forEach(function(m) {
                        if(m.getAttribute('onclick') && m.getAttribute('onclick').indexOf("'" + saved + "'") !== -1) {
                            target = m;
                        }
                    });
                    if(target) switchPage(saved, target);
                    else switchPage(saved, null);
                }
            }, 600);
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
            localStorage.setItem('adminActivePage', id);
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
    
        // ===== KOL FILTERS & RENDER =====
        var currentKolSort = ''; 

        function toggleSortKolByRev() {
            if(currentKolSort === '') currentKolSort = 'desc';
            else if(currentKolSort === 'desc') currentKolSort = 'asc';
            else currentKolSort = '';
            
            var lbl = document.getElementById('kSortLabel');
            if (lbl) lbl.textContent = currentKolSort === 'desc' ? 'DT Cao -> Thấp' : (currentKolSort === 'asc' ? 'DT Thấp -> Cao' : 'Sort Doanh Thu');
            renderKols();
        }

        function parseFollowers(valStr) {
            if(!valStr) return 0;
            var num = parseFloat(valStr);
            if(valStr.includes('M')) return num * 1000000;
            if(valStr.includes('K')) return num * 1000;
            return num;
        }

        function renderKols() {
            var kl = document.getElementById('kolBodyList');
            if (!kl) return;

            var fs = (document.getElementById('kFilterSearch') && document.getElementById('kFilterSearch').value.toLowerCase()) || '';
            var ft = (document.getElementById('kFilterType') && document.getElementById('kFilterType').value) || '';
            var fp = (document.getElementById('kFilterPlat') && document.getElementById('kFilterPlat').value) || '';
            var ff = (document.getElementById('kFilterFollower') && document.getElementById('kFilterFollower').value) || '';
            var ftag = (document.getElementById('kFilterTag') && document.getElementById('kFilterTag').value) || '';
            var fstat = (document.getElementById('kFilterStatus') && document.getElementById('kFilterStatus').value) || '';

            var filtered = kolData.map(function(k, i) { return {k:k, idx:i}; }).filter(function(item) {
                var k = item.k;
                var matchSearch = !fs || (k.name && k.name.toLowerCase().includes(fs)) || (k.id && k.id.toLowerCase().includes(fs));
                var matchType = !ft || k.type === ft;
                var matchPlat = !fp || k.platform === fp;
                var matchTag = !ftag || (k.tags && k.tags.includes(ftag));
                var matchStat = !fstat || k.status === fstat;
                
                var matchFol = true;
                if (ff) {
                    var folCount = parseFollowers(k.followers);
                    if(ff === 'micro') matchFol = folCount < 100000;
                    else if(ff === 'macro') matchFol = (folCount >= 100000 && folCount <= 1000000);
                    else if(ff === 'mega') matchFol = folCount > 1000000;
                }
                
                return matchSearch && matchType && matchPlat && matchTag && matchStat && matchFol;
            });

            if (currentKolSort === 'desc') {
                filtered.sort(function(a,b) { return (b.k.revenue || 0) - (a.k.revenue || 0); });
            } else if (currentKolSort === 'asc') {
                filtered.sort(function(a,b) { return (a.k.revenue || 0) - (b.k.revenue || 0); });
            }

            kl.innerHTML = filtered.map(function (item) {
                var k = item.k;
                var idx = item.idx;
                var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
                
                var rb = window.kolRanks || {'Basic':5, 'Silver':8, 'Gold':12, 'Diamond':20};
                var bg = k.rankColor || '#bdc3c7';
                var rnIcon = k.rankIcon ? '<i class="'+k.rankIcon+'" style="margin-right:4px;font-size:9px;"></i>' : '';
                var rankBadge = '<span style="background:' + bg + ';color:white;font-size:10px;padding:3px 8px;border-radius:12px;display:inline-block;margin-top:4px;box-shadow:0 1px 2px rgba(0,0,0,0.1);font-weight:600;">' + rnIcon + (k.rank||'Basic') + '</span>';
                var col1 = '<td style="padding:15px; border-bottom:1px solid #f1f2f6;"><div style="display:flex;align-items:center;gap:12px;">' +
                           '<img src="' + (k.avatar||'#') + '" style="width:45px;height:45px;border-radius:50%;object-fit:cover;">' +
                           '<div><strong style="font-size:15px;color:#2c3e50;">' + (k.name||'--') + '</strong> <span style="font-size:11px;color:#888;">#' + (k.id||'--') + '</span><br>' +
                           '<div style="font-size:12px;color:#7f8c8d;margin-top:3px;"><i class="'+ic+'"></i> ' + (k.platform||'--') + ' &middot; <b>' + (k.type||'--') + '</b></div>' + rankBadge +
                           '</div></div></td>';
                
                var erNum = k.er || '--';
                var clicksNum = k.clicks ? k.clicks.toLocaleString() : 0;
                var col2 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div><i class="fas fa-users" style="color:#aaa;width:16px;"></i> <b>' + (k.followers||0) + '</b> fls</div>' +
                           '<div><i class="fas fa-fire" style="color:#e74c3c;width:16px;"></i> <b>' + erNum + '</b> ER</div>' +
                           '<div><i class="fas fa-eye" style="color:#3498db;width:16px;"></i> <b>' + (k.avgView||'--') + '</b> View/v</div>' +
                           '<div><i class="fas fa-mouse-pointer" style="color:#2ecc71;width:16px;"></i> <b>' + clicksNum + '</b> Clicks</div></td>';

                var stStr = k.status || '--';
                var bdg = '<span style="font-size:11px;background:'+(stStr==='Đang hợp tác'?'#e8f8f5;color:#27ae60':(stStr==='Ngừng'?'#faecec;color:#e74c3c':'#fef5e7;color:#f39c12'))+';padding:3px 8px;border-radius:12px;font-weight:600;">' + stStr + '</span>';
                var col3 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px;">' +
                           '<div style="margin-bottom:5px;">' + bdg + '</div>' +
                           '<div style="color:#555;"><b>' + (k.campaigns||0) + '</b> Campaigns</div>' +
                           '<div style="color:#777;font-size:11px;margin-top:2px;">Tags: ' + (k.tags||'--') + '</div></td>';
                
                var curCom = rb[k.rank || 'Basic'] || 0;
                var estimatedCom = ((k.revenue||0) * curCom / 100).toFixed(1);
                var col4 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div style="font-size:15px;font-weight:bold;color:#2d6a4f;">' + (k.revenue||0) + ' Tr</div>' +
                           '<div style="color:#666;">Số đơn: <b>' + (k.orders||0) + '</b></div>' +
                           '<div style="color:#e67e22;">Hoa hồng ('+curCom+'%): <b>~'+estimatedCom+' Tr</b></div></td>';
                
                var cp = k.totalPaid || 0;
                var netRev = k.revenue || 0;
                var roi = cp > 0 ? Math.round((netRev / cp)*100) : '--';
                var roiColor = roi === '--' ? '#888' : (roi > 300 ? '#27ae60' : (roi > 100 ? '#f39c12' : '#e74c3c'));
                var col5 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div>Đã chi: <b>' + cp + ' Tr</b></div>' +
                           '<div>Cost/Post: ' + (k.costPerPost||0) + ' Tr</div>' +
                           '<div>ROI: <b style="color:'+roiColor+';">' + roi + '%</b></div></td>';
                
                var stars = '';
                var rv = Math.round(k.rating || 0);
                for(var st=1; st<=5; st++){ stars += '<i class="fa fa-star" style="color:'+(st<=rv?'#f1c40f':'#ddd')+';font-size:11px;"></i>';}
                var col6 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px;">' +
                           '<div>' + stars + ' (' + (k.rating||0) + ')</div>' +
                           '<div style="color:#777;font-style:italic;font-size:11px;margin-top:4px;max-width:150px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;" title="'+(k.note||'')+'">"'+(k.note||'--')+'"</div></td>';
                
                var col7 = '<td style="border-bottom:1px solid #f1f2f6; text-align:right;">' +
                           '<div style="display:flex;gap:6px;justify-content:flex-end;">' +
                           '<button class="btn-sm btn-success" style="font-size:11px;padding:5px 8px;" onclick="if(window.openKolProfile) openKolProfile('+idx+')"><i class="fas fa-eye"></i> Detail</button>' +
                           '<button class="btn-sm btn-blue" style="font-size:11px;padding:5px 8px;" onclick="editKol('+idx+')"><i class="fas fa-edit"></i> Sửa</button></div>' +
                           '<div style="margin-top:6px;font-size:11px;color:#aaa;cursor:pointer;" onclick="showToast(\'Đã chép link: '+(k.link||'hasaki.vn/aff')+'\')"><i class="fas fa-link"></i> Copy Link</div>' +
                           '</td>';
                           
                return '<tr>' + col1 + col2 + col3 + col4 + col5 + col6 + col7 + '</tr>';
            }).join('');
            
            if(filtered.length === 0) {
                kl.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:30px;color:#888;">Không tìm thấy KOL phù hợp!</td></tr>';
            }
        }
        
        document.addEventListener('DOMContentLoaded', function() {
            var filters = ['kFilterSearch', 'kFilterType', 'kFilterPlat', 'kFilterFollower', 'kFilterTag', 'kFilterStatus'];
            filters.forEach(function(fid) {
                var el = document.getElementById(fid);
                if(el) {
                    el.addEventListener(el.type === 'text' ? 'keyup' : 'change', renderKols);
                }
            });
                        setTimeout(renderCampaigns, 100);
            setTimeout(function(){ if(window.renderKaDashboard) renderKaDashboard(); }, 500);
setTimeout(renderKols, 100);
        });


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

            var newLink = link || ('hasaki.vn/aff/' + name.toLowerCase().replace(/\s+/g, ''));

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


        // ===== KOL ANALYTICS LOGIC (PHASE 2, 3, 4) =====
        var chartPieTier = null;
        var chartRadarCompare = null;
        var hasInitKaSelects = false;
        
        window.switchKaTab = function(idx) {
            var tabs = document.querySelectorAll('.ka-tab');
            var contents = document.querySelectorAll('.ka-content');
            for(var i=0; i<tabs.length; i++) {
                tabs[i].classList.remove('active');
                tabs[i].style.borderBottomColor = 'transparent';
                tabs[i].style.color = '#666';
                if(contents[i]) contents[i].style.display = 'none';
            }
            tabs[idx].classList.add('active');
            tabs[idx].style.borderBottomColor = 'var(--primary-color)';
            tabs[idx].style.color = 'var(--primary-color)';
            if(contents[idx]) contents[idx].style.display = 'block';
            
            if(idx === 0) renderKaDashboard();
            if(idx === 1) renderKaCompare();
            if(idx === 2) renderKaPredictions();
        };

        
        // --- DYNAMIC TIER LOGIC ---
        window.tierSettings = [
            { id: 't1', name: 'Kim Cương', minRev: 200, reward: 'Thưởng 10 Triệu', color: '#9b59b6', icon: 'fas fa-gem' },
            { id: 't2', name: 'Vàng', minRev: 100, reward: 'Thưởng 5 Triệu', color: '#f1c40f', icon: 'fas fa-crown' },
            { id: 't3', name: 'Bạc', minRev: 50, reward: 'Thưởng 2 Triệu', color: '#bdc3c7', icon: 'fas fa-medal' },
            { id: 't4', name: 'Đồng', minRev: 0, reward: 'Không có (0)', color: '#cd7f32', icon: 'fas fa-star' }
        ];

                // --- START DYNAMIC TIER EDITING ---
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
                                '<input type="color" id="tcColor'+i+'" value="'+t.color+'" style="visibility:hidden; position:absolute; width:0; height:0;" onchange="document.getElementById(\'tcIconPreview'+i+'\').parentNode.style.background=this.value;">' +
                            '</label>' +
                            '<select id="tcIcon'+i+'" style="width:70px;height:36px;border:1px solid #ddd;border-radius:8px;background:#fcfcfc;outline:none;font-size:12px;padding:4px;cursor:pointer;" onchange="document.getElementById(\'tcIconPreview'+i+'\').className=this.value;">' +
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
        };

        function renderKaDashboard() {
            var counts = new Array(window.tierSettings.length).fill(0);
            var sums = new Array(window.tierSettings.length).fill(0);
            
            // Assign KOL to Tiers dynamically & count
            kolData.forEach(function(k){
                var rev = parseFloat(k.revenue||0);
                for(var i=0; i<window.tierSettings.length; i++) {
                    if(rev >= window.tierSettings[i].minRev) {
                        counts[i]++;
                        sums[i] += rev;
                        k.rank = window.tierSettings[i].name; // Update Rank!
                        k.rankColor = window.tierSettings[i].color; k.rankIcon = window.tierSettings[i].icon;
                        break;
                    }
                }
            });
            
            var h = '';
            var pieLabels = [];
            var pieData = [];
            var pieColors = [];
            
            window.tierSettings.forEach(function(t, i) {
                var prev = window.tierSettings[i-1];
                var lblRev = t.minRev === 0 ? (prev ? '< ' + prev.minRev + ' Tr' : 'Mọi Mốc') : ('> ' + t.minRev + ' Tr');
                
                h += '<tr style="border-bottom:1px solid #eee;">' +
                     '<td style="padding:15px;font-weight:700;color:'+t.color+';"><i class="\'+(t.icon||"fas fa-star")+\'" style="margin-right:6px;"></i> '+t.name+'</td>' +
                     '<td style="padding:15px;color:#666;"><span style="background:#f1f2f6;padding:4px 8px;border-radius:6px;font-size:12px;font-weight:600;">'+lblRev+'</span></td>' +
                     '<td style="padding:15px;font-size:20px;font-weight:800;color:#2c3e50;">'+counts[i]+'<span style="font-size:12px;font-weight:normal;color:#888;margin-left:4px;">KOLs</span></td>' +
                     '<td style="padding:15px;font-weight:700;color:#27ae60;font-size:14px;letter-spacing:0.5px;">'+t.reward+'</td></tr>';
                     
                pieLabels.push(t.name);
                pieData.push(sums[i] > 0 ? sums[i] : (counts[i]+0.1));
                pieColors.push(t.color);
            });
            
            var tbl = document.getElementById('kaTierTable');
            if(tbl) tbl.innerHTML = h;
            
            // Re-render chart
            if(window.chartPieTier) window.chartPieTier.destroy();
            var ctxT = document.getElementById('kaTierChart');
            if (!ctxT) return;
            window.chartPieTier = new Chart(ctxT.getContext('2d'), {
                type: 'doughnut',
                data: {
                    labels: pieLabels,
                    datasets: [{ data: pieData, backgroundColor: pieColors }]
                },
                options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'right' } }, cutout: '65%' }
            });
        }
        
        window.renderKaCompare = functionwindow.renderKaCompare = function() {
            var s1 = document.getElementById('kaSelect1');
            var s2 = document.getElementById('kaSelect2');
            
            // Initialize dropdown options once
            if(!hasInitKaSelects) {
                var optsHtml = kolData.map(function(k, i) { return '<option value="'+i+'">'+k.name+'</option>'; }).join('');
                s1.innerHTML = optsHtml;
                s2.innerHTML = optsHtml;
                if(kolData.length > 1) s2.value = 1; // Default to second KOL for contrast
                hasInitKaSelects = true;
            }
            
            var i1 = parseInt(s1.value||0);
            var i2 = parseInt(s2.value||0);
            var k1 = kolData[i1] || kolData[0];
            var k2 = kolData[i2] || kolData[0];
            
            var n1 = k1.name;
            var n2 = k2.name;
            document.getElementById('kaName1').textContent = n1;
            document.getElementById('kaName2').textContent = n2;
            
            // Normalize scores for radar chart (max = scaled max value)
            function c_er(k) { return parseFloat((k.er||'0').replace('%','')); }
            function c_fol(k) { 
                var v = k.followers||'0'; 
                var mt = 1; if(v.includes('M')) mt=1000; if(v.includes('K')) mt=1;
                return parseFloat(v) * mt;
            }
            var vFol1=c_fol(k1), vFol2=c_fol(k2), mxFol=Math.max(vFol1, vFol2, 1);
            var vEr1=c_er(k1), vEr2=c_er(k2), mxEr=Math.max(vEr1, vEr2, 1);
            var vRev1=k1.revenue||0, vRev2=k2.revenue||0, mxRev=Math.max(vRev1, vRev2, 1);
            var vCli1=k1.clicks||0, vCli2=k2.clicks||0, mxCli=Math.max(vCli1, vCli2, 1);
            var vRat1=k1.rating||0, vRat2=k2.rating||0, mxRat=5;
            
            var d1 = [(vFol1/mxFol)*100, (vEr1/mxEr)*100, (vRev1/mxRev)*100, (vCli1/mxCli)*100, (vRat1/mxRat)*100];
            var d2 = [(vFol2/mxFol)*100, (vEr2/mxEr)*100, (vRev2/mxRev)*100, (vCli2/mxCli)*100, (vRat2/mxRat)*100];
            
            if(chartRadarCompare) chartRadarCompare.destroy();
            var ctxR = document.getElementById('kaRadarChart');
            if(ctxR) {
                chartRadarCompare = new Chart(ctxR.getContext('2d'), {
                    type: 'radar',
                    data: {
                        labels: ['Followers', 'Engagement', 'Doanh Thu', 'Clicks', 'Rating (1-5)'],
                        datasets: [
                            { label: n1, data: d1, borderColor: '#3498db', backgroundColor: 'rgba(52,152,219,0.2)', borderWidth:2 },
                            { label: n2, data: d2, borderColor: '#e74c3c', backgroundColor: 'rgba(231,76,60,0.2)', borderWidth:2 }
                        ]
                    },
                    options: { responsive:true, maintainAspectRatio:false, scales: { r: { beginAtZero:true, max:100, ticks:{display:false} } } }
                });
            }
            
            // Build comparison Table differences
            function tR(lbl, v1, v2, format) {
                var win = v1 > v2 ? 1 : (v2 > v1 ? 2 : 0);
                var c1 = win===1 ? 'color:#3498db;font-weight:800;' : 'color:#888;';
                var c2 = win===2 ? 'color:#e74c3c;font-weight:800;' : 'color:#888;';
                return '<tr><td style="padding:12px;text-align:left;border-bottom:1px solid #eee;">' + lbl + '</td>' +
                       '<td style="padding:12px;border-bottom:1px solid #eee;' + c1 + '">' + format(v1) + '</td>' +
                       '<td style="padding:12px;border-bottom:1px solid #eee;' + c2 + '">' + format(v2) + '</td></tr>';
            }
            
            var sH = '';
            sH += tR('Doanh thu ghi nhận', vRev1, vRev2, function(x){return x+' Tr';});
            sH += tR('Engagement Rate', vEr1, vEr2, function(x){return x+'%';});
            sH += tR('Lượt Click Affiliate', vCli1, vCli2, function(x){return x.toLocaleString();});
            
            var cost1 = k1.totalPaid||0, cost2 = k2.totalPaid||0;
            var roi1 = cost1>0 ? (vRev1/cost1)*100 : 0;
            var roi2 = cost2>0 ? (vRev2/cost2)*100 : 0;
            sH += tR('Tỷ suất hoàn vốn (ROI %)', roi1, roi2, function(x){return Math.round(x)+'%';});
            
            var cpc1 = vCli1>0 ? ((cost1*1000000)/vCli1) : 0;
            var cpc2 = vCli2>0 ? ((cost2*1000000)/vCli2) : 0;
            // Lower CPC is better, so the previous logic in tR is inverse for CPC, let's just make it neutral
            sH += '<tr><td style="padding:12px;text-align:left;border-bottom:1px solid #eee;">Giá mua 1 Click (CPC) <i style="font-weight:normal;color:#999">(Thấp là tốt)</i></td>' +
                  '<td style="padding:12px;border-bottom:1px solid #eee;color:'+(cpc1<cpc2?'#3498db':'#888')+'">' + Math.round(cpc1).toLocaleString() + ' đ</td>' +
                  '<td style="padding:12px;border-bottom:1px solid #eee;color:'+(cpc2<cpc1?'#e74c3c':'#888')+'">' + Math.round(cpc2).toLocaleString() + ' đ</td></tr>';
            
            document.getElementById('kaCompareTable').innerHTML = sH;
        };

        window.renderKaPredictions = function() {
            var kl = document.getElementById('kaPredictTable');
            if(!kl) return;
            
            // Generate predictive numbers
            var pData = kolData.map(function(k) {
                var cpc = k.clicks>0 && k.totalPaid>0 ? Math.round((k.totalPaid*1000000)/k.clicks) : 0;
                var predRev = (k.revenue||0) * (1 + (Math.random() * 0.4 - 0.15)); // +/- 20%
                var estCost = (k.costPerPost||0) * 2; // assume 2 posts next month
                var predRoi = estCost>0 ? Math.round((predRev/estCost)*100) : 0;
                
                var action = 'Giữ nguyên';
                var actColor = '#888';
                if(predRoi > 300) { action = '⭐️ Đẩy mạnh Ngân sách'; actColor = '#27ae60'; }
                else if(predRoi < 100) { action = '⚠️ Nên Cân nhắc Huỷ'; actColor = '#e74c3c'; }
                else { action = '✅ Duy trì Ổn định'; actColor = '#3498db'; }
                
                return {k:k, cpc:cpc, rev:predRev, roi:predRoi, action:action, color:actColor};
            });
            
            // Sort by predicted revenue
            pData.sort(function(a,b){ return b.rev - a.rev; });
            
            kl.innerHTML = pData.map(function(p, i) {
                if (i >= 6) return ''; // Only show top 6
                var k = p.k;
                var erNum = parseFloat((k.er||'0').replace('%',''));
                var trend = erNum > 8 ? '<i class="fas fa-arrow-up" style="color:#2ecc71;"></i> Tốt' : '<i class="fas fa-arrow-down" style="color:#e74c3c;"></i> Kém';
                
                return '<tr style="border-bottom:1px solid #eee;">' +
                       '<td style="padding:15px;"><div style="display:flex;align-items:center;gap:10px;">' +
                       '<img src="'+(k.avatar||'#')+'" style="width:35px;height:35px;border-radius:50%;object-fit:cover;">' +
                       '<div><b>' + k.name + '</b><br><span style="font-size:11px;color:#888;">' + (k.type||'KOC') + '</span></div></div></td>' +
                       '<td>' + trend + '</td>' +
                       '<td style="color:#2c3e50;font-weight:600;">' + (p.cpc>0 ? p.cpc.toLocaleString()+' đ' : 'Chưa có data') + '</td>' +
                       '<td style="color:#f39c12;font-size:16px;font-weight:800;">' + p.rev.toFixed(1) + ' Tr</td>' +
                       '<td style="color:#888;"><b>' + p.roi + '%</b></td>' +
                       '<td><span style="background:#f9f9f9;border-radius:12px;padding:5px 10px;font-size:12px;font-weight:600;color:'+p.color+';">' + p.action + '</span></td>' +
                       '</tr>';
            }).join('');
        };


        // ===== KOL CAMPAIGN MANAGEMENT LOGIC =====
        window.camData = [
            { id:'C26-01', name: 'Tết Nguyên Đán rộn ràng 2026', time: '10/01/2026 - 28/01/2026', count: 42, cost: 850, rev: 4100, status: 'Hoàn thành' },
            { id:'C26-02', name: 'Lễ Tình Nhân 14/2 - Yêu Thương Gấp Đôi', time: '05/02/2026 - 14/02/2026', count: 18, cost: 200, rev: 890, status: 'Hoàn thành' },
            { id:'C26-03', name: 'Quốc Tế Phụ Nữ 8/3 - Tôn vinh phái đẹp', time: '01/03/2026 - 08/03/2026', count: 35, cost: 420, rev: 1850, status: 'Hoàn thành' },
            { id:'C26-04', name: 'Tháng Ba Rực Rỡ - Xả Kho Cuối Quý 1', time: '20/03/2026 - 31/03/2026', count: 10, cost: 120, rev: 450, status: 'Hoàn thành' },
            { id:'C26-05', name: 'Flash Sale 4.4 - Sinh Nhật KiotViet', time: '01/04/2026 - 05/04/2026', count: 25, cost: 300, rev: 1400, status: 'Hoàn thành' },
            { id:'C26-06', name: 'Chào Hè Bùng Nổ - Đón Nắng Rực Rỡ', time: '15/04/2026 - 15/05/2026', count: 15, cost: 250, rev: 670, status: 'Đang diễn ra' },
            { id:'C26-07', name: 'Mega Sale 5.5 - Mua Sắm Xuyên Lễ', time: '01/05/2026 - 05/05/2026', count: 30, cost: 500, rev: 1200, status: 'Đang diễn ra' },
            { id:'C26-08', name: 'Quốc Tế Thiếu Nhi 1/6 - Bé Vui Khỏe', time: '25/05/2026 - 02/06/2026', count: 8, cost: 100, rev: 0, status: 'Sắp tới' },
            { id:'C26-09', name: 'Flash Sale 6.6 - Chào Đoan Ngọ', time: '01/06/2026 - 07/06/2026', count: 20, cost: 350, rev: 0, status: 'Sắp tới' },
            { id:'C26-10', name: 'Lễ Hội Trăng Rằm - Trung Thu Đoàn Viên', time: '15/08/2026 - 25/08/2026', count: 45, cost: 900, rev: 0, status: 'Sắp tới' },
            { id:'C26-11', name: 'Back to School - Học Giỏi Xinh Tươi', time: '20/08/2026 - 10/09/2026', count: 28, cost: 450, rev: 0, status: 'Sắp tới' },
            { id:'C26-12', name: 'Mega Sale 9.9 - Sale Hết Cỡ', time: '01/09/2026 - 10/09/2026', count: 50, cost: 1100, rev: 0, status: 'Sắp tới' },
            { id:'C26-13', name: 'Black Friday 11.11 - Cơn Lốc Đen', time: '05/11/2026 - 12/11/2026', count: 60, cost: 1500, rev: 0, status: 'Sắp tới' },
            { id:'C26-14', name: 'Siêu Hội Mua Sắm Cuối Năm 12.12', time: '05/12/2026 - 15/12/2026', count: 75, cost: 2000, rev: 0, status: 'Sắp tới' },
            { id:'C26-15', name: 'Giáng Sinh Ấm Áp - Sale Sập Sàn', time: '18/12/2026 - 25/12/2026', count: 25, cost: 400, rev: 0, status: 'Sắp tới' }
        ];

        function renderCampaigns() {
            var cb = document.getElementById('camBodyList');
            if(!cb) return;
            
            cb.innerHTML = camData.map(function(c) {
                var roas = c.cost > 0 && c.rev > 0 ? (c.rev / c.cost).toFixed(1) + 'x' : '--';
                
                var stColor = c.status === 'Hoàn thành' ? '#27ae60' : (c.status === 'Đang diễn ra' ? '#f39c12' : '#888');
                var stBg = c.status === 'Hoàn thành' ? '#e8f8f5' : (c.status === 'Đang diễn ra' ? '#fef5e7' : '#f9f9f9');
                var bdg = '<span style="background:'+stBg+';color:'+stColor+';padding:4px 10px;border-radius:12px;font-weight:600;font-size:12px;">' + c.status + '</span>';
                
                return '<tr style="border-bottom:1px solid #f1f2f6;">' +
                       '<td style="padding:15px 10px;"><strong style="color:#2c3e50;font-size:15px;">' + c.name + '</strong><br><span style="color:#888;font-size:11px;">#'+c.id+'</span></td>' +
                       '<td style="padding:15px 10px;color:#666;">' + c.time + '</td>' +
                       '<td style="padding:15px 10px;text-align:center;"><span style="background:#e8eff5;color:#2980b9;padding:4px 10px;border-radius:20px;font-weight:bold;">' + c.count + ' KOLs</span></td>' +
                       '<td style="padding:15px 10px;color:#e74c3c;font-weight:600;">' + c.cost + ' Tr</td>' +
                       '<td style="padding:15px 10px;color:#27ae60;font-weight:800;font-size:15px;">' + c.rev + ' Tr</td>' +
                       '<td style="padding:15px 10px;color:#8e44ad;font-weight:700;">' + roas + '</td>' +
                       '<td style="padding:15px 10px;">' + bdg + '</td>' +
                       '<td style="padding:15px 10px;text-align:right;">' +
                       '<button class="btn-sm btn-blue" style="padding:5px 8px;font-size:11px;"><i class="fas fa-edit"></i></button>' +
                       '<button class="btn-sm btn-warning" style="padding:5px 8px;font-size:11px;margin-left:5px;"><i class="fas fa-chart-line"></i> Report</button>' +
                       '</td></tr>';
            }).join('');
        }


        // ===== KOL DEEP PROFILE 4-TAB LOGIC =====
        var currentKpChart = null;
        
        window.switchKpTab = function(idx) {
            var tabs = document.querySelectorAll('.kp-tab');
            var contents = document.querySelectorAll('.kp-content');
            for(var i=0; i<tabs.length; i++) {
                if(tabs[i]) {
                    tabs[i].classList.remove('active');
                    tabs[i].style.borderBottomColor = 'transparent';
                    tabs[i].style.color = '#666';
                }
                if(contents[i]) contents[i].style.display = 'none';
            }
            if(tabs[idx]) {
                tabs[idx].classList.add('active');
                tabs[idx].style.borderBottomColor = 'var(--primary-color)';
                tabs[idx].style.color = 'var(--primary-color)';
            }
            if(contents[idx]) contents[idx].style.display = 'block';
        };

        window.openKolProfile = function(idx) {
            var k = kolData[idx];
            if(!k) return;
            
            document.getElementById('kpTitle').textContent = 'Hồ sơ chuyên sâu: ' + k.name;
            document.getElementById('kpAvatar').src = k.avatar || '#';
            document.getElementById('kpName').textContent = k.name;
            document.getElementById('kpId').textContent = 'Mã ĐT: ' + (k.id||'--');
            
            var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
            document.getElementById('kpPlatform').innerHTML = '<i class="' + ic + '"></i> Kênh: ' + k.platform + ' (' + (k.type||'KOC') + ')';
            
            var linkEl = document.getElementById('kpLinkA');
            if(linkEl) {
                linkEl.href = 'https://' + (k.link||'hasaki.vn/aff');
                linkEl.textContent = k.link||'hasaki.vn/aff';
            }
            
            // Status logic matches original UI
            var stStr = k.status || 'Tiềm năng';
            var bdgColor = '#fef5e7'; var bdgText = '#f39c12';
            if(stStr === 'Đang hợp tác' || stStr === 'Top') { bdgColor = '#e8f8f5'; bdgText = '#27ae60'; stStr='Đang hợp tác'; }
            else if(stStr === 'Ngừng' || stStr === 'Hủy') { bdgColor = '#faecec'; bdgText = '#e74c3c'; stStr='Ngừng hợp tác'; }
            var bdg = '<span style="background:'+bdgColor+';color:'+bdgText+';padding:6px 15px;border-radius:20px;font-weight:700;font-size:14px;"><i class="fas fa-circle" style="font-size:10px;margin-right:6px;"></i>' + stStr + '</span>';
            
            var stEl = document.getElementById('kpStatusBdg');
            if(stEl) stEl.innerHTML = bdg;
            
            document.getElementById('kpDate').textContent = k.startDate || 'Chưa xác nhận';
            document.getElementById('kpTag').textContent = k.tags || '--';
            document.getElementById('kpNote').textContent = k.note || 'Không có ghi chú...';
            
            // Tab 2: Dashboard core
            document.getElementById('kpFol').textContent = k.followers||0;
            document.getElementById('kpRev').textContent = (k.revenue||0) + ' Tr';
            document.getElementById('kpClk').textContent = (k.clicks||0).toLocaleString();
            
            var cp = k.totalPaid || 0;
            var roi = cp > 0 ? Math.round((k.revenue||0)/cp*100) : 0;
            var roiColor = roi > 300 ? '#27ae60' : (roi > 100 ? '#f39c12' : '#e74c3c');
            document.getElementById('kpRoiBadge').textContent = roi>0 ? roi+'%' : '--';
            document.getElementById('kpRoiBadge').style.color = roiColor;
            
            // Tab 1: Campaigns Table build
            var camHtml = '';
            var camCount = k.campaigns || 0;
            if(camCount===0) {
                camHtml = '<tr><td colspan="4" style="padding:15px;text-align:center;color:#999;">Chưa tham gia chiến dịch nào.</td></tr>';
            } else {
                for(var c=1; c<=camCount; c++) {
                    var cRev = Math.floor((k.revenue||0)/camCount * (1 + (Math.random()*0.2 - 0.1)));
                    camHtml += '<tr style="border-bottom:1px solid #f9f9f9;">' +
                               '<td style="padding:12px 0;"><i class="fas fa-bullhorn" style="color:#3498db;margin-right:8px;"></i><strong>Promo Đặc biệt ' + c + '/' + (2025 + Math.floor(Math.random()*2)) + '</strong></td>' +
                               '<td style="padding:12px 0;color:#666;">Tháng ' + (Math.floor(Math.random()*12)+1) + '</td>' +
                               '<td style="padding:12px 0;"><span style="background:#eee;padding:4px 10px;border-radius:12px;font-size:12px;color:#333;font-weight:600;">Affiliate Seeding</span></td>' +
                               '<td style="padding:12px 0;color:#27ae60;font-weight:700;text-align:right;">+ ' + cRev + ' Tr</td></tr>';
                }
            }
            document.getElementById('kpCamTable').innerHTML = camHtml;
            
            // Tab 3: Finance Ledger
            document.getElementById('kpCostTotal').textContent = (k.totalPaid||0) + ' Tr';
            document.getElementById('kpCostPost').textContent = (k.costPerPost||0) + ' Tr';
            document.getElementById('kpDebt').textContent = k.revenue>0 && Math.random()>0.5 ? Math.floor(Math.random()*15+5) + ' Tr' : '0 Tr';
            
            var billHtml = '';
            if(!k.totalPaid) {
                billHtml='<tr><td colspan="4" style="padding:15px;text-align:center;color:#999;">Không có lịch sử thanh toán.</td></tr>';
            } else {
                var tp = k.totalPaid || 0;
                var chunks = Math.ceil(tp / 10);
                for(var c=1; c<=chunks; c++){
                    var amt = (c===chunks) ? (tp - (chunks-1)*10) : 10;
                    billHtml += '<tr style="border-bottom:1px solid #f9f9f9;">' +
                               '<td style="padding:15px 0;font-weight:bold;color:#34495e;">#INV_2600' + Math.floor(Math.random()*900+100) + '</td>' +
                               '<td style="padding:15px 0;color:#666;">' + (Math.floor(Math.random()*28)+1) + '/02/2026</td>' +
                               '<td style="padding:15px 0;color:#333;">Thanh toán Booking phí định kỳ</td>' +
                               '<td style="padding:15px 0;color:#e74c3c;font-weight:bold;text-align:right;">- ' + amt.toFixed(1) + ' Tr</td></tr>';
                }
            }
            document.getElementById('kpBillTable').innerHTML = billHtml;
            
            // Draw Chart.js in Tab 2
            if(window.currentKpChart) { window.currentKpChart.destroy(); }
            
            var cvs = document.getElementById('kpChart');
            if(cvs) {
                var ctx = cvs.getContext('2d');
                var fakeViews = [0, 0, 0, 0, 0, 0];
                var fakeClicks= [0, 0, 0, 0, 0, 0];
                var baseClicks = (k.clicks||100)/6;
                
                for(var i=0; i<6; i++) {
                    fakeClicks[i] = Math.floor(baseClicks * (0.5 + Math.random()*0.8));
                    fakeViews[i] = Math.floor(fakeClicks[i] * 12 * (1 + Math.random()*0.5));
                }
                
                window.currentKpChart = new Chart(ctx, {
                    type: 'line',
                    data: {
                        labels: ['Tháng 9', 'Tháng 10', 'Tháng 11', 'Tháng 12', 'Tháng 1', 'Cập nhật Mới'],
                        datasets: [
                            {
                                label: 'Clicks từ Link (Affiliate)',
                                data: fakeClicks,
                                borderColor: '#e74c3c',
                                backgroundColor: 'rgba(231,76,60,0.1)',
                                borderWidth: 2.5,
                                fill: true,
                                tension: 0.4
                            },
                            {
                                label: 'Lượt View Tracking (x10)',
                                data: fakeViews.map(function(v){ return v/10; }),
                                borderColor: '#3498db',
                                borderDash: [5, 5],
                                borderWidth: 2,
                                fill: false,
                                tension: 0.4
                            }
                        ]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: { legend: { position: 'top' } },
                        scales: { y: { beginAtZero: true } }
                    }
                });
            }
            // Show default Tab Profile
            switchKpTab(0);
            openModal('modalKolProfile');
        };

        // Attach globally so standard HTML buttons can trace it
        window.openKolProfile = openKolProfile;
        window.switchKpTab = switchKpTab;


        setTimeout(function(){ if(window.renderCampaigns) window.renderCampaigns(); }, 200);
