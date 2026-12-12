# Sổ quyết định

## Đối chiếu frame 0 và 12

| Frame | Số mục hiển thị trong bảng Objects của job đang xem |
|---:|---:|
| 0 | 23 |
| 12 | 23 |

Các số trên lấy từ một bản gán đang mở trong CVAT, trước khi đối chiếu giữa các thành viên.

**Cập nhật ngày 13/12 — đếm lại trực tiếp từ 4 tệp đã nộp, tách rõ nửa trước / nửa sau:**

| Tệp | Frame 0 trước | Frame 0 sau | Frame 0 tổng | Frame 12 trước | Frame 12 sau | Frame 12 tổng |
|---|---:|---:|---:|---:|---:|---:|
| `nop_bai/p1/1.json` | 17 | 0 | 17 | (không có) | (không có) | — |
| `nop_bai/p1/2.json` | 16 | 7 | 23 | 14 | 4 | 18 |
| `nop_bai/p1/3.json` | 17 | 0 | 17 | 17 | 0 | 17 |
| `nop_bai/p1/4.json` | 17 | 6 | 23 | 17 | 6 | 23 |

Con số **23 chỉ đạt được khi cộng thêm 6–7 vật ở nửa sau xe ghi hình**. Người 1 và người 3
đếm **17 vật phía trước**, và người 4 cũng đếm đúng 17 vật phía trước ở cả hai frame.

→ Vậy con số chuẩn thống nhất là **17 vật phía trước**, và phần chênh 6 vật chính là quyết định #5.
Ghi nhận này thay cho bảng 23 / 23 ban đầu.

## Quyết định sau khi đối chiếu

| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| 1 | Frame 0, hai người đi bộ ở xa | Có gán hai người đi bộ ở xa không? Hai bản gán cả hai người, một bản bỏ qua cả hai. | Gán một cuboid `Pedestrian` cho mỗi người. | Nguyễn Thị Hương Giang (STT 4) |
| 2 | Frame 0, đuôi xe lớn phía trước LiDAR | Xếp xe vào lớp nào khi chỉ thấy phần đuôi và chưa xác định được loại xe cụ thể? | Gán lớp `Truck`. | Nguyễn Thị Hương Giang (STT 4) |
| 3 | Frame 12, xe nhỏ phía trước LiDAR | Xếp xe vào lớp `Van` hay `Car`? Hai bản gán `Van`, một bản gán `Car`. | Gán lớp `Van`. | Nguyễn Thị Hương Giang (STT 4) |
| 4 | Frame 12, hai người bị che khuất sau ô tô | Có gán hai người sau ô tô không? Một bản gán cả hai người, hai bản bỏ qua cả hai. | Gán một cuboid `Pedestrian` cho mỗi người. | Nguyễn Thị Hương Giang (STT 4) |

### #5 — Vật ở nửa sau xe ghi hình (`x < 0`)

**Câu hỏi.** `GUIDELINE.md` mục 1 ghi "gán vật nhìn thấy trong ảnh camera", nhưng `RUBRIC.md` dòng C1
chỉ ghi "đủ vật trong vùng 40 m". Vậy vật có ≥ 10 điểm LiDAR mà **không** nằm trong ảnh camera trước
có được gán không?

**Số liệu đo được.**

| Tệp | Khối `x < 0` toàn bộ | Khối `x < 0` trong khúc phụ trách |
|---|---:|---:|
| `1.json` (khúc 0–4) | 0 | 0 |
| `2.json` (khúc 4–9) | 51 | 33 (frame 5–9) + 7 (frame 4) |
| `3.json` (khúc 9–15) | 0 | 0 |
| `4.json` (khúc 15–24) | 12 | 0 |

Chi tiết 51 khối của người 2: azimuth −167,8° … 175,5°. Có **0** khối nằm trong ±40° (góc nhìn
camera trước), **51/51** khối nằm sau lưng xe (|azimuth| ≥ 90°). Toàn bộ 116 khối phía trước của
người 2 nằm trong −35,9° … 22,5°, tức không có khối nào lấn sang nửa sau.

Phía người 4: 12 khối `x < 0` đều nằm ở frame 0 và frame 12 (frame hiệu chỉnh), **0 khối trong khúc
16–24 của mình**. Người 1 và người 3 không gán khối nào ở `x < 0`.

