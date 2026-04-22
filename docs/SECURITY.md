# Chính Sách Bảo Mật Quy Trình (Security Guidelines)

Tài liệu này quy định các tiêu chuẩn phòng thủ và bảo mật tối thượng dành cho Hệ thống Quản trị **Hasaki KOL & Campaign Management**. Mọi lập trình viên tham gia dự án (kể cả AI Agent) đều phải tuân thủ nghiêm ngặt để bảo vệ dữ liệu nội bộ và dòng tiền của công ty.

---

## 1. Bảo Mật Xác Thực & Phân Quyền (Authentication & Authorization)

### 1.1 Khóa chặt Điểm vào (Entry Points)
- **Cơ chế Token:** Hệ thống sử dụng State-less JWT (JSON Web Token) có thời hạn ngắn (`expires_in: 1h`) kèm theo cơ chế Refresh Token xoay vòng (Rotation).
- **Mã hóa Mật khẩu:** Tuyệt đối không lưu mật khẩu ở dạng Raw Text. Bắt buộc dùng `Bcrypt` (chuẩn độ ngâm Work Factor >= 10) hoặc `Argon2`.
- **Ràng buộc Phiên (Session):** Mỗi user chỉ được đăng nhập tối đa trên 2 thiết bị. Session sẽ bị tước lập tức (Revoked) nếu phát hiện khác biệt lớn về địa lý (IP Geo-jumping).

### 1.2 Phân quyền Chặt chẽ (RBAC)
- Khai báo 3 Role cốt lõi với giới hạn cứng trên code Backend (không dựa dẫm vào ẩn hiện UI ở Frontend):
  1. **Super Admin:** Có quyền sinh / khóa tài khoản nội bộ khác.
  2. **Marketing Manager:** Quản lý Chiến dịch, gán KPI KOL, tạo mới KOL. Nhưng **TUYỆT ĐỐI KHÔNG ĐƯỢC** duyệt giải ngân dòng tiền.
  3. **Kế toán (Accountant):** Quyền Review đối soát (Audit). Quyền bấm "Duyệt chi" - Cần mã OTP (2FA) trước khi tiền được chuyển đi.

---

## 2. Bảo Vệ Giao Tiếp API (API & Transport Security)

### 2.1 Webhook Integrity (Luồng Nhận Đơn Chuyển Đổi)
Khi Hệ thống Bán Hàng Hasaki gửi lệnh (Webhook) báo cáo "KOL này vừa ra 100 đơn hàng trị giá x tiền":
- **Xác minh Chữ ký (Signature Verification):** Payload trả về luôn đi kèm Header `X-Hasaki-Signature`. Signature này là chuỗi băm `HMAC-SHA256` của Body và một Secret Key được trao đổi từ trước. 
- => Tránh kẻ gian giả mạo bắn request tạo danh thu ảo để chuộc lợi Hoa hồng.

### 2.2 Rate Limiting & Throttling
- API Admin (như List KOL) được giới hạn 100 requests / phút / User ID.
- API Tạo Chiến Dịch / Sửa thông tin được limit cứng hơn: 20 reqs / phút nhằm chống lại việc Submit liên tục.

### 2.3 Bảo Vệ Payload
- Tắt toàn bộ header lộ công nghệ Backend (`X-Powered-By: Express` , `Server: Nginx/1.18`).
- Chặn mọi origin không đáng tin qua cấu hình máy chủ Nginx (Chỉ cho phép `Admin Dashboard Domain`).

---

## 3. Chống Khai Thác Lỗ Hổng Ứng Dụng (Application Defense)

### 3.1 Chống tiêm nhiễm mã độc (Injection Attacks)
- **SQL Injection:** Không sử dụng Raw Query nối chuỗi (`WHERE name = '` + req.body.name + `'`). Bắt buộc dùng Parametrized Queries hoặc ORM (Sequelize, Prisma, TypeORM).
- **XSS (Cross Site Scripting):** Mọi text nhập từ Admin (Ví dụ: "Guidelines cho KOL") khi render ra HTML phải được Sanitized trước (VD: qua thư viện DOMPurify). Ngăn chặn mã Script trộm cookie hiển thị lén lút trong Admin Dashboard.

### 3.2 Security Audit Trails (Nhật ký Truy Vết Hành Động)
- Mọi cú Click làm thay đổi cơ sở dữ liệu (`POST`, `PUT`, `DELETE`) đều phải ghi vào bảng `activity_logs`.
- **Nội dung lưu:** `Ai (User ID)` -> `Làm hành động gì` -> `Lúc nào (Timestamp)` -> `Từ IP nào` -> `Dữ liệu Cũ (Before)` -> `Dữ liệu Mới (After)`.
- **Mục đích:** Khi có nhân viên gian lận đổi Hệ số % Affiliate của một KOL thân quen, Kế toán sẽ dễ dàng truy vết và cách ly.

---

## 4. Quyền Riêng Tư (Data Privacy)

Dữ liệu KOL chứa thông tin cực kỳ nhạy cảm (Sinh trắc, Tài khoản ngân hàng, Địa chỉ nhà).
- Card / Bank Numbers của KOL lưu trên DB phải được mã hoá 2 chiều bằng `AES-256-GCM` (Mã hoá At-Rest).
- Nhân viên hệ thống Admin Dashboard chỉ thấy đuôi thẻ (`**** **** **** 1234`) trừ trường hợp có ủy quyền đặc biệt (Role Kế Toán giải ngân). 

*Tài liệu này được biên soạn độc lập. Mọi vi phạm nguyên tắc bảo mật trên phải được coi là vi phạm nghiêm trọng và sẽ Rollback hệ thống ngay lập tức.*
