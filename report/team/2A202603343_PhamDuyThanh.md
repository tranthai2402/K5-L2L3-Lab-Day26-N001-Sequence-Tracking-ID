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
- **Phase 2 (tracking & `gid`):** gộp khúc 9–15 thành **18 Track** trên task `P2` (tạo từ
  `nhom_p1.zip`), nộp `nop_bai/p2/3.json` và bản gốc `nop_bai/p2/goc/3.json` (commit `7de6291`).
  Khúc của tôi **không cấp `gid` mới**: mọi vật đều nhận lại số đã có ở frame gối 9.

  | Nguồn `gid` ở frame 9 | `gid` |
  |---|---|
  | Khớp với bản của người 2 | 1, 2, 3, 4, 13, 14 |
  | Người 2 để trống, tôi lấy theo `SO_ID.csv` (người 1 cấp) | 8, 9, 12, 16, 18, 19 |
  | Khác với người 2 | người đi bộ (23,1 ; 7,9): người 2 đặt `15`, tôi đặt `11` |

  Ở frame 15, tôi chuyển cho người 4 các `gid` 1, 4, 10, 11, 12, 13, 14, 16, 18, 19. Khi ghép đủ 4 tệp,
  chỗ nối 3–4 **không còn dòng lỗi nào** trong `khac_biet_p2.csv`.

  Lỗi của tôi trong Phase 2:
  - Đặt nhầm **Outside** cho 5 người đi bộ bên phải: `gid` 5, 6, 7 từ frame 9, `gid` 8 từ frame 10,
    `gid` 9 từ frame 12. Các vật này vẫn có cuboid ở P1 đến frame 15, nên bản ghép mất **32 khối** ở
    frame 10–15 (P1: 366 khối; `nop_bai/p2/nhom.json`: 334 khối).
  - `gid` 16 bị tách làm 2 Track (frame 9 và frame 10–15). `tools/ghep.py` vẫn nối được vì cùng `gid`.
- **Giữ sổ ID:** khi chạy ghép thử đủ 4 tệp, tôi lập danh sách lỗi `gid` theo từng chỗ nối (93 dòng) để
  báo cho các thành viên. Sau khi nhóm sửa trên task ghép, tôi cập nhật `SO_ID.csv` khớp với
  `nop_bai/p2/nhom.json`: **27 `gid`**, đối chiếu lớp, frame đầu, frame cuối không lệch dòng nào.
  - Bỏ `gid` 15 (gộp vào 11) và `gid` 20 (gộp vào Van 14 ở frame 0–4).
  - Ghi `gid` 17 xuất hiện lại ở frame 19–24 sau đoạn Outside 5–18.
  - Thêm `gid` 21–27 (người 2 cấp, vật phía sau xe ở frame 5–9) và `gid` 28–29 (người 4 cấp, vượt
    40 m, chờ nhóm chốt).

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json` (135 khối); `nop_bai/p2/goc/3.json` (18 Track).
- Bản sau sửa: `nop_bai/p1/3.json` (giống bản gốc); `nop_bai/p2/3.json` (giống bản gốc, lỗi `gid` được
  sửa trực tiếp trên task ghép `nop_bai/p2/nhom.json`).
- Ghi nhận khác: `QUYET_DINH.md` (dòng `3.json` 17/17, #6, #7); `KIEM_CHEO.md` (vòng 2 → 3);
  `SO_ID.csv` (27 `gid`); commit `ebd8737`, `ef9fd49`, `7de6291`.

## 5. Tự đánh giá và bài học rút ra

- **Làm được:** khúc 9–15 ổn định 17 vật/frame từ frame 10, không có khối lơ lửng hay vượt 40 m. Tôi
  gán đủ hai frame hiệu chỉnh, và số liệu của tôi được dùng làm mốc chuẩn.
- **Chưa tốt:**
  - 63/87 `Pedestrian` và 8/8 `Truck` để hướng mặc định 0°;
  - chép khối sai qua 7 frame;
  - thiếu một người ở frame gối 9;
  - Phase 2: bấm nhầm Outside (`O`) thay vì Occluded (`Q`) cho 5 người đi bộ, làm mất 32 khối ở
    frame 10–15;
  - chưa kiểm chéo khúc 16–24.
- **Khó nhất trên CVAT:** tách người đi bộ đứng sát nhau. Phân biệt vật tĩnh cao với xe cũng khó: ở
  frame 9, cụm cao 2,3 m nhìn từ Top giống đuôi ô tô, phải xem Side mới thấy.
- **Bài học giữ sổ ID:** sổ chỉ có ích khi được cập nhật ngay lúc cấp số. Do tôi không giữ sổ chủ động,
  một vật ở biên frame 4 mang hai `gid` và hai lớp (`gid` 20 `Car` ↔ `gid` 14 `Van`), và một người đi bộ
  ở frame 9 mang hai `gid` (15 ↔ 11). Cả hai đã được gộp lại ở bản ghép cuối. Lẽ ra tôi phải
  chốt dải số cho từng người và lập bảng đối chiếu `gid` ở mỗi frame gối trước khi cấp số mới.
- **Nếu làm lại:** xoay hướng ngay khi vẽ; kiểm Side cho mọi `Car`; chạy `tools/kiem_khuc.py` trước khi
  nộp; giữ `SO_ID.csv` làm nơi duy nhất cấp `gid`.
