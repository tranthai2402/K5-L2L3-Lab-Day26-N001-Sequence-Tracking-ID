# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: N001
- Số thành viên: 4
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

| STT | Họ tên | MSSV | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ------------ | ------- |
| 1 | Nguyễn Ngọc Đức | 2A202603326 | 0–4 | Trưởng nhóm |
| 2 | Trần Trọng Thái | 2A202604065 | 4–9 | Giữ guideline |
| 3 | Phạm Duy Thanh | 2A202603343 | 9–15 | Giữ sổ ID |
| 4 | Nguyễn Thị Hương Giang | 2A202603233 | 15–24 | QC |

## 2. Quy trình phối hợp và hiệu chỉnh

Buổi hiệu chỉnh chạy trên hai frame 0 và 12. Mỗi người gán độc lập rồi đặt cạnh nhau để đếm số vật,
so lớp, hướng và kích thước.

**Kết quả đếm lại từ 4 tệp đã nộp, tách rõ nửa trước và nửa sau xe ghi hình:**

| Tệp | Frame 0 trước | Frame 0 sau | Frame 0 tổng | Frame 12 trước | Frame 12 sau | Frame 12 tổng |
|---|---:|---:|---:|---:|---:|---:|
| `1.json` | 17 | 0 | 17 | (không có) | (không có) | — |
| `2.json` | 16 | 7 | 23 | 14 | 4 | 18 |
| `3.json` | 17 | 0 | 17 | 17 | 0 | 17 |
| `4.json` | 17 | 6 | 23 | 17 | 6 | 23 |

Ba người đếm thống nhất **17 vật phía trước** ở frame 0. Con số 23 xuất hiện khi cộng thêm 6–7 vật ở
nửa sau xe — đây chính là điểm bất đồng lớn nhất của nhóm, đã ghi thành quyết định #5 trong
`QUYET_DINH.md` và **chưa được biểu quyết dứt điểm**. Quyết định #7 ghi nhận thêm ba vật bị người 2
bỏ sót ở hai frame hiệu chỉnh (1 `Cyclist` 35 điểm, 2 `Pedestrian` 91 và 104 điểm — đều đủ ngưỡng
10 điểm LiDAR và đã được ít nhất hai thành viên khác gán).

