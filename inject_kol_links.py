import codecs
import re

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# 1. Update kolData array
old_kol_data = """        var kolData = [
            { name: 'Linh Barbie', type: 'KOL', platform: 'TikTok', followers: '2.8M', orders: 342, commission: '10%', status: 'active' },
            { name: 'Trong Hieu', type: 'KOC', platform: 'YouTube', followers: '890K', orders: 128, commission: '8%', status: 'active' },
            { name: 'Ami Pham', type: 'KOL', platform: 'Instagram', followers: '1.2M', orders: 215, commission: '12%', status: 'active' },
            { name: 'Ha Truc', type: 'KOC', platform: 'TikTok', followers: '450K', orders: 67, commission: '7%', status: 'inactive' },
            { name: 'Khanh Vy', type: 'KOL', platform: 'Facebook', followers: '3.1M', orders: 511, commission: '15%', status: 'active' },
            { name: 'Quoc Anh', type: 'KOC', platform: 'YouTube', followers: '220K', orders: 41, commission: '6%', status: 'pending' },
        ];"""

new_kol_data = """        var kolData = [
            { name: 'Linh Barbie', type: 'KOL', platform: 'TikTok', followers: '2.8M', orders: 342, commission: '10%', link: 'hasaki.vn/aff/linhbarbie', status: 'active' },
            { name: 'Trong Hieu', type: 'KOC', platform: 'YouTube', followers: '890K', orders: 128, commission: '8%', link: 'hasaki.vn/aff/tronghieu95', status: 'active' },
            { name: 'Ami Pham', type: 'KOL', platform: 'Instagram', followers: '1.2M', orders: 215, commission: '12%', link: 'hasaki.vn/aff/amipham', status: 'active' },
            { name: 'Ha Truc', type: 'KOC', platform: 'TikTok', followers: '450K', orders: 67, commission: '7%', link: 'hasaki.vn/aff/hatructik', status: 'inactive' },
            { name: 'Khanh Vy', type: 'KOL', platform: 'Facebook', followers: '3.1M', orders: 511, commission: '15%', link: 'hasaki.vn/aff/khanhvyoffical', status: 'active' },
            { name: 'Quoc Anh', type: 'KOC', platform: 'YouTube', followers: '220K', orders: 41, commission: '6%', link: 'hasaki.vn/aff/quocanhvlogs', status: 'pending' },
        ];"""

if old_kol_data in text:
    text = text.replace(old_kol_data, new_kol_data)

# 2. Update renderData for kolGrid
# Look for: return '<div class="kol-card"><div class="kol-avatar">' + init + '</div><h4>' + k.name + '</h4>' +
# We should parse using regex
match = re.search(r'var kg = document.getElementById\(\'kolGrid\'\);\s*if \(kg\) kg\.innerHTML = kolData\.map\(function \(k\) \{.*?(?=\}\)\.join\(\'\'\);)', text, flags=re.DOTALL)

if match:
    # Rewrite the whole mapping block to include the link
    new_kg_logic = """var kg = document.getElementById('kolGrid');
            if (kg) kg.innerHTML = kolData.map(function (k) {
                var ic = k.platform === 'TikTok' ? 'fab fa-tiktok' : k.platform === 'YouTube' ? 'fab fa-youtube' : k.platform === 'Instagram' ? 'fab fa-instagram' : 'fab fa-facebook';
                var init = k.name.split(' ').pop()[0];
                var linkText = k.link ? ('<div style="background:#f9f9f9;padding:6px 10px;border-radius:4px;font-size:11px;color:#555;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;">' + 
                  '<span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-right:8px;"><i class="fas fa-link" style="color:#2d6a4f;margin-right:5px;"></i>' + k.link + '</span>' +
                  '<i class="far fa-copy" style="cursor:pointer;color:#888;" onclick="showToast(\\\'Đã chép link: ' + k.link + '\\\')" title="Copy Link"></i></div>') : '';

                return '<div class="kol-card"><div class="kol-avatar">' + init + '</div><h4>' + k.name + '</h4>' +
                    '<p><i class="' + ic + '" style="margin-right:4px;"></i>' + k.platform + ' &middot; ' + k.type + ' &middot; ' + k.followers + ' followers</p>' +
                    linkText +
                    '<div class="kol-stats"><div><div class="val">' + k.orders + '</div><div class="lbl">Đơn hàng</div></div>' +
                    '<div><div class="val">' + k.commission + '</div><div class="lbl">Hoa hồng</div></div></div>' +
                    statusBadge(k.status) +
                    '<div class="kol-actions" style="margin-top:10px;"><button class="btn-sm btn-blue" style="font-size:12px;padding:6px 12px;"><i class="fas fa-edit"></i> Sửa</button>' +
                    '<button class="btn-sm" style="background:#eee;font-size:12px;padding:6px 12px;"><i class="fas fa-chart-bar"></i> Thống kê</button></div></div>';
            """
    text = text[:match.start()] + new_kg_logic + text[match.end():]
    
    with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)
    print("SUCCESS: KOL Affiliate Links injected")
else:
    print("FAILED: Could not find kolGrid block")
