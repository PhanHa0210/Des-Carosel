# Bài đã chốt — 06 KIỂU ĐAU BỤNG KHI CÓ THAI CẦN LƯU Ý — V15
- 8 ảnh 1080 x 1080; bản duyệt đúng ảnh tổng ngày 24/12/2026. Không phải template mới.
- illustrator-svg/: 8 SVG nguồn phân lớp chỉnh sửa, ảnh minh họa bitmap có liên kết tương đối tới Minh-Hoa-Da-Chot.png (chỉ lưu một lần để tránh lặp dữ liệu). Các phần khác vector/text.
- illustrator-svg/: 8 SVG nhóm theo nền lưới, card, blur, nút X, hashtag, tiêu đề, minh họa, nội dung. Đây là bản hỗ trợ nhập Illustrator, chưa chạy bằng Illustrator.
- PDF và bộ SVG nhúng tự chứa đầy đủ được lưu trong Library của chủ dự án (không commit PDF/ZIP trùng 8 ảnh). Không đổi đuôi PDF thành AI.
- fonts/: Nunito và giấy phép OFL. Windows: cài 400/700/900 static trước khi nhập; không cài trùng variable nếu gây xung đột.
- Để tạo AI native: giải nén toàn bộ; mở Adobe Illustrator; File > Scripts > Other Script > chọn Tao-8-Artboard-Illustrator.jsx. Script tạo tài liệu mới, 8 artboards, lưu .ai cạnh script và không ghi đè. Sau đó kiểm tra chữ Việt có editable, blur, clip, hình minh họa và so với 8 PNG đã duyệt. Nếu import SVG có sai khác do phiên bản AI, ưu tiên mở SVG riêng, hoặc mở PDF để tham chiếu; không gọi AI đã xác minh trước khi thực sự chạy.
- Cloud Linux không có Illustrator, không có desktop Windows kết nối. Script chưa chạy thử bằng Illustrator native.
- Nguồn y khoa lưu trong Nguon-va-ban-giao.md, không in trên ảnh.

- Mở SVG trực tiếp hoặc dùng JSX (cài Nunito trước). Không đổi tên SVG thành AI.
