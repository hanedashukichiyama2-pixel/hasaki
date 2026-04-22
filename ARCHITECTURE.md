# Sơ đồ Kiến trúc Hệ thống (System Architecture)

Kiến trúc của module **Hasaki KOL Campaign** được thiết kế theo mô hình **Service-Oriented Architecture (SOA)**, tách biệt hoàn toàn Frontend Admin và Backend APIs để dễ dàng mở rộng, đồng thời có thể trao đổi dữ liệu mượt mà với sàn Ecommerce Hasaki hiện hữu.

## 1. High-Level Architecture (Cấp cao)

```mermaid
graph TD
    Client[("Trình duyệt Admin\n(HTML/JS/CSS)")] -->|HTTPS / REST API| ALB[Lớp Load Balancer\n(Nginx/Cloudflare)]
    
    ALB --> Gateway[API Gateway\n(Xử lý Auth, Rate Limit)]
    
    subgraph "KOL Management System (Backend)"
        Gateway --> AuthSvc[Authentication Service]
        Gateway --> KolSvc[KOL & Tier Service]
        Gateway --> CampSvc[Campaign & Budget Service]
        Gateway --> ReportSvc[Analytics & ROAS Service]
    }
    
    subgraph "Hasaki Ecosystem (External)"
        POS[Hasaki POS / Ecommerce Engine] -->|Webhook / Message Queue| ReportSvc
    }
    
    subgraph "Data Storage Layer"
        KolSvc --> MasterDB[(PostgreSQL\nMaster DB)]
        CampSvc --> MasterDB
        ReportSvc --> ClickDB[(ClickHouse \n/ TimescaleDB)]
        
        AuthSvc --> RedisCache[(Redis Cache\nSession & Rate Limit)]
        KolSvc --> RedisCache
    }
```

## 2. Diễn giải các Thành phần cốt lõi

### 2.1 Frontend (Trình duyệt Admin)
- Được code hoàn toàn bằng `HTML/CSS/JS (Vanilla)` gọn nhẹ. Không phụ thuộc nặng vào framework cỡ lớn (React/Vue) để tải thần tốc vào máy cấu hình thấp.
- Logic Rendering nội bộ qua các functions như `renderCampaigns()`.
- Lợi ích: Khởi động dưới `<1s`, thân thiện với quản trị viên.

### 2.2 Lớp Mạng & Điều phối (Nginx & API Gateway)
- Phục vụ file tĩnh (HTML, CSS).
- `Reverse Proxy` định tuyến các request chứa `/api/v1/*` về phía máy chủ Node.js/Go.
- Block các hành vi đánh chặn, DDOS.

### 2.3 Microservices Nội bộ
- **KOL & Tier Service:** Xử lý việc xếp hạng (Vàng, Bạc, Đồng), phân tích Engagement Rate. Cập nhật động cấu hình Tier.
- **Campaign & Budget Service:** Quản lý ngân sách 4 Zone của chiến dịch. Tính khái toán xem chiến dịch vượt ngân sách chưa (Burn rate).
- **Analytics Service:** Nhận webhook từ Website bán hàng Hasaki. Khi có đơn hàng từ mã giới thiệu của KOL, service này cập nhật ngay GMV, tính ROAS tự động. Cơ sở dữ liệu thường dùng dòng **Time-Series (ClickHouse)** để đếm click nhanh.

### 2.4 Tích hợp ngoài (Ecommerce & Tracking)
- Nền tảng bán hàng cốt lõi của Hasaki đóng vai trò cấp dữ liệu (Order data).
- Liên lạc bất đồng bộ (Asynchronous) qua Kafka hoặc webhook để tránh thất thoát dữ liệu hoa hồng KOL khi mạng chập chờn.
