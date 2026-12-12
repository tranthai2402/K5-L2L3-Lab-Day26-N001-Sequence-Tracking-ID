# Sổ quyết định

## Đối chiếu frame 0 và 12

| Frame | Số mục hiển thị trong bảng Objects của job đang xem |
|---:|---:|
| 0 | 23 |
| 12 | 23 |

Các số trên lấy từ một bản gán đang mở trong CVAT, trước khi đối chiếu giữa các thành viên.

## Quyết định sau khi đối chiếu

| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| 1 | Frame 0, hai người đi bộ ở xa | Có gán hai người đi bộ ở xa không? Hai bản gán cả hai người, một bản bỏ qua cả hai. | Gán một cuboid `Pedestrian` cho mỗi người. | Nguyễn Thị Hương Giang (STT 4) |
| 2 | Frame 0, đuôi xe lớn phía trước LiDAR | Xếp xe vào lớp nào khi chỉ thấy phần đuôi và chưa xác định được loại xe cụ thể? | Gán lớp `Truck`. | Nguyễn Thị Hương Giang (STT 4) |
| 3 | Frame 12, xe nhỏ phía trước LiDAR | Xếp xe vào lớp `Van` hay `Car`? Hai bản gán `Van`, một bản gán `Car`. | Gán lớp `Van`. | Nguyễn Thị Hương Giang (STT 4) |
| 4 | Frame 12, hai người bị che khuất sau ô tô | Có gán hai người sau ô tô không? Một bản gán cả hai người, hai bản bỏ qua cả hai. | Gán một cuboid `Pedestrian` cho mỗi người. | Nguyễn Thị Hương Giang (STT 4) |