Các quy ước nhóm đã chốt trong `QUYET_DINH.md` gồm: gán đủ hai người đi bộ ở xa (quyết định #1), xếp
đuôi xe lớn vào `Truck` (#2), xếp xe nhỏ frame 12 vào `Van` (#3), gán hai người bị che sau ô tô (#4).

## 3. Số liệu bất đồng trước và sau xử lý

Lần ghép Phase 1 đầu tiên cho ra `khac_biet_p1.csv` với **59 dòng**:

| Loại vấn đề | Số dòng |
|---|---:|
| Kích thước lệch quá 15% | 20 |
| Chỉ người 2 gán | 15 |
| Chỉ người 3 gán | 11 |
| Hướng lệch quá 15° | 6 |
| Chỉ người 1 gán | 5 |
| Khác lớp (`Car` / `Van`) | 1 |
| Chỉ người 4 gán | 1 |

Phân bố theo frame gối: frame 4 (cặp 1–2) có 27 dòng, frame 9 (cặp 2–3) có 17 dòng, frame 15
(cặp 3–4) có 15 dòng.

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | 59 | 59 | Kích thước lệch quá 15% (20 dòng), sau đó là vật chỉ một người gán (32 dòng) |
| Phase 2 (`khac_biet_p2.csv`) | 93 | 0 lỗi `gid` trong `nhom.json` | Thiếu `gid` (61 dòng, 58 trong khúc người 2) |

**Phase 2.** Lần ghép đầu đủ 4 tệp (`tools/ghep.py ... --track`) cho ra `khac_biet_p2.csv` với
**93 dòng**:

| Loại vấn đề | Số dòng | Chỗ xuất hiện |
|---|---:|---|
| Thiếu `gid` | 61 | Người 2: 58 dòng ở frame 5–9 (gồm 7 vật phía sau xe). Người 4: 3 Track ở frame 17–24 |
| Khác `gid` ở frame gối | 20 | Frame 4 (cặp 1–2): 13 dòng. Frame 9 (cặp 2–3): 7 dòng, trong đó người đi bộ (23,1 ; 7,9) mang `15` / `11` |
| Chỉ người 2 gán | 9 | Frame 9 (cặp 2–3) |
| Hướng lệch quá 15° | 3 | Frame 9 (cặp 2–3) |

Chỗ nối frame 15 (cặp 3–4) không có dòng lỗi nào. Nhóm sửa trực tiếp trên task ghép trong CVAT rồi
lấy kết quả làm `nop_bai/p2/nhom.json`, nên các tệp `nop_bai/p2/1..4.json` vẫn giữ như bản nộp ban
đầu. Kết quả trong `nhom.json`:
- **27 Track, 0 Track thiếu `gid`**, mỗi `gid` chỉ một lớp.
- Gộp `gid` 15 vào 11 và `gid` 20 vào Van 14. Nối `gid` 17 với chiếc `Car` xuất hiện lại ở frame 19–24.
- Cấp mới `gid` 21–29. Toàn bộ đã ghi vào `SO_ID.csv`, đối chiếu khớp với `nhom.json`.

Còn tồn đọng ở Phase 2: `gid` 5–9 bị đặt Outside từ frame 9–12 trong khúc người 3, nên `nhom.json`
có 334 khối so với 366 khối của P1 (hụt 32 khối ở frame 10–15). `gid` 28–29 nằm ở x ≈ 49,5 m, vượt
giới hạn 40 m, đang chờ nhóm chốt.

Cần nói rõ: 59 dòng Phase 1 trên **chưa về 0**. Phần lớn đã được giải thích và phân loại nguyên nhân, nhưng
việc sửa khối phải do chủ khúc tự làm lại trên CVAT (`RULES.md` không cho dùng công cụ tự động sinh
hoặc sửa cuboid). Trạng thái từng dòng nằm trong `KIEM_CHEO.md`.

## 4. Ba ca khó nhất

**Ca 1 — Vật ở nửa sau xe ghi hình: có gán hay không (mọi frame).** `GUIDELINE.md` mục 1 ghi "gán vật
nhìn thấy trong ảnh camera", còn `RUBRIC.md` dòng C1 chỉ ghi "đủ vật trong vùng 40 m". Hai cách hiểu
cho ra hai kết quả khác hẳn: người 2 gán 51 khối ở `x < 0` (azimuth −167,8° … 175,5°, **0 khối** nằm
trong ±40° góc nhìn camera, **51/51** nằm sau lưng xe), người 1 và người 3 gán **0 khối**. Người 4 có
12 khối `x < 0` nhưng toàn bộ ở frame 0 và 12, không có khối nào trong khúc 16–24. Đây là ca làm lệch
nhiều dòng nhất trong `khac_biet_p1.csv`. Nhóm chưa biểu quyết; người giữ guideline đề xuất theo
`RUBRIC.md` (gán mọi vật trong 40 m có ≥ 10 điểm LiDAR) nhưng chưa được chốt.

**Ca 2 — Frame 9, xe ở khoảng (30, 6): một xe hay hai.** Người 2 gán `Car` ở (31,66 ; 6,13), người 3
gán `Car` ở (29,00 ; 6,45), hai tâm cách nhau 2,68 m nên công cụ ghép không cặp được. Đo point cloud
cho thấy **hai cụm điểm tách rời** với khoảng trống 1,15 m có **0 điểm LiDAR**. Đo chiều cao trên mặt
đường: cụm gần (tâm 27,4 ; 6,2) cao trung vị 2,34 m, chỉ 13% số điểm dưới 1,6 m — **không phải ô tô**;
cụm xa (tâm 31,70 ; 5,43) cao trung vị 0,60 m, 96% số điểm dưới 1,6 m — đúng là ô tô. Đối chiếu với
các `Car` đã chốt ở frame 10, 12, 14 (trung vị 0,74–0,89 m) thì kết luận này vững. Mức khít: khối của
người 2 chỉ ôm 49% (55/113) điểm của cụm xe, khối người 3 ôm 25% và lệch tâm 2,89 m. Vậy **cả hai
khối đều phải vẽ lại**, không phải chỉ một bên sai.

**Ca 3 — Frame nối 15 → 16: khúc của người 4 hụt vật so với khúc người 3.** Người 3 gán 17 khối ở
frame 15, người 4 gán 8 khối ở frame 16. Vì cảnh gần như đứng yên (dịch chuyển đo được chỉ
(−0,06 ; +0,23) m), có thể đem từng khối của frame 15 dịch sang frame 16 để kiểm. Kết quả: **10 vật
vẫn còn ≥ 10 điểm LiDAR ở frame 16 mà người 4 không gán** — trong đó có `Car` (15,4 ; 6,6) với 2.843
điểm, `Cyclist` (13,9 ; 4,3) với 1.213 điểm, `Truck` (39,3 ; 0,7) với 468 điểm và 5 `Pedestrian`
trong khoảng 17–19 m. Tất cả đều nằm trong vùng 40 m. Nguyên nhân là người 4 chỉ gán các vật ở xa:
trung bình chỉ 1,1 khối mỗi frame nằm trong bán kính 25 m (người 1, 2, 3 lần lượt là 10,0 / 14,0 / 8,8).
Ngoài ra người 4 còn gán 14 khối vượt 40 m (xa nhất 49,9 m), trái với giới hạn 40 m trong
`GUIDELINE.md`. Ca này được nêu để chủ khúc 4 và người kiểm chéo vòng 3 → 4 xử lý.

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

Số liệu Phase 1 sau khi ghép 4 tệp: **366 cuboid**, 0 Track, phủ đủ 25/25 frame. Theo lớp: 247
`Pedestrian`, 69 `Car`, 21 `Cyclist`, 18 `Van`, 11 `Truck`. Số khối trung bình mỗi frame theo khúc:
người 1 là 17,0 (frame 0–4), người 2 là 21,2 (frame 5–9), người 3 là 17,0 (frame 10–15), người 4 là
8,1 (frame 16–24).

Số liệu Phase 2 trong `nop_bai/p2/nhom.json`: **27 Track** (19 `Pedestrian`, 4 `Car`, 2 `Cyclist`,
1 `Van`, 1 `Truck`), **334 khối** hiển thị phủ đủ 25/25 frame, trong đó 14 khối được đánh dấu
Occluded. Số khối trung bình mỗi frame theo khúc: người 1 là 17,0, người 2 là 21,2, người 3 là 11,7
(giảm so với 17,0 ở P1 do lỗi Outside nêu ở mục 3), người 4 là 8,1. Sổ `SO_ID.csv` có 27 `gid`
(1–14, 16–19, 21–29).

## 6. Nếu làm lại (đề xuất bổ sung guideline)

- **Chốt phạm vi không gian ngay từ đầu.** Cần ghi rõ trong `GUIDELINE.md`: gán mọi vật trong bán
  kính 40 m quanh xe ghi hình có ≥ 10 điểm LiDAR, **không** phụ thuộc việc vật có nằm trong ảnh camera
  trước hay không. Câu "nhìn thấy trong ảnh camera" hiện tại đã gây lệch 51 khối.
- **Ghi cả cận trên lẫn cận dưới của vùng gán.** Guideline chỉ nói "tối đa 40 m", nên một thành viên
  gán tới 49,9 m mà không thấy mâu thuẫn. Nên ghi thành "bán kính ≤ 40 m tính từ tâm xe ghi hình".
- **Đếm vật ở frame hiệu chỉnh theo cả hai nửa.** Bảng đối chiếu frame 0/12 nên tách cột "nửa trước"
  và "nửa sau" thay vì một con số tổng, vì chính con số tổng đã che mất việc nhóm đang hiểu khác nhau.
- **Kiểm tra mật độ theo dải khoảng cách, không chỉ đếm tổng số khối.** Nếu ở bước hiệu chỉnh nhóm so
  luôn "số khối trong bán kính 25 m" thì đã phát hiện sớm việc khúc 4 chỉ gán vật ở xa.
- **Quy trình kiểm chéo nên kèm phép đo định lượng.** Khi hai khối lệch nhau, đừng chỉ so tâm và
  kích thước — cần đo khối nào ôm được bao nhiêu phần trăm điểm thật của vật. Ở frame 9, chính phép
  đo "49% so với 25%" mới cho thấy cả hai bên đều sai, chứ không phải chỉ một bên.
- **Phân biệt vật tĩnh cao và xe.** Cụm cao 2,34 m đứng yên suốt 6 frame đã bị một thành viên gán
  thành `Car`. Nên bổ sung một bước kiểm chiều cao: `Car`/`Van` phải có phần lớn điểm dưới 1,6 m.
