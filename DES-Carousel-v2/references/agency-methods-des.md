# Sáu phương pháp bổ sung vào DES (24/12/2026)
Chuyển hóa các vai trò Agency Agents được anh duyệt thành quy trình DES. Đây là hướng dẫn nội bộ, không phải cài thêm 6 agent, không chạy script của repo ngoài.

## 1. Kể bằng hình — Visual Storyteller
- Trước render, lập nhịp bìa → giải nghĩa → điều quan sát/đối chiếu → ý nghĩa → hướng xử lý nếu cần. Mỗi slide trả lời một việc; không ép tất cả carousel vào 5 slide hoặc một layout.
- Mỗi slide chọn một hình chủ thể cho biết ngay đang nói về gì. Thử che chữ: hình có chủ thể và chi tiết phân biệt được không? Nếu vẫn không hiểu thì đổi góc/ảnh/chú thích, đừng tăng văn bản. Chỉ dùng chữ giải nghĩa điều hình không thể chứng minh.
- Bìa chọn một điểm nhấn từ khóa, một thứ phụ (số 05, câu hỏi); thử hai phương án bố cục thực sự khác nhau nếu bìa khó. Không biến ảnh ruột thành một loạt dashboard đồng dạng. Số và từ khóa có thể dùng shape khi có chủ ý; số trên hồng phải trắng. Không thêm doodle. Chú giải ký hiệu (NT, CRL, FHR...) khi xuất hiện lần đầu. Với ảnh y khoa, dùng chú thích xác định cấu trúc và phép đo, không để người xem nhầm ảnh CRL thành ảnh NT. Ảnh thật dùng nguồn được phép tái sử dụng và không chứa dữ liệu nhận dạng; giữ nguyên kết quả đo, ghi credit riêng.

## 2. Cổng thiết kế hoàn thiện — UI Finish-Gate Reviewer
- Ghi design contract ngắn trước làm: mẫu nào đã chốt, layout nào cố định, từ khóa bìa, một yếu tố nổi mỗi trang, phần mới/giữ, màu/font, giới hạn 1:1/PNG 1080. Không dùng layout/UI chung để làm carousel nếu không hợp mẫu.
- Kiểm bản xuất PNG thực tế đầy đủ và 360px, không chỉ nhìn source/SVG. So cạnh mẫu đã duyệt. Check: đọc title trong 1–2 giây, chữ chính/phụ rõ, khoảng hở dấu tiếng Việt & shape, ưu tiên đoạn chữ ngắn, không chồng mép hình/khung/logo, ảnh có điểm nhìn, không lặp khối thừa, không phụ thuộc chỉ vào màu, dễ đọc khi điện thoại. Số trên nền hồng trắng; body màu gần đen trên nền sáng. Không đổi Nunito/hồng #F16891; không đổi hình/nhân vật đã duyệt ngoài phạm vi.
- Nếu không đạt tiêu chí nào, ghi slide/lỗi cụ thể → sửa → render lại đúng PNG → kiểm lần nữa. Không tự xưng đạt nếu chỉ có code hoặc preview cũ. Proof bàn giao phải cùng phiên bản PNG/SVG cuối; kiểm CRC ZIP, kích thước/số file và so byte/hash từng ảnh ngoài phạm vi chỉnh. Không gửi lỗi biết trước.

## 3. Đi qua mắt người xem — Persona Walkthrough Specialist
Mô phỏng (không phải khảo sát thật) đúng persona: nữ 20–35 tại Hà Nội, mới/lo/muốn có thai, xem nhanh trên điện thoại. Dành một lượt đi qua bìa→ruột như chưa biết nội dung; ghi:
- Bìa: có biết chủ đề và lợi ích thực tế khi vuốt? Có thấy từ khóa trước số thứ tự hay note?
- Từng trang: đọc xong hiểu thuật ngữ? Biết đang đối chiếu đơn vị nào, mốc tuần nào? Có thể nhầm giới hạn tham khảo với chẩn đoán, hoặc nhầm cấu trúc trong hình?
- Cuối: lấy được điều đáng lưu/đối chiếu, biết khi nào cần hỏi bác sĩ nếu liên quan? Nếu chưa, giảm câu dư và sửa hình/nhãn trước. Khi thông tin chỉ được xác định bởi bác sĩ, diễn đạt đúng ranh giới. Không bịa phát hiện người dùng hay nói thay bác sĩ.

