import codecs
import re

with codecs.open('hasaki_deals.html', 'r', 'utf-8') as f:
    content = f.read()

header_footer = re.split(r'<!-- DEALS MAIN SECTION -->', content)
if len(header_footer) == 2:
    header = header_footer[0]
    footer = re.split(r'</main>', header_footer[1])[1]
    
    hot_deals_main = '''    <!-- HOT DEALS MAIN SECTION -->
    <main class="hot-deals-page">
        <div class="container">
            <!-- Breadcrumb -->
            <div class="hot-deals-breadcrumb">
                <a href="index.html">Trang chủ</a> <i class="fas fa-chevron-right"></i> <span>Chương trình HOT</span>
            </div>
            
            <div class="hot-deals-grid">
                <div class="hot-deal-item">
                    <a href="#"><img src="https://placehold.co/800x300/fbc2eb/a6c1ee?text=Sale+That+Khong+Dua" class="hot-deal-img" alt="Sale"></a>
                    <a href="#" class="hot-deal-title">1 & 3.4 Sale Thật Không Đùa - Quà Tặng Ngập Lối</a>
                </div>
                <div class="hot-deal-item">
                    <a href="#"><img src="https://placehold.co/800x300/a8e063/56ab2f?text=Khai+Truong+Chi+Nhanh" class="hot-deal-img" alt="Khai truong"></a>
                    <a href="#" class="hot-deal-title">Khai trương chi nhánh 311, 312 - Lạng Sơn, Phú Quốc</a>
                </div>
                <div class="hot-deal-item">
                    <a href="#"><img src="https://placehold.co/800x300/e0c3fc/8ec5fc?text=Duoc+My+Pham" class="hot-deal-img" alt="Duoc my pham"></a>
                    <a href="#" class="hot-deal-title">Dược Mỹ Phẩm - Giải Pháp Cho Mọi Làn Da</a>
                </div>
                <div class="hot-deal-item">
                    <a href="#"><img src="https://placehold.co/800x300/fad0c4/ffd1ff?text=Unilever" class="hot-deal-img" alt="Unilever"></a>
                    <a href="#" class="hot-deal-title">Unilever Nâng Niu Nét Đẹp Toàn Diện</a>
                </div>
                <div class="hot-deal-item">
                    <a href="#"><img src="https://placehold.co/800x300/3f51b1/5a55ae?text=Cong+Nghe+Cao" class="hot-deal-img" alt="Cong Nghe Cao"></a>
                    <a href="#" class="hot-deal-title">Thăng Hạng Nhan Sắc Với Công Nghệ Cao</a>
                </div>
                <div class="hot-deal-item">
                    <a href="#"><img src="https://placehold.co/800x300/f6d365/fda085?text=Sieu+Sale+Thang+4" class="hot-deal-img" alt="Sieu Sale"></a>
                    <a href="#" class="hot-deal-title">Siêu sale liên hoàn tháng 4</a>
                </div>
            </div>
        </div>
    </main>
'''
    
    with codecs.open('hot_deals.html', 'w', 'utf-8') as f:
        f.write(header + hot_deals_main + footer)
    print('Generated hot_deals.html successfully.')
else:
    print('Failed to split hasaki_deals.html')
