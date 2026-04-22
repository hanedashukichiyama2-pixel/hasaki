# strip_index_for_deals.py
with open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = '    <!-- HERO SECTION (Slider & App Banner) -->'
end_marker = '        <!-- Swiper JS -->'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    new_content = content[:start_idx] + """    <!-- DEALS MAIN SECTION -->
    <main class="deals-page" style="background-color: #f5f5f5; padding-bottom: 40px;">
        <div class="container deals-container">
            <!-- Header title -->
            <div class="flash-deal-header">
                <h1 class="flash-deal-title"><i class="fas fa-bolt"></i> FLASH DEAL</h1>
            </div>

            <!-- Tabs Navigation -->
            <div class="deal-tabs">
                <div class="deal-tab-item active">Tất cả</div>
                <div class="deal-tab-item">Mỹ Phẩm High-End</div>
                <div class="deal-tab-item">Chăm Sóc Da Mặt</div>
                <div class="deal-tab-item">Trang Điểm</div>
                <div class="deal-tab-item">Chăm Sóc Tóc Và Da Đầu</div>
                <div class="deal-tab-item">Chăm Sóc Cơ Thể</div>
                <div class="deal-tab-item">Chăm Sóc Cá Nhân</div>
                <div class="deal-tab-item">Nước Hoa</div>
            </div>

            <!-- Deals Grid -->
            <div class="deals-grid">
                <!-- Product Cards will go here -->
            </div>

            <!-- Pagination -->
            <div class="deals-pagination">
                <a href="#" class="page-nav">&lt;</a>
                <a href="#" class="page-num active">1</a>
                <a href="#" class="page-num">2</a>
                <a href="#" class="page-num">3</a>
                <a href="#" class="page-num">4</a>
                <a href="#" class="page-num">5</a>
                <span class="page-dots">...</span>
                <a href="#" class="page-num">127</a>
                <a href="#" class="page-nav">&gt;</a>
            </div>
        </div>
    </main>

""" + content[end_idx:]

    with open(r'C:\xampp\htdocs\hasaki\hasaki_deals.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("SUCCESS")
else:
    print(f"Failed. Start: {start_idx}, End: {end_idx}")
