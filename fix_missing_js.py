import codecs

fp = r'c:\xampp\htdocs\hasaki\admin.html'
with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

NEW_JS = """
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
                var bg = k.rank==='Diamond'?'#9b59b6':k.rank==='Gold'?'#f1c40f':k.rank==='Silver'?'#bdc3c7':'#95a5a6';
                var rankBadge = '<span style="background:' + bg + ';color:white;font-size:10px;padding:2px 6px;border-radius:10px;display:inline-block;margin-top:4px;">' + (k.rank||'Basic') + '</span>';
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
                           '<button class="btn-sm btn-blue" style="font-size:11px;padding:5px 8px;"><i class="fas fa-edit"></i> Sửa</button></div>' +
                           '<div style="margin-top:6px;font-size:11px;color:#aaa;cursor:pointer;" onclick="showToast(\\\'Đã chép link: '+(k.link||'hasaki.vn/aff')+'\\\')"><i class="fas fa-link"></i> Copy Link</div>' +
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
            setTimeout(renderKols, 100);
        });
"""

# Let's find the FIRST `</script>` tag after `var kolData = [`
# Because that's the main JS block where renderKols should live so it can access kolData and be called by DOMContentLoaded.
idx = text.rfind('</script>')
if idx != -1:
    # insert before the last script tag
    text = text[:idx] + NEW_JS + '\n' + text[idx:]
    with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)
    print("SUCCESS: Injected using rigid string splicing.")
else:
    print("FAILED: Could not find </script>")