**Trạng thái: chưa chốt — cần cả nhóm biểu quyết.** Hai hướng đều tự nhất quán:
- *Chỉ gán trong ảnh camera* → bỏ 51 khối của người 2; nhưng khi đó frame 0 và 12 chỉ còn 17 vật, và
  phải giải thích vì sao người 4 lại gán 6 khối nửa sau ở hai frame hiệu chỉnh.
- *Gán mọi vật trong 40 m có ≥ 10 điểm* → người 1 và người 3 phải bổ sung khối nửa sau cho khúc
  của mình, và điểm C1 sẽ chấm theo hướng này.

Đề xuất của người giữ guideline: chọn hướng **thứ hai** (theo `RUBRIC.md`), vì tiêu chí chấm C1 chỉ
nói vùng 40 m + ≥ 10 điểm LiDAR, và vì ảnh camera chỉ là ảnh trước nên không thể là điều kiện loại.
Nhưng đây là quyết định của cả nhóm, chưa được ghi là đã chốt.

### #6 — Frame 9 (frame gối 2–3): một xe hay hai xe?

Người 2 gán `Car` ở (31,66 ; 6,13), người 3 gán `Car` ở (29,00 ; 6,45). Hai khối cách nhau 2,68 m
nên `tools/ghep.py` không ghép cặp được.

**Số liệu đo được từ point cloud frame 9** (mặt đường z = −1,70 m).

Mặt cắt dọc trục x trong dải `y` 4,5–8,5 cho thấy **hai cụm điểm tách rời**, khoảng trống **1,15 m**
(x 28,85–30,00) có **0 điểm LiDAR**. Đo riêng từng cụm:

| Cụm | Vị trí | Số điểm | Dài × rộng | Chiều cao trên mặt đường (trung vị · lớn nhất) | Tỉ lệ điểm dưới 1,6 m |
|---|---|---:|---|---|---:|
| Xa — đúng là ô tô | tâm (31,70 ; 5,43) | 113 | 3,33 × 2,83 m | 0,60 m · 1,77 m | 96% |
| Gần — vật cao, **không phải ô tô** | tâm (27,4 ; 6,2) | 146 | 2,75 × 1,81 m | 2,34 m · 2,60 m | 13% |

Đối chiếu với các `Car` đã chốt trong khúc người 3 (frame 10, 12, 14): trung vị 0,74–0,89 m, 69–97%
điểm dưới 1,6 m. Vậy cụm xa đúng là xe; cụm gần cao 2,3–2,6 m nên **không thể là ô tô** — nhiều khả
năng là cột biển báo, cây hoặc công trình bên đường, và nó **đứng yên** suốt frame 4–9 (110–165 điểm
mỗi frame) nên cũng không phải vật đang chạy.

Mức khít của hai khối đang có:

| Khối | Tâm | Lệch so với tâm cụm xe | Kích thước | Ôm được bao nhiêu điểm của cụm xe |
|---|---|---|---:|---:|
| Người 2 `Car` | (31,66 ; 6,13) | 0,71 m | 3,53 × 1,46 × 1,25 m | 55/113 = **49%** |
| Người 3 `Car` | (29,00 ; 6,45) | 2,89 m | 4,10 × 1,75 × 1,50 m | 28/113 = **25%** |

**Trạng thái: chưa chốt — cả hai khối đều phải vẽ lại.** Kết luận chắc chắn: đây là **hai vật riêng
biệt**, không phải một xe dài. Khối của người 3 lệch tâm 2,89 m và nằm vắt qua khoảng trống nên sai
rõ ràng. Khối của người 2 tuy gần tâm hơn nhưng **chỉ ôm 49% số điểm của xe** và chiều rộng 1,46 m
hẹp hơn bề rộng thật 2,83 m — cũng cần nới lại. Việc vẽ lại phải do hai thành viên tự làm trên CVAT
(`RULES.md` không cho dùng công cụ tự động sinh cuboid).

### #7 — Đếm lại frame hiệu chỉnh: ba vật bị bỏ sót

