# Thứ tự Phát triển Module (Dependency Order & Roadmap)

Dưới đây là cây phân rã thứ tự logic để Team Dev bắt tay vào hiện thực hóa dự án KOL Campaign Management từ con số 0 đến Hệ thống hoàn chỉnh. Các module tuyến dưới bắt buộc phải đợi module tuyến trên hoàn thiện.

### Lộ trình thi công (Roadmap)

`Giai đoạn 1` ➔ `Giai đoạn 2` ➔ `Giai đoạn 3` ➔ `Giai đoạn 4`

---

## 1. Giai đoạn 1: Core Foundation & Master Data (Nền tảng lõi)
*Phải làm đầu tiên, Database rỗng thì không có gì để ánh xạ.*

1. **Auth & RBAC (Role-Based Access Control):** 
   - Đăng nhập (Login/Logout), mã hoá mật khẩu.
   - Phân quyền: Quyền Kế toán (Chỉ duyệt chi), Quyền Marketing (Tạo chiến dịch).
2. **KOL Directory (Danh bạ KOL):**
   - Bảng Data thông tin gốc của KOL (Name, Phone, STK Ngân hàng, Link Social).
   - CRUD (Create, Read, Update, Delete) danh sách KOL.
3. **Dynamic Tier Configuration (Hệ thống Hạng):**
   - Component cài đặt hạng (Vàng, Bạc, Đồng) và logic chấm điểm tự động.

## 2. Giai đoạn 2: Campaign Management Setup (Khởi tạo Chiến dịch)
*Khi đã có List KOL, bắt tay xây dựng tính năng tạo Chiến dịch.*

1. **Campaign CRUD Module:**
   - Xây dựng Form tạo mới (Form 4 vùng đã thiết kế).
   - Validation ngân sách, parse định dạng ngày tháng.
2. **KOL Allocation Engine (Gán KOL vào Campaign):**
   - Chức năng Select Multi tìm kiếm KOL.
   - Thỏa thuận Booking vs Affiliate cho từng Assignee.

## 3. Giai đoạn 3: Tracking & Integration (Hòa mạng Data)
*Đòi hỏi phối hợp với Team IT Cốt lõi của Website Hasaki.*

1. **Webhook Tracking Endpoint:**
   - Mở cửa cổng API bảo mật để nhận Đơn hàng tự động từ Server Hasaki POS dội về.
2. **Metrics & KPI Aggregation:**
   - Cron-job chạy ngầm mỗi 15 phút: Tính tổng lượng Link Clicks, GMV theo thời gian thực (Real-time tracking).
   - Nạp dữ liệu vào Chart.js trên Tab Hiệu quả.

## 4. Giai đoạn 4: Financial & Settlement (Hệ thống Kế toán - Thanh toán)
*Giai đoạn đóng gói quy trình, đưa vào nghiệm thu.*

1. **Sổ phụ / Bank reconciliation:**
   - Sinh tự động phiếu Yêu cầu chi tiền (Payment Request) mỗi khi hoàn thành Chiến dịch.
2. **Approval Workflow (Luồng Duyệt):**
   - Click duyệt -> Đổi trạng thái -> Thông báo Mail/Zalo cho KOL báo đã nhận tiền.

---

### Sơ đồ Khóa phụ thuộc (Dependency Graph)

```mermaid
graph LR
    A[Core Data: Quản lý Tier & Profile KOL] --> B[Campaign Creation]
    B --> C[Assign KOL & Booking Price]
    
    D[Hasaki Website Orders API] -->|Webhooks| E[Tracking Engine]
    C --> E
    
    E --> F[Dashboard Analytics / ROAS Chart]
    E --> G[Sổ phụ Kế Toán & Payouts]
```
