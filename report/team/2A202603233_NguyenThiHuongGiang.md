# Báo cáo cá nhân Day 26 — Nguyễn Thị Hương Giang

## 1. Thông tin thành viên

- **Họ tên** Nguyễn Thị Hương Giang
- **MSSV** 2A202603233
- **Email** nthgiang0511@gmail.com
- **STT trong nhóm** 4
- **Khúc phụ trách** Frame 15–24, gối với khúc của thành viên số 3 tại frame 15.
- **Vai trò** Kiểm soát chất lượng (QC), kiêm tổng hợp báo cáo và rà hướng, kích thước cuboid theo phân công trong [TEAM.md](../../TEAM.md).

## 2. Phần việc phụ trách

Tôi phụ trách gán cuboid 3D bằng chế độ Shape trong CVAT cho 10 frame từ 15 đến 24. Theo phân công QC, tôi phụ trách đối chiếu hướng và kích thước cuboid ở frame gối, đồng thời kiểm chéo khúc của thành viên số 1 theo vòng kiểm chéo của nhóm. Ở Phase 2, phần việc được giao là nối các cuboid của cùng một vật thành Track trong khúc 15–24 và tiếp nhận `gid` từ thành viên số 3 cho các vật đã xuất hiện ở frame 15.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh frame 0 và 12.** Tôi ghi bốn quyết định của nhóm vào [sổ quyết định](../../QUYET_DINH.md). Ở frame 0, nhóm chốt gán một cuboid `Pedestrian` cho mỗi người trong cặp đi bộ ở xa và dùng lớp `Truck` cho xe lớn chỉ thấy phần đuôi. Ở frame 12, nhóm chốt dùng lớp `Van` cho xe nhỏ phía trước LiDAR và gán riêng hai người bị che khuất sau ô tô. Bản xuất cá nhân có 23 cuboid ở mỗi frame hiệu chỉnh.
- **Phase 1 — Cuboid.** Tôi gán thủ công 81 cuboid trong khúc 15–24, gồm 56 `Pedestrian`, 17 `Car` và 8 `Van`. Số liệu này tính riêng khúc được giao. Tôi lưu bản gốc và bản nộp cá nhân vào repo ở commit `f78ba5d`. Hai tệp đang có nội dung giống nhau.
- **Kiểm chéo và sửa lỗi.** Đối chiếu số lượng trong hai bản Phase 1 tại frame 15 cho thấy bản thành viên số 3 có 17 cuboid, còn bản của tôi có 8. Đây là chênh lệch tổng số cuboid theo tệp xuất. Cần đối chiếu từng vật bằng ảnh camera và point cloud để xác định vật nào đủ điều kiện gán, sau đó rà lớp, hướng và kích thước của các cuboid tương ứng. Repo hiện chưa có biên bản `KIEM_CHEO.md` ở thư mục gốc để xác nhận lỗi cụ thể và kết quả sửa.
- **Phase 2 — Tracking và `gid`.** Repo hiện chưa có bản xuất Phase 2 của thành viên số 4 hoặc sổ `SO_ID.csv` ở thư mục gốc. Việc bàn giao `gid` ở frame 15 và kết quả tracking cá nhân chưa được xác nhận.

## 4. Bằng chứng

| Nội dung | Bằng chứng |
| --- | --- |
| Phân công và thông tin thành viên | [TEAM.md](../../TEAM.md) |
| Bốn quyết định hiệu chỉnh tại frame 0 và 12 | [QUYET_DINH.md](../../QUYET_DINH.md), mục Quyết định sau khi đối chiếu |
| Phase 1, bản gốc và bản nộp | [nop_bai/p1/goc/4.json](../../nop_bai/p1/goc/4.json) và [nop_bai/p1/4.json](../../nop_bai/p1/4.json) |
| Đối chiếu sơ bộ tại frame 15 | [nop_bai/p1/3.json](../../nop_bai/p1/3.json) và bản Phase 1 của thành viên số 4 |

## 5. Tự đánh giá và bài học rút ra

Tôi đã gán cuboid trên đủ 10 frame được giao và ghi lại các quyết định hiệu chỉnh để nhóm có căn cứ khi gặp tình huống tương tự. Hai frame hiệu chỉnh đều có 23 cuboid trong bản xuất của tôi, nhưng các quyết định về xe và người đi bộ cho thấy tôi cần đối chiếu từng vật với ảnh camera và point cloud để kiểm tra lớp và phạm vi gán.

Nếu làm lại, tôi sẽ ưu tiên đối chiếu frame 15 sớm với thành viên số 3 và ghi ngay các trường hợp chênh lệch vào biên bản kiểm chéo. Khi sang Phase 2, tôi sẽ dùng kết quả đối chiếu từng vật ở frame 15 để nhận đúng `gid` trước khi cấp ID cho vật mới.
