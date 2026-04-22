import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# --- 1. NEW HTML LAYOUT ---
NEW_HTML = """            <!-- KOL/KOC PAGE -->
            <div class="page" id="page-kol">
                <!-- THỐNG KÊ MỚI -->
                <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:20px;">
                    <div class="chart-card" style="padding:16px; border-left: 4px solid var(--primary-color);">
                        <div style="font-size:12px;color:#888;">KOL/KOC mới trong tháng</div>
                        <div style="font-size:28px;font-weight:800;color:var(--primary-color);">+15</div>
                    </div>
                    <div class="chart-card" style="padding:16px; border-left: 4px solid #f39c12;">
                        <div style="font-size:12px;color:#888;">Tỷ lệ CVR trung bình</div>
                        <div style="font-size:28px;font-weight:800;color:#f39c12;">3.8%</div>
                    </div>
                    <div class="chart-card" style="padding:16px; border-left: 4px solid #e74c3c;">
                        <div style="font-size:12px;color:#888;">Top 1 Doanh Thu</div>
                        <div style="font-size:20px;font-weight:800;color:#e74c3c;margin-top:5px;">560Tr <span style="font-weight:400;font-size:14px;color:#555;">(Phạm Thoại)</span></div>
                    </div>
                    <div class="chart-card" style="padding:16px; border-left: 4px solid #9b59b6;">
                        <div style="font-size:12px;color:#888;">Chỉ số ROI tổng thể</div>
                        <div style="font-size:28px;font-weight:800;color:#9b59b6;">442%</div>
                    </div>
                </div>

                <!-- BỘ LỌC NÂNG CAO -->
                <div class="filter-bar" style="flex-wrap: wrap; gap: 10px; margin-bottom:15px; padding: 15px; background: #fff; border-radius:8px; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                    <input type="text" id="kFilterSearch" placeholder="🔍 Tìm KOL..." style="width:160px; padding:8px; border:1px solid #ddd; border-radius:4px;">
                    <select id="kFilterType" style="padding:8px; border:1px solid #ddd; border-radius:4px;"><option value="">Tất cả vai trò</option><option value="KOL">KOL</option><option value="KOC">KOC</option></select>
                    <select id="kFilterPlat" style="padding:8px; border:1px solid #ddd; border-radius:4px;"><option value="">Nền tảng</option><option>TikTok</option><option>YouTube</option><option>Instagram</option><option>Facebook</option></select>
                    <select id="kFilterFollower" style="padding:8px; border:1px solid #ddd; border-radius:4px;">
                        <option value="">Lượng Follower</option>
                        <option value="micro">< 100K</option>
                        <option value="macro">100K - 1M</option>
                        <option value="mega">> 1M</option>
                    </select>
                    <select id="kFilterTag" style="padding:8px; border:1px solid #ddd; border-radius:4px;">
                        <option value="">Ngành hàng</option>
                        <option>Beauty</option>
                        <option>Tech</option>
                        <option>Fashion</option>
                        <option>Skincare</option>
                        <option>Livestream</option>
                    </select>
                    <select id="kFilterStatus" style="padding:8px; border:1px solid #ddd; border-radius:4px;">
                        <option value="">Trạng thái</option>
                        <option>Đang hợp tác</option>
                        <option>Tiềm năng</option>
                        <option>Ngừng</option>
                    </select>
                    
                    <button class="btn-sm" style="background:#fff;border:1px solid #ddd;color:#333;padding:8px;" onclick="toggleSortKolByRev()">
                       <i class="fas fa-sort-amount-down"></i> <span id="kSortLabel">Sort Doanh Thu</span>
                    </button>

                    <div style="margin-left:auto;display:flex;gap:10px;">
                        <button class="btn-sm btn-warning" onclick="openRankConfig()"><i class="fas fa-cog"></i> Cấu hình Hạng</button>
                        <button class="btn-sm btn-blue" onclick="openModal('modalAddKOL')"><i class="fas fa-plus"></i> Thêm KOL</button>
                    </div>
                </div>

                <!-- BẢNG DỮ LIỆU KOL -->
                <div class="table-card" style="overflow-x:auto;">
                    <table style="width: 1500px; min-width: 100%; border-collapse: separate; border-spacing: 0;">
                        <thead style="background:#f8f9fa;">
                            <tr>
                                <th style="padding:15px">ID / Kênh</th>
                                <th>Chỉ số mxh (Follower/ER/View)</th>
                                <th>Chiến dịch / Ngành</th>
                                <th>Doanh Thu / CVR</th>
                                <th>Chi Phí / ROI</th>
                                <th>Đánh Giá</th>
                                <th style="text-align:right;">Hành Động</th>
                            </tr>
                        </thead>
                        <tbody id="kolBodyList"></tbody>
                    </table>
                </div>
            </div>

            <!-- USERS PAGE -->"""

