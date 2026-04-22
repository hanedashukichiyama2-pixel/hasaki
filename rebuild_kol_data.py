import codecs
import re
import json

fp = r'c:\xampp\htdocs\hasaki\admin.html'

with codecs.open(fp, 'r', 'utf-8') as f:
    text = f.read()

# Define the new rich KOL payload
NEW_KOL_DATA_JS = """        var kolData = [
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
        ];"""

# Replace the block. Wait, the block might have spaces or have been changed. We'll use regex.
replace_pattern = re.compile(r'var kolData = \[.*?\];', re.DOTALL)
if replace_pattern.search(text):
    text = replace_pattern.sub(NEW_KOL_DATA_JS, text)
    with codecs.open(fp, 'w', 'utf-8') as f:
        f.write(text)
    print("SUCCESS: Rich KOL data injected.")
else:
    print("FAILED: Could not find kolData array.")
