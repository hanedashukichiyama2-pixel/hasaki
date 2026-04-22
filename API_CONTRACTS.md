# API Contracts

Tài liệu này xác định giao thức giao tiếp giữa Frontend (Trang Admin Dashboard) và Backend (API Server). Hệ thống tuân thủ kiến trúc **RESTful API** với định dạng **JSON**.

## 1. Authentication (Xác thực)

### 1.1 `POST /api/v1/auth/login`
- **Mô tả:** Đăng nhập hệ thống Admin.
- **Request Body:**
```json
{
  "username": "admin@hasaki.vn",
  "password": "hashed_password"
}
```
- **Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI...",
    "expires_in": 3600,
    "user": { "id": 1, "role": "Admin", "name": "Quản trị viên" }
  }
}
```

---

## 2. Quản lý KOL / Tier

### 2.1 `GET /api/v1/kols`
- **Mô tả:** Lấy danh sách KOL (có phân trang & Lọc).
- **Query Params:** `?page=1&limit=20&tier=12&search=Ha+Quynh+Trang`
- **Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": "k_123",
      "full_name": "Hà Quỳnh Trang",
      "tier": { "id": 12, "name": "Kim Cương", "color": "#e74c3c" },
      "followers": 1500000,
      "er_rate": 15.5
    }
  ],
  "meta": { "total": 150, "pages": 8 }
}
```

### 2.2 `PUT /api/v1/kols/{id}/tier`
- **Mô tả:** Cập nhật Hạng cho một KOL cụ thể.
- **Request Body:** `{ "tier_id": 15 }`
- **Response (200 OK):** `{ "success": true, "message": "Cập nhật hạng thành công" }`

---

## 3. Chiến Dịch (Campaigns)

### 3.1 `POST /api/v1/campaigns`
- **Mô tả:** Tạo mới Chiến dịch KOL (Mọi dữ liệu 4 Tab).
- **Request Body:**
```json
{
  "name": "Mega Sale 9.9",
  "budget_allocated": 150000000,
  "target_revenue": 500000000,
  "time_start": "2026-09-01T00:00:00Z",
  "time_end": "2026-09-10T23:59:59Z",
  "assigned_kol_ids": ["k_123", "k_456"],
  "commission_rate_default": 15.0
}
```
- **Response (201 Created):** `{ "success": true, "campaign_id": "c_999" }`

### 3.2 `GET /api/v1/campaigns/{id}/details`
- **Mô tả:** Lấy toàn bộ thông tin chi tiết của 1 Campaign (Để fill vào 4 tab của Detail Modal).
- **Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "overview": {
      "kol_count": 25,
      "budget_spent": 45000000,
      "current_revenue": 125000000,
      "roas": 2.77
    },
    "kols": [
      { "id": "k_123", "name": "Hà Quỳnh Trang", "post_url": "tiktok.com/.../video", "clicks": 4500 }
    ],
    "transactions": [
      { "tx_code": "TX-091", "amount": 15000000, "status": "Paid" }
    ]
  }
}
```

---

## 4. Báo cáo Tín Hiệu (Webhooks / Analytics)

### 4.1 `POST /api/v1/webhooks/tracking`
- **Mô tả:** API hứng dữ liệu lượt mua hàng (Conversion) từ hệ thống POS/Ecommerce đổ về để tính HOA HỒNG (Affiliate) cho KOL.
- **Request Body:**
```json
{
  "order_id": "ORD-556677",
  "total_value": 750000,
  "affiliate_code": "KOL_HAQUYNHTRANG",
  "timestamp": "2026-10-01T15:30:00Z"
}
```
