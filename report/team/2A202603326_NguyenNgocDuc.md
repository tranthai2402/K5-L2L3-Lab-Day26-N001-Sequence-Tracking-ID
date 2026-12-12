# Báo cáo cá nhân — NguyenNgocDuc-2A202603326

## 1. Thông tin thành viên

- Họ tên: Nguyễn Ngọc Đức
- MSSV: 2A202603326
- Email: nnduc1520@gmail.com
- STT trong nhóm (khớp `1.json`): 1 (`1.json`)
- Khúc phụ trách (frame): 0–4
- Vai trò trong nhóm: Trưởng nhóm (TEAM.md, ghép tệp, quản lý repo nhóm); người cấp `gid` đầu tiên ở Phase 2

## 2. Phần việc phụ trách

Với vai trò trưởng nhóm, tôi lập và quản lý repo nhóm, điền bảng thành viên và chia khúc frame trong
`TEAM.md` theo `PHOI_HOP.md`, điều phối tiến độ giữa bốn người. Tôi gán cuboid 3D cho khúc đầu tiên
(frame 0–4, gối frame 4 với người 2) ở Phase 1, rồi ở Phase 2 gộp các khối thành Track và là người
cấp `gid` đầu tiên, nên các số `gid` nhỏ nhất của chuỗi xuất phát từ khúc của tôi. Tôi cũng phụ trách
gom tệp `nop_bai/p1/1.json` của các thành viên để chạy `tools/ghep.py`, sinh `khac_biet_p1.csv`
làm căn cứ cho kiểm chéo ở các frame gối.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Ở frame 0 tôi gán **17 vật**, tất cả nằm ở nửa trước xe ghi hình
  (0 khối `x < 0`). Con số này khớp với người 3 và với phần nửa trước của người 4, và được ghi vào
  `QUYET_DINH.md` làm con số chuẩn thống nhất "17 vật phía trước" (phần chênh 6–7 vật nửa sau thuộc
  quyết định #5). Tuy vậy, khi đối chiếu tôi thấy hai thiếu sót của mình: (1) **chưa gán frame 12** —
  `1.json` không có khối nào ở frame 12, nên bảng đối chiếu ghi "(không có)"; (2) frame 0 của tôi
  **không có khối `Truck`** nào, trong khi quyết định #2 đã chốt gán `Truck` cho đuôi xe lớn phía trước
  LiDAR. Vật này người 2 đã gán ở frame 4 (`Truck` (28,8 ; 0,3), dòng "chỉ người 2 gán" trong
  `khac_biet_p1.csv`).
- **Phase 1 (cuboid):** Gán 17 vật trong khúc frame 0–4 (5 `Car`, 11 `Pedestrian`, 1 `Cyclist`), mỗi
  vật có khối ở cả 5 frame (tổng **85 khối**), gồm cả frame gối 4 với người 2. Không có khối nào ở
  nửa sau xe, theo cách hiểu "gán vật nhìn thấy trong ảnh camera" của `GUIDELINE.md`. Ca khó nhất là
  nhóm 5 `Pedestrian` đứng sát nhau ở khoảng 13–15 m (y từ −5,0 đến −8,2): đám điểm dính liền nên phải
  dùng hình chiếu Top để tách từng người. Ca thứ hai là vật ở xa gần ngưỡng 40 m: ba `Pedestrian` ở
  khoảng 35–36 m và hai `Car` ở 39–41 m. Riêng xe ở (41,2 ; 3,2) tại frame 0 cách xe ghi hình 41,3 m,
  **vượt giới hạn 40 m** của guideline. Xe tiến lại 37,9 m ở frame 4, nên lẽ ra chỉ được bắt đầu gán
  từ frame xe vào trong 40 m.
- **Kiểm chéo & sửa lỗi:** Kết quả ghép ở frame gối 4 (cặp 1–2) trong `khac_biet_p1.csv`:
  - 5 vật chỉ tôi gán (2 `Car`, 3 `Pedestrian`);
  - 8 vật chỉ người 2 gán, trong đó 7 ở `x < 0` (phụ thuộc quyết định #5) và 1 `Truck` tôi bỏ sót;
  - 9 dòng lệch kích thước/hướng `Pedestrian`, 1 dòng lệch kích thước `Cyclist`;
  - 1 xe khác lớp `Car` / `Van` ở (37,7 ; 3,6).

- **Phase 2 (tracking & `gid`):** Gộp 17 vật trong frame 0–4 thành **17 Track**, không còn khối Shape
  lẻ nào trong khúc. Tôi cấp `gid` 1–12 và 16–20 và bỏ qua 13–15 vì người 2 đã cấp ba số này. Hiện
  `SO_ID.csv` mới ghi `gid` 1–4. Các `gid` 5–12 và 16–20 **chưa được ghi vào sổ**, cần bổ sung để
  tránh người khác cấp trùng. Khi đối chiếu với tệp P2 của người 2 ở biên khúc, tôi thấy hai ca cần chốt:
  - **`gid` 20 ↔ `gid` 14:** xe tôi gán `Car` `gid` 20 (từ (41,2 ; 3,2) ở frame 0 đến (37,7 ; 3,6) ở
    frame 4) chính là xe người 2 gán `Van` `gid` 14 (36,7 ; 3,6) từ frame 5. Một vật đang mang hai
    `gid` và hai lớp. Cần thống nhất lớp (ưu tiên `Van`, cùng cách xử lý như quyết định #3) và dùng
    chung một `gid`.
  - **`gid` 11/12 ↔ `gid` 15:** hai `Pedestrian` của tôi ở khoảng (22,0 ; 8,0) và (21,9 ; 8,6) tại
    frame 4 có thể là cùng người với `Pedestrian` `gid` 15 (22,9 ; 8,0) mà người 2 cấp từ frame 8.
    Cần kiểm frame 5–8 để xác nhận rồi gộp `gid`.
  - Thêm vào đó, `Truck` `gid` 13 của người 2 có từ frame 5 nhưng trong khúc 0–4 của tôi không có
    Track tương ứng, do tôi bỏ sót vật này từ Phase 1.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/1.json` (85 khối, frame 0–4), `nop_bai/p2/goc/1.json` (17 Track)
- Bản sau sửa: `nop_bai/p1/1.json`, `nop_bai/p2/1.json` (hiện giống hệt bản gốc, chưa sửa theo kiểm chéo)
- Ghi nhận khác: `TEAM.md`; `QUYET_DINH.md` (bảng đối chiếu frame 0, dòng `1.json`); `SO_ID.csv`
  (`gid` 1–4 đã ghi với `nguoi_cap = 1`, còn 5–12 và 16–20 cần bổ sung); `khac_biet_p1.csv`
  (frame 4, cặp 1–2)

## 5. Tự đánh giá và bài học rút ra

- **Điểm làm được:** Khúc 0–4 đều đặn 17 vật mỗi frame, mỗi vật có đủ khối ở cả 5 frame. Nhờ đó khi
  sang Phase 2 tôi gộp được trọn 17 Track, không còn Shape lẻ. Con số 17 vật ở frame 0 của tôi được
  nhóm dùng làm mốc chuẩn khi đối chiếu.
- **Điểm chưa tốt:** 8/11 `Pedestrian` (`gid` 5–12) để hướng mặc định 0°, chưa xoay theo hướng đi
  như guideline yêu cầu. Đây cũng là nguồn của các dòng "hướng/kích thước lệch" ở frame 4. Tôi bỏ sót
  `Truck` phía trước, chưa gán frame hiệu chỉnh 12, và có một khối vượt 40 m.
- **Khó nhất khi gán 3D trên CVAT:** tách các người đi bộ đứng sát nhau, và ước lượng kích thước vật
  ở xa khi chỉ có vài chục điểm LiDAR. Phải chuyển qua lại giữa ba hình chiếu Top/Side/Front mới đặt
  đúng tâm và chiều cao, chỉ nhìn ảnh camera thì không đủ.
- **Bài học phối hợp nhóm:** Với vai trưởng nhóm, lẽ ra tôi phải chốt các điểm mơ hồ trước khi tách ra
  làm: gán nửa sau xe hay không (#5), lớp `Truck`/`Van` cho xe lớn. Tôi cũng phải ghi `gid` vào
  `SO_ID.csv` ngay khi cấp và rà frame gối với người 2. Ca `gid` 20 ↔ 14 cho thấy cấp số theo thứ tự
  thôi chưa đủ: một vật đi qua biên khúc phải được nối cùng một `gid`.
- **Nếu làm lại:** tôi sẽ gán đủ cả hai frame hiệu chỉnh 0 và 12 trước tiên. Mỗi khối sẽ được đặt
  hướng ngay khi vẽ. Ghi sổ ID liền sau mỗi lần cấp, và cùng người 2 đối chiếu frame gối 4 trước khi
  nộp P2, không đợi lúc ghép mới phát hiện lệch.
