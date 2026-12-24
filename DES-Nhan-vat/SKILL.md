---
name: des-nhan-vat
description: Giữ đúng nhân vật gốc DES Carousel khi đổi tư thế, biểu cảm, tương tác và đạo cụ cho nội dung mới.
---
# DES — Nhân vật carousel
Dùng kèm DES Carousel v2. Xem DES-Nhan-vat-Goc.png và đối chiếu đúng dòng ngày 06, 07 hoặc 08. pose-goc chứa hình cắt đối chiếu, không dùng làm ảnh tách nền. pose-svg chứa 4 nhóm tranh tách trực tiếp từ file gốc và PNG alpha đã kiểm; có thể còn mảng đổ bóng raster đi kèm, không phải bộ xương hay toàn bộ layer Illustrator.

## Giữ nhân vật, đổi diễn xuất
- Khóa tỉ lệ đầu/mặt, búi nâu cao và mái xéo theo lớp, dáng mắt/mũi, tông da ấm, áo hồng, đường viền và kiểu đổ bóng. Giữ nhận diện theo **một** bộ; không trộn sắc tóc và shading giữa ba ngày.
- Mỗi trang ghi ba việc trước khi vẽ: đang làm gì, cảm xúc nào, nhìn/chạm vào đâu. Ví dụ: “ngạc nhiên nhẹ, quay mắt nhìn bảng, tay chỉ đúng dòng” khác với “băn khoăn, nhìn hai món trên tay”.
- Biểu cảm mới: đổi mày, mí, hướng nhìn và miệng, không kéo méo khuôn mặt. Tư thế mới: giữ hình đầu, mái và thân đúng góc nhìn; vẽ lại phần vai/tay/bàn tay cần đổi, phối lớp tay trước/sau cơ thể, đặt tay thật sự chạm đạo cụ. Không chỉ lật tay, ghép bàn tay lệch góc hay làm thiếu ngón đang lộ. Tránh phóng to bụng không đúng ngữ cảnh.
- Dùng tư thế nguyên mẫu khi nó hợp ý trang. Nếu cần vẽ vector mới, tách nhóm đầu/tóc, mặt, thân/áo, tay sau, tay trước, bàn tay và đạo cụ; khớp neo ở cổ–vai–khuỷu–cổ tay. Tách phần mới, không tự làm phẳng nét cũ. Nếu chỉ có nguồn ảnh đã gộp, không tuyên bố có layer gốc.

## Chọn công cụ
- Mặc định giữ đường vector gốc trên cloud và vẽ thêm ở nhóm SVG riêng; tay, mặt và đạo cụ mới sửa độc lập được.
- Nếu mở được trên Illustrator, khóa phần không đổi. Puppet Warp chỉ để thử điều chỉnh nhỏ, chẳng hạn độ nghiêng cánh tay; không dùng để ép đổi góc lớn hoặc hình bàn tay, không làm méo mặt.
- Skill tạo ảnh chính thức của OpenAI chỉ dùng khi cần **phác tư thế/ảnh tham khảo** ngoài SVG. Nạp đúng ảnh nguồn của bộ đang làm và chỉ định phần đổi; không coi raster tạo ra là vector hoặc ảnh chuẩn đã duyệt. Không phụ thuộc tool bên thứ ba chưa kiểm.

## Kiểm trước khi giao
Đặt mẫu gốc và mẫu mới cạnh nhau. Kiểm mái/búi, màu, mặt, cổ/khớp tay, hướng mắt, ngón tay đang nhìn thấy, điểm chạm vật và bóng đổ. Xem ở cỡ điện thoại. Chưa có brief thật thì giữ bộ gốc; ở bài đầu trình một dáng mới để anh duyệt trước khi dựng cả bộ.

Tham chiếu: https://helpx.adobe.com/illustrator/using/tool-techniques/puppet-warp-tool.html ; https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md

## Bài học kiểm hình 18–21/12
- Khi tách từ artboard, chọn đầy đủ nhóm nhân vật (bao gồm định nghĩa clip/mask và all paths cần thiết), kiểm bằng mắt ở bản render alpha. Không dùng subset nếu thiếu đường tay/thân; ưu tiên pose đã tách nguyên nhóm khi phù hợp.
- Không tự mở to/trợn mắt để tạo lo âu; đổi hướng nhìn sau khi kiểm nhân vật mẫu, giữ mũi/miệng và mái tóc đúng nhận diện. Nếu pose gốc có mắt to nhưng đúng biểu cảm, không sửa máy móc toàn mặt.
- Với tư thế mới, trình ảnh cận ở 1080 px và 360 px: mặt, búi, cổ, vai, khuỷu, bàn tay đặt đúng bề mặt; ngón tay đủ theo góc nhìn, không xuyên hoặc dính shape. Nếu người dùng chỉ yêu cầu sửa nhân vật, bảo toàn typography đã chốt và các phần khác.