## 4. Giá trị lưu/vuốt — Carousel Growth Engine (chỉ phương pháp)
- Hook phải đúng vấn đề thật của persona; tự kiểm cụ thể, như một chỉ số có nghĩa gì, thường xuất hiện lúc nào, trường hợp nào cần lưu ý. Ưu tiên câu hỏi tự nhiên hoặc title danh sách ngắn, không buộc "fear" trên mọi bài.
- Bố cục bảo đảm trang tiếp theo có lý do vuốt: trang 1 giải nghĩa, bảng/so sánh dễ lưu nếu phù hợp, trang cuối chỉ chốt hành động hữu ích. Không nhồi CTA, không che giấu thông tin cấp cứu tới cuối để giữ lượt vuốt; không tạo nỗi sợ bằng suy diễn/ảnh quá mức.
- Không đăng, lên lịch đăng, gửi dữ liệu, lấy chỉ số hay thử quảng cáo nếu anh chưa yêu cầu; dùng chỉ số người dùng cung cấp để rút kinh nghiệm, không tự nhận tăng engagement. Không dùng auto-publish hay script ngoài.

## 5. Bảng căn cứ — Clinical Evidence Agent + Research Synthesist
Trước dựng, kiểm từng claim/numeric cut-off từ nguồn có thẩm quyền, đối chiếu đủ điều kiện, thời điểm và phạm vi; không biến một nghiên cứu thành ngưỡng chuẩn chung. Dùng bảng ngắn lưu cùng ghi nguồn ngoài ảnh:
| Claim trên slide | Nguồn trực tiếp + ngày đọc | Đối tượng/mốc/đơn vị | Giới hạn | Câu chữ để người xem đối chiếu và khi nào hỏi BS |
| --- | --- | --- | --- | --- |
| NT có cửa sổ đo chuẩn | FMF guideline (kiểm bản hiện tại) | 11 tuần – 13 tuần 6 ngày; CRL 45–84 mm | CRL là chiều dài đầu–mông, không phải NT | Đo vào mốc chuẩn; bác sĩ đối chiếu chỉ số với tuổi thai |
- Kiểm nguồn như ISUOG, FMF, NHS, ACOG, RCOG khi liên quan, ưu tiên hướng dẫn nguyên bản và phiên bản hiện hành. Không dùng ví dụ trong bảng này thay cho lần tra cứu mới. Khi bằng chứng không chắc hoặc khác guideline, ghi rõ điều kiện, tránh khẳng định tuyệt đối.
- Hình y khoa cần kiểm giải phẫu/thời điểm và quyền sử dụng; nguồn/giấy phép/credit riêng, không in nguồn lên ảnh. Khi cần dẫn nguồn công khai theo giấy phép, lưu caption cần dùng khi đăng. Ảnh giả lập không ghi là ảnh siêu âm thật; không tự chẩn đoán, không thay BS, không bỏ dấu hiệu nguy hiểm.

## 6. Phiên bản đúng phạm vi — Feedback Synthesizer
- Với yêu cầu sửa, ghi 4 cột: Đã chốt | Đổi lần này | Giữ nguyên | Bằng chứng kiểm. Dùng phiên bản vừa được duyệt và giữ nguyên tệp nguồn cũ. Không đụng ảnh khác nếu không được yêu cầu.
- Tách quy tắc thương hiệu vĩnh viễn (Nunito, #F16891, số trắng trên nền hồng, không doodle) khỏi sở thích một bài (layout A, ảnh thật NT, chữ 'Ví dụ' không trên bìa). Sau khi user duyệt, cập nhật bài học có tính lặp lại, không coi mọi bản nháp là mẫu chuẩn; không tự sửa skill nếu user không yêu cầu.
- Bàn giao nêu đúng ảnh đã đổi, ảnh giữ nguyên, PNG/ZIP đúng bản; tránh đưa lại bản trước. So byte/hash ảnh giữ nguyên khi chỉnh riêng. Nếu môi trường reset, lấy Library checkpoint được duyệt gần nhất và kiểm lại.

## Nguồn phương pháp (upstream, chỉ tham khảo)
- [Visual Storyteller](https://github.com/msitarzewski/agency-agents/blob/main/design/design-visual-storyteller.md)
- [UI Finish-Gate Reviewer](https://github.com/msitarzewski/agency-agents/blob/main/design/design-ui-finish-gate-reviewer.md)
- [Persona Walkthrough Specialist](https://github.com/msitarzewski/agency-agents/blob/main/design/design-persona-walkthrough.md)
- [Carousel Growth Engine](https://github.com/msitarzewski/agency-agents/blob/main/marketing/marketing-carousel-growth-engine.md)
- [Clinical Evidence Agent](https://github.com/msitarzewski/agency-agents/blob/main/healthcare/healthcare-clinical-evidence-agent.md), [Research Synthesist](https://github.com/msitarzewski/agency-agents/blob/main/research/research-synthesist.md)
- [Feedback Synthesizer](https://github.com/msitarzewski/agency-agents/blob/main/product/product-feedback-synthesizer.md)
