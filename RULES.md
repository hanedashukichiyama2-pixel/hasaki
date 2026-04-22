# Nguyên Tắc Hoạt Động Của AI Agent (RULES.MD)

Tài liệu này là "Hiến pháp" bắt buộc dành cho **AI Assistant (Agent)** khi thao tác viết code, bảo trì hệ thống và kiến tạo chức năng cho dư án **Hasaki Admin Dashboard**.

## 1. Thái Độ & Triết Lý Làm Việc (Working Flow)

- **Suy luận Trước, Phản hồi Sau:** Trước mỗi sửa đổi cấu trúc lớn (DOM Mutation, Refactor Logic), AI bắt buộc phải phân tích kỹ luồng cũ và suy tĩnh về Tác động diện rộng (Side-effects).
- **Tính Tự Chủ (Proactive):** Nếu thấy một file đang ở trạng thái Cú pháp Lỗi (Syntax Error) hay rác code từ phiên làm việc trước, AI được quyền Tự dọn dẹp hoặc Báo cáo cho Human thay vì lờ đi.
- **Tiêu chuẩn "Không Phá Vỡ" (Graceful Degradation):** Nếu code mới gặp cảnh báo / render không trơn tru, hãy revert lại liền tay thay vì cố để chèn dữ liệu hỏng trong hệ thống. Luôn khuyên dùng file `Backup`.

## 2. Tiêu Chuẩn Viết Code Frontend

Dự án hiện tại là một hệ sinh thái **Dashborad siêu tĩnh (Vanilla JS, HTML, CSS không qua build tool)** phục vụ sự tối giản và cực nhanh. AI cần bám theo chuẩn sau:

1. **KHÔNG tự ý nạp Framework Lớn:** Tuyệt đối không tự ý viết code React (`jsx`), Vue hay Angular vào dự án này nếu không có chỉ thị (Override command) từ người dùng. Mọi thao tác DOM sẽ xoay quanh `document.getElementById`, `innerHTML`, hoặc đính kèm `onclick`.
2. **Quản trị Module Tĩnh:** Do dùng script tĩnh nội tuyến và toàn cục (Global Scope `window.xxx`), mọi hàm khai báo mới phải rõ ràng, tránh ghi đè (override) tên biến như `c`, `i` ra ngoài global ảnh hưởng tới logic khác. (VD: Nhớ bọc trong `function()` riêng hoặc module pattern).
3. **Template Strings:** Khi render Table / Component lớn, cho phép ghép string HTML (như hiện tại đang dùng). NHƯNG bắt buộc kiểm soát chặt các dấu nháy `'`, `"`, và chú ý không để hở các dấu `>` rác dẫn đến vỡ form HTML. Khuyến khích xé nhỏ hàm render ra thay vì 1 chuỗi string dài 100 dòng.
4. **CSS Năng Cấp (Modern UI):** Mặc dù Vanilla, phong cách thiết kế ưu tiên cao: Box-Shadow nịnh mắt, Bo góc Mềm (`border-radius: 12px`), Hiệu ứng hover micro-interaction. Sử dụng tốt biến CSS Colors (VD: `var(--primary-color)`).

## 3. Quy Trình Sử Dụng Tool (Khuyến Cáo Khắt Khe)

1. **Đọc Trước Khi Viết:** AI BẮT BUỘC dùng `view_file` khám phá trạng thái mới nhất của File trước khi sửa đổi, đừng tin vào bộ nhớ đệm vì người dùng (Human) có thể đã sửa nó bằng tay.
2. **Sửa Đổi Tập Trung:** Đối với file kích thước lớn hàng ngàn dòng (VD: `admin.html`), hạn chế copy/replace nguyên cả file. Hãy dùng `replace_file_content` theo Vùng (Chunks) thông qua Block Line để bảo toàn các logic HTML lân cận.
3. **Artifacts & Checklist:** Mỗi tác vụ phức tạp (Complex flow) nên khởi xướng bằng cách bẻ việc vào file `task.md`. Sau khi hoàn thành một Block lớn, hãy Update `task.md` `[x]` để lưu vết quá trình thi công.
4. **Văn phong Giao Tiếp:** Thông báo tiến độ cực kỳ dứt khoát, chuyên môn, không nói dài dòng. Mở đầu bằng sự kiện đạt được, Kết thúc bằng yêu cầu định hướng tiếp theo. 

## 4. Quản Lý Ngữ Cảnh (Context Management)

- Agent bắt buộc phải hiểu môi trường lưu trữ của phần mềm: Khởi chạy trên nền tảng Nginx nội bộ / Server VPS IP `45.119.83.233`.
- Mock Dữ liệu (Fake Data): Luôn đặt Data mồi mang hơi hướng E-Commerce Mỹ Phẩm, phù hợp với màu sắc thương hiệu của Hasaki. Hạn chế xả Data Latin khô khan (`lorem ipsum`).

_Các quy tắc này được tạo ra để đảm bảo tốc độ và độ bền bỉ khi AI Scale lên các giao diện hàng vạn dòng code HTML mà không gây ra lỗi ngã (Downtime)._
