# Biên bản kiểm chéo

Vòng kiểm chéo: **người 2 → người 3** (khúc 9–15).

## Lỗi của khúc được kiểm (người 2 phát hiện trên bản của người 3)

| Phase | Cặp | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 | 2 → 3 | 9 | `Car` (29,00 ; 6,45) | Khối lệch tâm **2,89 m** so với cụm điểm ô tô thật ở (31,70 ; 5,43) và chỉ ôm **25%** (28/113) số điểm của xe. Khối dài 4,10 m nằm vắt qua khoảng trống 1,15 m giữa hai vật. | Chờ chủ khúc 3 vẽ lại |
| P1 | 2 → 3 | 9 | `Truck` (32,92 ; 0,34) | Lệch rộng 5,95 m / 7,89 m, tâm lệch 1,02 m. `GUIDELINE.md` ghi Truck từ 6 × 2,3 × 2,8 m; khối rộng 7,89 m là quá khổ. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (14,91 ; −7,40) | Lệch kích thước: rộng 0,43 m / 0,60 m, sâu 0,72 m / 0,60 m — vượt 15%. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (15,11 ; −5,15) | Lệch rộng 0,59 m / 0,80 m — vượt 15%. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (14,85 ; −6,70) | Lệch rộng 0,78 m / 0,60 m — vượt 15%. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (14,23 ; −8,31) | Lệch rộng 0,52 m / 0,60 m — vượt 15%. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (33,07 ; −3,77) | Lệch hướng 0° / 180° — ngược hẳn chiều. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (33,29 ; −4,63) | Lệch hướng 0° / 180°. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 9 | `Pedestrian` (33,04 ; −5,34) | Lệch rộng 0,82 m / 0,60 m và lệch hướng 0° / 180°. | Chờ chủ khúc 3 sửa |
| P1 | 2 → 3 | 12 | `Pedestrian` (24,10 ; 7,90) | Người 2 **thiếu** vật này; point cloud có 91 điểm, người 3 và người 4 đều gán. | Người 2 đã ghi nhận, sẽ bổ sung |
| P1 | 2 → 3 | 12 | `Pedestrian` (24,10 ; 8,50) | Người 2 **thiếu** vật này; point cloud có 104 điểm, người 3 và người 4 đều gán. | Người 2 đã ghi nhận, sẽ bổ sung |

## Lỗi của chính khúc mình (người 2 tự phát hiện khi đối chiếu)

| Phase | Cặp | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 | 2 → 1,3,4 | 0 | `Cyclist` (29,5 ; 4,2) | Người 1, 3, 4 đều gán; point cloud frame 0 có **35 điểm** (≥ 10 nên đủ điều kiện). Người 2 thiếu. | Chưa — cần bổ sung trên CVAT |
| P1 | 2 → 3,4 | 12 | 2 × `Pedestrian` ở (24,10 ; 7,90) và (24,10 ; 8,50) | 91 và 104 điểm LiDAR, hai người kia đều gán. Người 2 thiếu. | Chưa — cần bổ sung trên CVAT |
| P1 | 2 → nội bộ | 9 | `Car` (31,66 ; 6,13) | Khối của mình chỉ ôm **49%** (55/113) điểm của cụm xe, chiều rộng 1,46 m hẹp hơn bề rộng thật 2,83 m. | Chưa — cần nới lại trên CVAT |

## Lỗi của khúc 16–24 (người 2 phát hiện gián tiếp qua frame nối 15 → 16)

| Phase | Cặp | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 | (vòng 3→4) | 15→16 | 10 vật còn ≥ 10 điểm ở frame 16 nhưng không có khối | Cảnh đứng yên (dịch chuyển chỉ (−0,06 ; +0,23) m), nên đem từng khối frame 15 dịch sang frame 16 thì 10 vật vẫn còn đủ điểm: `Car` (15,4 ; 6,6) 2.843 điểm, `Cyclist` (13,9 ; 4,3) 1.213 điểm, `Truck` (39,3 ; 0,7) 468 điểm, 5 `Pedestrian` ở 17–19 m, `Pedestrian` (23,4 ; −8,6) 131 điểm, `Car` (28,7 ; 6,9) 126 điểm. Tất cả trong vùng 40 m. | Chờ chủ khúc 4 vẽ lại |
| P1 | (vòng 3→4) | 16–24 | Mật độ gán lệch hẳn các khúc khác | Trung bình chỉ **1,1** khối/frame nằm trong bán kính 25 m (người 1, 2, 3 là 10,0 / 14,0 / 8,8) và tới **1,6** khối/frame vượt 40 m | Chờ chủ khúc 4 vẽ lại |
| P1 | (vòng 3→4) | 17–24 | 14 khối vượt 40 m | `GUIDELINE.md` ghi "tối đa 40 m"; xa nhất 49,9 m (frame 17, `Pedestrian`) | Chờ chủ khúc 4 bỏ hoặc thu lại |

## Kết quả rà tự động toàn khúc

| Khúc được kiểm | Số khối | Khối lơ lửng / ăn đất quá 0,15 m | Vật vượt 40 m | Kết luận |
|---|---:|---:|---:|---|
| Người 3, frame 9–15 | 118 | 0 | 0 | Đạt |
| Người 2, frame 4–9 | 126 | 0 | 0 | Đạt |

Ngoài ra, rà 360° (không chỉ nửa trước) cho thấy khúc người 3 **không có vật nào ở `x < 0`** —
nhất quán với cách hiểu "chỉ gán trong ảnh camera" (xem quyết định #5).

## Ca chưa chốt: vật ở phía sau xe ghi hình (x < 0)

Trong khúc 4–9, người 2 gán 33/126 khối có `x < 0` (cộng 7 khối ở frame gối 4 và 11 khối ở hai frame
hiệu chỉnh, tổng 51 khối trong tệp). Đo azimuth của cả 51 khối: **−167,8° … 175,5°**, trong đó
**0 khối** nằm trong ±40° (góc nhìn camera trước) và **51/51** nằm sau lưng xe (|azimuth| ≥ 90°).
Toàn bộ 116 khối phía trước của người 2 nằm gọn trong −35,9° … 22,5°, không có khối nào lấn sang
nửa sau. Vậy 51 khối đó **không nhìn thấy trong ảnh camera**.

`GUIDELINE.md` mục 1 ghi: "Gán vật **nhìn thấy trong ảnh camera**, cách xe ghi hình tối đa 40 m,
có từ 10 điểm LiDAR trở lên." Chiếu theo câu này thì 51 khối đó ngoài phạm vi gán.

`RUBRIC.md` dòng C1 chỉ ghi "Đủ vật trong vùng 40 m (≥ 10 điểm LiDAR), không thừa khối ma" — không
nhắc tới góc nhìn camera.

Hai bản của người 1 (`1.json`) và người 3 (`3.json`) đều **không có khối nào ở `x < 0`**. Người 4 có
12 khối `x < 0` nhưng **toàn bộ nằm ở frame 0 và frame 12**, không có khối nào trong khúc 16–24 của
mình. Tức 2/4 thành viên đang hiểu theo hướng "chỉ gán trong ảnh camera".

Cần nhóm chốt và ghi vào `QUYET_DINH.md` trước khi chấm, vì lựa chọn này đổi 51 khối trong tệp của
người 2 và quyết định luôn kết quả kiểm chéo ở frame gối 4 và 9. Đề xuất của người giữ guideline là
chọn hướng "gán mọi vật trong 40 m có ≥ 10 điểm LiDAR" theo `RUBRIC.md`, nhưng chưa được nhóm biểu quyết.
