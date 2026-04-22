import codecs
import re

with codecs.open('hasaki_deals.html', 'r', 'utf-8') as f:
    content = f.read()

header_footer = re.split(r'<!-- DEALS MAIN SECTION -->', content)
if len(header_footer) == 2:
    header = header_footer[0]
    footer = re.split(r'</main>', header_footer[1])[1]
    
    product_template = '''
                    <div class="product-card">
                        <div class="product-card-img">
                            <img src="https://placehold.co/400x400/f5f5f5/666666?text=Image" alt="Product">
                            <span class="product-badge-discount">-30%</span>
                            <span class="product-badge-hot">HOT</span>
                            <button class="product-quick-add"><i class="fas fa-cart-plus"></i></button>
                        </div>
                        <div class="product-card-body">
                            <div class="product-card-brand">L\'OREAL</div>
                            <div class="product-card-name">Kem Chống Nắng L\'Oreal Paris Bảo Vệ Da Khỏi Tia UV 50ml</div>
                            <div class="product-card-rating">
                                <span class="stars">
                                    <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star-half-alt"></i>
                                </span>
                                <span class="rating-count">(450)</span>
                                <span class="sold-count">Đã bán 12k</span>
                            </div>
                            <div class="product-card-price">
                                <span class="price-current">239.000 ₫</span>
                                <span class="price-old">350.000 ₫</span>
                            </div>
                        </div>
                    </div>
'''
    
    banchay_main = '''    <!-- CATEGORY MAIN SECTION -->
    <main class="category-page" style="background-color: #f5f5f5;">
        <div class="container">
            <!-- Breadcrumb -->
            <div class="breadcrumb">
                <a href="index.html">Trang chủ</a> <i class="fas fa-chevron-right"></i> <span>Sản phẩm bán chạy</span>
            </div>
            
            <div class="cat-layout">
                <!-- Sidebar Filters -->
                <aside class="cat-sidebar">
                    <div class="filter-group">
                        <div class="filter-group-title">Danh Mục <i class="fas fa-chevron-up"></i></div>
                        <ul class="filter-list">
                            <li><a href="#" class="active">Tất cả sản phẩm bán chạy</a></li>
                            <li><a href="#">Sữa Rửa Mặt</a></li>
                            <li><a href="#">Tẩy Trang</a></li>
                            <li><a href="#">Nước Hoa Hồng / Toner</a></li>
                            <li><a href="#">Dưỡng Thể</a></li>
                            <li><a href="#">Bông Tẩy Trang</a></li>
                        </ul>
                    </div>
                    
                    <div class="filter-group">
                        <div class="filter-group-title">Thương Hiệu <i class="fas fa-chevron-up"></i></div>
                        <div class="filter-search-input">
                            <input type="text" placeholder="Tìm thương hiệu">
                            <i class="fas fa-search"></i>
                        </div>
                        <div class="filter-check-list">
                            <label><input type="checkbox"> La Roche-Posay</label>
                            <label><input type="checkbox"> CeraVe</label>
                            <label><input type="checkbox"> L'Oréal Paris</label>
                            <label><input type="checkbox"> Simple</label>
                            <label><input type="checkbox"> Bioderma</label>
                        </div>
                        <div class="filter-show-more">Xem thêm <i class="fas fa-angle-down"></i></div>
                    </div>
                    
                    <div class="filter-group">
                        <div class="filter-group-title">Mức Giá <i class="fas fa-chevron-up"></i></div>
                        <div class="price-inputs">
                            <input type="text" placeholder="TỪ">
                            <span>-</span>
                            <input type="text" placeholder="ĐẾN">
                        </div>
                        <ul class="price-options">
                            <li><a href="#">Dưới 100.000đ</a></li>
                            <li><a href="#">100.000đ - 300.000đ</a></li>
                            <li><a href="#">300.000đ - 500.000đ</a></li>
                            <li><a href="#">Trên 500.000đ</a></li>
                        </ul>
                    </div>
                </aside>
                
                <!-- Main Products Area -->
                <div class="cat-main">
                    <div class="sort-bar">
                        <div class="sort-left">
                            <span class="sort-label">Sắp xếp theo:</span>
                            <button class="sort-btn active">Bán chạy</button>
                            <button class="sort-btn">Mới nhất</button>
                            <button class="sort-btn">Giá Tăng Dần</button>
                            <button class="sort-btn">Giá Giảm Dần</button>
                        </div>
                        <div class="sort-right">
                            <span class="product-count">1,234 sản phẩm</span>
                            <div class="view-toggle">
                                <button class="view-btn active"><i class="fas fa-th-large"></i></button>
                                <button class="view-btn"><i class="fas fa-list"></i></button>
                            </div>
                        </div>
                    </div>
                    
                    <div class="products-grid">
''' + (product_template * 30) + '''
                    </div>
                    
                    <!-- Pagination -->
                    <div class="pagination">
                        <button class="page-btn"><i class="fas fa-chevron-left"></i></button>
                        <button class="page-btn active">1</button>
                        <button class="page-btn">2</button>
                        <button class="page-btn">3</button>
                        <button class="page-btn">...</button>
                        <button class="page-btn">25</button>
                        <button class="page-btn"><i class="fas fa-chevron-right"></i></button>
                    </div>
                </div>
            </div>
        </div>
    </main>
'''
    
    with codecs.open('san-pham-ban-chay.html', 'w', 'utf-8') as f:
        f.write(header + banchay_main + footer)
    print('Generated san-pham-ban-chay.html successfully.')
else:
    print('Failed to split hasaki_deals.html')
