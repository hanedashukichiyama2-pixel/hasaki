# Cấu trúc Cơ sở dữ liệu (Database Schema)

Dựa trên các Usecase quản lý KOL và Chiến dịch (Campaign) của Hasaki, hệ thống sử dụng Cơ sở dữ liệu Quan hệ (RDBMS) như **PostgreSQL** hoặc **MySQL** nhằm đảm bảo tính toàn vẹn dữ liệu (ACID) cho dòng tiền và phân tích đối soát.

## 1. Sơ đồ Thực thể Liên kết (ERD)

```mermaid
erDiagram
    USERS ||--o{ CAMPAIGNS : creates
    KOL_TIERS ||--o{ KOLS : assigns
    KOLS ||--o{ CAMPAIGN_KOL : participates
    CAMPAIGNS ||--o{ CAMPAIGN_KOL : includes
    CAMPAIGN_KOL ||--o{ TRANSACTIONS : receives
    CAMPAIGN_KOL ||--o{ METRICS : tracks

    USERS {
        int id PK
        string username
        string password_hash
        string role "Admin, Staff"
        timestamp created_at
    }

    KOL_TIERS {
        int id PK
        string name "Vàng, Bạc, Đồng"
        float min_engagement
        string color_code
    }

    KOLS {
        int id PK
        int tier_id FK
        string full_name
        string avatar_url
        string platform "Tiktok, FB, IG"
        int followers
        float er_rate
        string status
        timestamp created_at
    }

    CAMPAIGNS {
        int id PK
        int creator_id FK
        string name
        string time_range
        float budget_allocated
        float target_revenue
        string status "Sắp tới, Đang diễn ra, Hoàn thành"
        text guidelines
        timestamp created_at
    }

    CAMPAIGN_KOL {
        int id PK
        int kol_id FK
        int campaign_id FK
        float commission_rate
        float custom_booking_price
        string post_url
        int specific_kpi_target
    }

    TRANSACTIONS {
        int id PK
        int campaign_kol_id FK
        float amount
        string type "Booking, Affiliate"
        string status "Đã thanh toán, Chờ đối soát"
        date payment_date
    }

    METRICS {
        int id PK
        int campaign_kol_id FK
        int clicks
        int conversions
        float gmv_generated
        date recorded_date
    }
```

## 2. Chi tiết các Bảng cốt lõi

### 2.1 Bảng `kols` (Lưu thông tin hồ sơ KOL/KOC)
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | UUID | PK | Định danh KOL |
| `tier_id` | INT | FK | ID hạng (Kim Cương, Vàng...) |
| `full_name` | VARCHAR(255) | NOT NULL | Tên KOL |
| `followers` | INT | DEFAULT 0 | Tổng số lượng người theo dõi |
| `er_rate` | DECIMAL(5,2) | | Tỉ lệ tương tác (Engagement Rate) |
| `status` | VARCHAR(50) | | Trạng thái (Hoạt động, Ngừng, Chờ duyệt) |

### 2.2 Bảng `campaigns` (Chiến dịch quản lý)
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | UUID | PK | Định danh Chiến dịch |
| `name` | VARCHAR(255) | NOT NULL | Tên (VD: Mega Sale 9.9) |
| `budget_allocated`| DECIMAL(15,2) | | Tổng ngân sách cấp (Triệu VNĐ) |
| `target_revenue` | DECIMAL(15,2) | | Mục tiêu doanh thu KPI |
| `status` | VARCHAR(50) | | Sắp tới, Đang chạy, Hoàn thành |

### 2.3 Bảng `campaign_kols` (Pivot mapping KOL tham gia Chiến dịch)
*Đây là bảng quan trọng nhất kết nối KOL với Chiến dịch.*
| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | UUID | PK | Định danh riêng của Assign |
| `kol_id` | UUID | FK | Mã KOL |
| `campaign_id` | UUID | FK | Mã Chiến dịch |
| `booking_price` | DECIMAL(15,2) | | Giá thuê (nếu có) |
| `commission_rate` | DECIMAL(5,2) | | Tỉ lệ % Affiliate (Cpa) |
| `post_url` | TEXT | | Link Video/Bài viết KOL đã lên |

### 2.4 Bảng `transactions` (Sổ phụ giải ngân)
Lưu trữ mọi lịch sử luân chuyển dòng tiền trả cho KOL.
| Column | Type | Constraints | Description |
|---|---|---|---|
| `tx_code` | VARCHAR(50) | UNIQUE | Mã giao dịch hệ thống (`#TX-...`) |
| `amount` | DECIMAL(15,2) | NOT NULL | Số tiền chi |
| `type` | VARCHAR(50) | | Loại: Booking, Commission, Bonus |
| `status` | VARCHAR(50) | | Đã nghiệm thu, Chờ đối soát, Hủy |
