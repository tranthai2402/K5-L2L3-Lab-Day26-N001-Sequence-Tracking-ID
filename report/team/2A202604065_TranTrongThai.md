# Báo cáo cá nhân — TranTrongThai-2A202604065

## 1. Thông tin thành viên

- Họ tên: Trần Trọng Thái
- MSSV: 2A202604065
- Email: trantrongthai.aleri@gmail.com
- STT trong nhóm (khớp `2.json`): 2
- Khúc phụ trách (frame): 4–9
- Vai trò trong nhóm: Giữ guideline

## 2. Phần việc phụ trách

Gán cuboid 3D cho khúc frame 4–9 (gối frame 4 với người 1 và frame 9 với người 3), giữ và cập nhật
`QUYET_DINH.md` theo `GUIDELINE.md`, kiểm chéo khúc của người 3 (frame 9–15) và ghi biên bản vào
`KIEM_CHEO.md`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Gán độc lập frame 0 và frame 12 để đối chiếu với cả nhóm. Bản gán
  của tôi đếm 23 vật ở frame 0 (16 trước + 7 sau xe ghi hình) và 18 vật ở frame 12 (14 trước + 4 sau).
  Sau khi đối chiếu mới thấy mình **thiếu 1 `Cyclist`** ở frame 0 (35 điểm LiDAR, cả ba bạn đều gán)
  và **thiếu 2 `Pedestrian`** ở frame 12 (91 và 104 điểm, người 3 và người 4 đều gán) — ba vật này
  đã ghi vào `KIEM_CHEO.md` để bổ sung.
- **Phase 1 (cuboid):** 126 cuboid trong khúc 4–9, phân bố 20/21/21/21/21/22 theo từng frame.
  Theo lớp: 89 `Pedestrian`, 13 `Car`, 12 `Cyclist`, 6 `Van`, 6 `Truck`. Trong đó 86 khối ở nửa trước và
  40 khối ở nửa sau xe ghi hình (xem ca chưa chốt #5).
- **Kiểm chéo & sửa lỗi:** Rà khúc 9–15 của người 3, gồm so khớp frame gối 9 và rà tự động toàn khúc
  (cao độ đáy so với mặt phẳng RANSAC, khoảng cách 40 m, quét 360°). Kết quả ghi trong `KIEM_CHEO.md`:
  9 lỗi lệch kích thước/hướng/lớp tại frame 9, 0 lỗi cao độ và 0 vật vượt 40 m trong khúc 9–15.
  Đào sâu frame 9 bằng cách đo chiều cao trên mặt đường và mức khít của từng khối, tôi xác định được
  vùng đó có **hai vật tách rời** (khoảng trống 1,15 m có 0 điểm), trong đó vật gần cao 2,34 m nên
  không phải ô tô — cả khối của người 3 (lệch tâm 2,89 m, ôm 25% điểm) lẫn khối của chính tôi
  (chỉ ôm 49% điểm, rộng 1,46 m so với bề rộng thật 2,83 m) đều phải vẽ lại.
- **Phát hiện thêm ngoài phạm vi vòng kiểm chéo:** Khi rà frame nối 15 → 16, tôi thấy khúc 16–24 chỉ
  có 8 khối so với 17 khối ở frame 15. Vì cảnh gần như đứng yên (dịch chuyển đo được (−0,06 ; +0,23) m),
  tôi dịch từng khối frame 15 sang frame 16 và đếm lại điểm: **10 vật vẫn còn ≥ 10 điểm LiDAR mà không
  có khối**, gồm `Car` 2.843 điểm và `Cyclist` 1.213 điểm ở khoảng 15 m. Đo mật độ theo dải khoảng cách
  cho thấy khúc này chỉ có 1,1 khối/frame trong bán kính 25 m (ba khúc kia là 10,0 / 14,0 / 8,8) và có
  14 khối vượt 40 m. Đã ghi thành quyết định #8 và chuyển cho vòng kiểm chéo 3 → 4.
- **Phase 2 (tracking & `gid`):** Chưa làm — bộ dữ liệu hiện tại chưa có Track và chưa có `gid` nào
  được cấp, nên `nop_bai/p2/2.json` chưa tồn tại.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/2.json` (126 khối khúc 4–9, không sửa sau khi xuất)
- Bản sau sửa: `nop_bai/p1/2.json` (hiện giống hệt bản gốc vì chưa có sửa theo kiểm chéo)
- Ghi nhận khác: `QUYET_DINH.md` dòng #5 và #6 (do tôi ghi), toàn bộ `KIEM_CHEO.md`, `TEAM.md`

## 5. Tự đánh giá và bài học rút ra

- **Điểm làm được:** Khúc 4–9 đủ vật trong vùng 40 m, mọi khối đều ≥ 10 điểm LiDAR, đáy khối chạm
  mặt đường, và tôi đã gán cả frame gối 4 và frame gối 9 đúng quy ước.
- **Điểm phải sửa:** Kích thước các khối `Pedestrian` chưa ổn định giữa các frame — rộng dao động
  tới 0.5 m trên cùng một người, vượt xa mức 0.2 m mà `GUIDELINE.md` cho phép. Nguyên nhân là tôi ôm
  khối theo đám điểm nhìn thấy ở từng frame thay vì giữ một kích thước thống nhất cho cả Track.
  Tương tự, 53/89 khối `Pedestrian` và 6/6 khối `Truck` có hướng đúng bằng 0° — nghĩa là tôi để mặc
  định chứ chưa xoay mũi khối về phía mặt người/đầu xe như guideline yêu cầu.
- **Ba vật bị bỏ sót:** Ở hai frame hiệu chỉnh tôi thiếu 1 `Cyclist` và 2 `Pedestrian` mà các bạn đều
  gán. Lỗi này lẽ ra phải phát hiện ngay ở bước hiệu chỉnh, vì đó chính là mục đích của frame 0 và 12.
  Tôi đã rà lại bằng cách đếm điểm LiDAR trong khối chuẩn của từng người để xác nhận ba vật đó đủ
  ngưỡng 10 điểm, chứ không chỉ tin vào số đông.
- **Bài học về vai giữ guideline:** Câu "gán vật nhìn thấy trong ảnh camera" trong `GUIDELINE.md` dễ
  hiểu hai cách. Tôi hiểu là gán mọi vật có đủ điểm LiDAR trong 40 m, kể cả phía sau xe; hai bạn còn
  lại chỉ gán phần trước. Vì tôi giữ guideline nên lẽ ra phải phát hiện và chốt điểm này ngay ở bước
  hiệu chỉnh frame 0 và 12, thay vì để phát sinh lệch 51 khối rồi mới ghi vào sổ quyết định.
  Lần sau cần đọc rubric đối chiếu với guideline trước khi cả nhóm tách ra làm.
- **Bài học về kiểm chéo:** Khi hai khối của hai người lệch nhau, đừng chỉ so tâm và kích thước —
  phải đo xem khối nào ôm được bao nhiêu phần trăm điểm thật của vật. Ở frame 9, chính phép đo
  "49% so với 25%" mới cho thấy khối của tôi cũng sai, chứ không phải chỉ người 3 sai.