# Match `<div class="page" id="page-kol">` all the way to `<!-- USERS PAGE -->`
pattern_html = re.compile(r'<!-- KOL/KOC PAGE -->.*?<!-- USERS PAGE -->', re.DOTALL)
if pattern_html.search(text):
    text = pattern_html.sub(NEW_HTML, text)
else:
    print("FAILED to replace HTML layout.")

# --- 2. NEW RENDER JS ---
NEW_JS = """
        // ===== KOL FILTERS & RENDER =====
        var currentKolSort = ''; // 'desc' or 'asc' or ''

        function toggleSortKolByRev() {
            if(currentKolSort === '') currentKolSort = 'desc';
            else if(currentKolSort === 'desc') currentKolSort = 'asc';
            else currentKolSort = '';
            
            document.getElementById('kSortLabel').textContent = currentKolSort === 'desc' ? 'DT Cao -> Thấp' : (currentKolSort === 'asc' ? 'DT Thấp -> Cao' : 'Sort Doanh Thu');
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

            // Gather filters
            var fs = (document.getElementById('kFilterSearch') && document.getElementById('kFilterSearch').value.toLowerCase()) || '';
            var ft = (document.getElementById('kFilterType') && document.getElementById('kFilterType').value) || '';
            var fp = (document.getElementById('kFilterPlat') && document.getElementById('kFilterPlat').value) || '';
            var ff = (document.getElementById('kFilterFollower') && document.getElementById('kFilterFollower').value) || '';
            var ftag = (document.getElementById('kFilterTag') && document.getElementById('kFilterTag').value) || '';
            var fstat = (document.getElementById('kFilterStatus') && document.getElementById('kFilterStatus').value) || '';

            var filtered = kolData.map(function(k, i) { return {k:k, idx:i}; }).filter(function(item) {
                var k = item.k;
                var matchSearch = !fs || k.name.toLowerCase().includes(fs) || (k.id && k.id.toLowerCase().includes(fs));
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

            // Sorting
            if (currentKolSort === 'desc') {
                filtered.sort(function(a,b) { return (b.k.revenue || 0) - (a.k.revenue || 0); });
            } else if (currentKolSort === 'asc') {
                filtered.sort(function(a,b) { return (a.k.revenue || 0) - (b.k.revenue || 0); });
            }

            kl.innerHTML = filtered.map(function (item) {
                var k = item.k;
                var idx = item.idx;
                var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
                
                // Cột 1: Kênh
                var rankBadge = '<span style="background:' + getRankColor(k.rank) + ';color:white;font-size:10px;padding:2px 6px;border-radius:10px;display:inline-block;margin-top:4px;">' + (k.rank||'Basic') + '</span>';
                var col1 = '<td style="padding:15px; border-bottom:1px solid #f1f2f6;"><div style="display:flex;align-items:center;gap:12px;">' +
                           '<img src="' + (k.avatar||'#') + '" style="width:45px;height:45px;border-radius:50%;object-fit:cover;">' +
                           '<div><strong style="font-size:15px;color:#2c3e50;">' + k.name + '</strong> <span style="font-size:11px;color:#888;">#' + (k.id||'--') + '</span><br>' +
                           '<div style="font-size:12px;color:#7f8c8d;margin-top:3px;"><i class="'+ic+'"></i> ' + k.platform + ' &middot; <b>' + k.type + '</b></div>' + rankBadge +
                           '</div></div></td>';
                
                // Cột 2: Performance
                var col2 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div><i class="fas fa-users" style="color:#aaa;width:16px;"></i> <b>' + k.followers + '</b> fls</div>' +
                           '<div><i class="fas fa-fire" style="color:#e74c3c;width:16px;"></i> <b>' + (k.er||'--') + '</b> ER</div>' +
                           '<div><i class="fas fa-eye" style="color:#3498db;width:16px;"></i> <b>' + (k.avgView||'--') + '</b> View/v</div>' +
                           '<div><i class="fas fa-mouse-pointer" style="color:#2ecc71;width:16px;"></i> <b>' + (k.clicks||0).toLocaleString() + '</b> Clicks</div></td>';

                // Cột 3: Chiến dịch / Tình trạng
                var col3 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px;">' +
                           '<div style="margin-bottom:5px;">' + statusBadge(k.status) + '</div>' +
                           '<div style="color:#555;"><b>' + (k.campaigns||0) + '</b> Campaigns</div>' +
                           '<div style="color:#777;font-size:11px;margin-top:2px;">Tags: ' + (k.tags||'--') + '</div></td>';
                
                // Cột 4: Doanh thu
                var curCom = kolRanks[k.rank || 'Basic'] || 0;
                var estimatedCom = ((k.revenue||0) * curCom / 100).toFixed(1);
                var col4 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div style="font-size:15px;font-weight:bold;color:#2d6a4f;">' + (k.revenue||0) + ' Tr</div>' +
                           '<div style="color:#666;">Số đơn: <b>' + (k.orders||0) + '</b></div>' +
                           '<div style="color:#e67e22;">Hoa hồng ('+curCom+'%): <b>~'+estimatedCom+' Tr</b></div></td>';
                
                // Cột 5: Chi phí & ROI
                var cp = k.totalPaid || 0;
                var netRev = k.revenue || 0;
                var roi = cp > 0 ? Math.round((netRev / cp)*100) : '--';
                var roiColor = roi === '--' ? '#888' : (roi > 300 ? '#27ae60' : (roi > 100 ? '#f39c12' : '#e74c3c'));
                var col5 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div>Đã chi: <b>' + cp + ' Tr</b></div>' +
                           '<div>Cost/Post: ' + (k.costPerPost||0) + ' Tr</div>' +
                           '<div>ROI: <b style="color:'+roiColor+';">' + roi + '%</b></div></td>';
                
                // Cột 6: Đánh giá
                var stars = '';
                var rv = Math.round(k.rating || 0);
                for(var st=1; st<=5; st++){ stars += '<i class="fa fa-star" style="color:'+(st<=rv?'#f1c40f':'#ddd')+';font-size:11px;"></i>';}
                var col6 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px;">' +
                           '<div>' + stars + ' (' + (k.rating||0) + ')</div>' +
                           '<div style="color:#777;font-style:italic;font-size:11px;margin-top:4px;max-width:150px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;" title="'+(k.note||'')+'">"'+(k.note||'--')+'"</div></td>';
                
                // Cột 7: Action
                var col7 = '<td style="border-bottom:1px solid #f1f2f6; text-align:right;">' +
                           '<div style="display:flex;gap:6px;justify-content:flex-end;">' +
                           '<button class="btn-sm btn-success" style="font-size:11px;padding:5px 8px;" onclick="viewKolProfile('+idx+')"><i class="fas fa-eye"></i> Detail</button>' +
                           '<button class="btn-sm btn-blue" style="font-size:11px;padding:5px 8px;"><i class="fas fa-edit"></i> Sửa</button></div>' +
                           '<div style="margin-top:6px;font-size:11px;color:#aaa;cursor:pointer;" onclick="showToast(\\\'Đã chép link: '+k.link+'\\\')"><i class="fas fa-link"></i> Copy Link</div>' +
                           '</td>';
                           
                return '<tr>' + col1 + col2 + col3 + col4 + col5 + col6 + col7 + '</tr>';
            }).join('');
            
            if(filtered.length === 0) {
                kl.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:30px;color:#888;">Không tìm thấy KOL phù hợp!</td></tr>';
            }
        }
        
        // Form filters trigger re-render
        document.addEventListener('DOMContentLoaded', function() {
            var filters = ['kFilterSearch', 'kFilterType', 'kFilterPlat', 'kFilterFollower', 'kFilterTag', 'kFilterStatus'];
            filters.forEach(function(fid) {
                var el = document.getElementById(fid);
                if(el) {
                    el.addEventListener(el.type === 'text' ? 'keyup' : 'change', renderKols);
                }
            });
        });
        
        window.viewKolProfile = function(idx) {
            // Profile display logic will be implemented in Step 5
            showToast("Mở chi tiết KOL: " + kolData[idx].name);
        };
"""

pattern_js = re.compile(r'function renderKols\(\)\s*\{.*?(?=\}\s*// =====|\n\s*if \(\'window\.openRankConfig)', re.DOTALL)
if pattern_js.search(text):
    text = pattern_js.sub(NEW_JS, text)
else:
    print("FAILED to replace renderKols function.")
    
with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)

print("SUCCESS: Kol UI Layout injected")
