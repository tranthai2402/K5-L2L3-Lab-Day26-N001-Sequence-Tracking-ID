# Báo cáo cá nhân — PhamDuyThanh-2A202603343

## 1. Thông tin thành viên

- Họ tên: Phạm Duy Thanh
- MSSV: 2A202603343
- Email: phamduythanh43@gmail.com
- STT trong nhóm (khớp `3.json`): 3
- Khúc phụ trách (frame): 9–15 (gối frame 9 với người 2, frame 15 với người 4)
- Vai trò trong nhóm: Giữ sổ ID (`SO_ID.csv`)

## 2. Phần việc phụ trách

- **Phase 1:** gán cuboid khúc 9–15 và hai frame hiệu chỉnh 0, 12.
- **Phase 2:** nhận `gid` ở frame 9 từ người 2, cấp số mới, chuyển `gid` ở frame 15 cho người 4.
- **Giữ sổ ID:** ghi mọi `gid` mới vào `SO_ID.csv` để không cấp trùng.
- **Kiểm chéo:** kiểm khúc 15–24 của người 4.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** mỗi frame gán 17 vật, đều ở nửa trước xe: 11 `Pedestrian`, 3 `Car`,
  1 `Van`, 1 `Truck`, 1 `Cyclist`. `QUYET_DINH.md` dùng con số này làm mốc "17 vật phía trước". Bản của
  tôi khớp các quyết định #2 (`Truck`), #3 (`Van`) và #4 (gán hai người bị che ở frame 12). Hai người
  này và `Cyclist` (29,5 ; 4,2) ở frame 0 là căn cứ của quyết định #7.
- **Phase 1 (cuboid):** 135 khối, gồm 118 khối khúc 9–15 và 17 khối frame 0. Theo lớp: 87 `Pedestrian`,
  24 `Car`, 8 `Van`, 8 `Truck`, 8 `Cyclist`. Không có khối `x < 0`, tức hiểu theo "chỉ gán vật nhìn thấy
  trong ảnh camera" (#5, chưa chốt). Theo `KIEM_CHEO.md`, khúc này có 0 khối lơ lửng và 0 khối vượt
  40 m. Ca khó nhất là 5 người đi bộ đứng sát nhau ở 14–17 m bên phải: phải dùng hình chiếu Top để tách.
- **Kiểm chéo & sửa lỗi:** người 2 ghi 9 lỗi ở frame 9:
  - `Car` (29,00 ; 6,45) lệch tâm 2,89 m, chỉ ôm 25% điểm và vắt qua hai vật tách rời (#6);
  - `Truck` rộng 7,89 m, quá khổ;
  - 6 `Pedestrian` lệch rộng quá 15% hoặc ngược hướng 180°.

  Tôi chạy thêm `tools/kiem_khuc.py` và thấy:
  - khối `Car` trên ôm thiếu điểm ở cả 7 frame 9–15 (19–47%), vì tôi chép nguyên khối qua các frame;
  - hai người đi bộ ở (23–25 ; 8) ôm dưới 60% điểm ở 5 frame;
  - frame 9 chỉ có 16 khối, thiếu người đi bộ ở (22 ; −9,2);
  - `Van` frame 0 cách xe 40,9 m.

  Các lỗi đều đang "chờ chủ khúc 3 sửa", và `3.json` vẫn giống bản gốc. Tôi chưa ghi lỗi khúc 16–24
  vào `KIEM_CHEO.md`. Lỗi của khúc đó hiện nằm ở quyết định #8, do người 2 phát hiện.
- **Phase 2 (tracking & `gid`):** **chưa làm**: chưa gộp Track, chưa cấp `gid`, chưa nộp
  `nop_bai/p2/3.json`. `SO_ID.csv` hiện có `gid` 1–20, do người 1 và người 2 tự ghi. Đối chiếu bản P2 của
  người 2, frame 9 nhận được các `gid` sau:

  | `gid` | Lớp | Khối tương ứng trong `3.json` (frame 9) |
  |---:|---|---|
  | 1 | `Car` | (24,08 ; 6,13) |
  | 2 | `Car` | (15,76 ; 6,10) |
  | 3 | `Cyclist` | (20,36 ; 4,07) |
  | 4 | `Car` | (29,00 ; 6,45): vẽ lại theo #6 rồi mới nối |
  | 13 | `Truck` | (33,94 ; 0,32) |
  | 14 | `Van` | (33,13 ; 3,58) |
  | 15 | `Pedestrian` | (23,16 ; 8,02) |

  Người đi bộ còn lại cần nối với các `gid` người 1 đã cấp (5–10, 16, 18, 19) trước khi cấp số mới
  từ 21.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json` (135 khối). Chưa có `nop_bai/p2/goc/3.json`.
- Bản sau sửa: `nop_bai/p1/3.json` (giống bản gốc). Chưa có `nop_bai/p2/3.json`.
- Ghi nhận khác: `QUYET_DINH.md` (dòng `3.json` 17/17, #6, #7); `KIEM_CHEO.md` (vòng 2 → 3);
  `SO_ID.csv`; commit `ebd8737`, `ef9fd49`.

## 5. Tự đánh giá và bài học rút ra

- **Làm được:** khúc 9–15 ổn định 17 vật/frame từ frame 10, không có khối lơ lửng hay vượt 40 m. Tôi
  gán đủ hai frame hiệu chỉnh, và số liệu của tôi được dùng làm mốc chuẩn.
- **Chưa tốt:**
  - 63/87 `Pedestrian` và 8/8 `Truck` để hướng mặc định 0°;
  - chép khối sai qua 7 frame;
  - thiếu một người ở frame gối 9;
  - chưa làm Phase 2 và chưa kiểm chéo khúc 16–24.
- **Khó nhất trên CVAT:** tách người đi bộ đứng sát nhau. Phân biệt vật tĩnh cao với xe cũng khó: ở
  frame 9, cụm cao 2,3 m nhìn từ Top giống đuôi ô tô, phải xem Side mới thấy.
- **Bài học giữ sổ ID:** sổ chỉ có ích khi được cập nhật ngay lúc cấp số. Do tôi không giữ sổ chủ động,
  một vật ở biên frame 4 mang hai `gid` và hai lớp (`gid` 20 `Car` ↔ `gid` 14 `Van`). Lẽ ra tôi phải
  chốt dải số cho từng người và lập bảng đối chiếu `gid` ở mỗi frame gối trước khi cấp số mới.
- **Nếu làm lại:** xoay hướng ngay khi vẽ; kiểm Side cho mọi `Car`; chạy `tools/kiem_khuc.py` trước khi
  nộp; giữ `SO_ID.csv` làm nơi duy nhất cấp `gid`.