Rà tự động 4 tệp ở hai frame hiệu chỉnh, đối chiếu từng cặp, phát hiện ba vật mà bản của người 2
không có nhưng ít nhất hai thành viên khác đều có, và point cloud xác nhận đủ ngưỡng ≥ 10 điểm:

| Frame | Vật | Số điểm LiDAR | Ai đã gán | Người 2 |
|---|---|---:|---|---|
| 0 | `Cyclist` (29,5 ; 4,2) | 35 | người 1, 3, 4 | thiếu |
| 12 | `Pedestrian` (24,10 ; 7,90) | 91 | người 3, 4 | thiếu |
| 12 | `Pedestrian` (24,10 ; 8,50) | 104 | người 3, 4 | thiếu |

Ba vật này thuộc frame hiệu chỉnh nên không nằm trong khúc 4–9, nhưng chúng đang làm lệch con số
đồng thuận. Người 2 cần bổ sung khi mở lại CVAT. Ngoài ra ở frame 12, người 2 còn thiếu `Car` (29,0 ; 6,45)
— cùng vật đang tranh chấp ở quyết định #6, nên xử lý #6 trước rồi tính lại frame 12.

### #8 — Frame nối 15 → 16: khúc 16–24 hụt vật so với khúc 10–15

**Câu hỏi.** Người 3 gán 17 khối ở frame 15, người 4 gán 8 khối ở frame 16. Có phải các vật đã ra
khỏi vùng gán, hay người 4 bỏ sót?

**Số liệu đo được.** Cảnh gần như đứng yên: theo dõi một toà nhà cố định, dịch chuyển frame 15 → 16 chỉ
**(−0,06 ; +0,23) m**. Nhờ vậy có thể dịch từng khối của frame 15 sang frame 16 rồi đếm điểm LiDAR
trong đúng khối đó. Kết quả: **10 vật vẫn còn ≥ 10 điểm ở frame 16 mà người 4 không gán**:

| Lớp | Vị trí tại frame 16 | Số điểm LiDAR | Bán kính |
|---|---|---:|---:|
| `Car` | (15,4 ; 6,6) | 2.843 | 16,8 m |
| `Cyclist` | (13,9 ; 4,3) | 1.213 | 14,5 m |
| `Truck` | (39,3 ; 0,7) | 468 | 39,3 m |
| `Pedestrian` | (16,8 ; −4,8) | 445 | 17,5 m |
| `Pedestrian` | (16,5 ; −5,5) | 377 | 17,4 m |
| `Pedestrian` | (16,6 ; −6,9) | 214 | 18,0 m |
| `Pedestrian` | (16,5 ; −6,2) | 238 | 17,6 m |
| `Pedestrian` | (16,1 ; −7,8) | 249 | 17,9 m |
| `Pedestrian` | (23,4 ; −8,6) | 131 | 24,9 m |
| `Car` | (28,7 ; 6,9) | 126 | 29,5 m |

Tất cả đều nằm trong vùng 40 m nên theo `GUIDELINE.md` phải được gán.

**Nguyên nhân.** Người 4 chỉ gán các vật ở xa. Số khối trung bình mỗi frame nằm trong bán kính 25 m:

| Người | Khúc | Khối/frame | Trong 25 m | 25–40 m | Vượt 40 m |
|---|---|---:|---:|---:|---:|
| 1 | 0–4 | 17,0 | 10,0 | 6,6 | 0,4 |
| 2 | 5–9 | 21,2 | 14,0 | 7,2 | 0,0 |
| 3 | 10–15 | 17,0 | 8,8 | 8,2 | 0,0 |
| 4 | 16–24 | 8,1 | **1,1** | 5,4 | **1,6** |

Người 4 còn gán 14 khối vượt 40 m (xa nhất 49,9 m). `GUIDELINE.md` ghi "tối đa 40 m", nên đây là
vượt giới hạn; đồng thời phần gần lại bị bỏ trống.

**Trạng thái: chưa chốt — cần người 4 vẽ lại khúc 16–24.** Người 4 nên bổ sung các vật trong bán kính
25 m và bỏ các khối vượt 40 m. Người kiểm chéo vòng 3 → 4 cần ghi việc này vào `KIEM_CHEO.md`.
Việc vẽ lại phải do chính người 4 làm trên CVAT theo `RULES.md`.

