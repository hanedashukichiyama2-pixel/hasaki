# Các Luồng Nghiệp Vụ Quan Trọng (Critical Paths)

Tài liệu này định nghĩa dòng chảy nghiệp vụ (Business Flows) nhạy cảm nhất trong hệ thống quản lý KOL. Lỗi ở các luồng này có thể gây thất thoát tài chính hoặc rủi ro pháp lý với đối tác KOL.

---

## 1. Luồng Khởi tạo Chiến dịch & Phân bổ Ngân sách (Campaign Creation)

Đây là thao tác có rủi ro cao vì nó chốt hạn mức CẤP VỐN (Budget).

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant Frontend
    participant CampAPI as Campaign API
    participant DB as System DB
    
    Admin->>Frontend: Mở Form "Tạo Chiến Dịch Nâng Cao"
    Admin->>Frontend: Nhập Ngân sách, Chọn KOL & Ấn Xuất bản
    Frontend->>CampAPI: POST /api/v1/campaigns (JSON Payload)
    
    CampAPI->>CampAPI: Validate() kiểm tra hạn mức ngân sách hợp lệ
    alt Ngân sách Vượt rào
        CampAPI-->>Frontend: 400 Error (Ngân sách bất thường)
    else Hợp lệ
        CampAPI->>DB: BEGIN TRANSACTION
        DB->>DB: Lưu Campaign Info
        DB->>DB: Mapping danh sách KOL (Campaign_KOL)
        DB->>DB: COMMIT TRANSACTION
        CampAPI-->>Frontend: 201 Created Success
        Frontend->>Frontend: Trigger renderCampaigns() & Hiện Toast
    end
```

---

## 2. Luồng Đối soát & Cập nhật Doanh thu Tự động (Tracking & ROAS Flow)

Hoạt động sống còn của Affiliate: Website bán được hàng phải ghi công cho KOL chuẩn xác, thời gian thực.

```mermaid
flowchart TD
    A([Khách hàng Mua hàng tại Hasaki.vn]) --> B{Áp dụng mã Coupon\nhoặc Link Affiliate KOL?}
    
    B -- Không --> C([Bỏ qua flow này])
    B -- Có --> D[Website ERP gọi Webhook tới \nKOL Report Service]
    
    D --> E[Report Service phân tích \nMã KOL -> Thuộc Chiến dịch nào?]
    
    E --> F[Database: Cộng `target_revenue`\nCộng `conversions`]
    
    F --> G{Tính toán Commission}
    G --> H[Update DB: Cập nhật Sổ phụ (Transactions)\nchuyển thành trạng thái Chờ Đối Soát]
    
    H --> I([Hoàn tất - Admin Refresh Modal Chi tiết sẽ thấy số GMV nhảy])
```

---

## 3. Luồng Chốt Sổ & Giải ngân Tiền cho KOL (Payout Flow)

Kế toán và Marketing phối hợp để xem xét mức độ hiệu quả trước khi chuyển khoản tiền thật.

```mermaid
sequenceDiagram
    autonumber
    actor KT as Kế Toán / Admin
    participant Syst as KOL System
    participant Bank as Banking API
    
    KT->>Syst: Mở "Modal Chi Tiết Chiến Dịch" -> Tab Ngân sách
    Syst-->>KT: Hiển thị các khoản nợ (Booking + Hoa hồng) "Chờ Đối Soát"
    KT->>Syst: Xem Review Link Bài Post & Checklist KPI
    
    alt Không đạt KPI
        KT->>Syst: Reject khoản chi -> Hạ tín nhiệm KOL (Trừ Rank)
    else Đạt KPI
        KT->>Syst: Nhấn "Phê duyệt Giải Ngân"
        Syst->>Bank: API Chuyển tiền (Momo/Napas) tới ví KOL
        Bank-->>Syst: SMS/Giao dịch Thành công
        Syst->>Syst: Cập nhật CSDL: Status -> "Đã thanh toán"
    end
```
