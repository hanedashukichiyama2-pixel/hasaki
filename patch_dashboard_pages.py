import codecs
fp = r'c:\xampp\htdocs\hasaki\admin.html'
text = codecs.open(fp, 'r', 'utf-8').read()

idx1 = text.find('<!-- KOL CAMPAIGN PAGE -->')
idx2 = text.find('<!-- USERS PAGE -->')

if idx1 == -1 or idx2 == -1:
    print('Failed to find boundaries')
    exit()

HTML_PAGES = """<!-- KOL CAMPAIGN PAGE -->
            <div class="page" id="page-kol-campaign" style="display:none;">
                <div class="filter-bar">
                    <input type="text" placeholder="🔍 Tên chiến dịch..." style="width:240px;">
                    <select>
                        <option>Tất cả trạng thái</option>
                        <option>Đang diễn ra</option>
                        <option>Sắp tới</option>
                        <option>Hoàn thành</option>
                    </select>
                    <input type="date" style="width:160px;" title="Ngày bắt đầu">
                    <button class="btn-sm btn-success">Lọc KPI</button>
                    <button class="btn-sm btn-blue" style="margin-left:auto;"><i class="fas fa-plus"></i> Tạo Chiến dịch</button>
                </div>
                <div class="table-card">
                    <div class="table-header">
                        <h4>Danh sách Campaign Toàn Hệ thống</h4>
                    </div>
                    <table style="width:100%; border-collapse:collapse; text-align:left;">
                        <thead>
                            <tr style="background:#f8f9fa;">
                                <th style="padding:15px 10px;">Tên Campaign</th>
                                <th style="padding:15px 10px;">Thời gian</th>
                                <th style="padding:15px 10px;text-align:center;">SL KOL</th>
                                <th style="padding:15px 10px;">Ngân sách Giải ngân</th>
                                <th style="padding:15px 10px;">Doanh thu Thu về</th>
                                <th style="padding:15px 10px;">Hiệu suất (ROAS)</th>
                                <th style="padding:15px 10px;">Trạng thái</th>
                                <th style="padding:15px 10px;text-align:right;">Thao tác</th>
                            </tr>
                        </thead>
                        <tbody id="camBodyList">
                            <!-- JS Will Render Here -->
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- KOL ANALYTICS PAGE -->
            <div class="page" id="page-kol-analytics" style="display:none;">
                <div style="background:#fff; border-radius:12px; box-shadow:0 1px 4px rgba(0,0,0,0.05); margin-bottom:25px; display:flex;">
                    <div class="ka-tab active" onclick="switchKaTab(0)" style="padding:15px 25px;font-weight:700;cursor:pointer;border-bottom:3px solid var(--primary-color);color:var(--primary-color);">Phân hạng A/B/C</div>
                    <div class="ka-tab" onclick="switchKaTab(1)" style="padding:15px 25px;font-weight:700;cursor:pointer;color:#666;border-bottom:3px solid transparent;">Công cụ So Sánh</div>
                    <div class="ka-tab" onclick="switchKaTab(2)" style="padding:15px 25px;font-weight:700;cursor:pointer;color:#666;border-bottom:3px solid transparent;">AI Dự báo Doanh thu</div>
                </div>

                <!-- Tab 1: Ranking Tier -->
                <div class="ka-content" id="kaTab0">
                    <div class="chart-grid" style="grid-template-columns: 1fr 1fr;">
                        <div class="chart-card">
                            <h4><i class="fas fa-medal" style="color:#f1c40f;margin-right:8px;"></i> Tỉ trọng Doanh thu theo Hạng</h4>
                            <div style="height:320px;position:relative;">
                                <canvas id="kaTierChart"></canvas>
                            </div>
                        </div>
                        <div class="chart-card">
                            <h4><i class="fas fa-list-ol" style="color:#3498db;margin-right:8px;"></i> Cơ cấu Cấp bậc KOL</h4>
                            <table style="width:100%; border-collapse:collapse; margin-top:15px;">
                                <thead>
                                    <tr style="background:#f8f9fa;">
                                        <th style="padding:12px;text-align:left;">Phân loại Hạng</th>
                                        <th style="padding:12px;text-align:left;">Cột mốc Doanh thu</th>
                                        <th style="padding:12px;text-align:left;">Số KOL</th>
                                        <th style="padding:12px;text-align:left;">Sản lượng</th>
                                    </tr>
                                </thead>
                                <tbody id="kaTierTable"></tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Tab 2: Compare -->
                <div class="ka-content" id="kaTab1" style="display:none;">
                    <div class="filter-bar" style="background:#fff;padding:20px;border-radius:12px;box-shadow:0 1px 4px rgba(0,0,0,0.05);justify-content:center;margin-bottom:20px;">
                        <span style="font-weight:700;color:#2c3e50;">KOL Nhóm 1:</span>
                        <select id="kaSelect1" style="width:250px;" onchange="renderKaCompare()"></select>
                        <span style="margin:0 15px;color:#e74c3c;font-weight:bold;font-size:16px;">VS</span>
                        <span style="font-weight:700;color:#2c3e50;">KOL Nhóm 2:</span>
                        <select id="kaSelect2" style="width:250px;" onchange="renderKaCompare()"></select>
                    </div>
                    <div class="chart-grid" style="grid-template-columns: 1fr 1.5fr;">
                        <div class="chart-card">
                            <h4><i class="fas fa-spider" style="color:#2ecc71;margin-right:8px;"></i> Đồ thị Năng lực Đa chiều</h4>
                            <div style="height:300px;position:relative;">
                                <canvas id="kaRadarChart"></canvas>
                            </div>
                        </div>
                        <div class="table-card" style="margin:0;">
                            <h4><i class="fas fa-balance-scale" style="color:#e67e22;margin-right:8px;"></i> Bảng Đối chiếu Giao dịch</h4>
                            <table style="width:100%; text-align:center; margin-top:10px;">
                                <thead>
                                    <tr style="background:#f8f9fa;">
                                        <th style="padding:12px;text-align:left;">Chỉ số Tracking</th>
                                        <th style="padding:12px;color:#3498db;" id="kaName1">KOL 1</th>
                                        <th style="padding:12px;color:#e74c3c;" id="kaName2">KOL 2</th>
                                    </tr>
                                </thead>
                                <tbody id="kaCompareTable">
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Tab 3: Prediction (AI) -->
                <div class="ka-content" id="kaTab2" style="display:none;">
                    <div class="table-card">
                        <div class="table-header">
                            <h4><i class="fas fa-robot" style="color:#9b59b6;margin-right:8px;"></i> Hệ thống Khuyến nghị & Ước tính Tháng tới</h4>
                        </div>
                        <table style="width:100%; border-collapse:collapse; text-align:left;">
                            <thead>
                                <tr style="background:#f8f9fa;">
                                    <th style="padding:15px;width:25%;">KOL/KOC</th>
                                    <th style="padding:15px;width:15%;">Xu hướng ER</th>
                                    <th style="padding:15px;width:15%;">Giá Click dự kiến</th>
                                    <th style="padding:15px;width:15%;color:#e67e22;">Doanh thu Khả thi</th>
                                    <th style="padding:15px;width:15%;">ROI Quy chiếu</th>
                                    <th style="padding:15px;width:15%;">Đề xuất Action</th>
                                </tr>
                            </thead>
                            <tbody id="kaPredictTable">
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>

            """

text = text[:idx1] + HTML_PAGES + '\n            ' + text[idx2:]

with codecs.open(fp, 'w', 'utf-8') as f:
    f.write(text)

print("SUCCESS: Campaign & Analytics HTML Overwritten Successfully")
