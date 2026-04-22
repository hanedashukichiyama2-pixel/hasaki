import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

NEW_RENDER_KOLS = """function renderKols() {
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
                
                // Calculate Rank A/B/C
                var tier = 'C'; var tierColor = '#3498db';
                var rev = k.revenue || 0;
                if(rev >= 200) { tier = 'A'; tierColor = '#e74c3c'; }
                else if(rev >= 100) { tier = 'B'; tierColor = '#f39c12'; }
                
                var rankBadgeABC = '<span style="background:' + tierColor + ';color:white;font-size:10px;padding:3px 8px;border-radius:12px;font-weight:bold;margin-left:8px;" title="Xếp hạng (Tier) theo doanh thu">Hạng ' + tier + '</span>';
                
                // Col 1: Tên + Kênh + Rank A/B/C
                var col1 = '<td style="padding:15px; border-bottom:1px solid #f1f2f6;"><div style="display:flex;align-items:center;gap:12px;">' +
                           '<img src="' + (k.avatar||'#') + '" style="width:45px;height:45px;border-radius:50%;object-fit:cover;">' +
                           '<div><strong style="font-size:15px;color:#2c3e50;">' + (k.name||'--') + '</strong>'+rankBadgeABC+'<br>' +
                           '<div style="font-size:12px;color:#7f8c8d;margin-top:4px;"><i class="'+ic+'"></i> ' + (k.platform||'--') + ' (' + (k.type||'KOC') + ')</div>' +
                           '</div></div></td>';
                
                // Col 2: Follower / ER / View
                var erNum = k.er || '--';
                var col2 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px; line-height:1.6;">' +
                           '<div><i class="fas fa-users" style="color:#aaa;width:16px;"></i> <b>' + (k.followers||0) + '</b> fls</div>' +
                           '<div><i class="fas fa-fire" style="color:#e74c3c;width:16px;"></i> <b>' + erNum + '</b> ER</div>' +
                           '<div><i class="fas fa-eye" style="color:#3498db;width:16px;"></i> <b>' + (k.avgView||'--') + '</b> View/v</div></td>';

                // Col 3: Trạng thái (Top / Tiềm năng / Ngừng)
                var stStr = k.status || '--';
                var bdgColor = '#fef5e7'; var bdgText = '#f39c12';
                if(stStr === 'Đang hợp tác' || stStr === 'Top') { bdgColor = '#e8f8f5'; bdgText = '#27ae60'; stStr = 'Đang hợp tác'; }
                else if(stStr === 'Ngừng' || stStr === 'Hủy') { bdgColor = '#faecec'; bdgText = '#e74c3c'; }
                var bdg = '<span style="font-size:12px;background:'+bdgColor+';color:'+bdgText+';padding:4px 10px;border-radius:12px;font-weight:600;">&bull; ' + stStr + '</span>';
                var col3 = '<td style="border-bottom:1px solid #f1f2f6; font-weight:500;">' + bdg + '</td>';
                
                // Col 4: Doanh thu (tổng)
                var col4 = '<td style="border-bottom:1px solid #f1f2f6; font-size:15px; font-weight:bold; color:#2d6a4f;">' + (k.revenue||0) + ' Tr</td>';
                
                // Col 5: ROI (tóm tắt)
                var cp = k.totalPaid || 0;
                var netRev = k.revenue || 0;
                var roi = cp > 0 ? Math.round((netRev / cp)*100) : '--';
                var roiColor = roi === '--' ? '#888' : (roi > 300 ? '#27ae60' : (roi > 100 ? '#f39c12' : '#e74c3c'));
                var col5 = '<td style="border-bottom:1px solid #f1f2f6; font-size:15px; font-weight:bold; color:'+roiColor+';">' + roi + '%</td>';
                
                // Col 6: Rating
                var stars = '';
                var rv = Math.round(k.rating || 0);
                for(var st=1; st<=5; st++){ stars += '<i class="fa fa-star" style="color:'+(st<=rv?'#f1c40f':'#ddd')+';font-size:11px;"></i>';}
                var col6 = '<td style="border-bottom:1px solid #f1f2f6; font-size:13px;">' + stars + ' (' + (k.rating||0) + ')</td>';
                
                // Col 7: Actions
                var col7 = '<td style="border-bottom:1px solid #f1f2f6; text-align:right;">' +
                           '<div style="display:flex;gap:6px;justify-content:flex-end;">' +
                           '<button class="btn-sm btn-success" style="font-size:11px;padding:6px 10px;border-radius:6px;" onclick="if(window.openKolProfile) openKolProfile('+idx+')"><i class="fas fa-eye"></i> Detail</button>' +
                           '<button class="btn-sm btn-blue" style="font-size:11px;padding:6px 10px;border-radius:6px;" onclick="editKol('+idx+')"><i class="fas fa-edit"></i> Sửa</button></div>' +
                           '</td>';
                           
                return '<tr>' + col1 + col2 + col3 + col4 + col5 + col6 + col7 + '</tr>';
            }).join('');
            
            if(filtered.length === 0) {
                kl.innerHTML = '<tr><td colspan="7" style="text-align:center;padding:30px;color:#888;">Không tìm thấy KOL phù hợp!</td></tr>';
            }
        }"""

text = re.sub(r'function renderKols\(\) \{.*?\n        \}\n*(?=        document\.addEventListener|        // ===== KOL)', NEW_RENDER_KOLS + '\n\n', text, flags=re.DOTALL)

NEW_HEADERS = """<tr style="border-bottom:2px solid #eee; color:#777; font-size:13px; text-transform:uppercase;">
                                <th style="padding-bottom:10px;">Hồ sơ KOL/KOC</th>
                                <th style="padding-bottom:10px;">Chỉ số Hấp dẫn</th>
                                <th style="padding-bottom:10px;">Tình trạng</th>
                                <th style="padding-bottom:10px;">Dòng tiền (Tổng)</th>
                                <th style="padding-bottom:10px;">ROI (Tỷ suất)</th>
                                <th style="padding-bottom:10px;">Uy tín (Rating)</th>
                                <th style="text-align:right;padding-bottom:10px;">Hành Động</th>
                            </tr>"""

text = re.sub(r'<thead id="kolTableHead".*?</thead>', '<thead id="kolTableHead">\n                            ' + NEW_HEADERS + '\n                        </thead>', text, flags=re.DOTALL)

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print('SUCCESS')
