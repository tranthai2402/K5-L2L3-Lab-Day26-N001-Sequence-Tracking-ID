# Thao tác trên CVAT và nộp bài

## 0. Mở CVAT 2.81.0 trên máy

Bài này dùng **CVAT 2.81.0 chạy bằng Docker trên laptop của bạn** (đã cài từ GĐ1 Day 08).

1. Mở Docker Desktop. Trong thư mục cài `cvat` trên máy, chạy:
   ```bash
   git checkout v2.81.0
   docker compose up -d
   ```
2. Mở `http://localhost:8080` bằng Chrome hoặc Edge và đăng nhập.
3. Kiểm tra phiên bản: bấm tên tài khoản (góc phải) → **About**, xác nhận là **2.81.0**. Nếu máy đang cài phiên bản khác (ví dụ 2.83 từ Day 25), thử mở `cvat/d26_nhom_backup.zip` ngay ở phút 0–20; nếu báo lỗi định dạng backup thì chuyển về `v2.81.0` hoặc báo Coach.
4. Máy RAM 8 GB nên đóng bớt ứng dụng thừa và giới hạn Docker Desktop khoảng 5 GB. Mac chip Apple bật *Use Rosetta for x86/amd64 emulation*.

## 1. Chuẩn bị và hiệu chỉnh (phút 0–40)

1. **Fork và dựng khung nhóm (phút 0–20):**
   - Trưởng nhóm fork repo đề theo đúng mẫu tên `K5-<Level>-DAY26-<TenNhom>-SequenceTrackingID` trong [SUBMISSION.md](SUBMISSION.md), để **public**, mời toàn bộ thành viên làm collaborator.
   - Chép 3 tệp `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` từ `mau/` ra **thư mục gốc**, điền bảng thành viên vào `TEAM.md` (STT `1..n` khớp tên tệp `1.json..n.json`), commit khung ban đầu rồi mọi người clone bằng URL HTTPS của fork nhóm.
2. **Tạo task `P1`:** mỗi người mở CVAT → **Tasks → + → Create from backup** → chọn `cvat/d26_nhom_backup.zip`. CVAT sẽ tạo task tên mặc định `d26v2-nhom-25` — bấm vào tên task để đổi ngay thành `P1` (tránh trùng tên khi tạo `P2` ở Phase 2).
3. **Kiểm tra task:** mở job, xác nhận thấy point cloud, ảnh camera, 5 lớp (`Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`), số frame chạy `0–24` và chưa có khối nào.
4. **Hiệu chỉnh cả nhóm (phút 20–40):** mỗi người gán độc lập **frame 0 và frame 12** ngay trong `P1`, so kết quả cạnh nhau theo [PHOI_HOP.md](PHOI_HOP.md) và ghi mọi điểm đã chốt vào `QUYET_DINH.md`. Xong bước này, thành viên không phụ trách frame 0 hoặc 12 có thể xóa 2 frame hiệu chỉnh cho gọn (nếu để nguyên, `tools/ghep.py` cũng tự lọc theo đúng khúc).

## 2. Phase 1 — cuboid (phút 40–130)

1. Chọn công cụ cuboid, chọn lớp, chế độ **Shape** (chưa dùng Track), vẽ trong point cloud.
2. Chỉnh trên ba hình chiếu (Top, Side, Front), đối chiếu ảnh camera, đặt `occlusion`, `truncated`, `uncertain`. Để trống `gid`.
3. Chỉ gán khúc của mình (bảng trong [PHOI_HOP.md](PHOI_HOP.md)), kể cả frame gối ở hai đầu. Bấm `Ctrl+S` (Mac: `Cmd+S`) để lưu thường xuyên.
4. **Lấy `annotations.json`:** ở trang **Tasks**, mở menu của task `P1` → **Backup Task**, tải file `.zip` ở trang **Requests**, giải nén ở **thư mục ngoài repo** (không giải nén trực tiếp vào thư mục repo để tránh lẫn `data/pointcloud/` vào Git) và lấy tệp `annotations.json`.
5. Đặt `annotations.json` vào `nop_bai/p1/<số>.json` (`1.json`, `2.json`, ... khớp STT trong `TEAM.md`). Chép thêm một bản y hệt vào `nop_bai/p1/goc/<số>.json` và **không sửa bản trong `goc/` nữa** (điểm cá nhân chấm trên bản gốc). Commit và push.

**Trưởng nhóm ghép Phase 1** (cần Python 3.9 trở lên, không cần cài thêm thư viện; `tools/ghep.py` nhận cả `.json` lẫn `.zip` backup, nhưng tệp đưa vào `nop_bai/` luôn là `.json`):

Windows (PowerShell / CMD):

```powershell
python tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
```

macOS / Linux:

```bash
python3 tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
```

Nhóm 5–6 người thêm `nop_bai/p1/5.json`, `nop_bai/p1/6.json` theo đúng thứ tự. Lệnh tạo `nhom_p1.zip` (mở bằng **Create from backup** trong CVAT) và `nhom_p1.json`.

### Soát một tệp trước khi ghép (tùy chọn)

`tools/kiem_khuc.py` đọc point cloud thật trong `cvat/d26_nhom_backup.zip` và chỉ ra khối nào còn đáng ngờ, để bạn biết cần mở CVAT xem lại chỗ nào:

```powershell
python tools/kiem_khuc.py nop_bai/p1/2.json
python tools/kiem_khuc.py nhom_p1.zip
```

Công cụ **chỉ đọc và báo cáo**, không tạo và không sửa cuboid/Track nào — mọi thay đổi vẫn phải vẽ tay trên CVAT theo [RULES.md](RULES.md). Nó bỏ qua phần tìm vật bị bỏ sót, vì việc đó phải làm bằng mắt trên cả ba hình chiếu.

- Sửa theo kiểm chéo thì ghi đè tệp ở `nop_bai/p1/<số>.json`, giữ nguyên tệp trong `nop_bai/p1/goc/`.
- Xử lý từng dòng trong `khac_biet_p1.csv`: hai người liên quan sửa trong CVAT, xuất lại, ghép lại.
- Chép `nhom_p1.json` thành `nop_bai/p1/nhom.json` (đổi đúng tên thành `nhom.json`, không để tên `nhom_p1.json`).
- **Tự kiểm và nộp Phase 1 trước phút 130:** chạy `python tools/kiem_tra.py --phase 1 --so-nguoi <4|5|6>` (macOS/Linux: `python3`), commit `nop_bai/p1/` (gồm `1.json`…, `nhom.json`, `goc/`), `TEAM.md`, `QUYET_DINH.md` với lời nhắn `Phase 1` rồi push lên repo nhóm. Sau mốc này không sửa thư mục `nop_bai/p1/` nữa.
- **Nộp form:** trưởng nhóm điền [form nộp Phase 1](https://docs.google.com/forms/d/e/1FAIpQLSfvNA5SqNbL5TdMYUgxN8H1xjijw7CXsfwfcQts3Ve3J_xxMA/viewform) (đăng nhập Google): họ tên và MSHV trưởng nhóm,
  MSHV các thành viên (tối đa 6 người), link repo, 7 ký tự đầu của mã commit `Phase 1`, và tải lên `nhom.json`.
  Mỗi nhóm nộp một lần.

## 3. Phase 2 — tracking (phút 140–225)

1. Mỗi người `git pull`, chạy lại đúng lệnh ghép Phase 1 ở trên với **đúng đủ số tệp của nhóm (4, 5 hoặc 6 tệp)** để tạo lại `nhom_p1.zip` trên máy (tệp `.zip` không nằm trong repo), rồi **Create from backup** từ `nhom_p1.zip`. Mở task mới tạo (tên mặc định `d26v2-nhom-25`) và đổi tên ngay thành `P2`.
2. Trong khúc của mình, với từng vật xuất hiện từ 2 frame trở lên: bấm `M` (nút **Merge** ở thanh trái sáng lên), bấm vào khối của vật đó ở lần lượt từng frame (`F` để sang frame sau), bấm `M` lần nữa để gộp thành một Track.
   - Gộp xong, mục của vật trong bảng **Objects** bên phải đổi từ `CUBOID SHAPE` thành `CUBOID TRACK`. Khung 3D không ghi số lên khối, nên kéo cửa sổ đủ rộng để thấy bảng này.
   - Số ở góc mục là ID do CVAT tự đánh, mỗi máy một khác. `gid` mới là ID chung của nhóm.
   - **Vật chỉ xuất hiện ở 1 frame trong khúc của bạn** (ví dụ vật mới vào hoặc vừa rời đúng tại frame gối nhau): CVAT không gộp 1 khối thành Track được — giữ nguyên `CUBOID SHAPE`, vẫn mở `DETAILS` của khối đó để điền đúng `gid` chung của nhóm để `tools/ghep.py` tự nối với Track của thành viên kề bên.
3. Điền `gid` (số nguyên dương `1`, `2`, `3`..., không thêm số 0 ở đầu) theo `SO_ID.csv`. Người 1 cấp trước; người sau nhận `gid` của vật ở frame gối rồi mới cấp số mới.
4. Vật khuất hẳn rồi hiện lại: gộp chung một Track và đặt **Occluded (`Q`)** ở frame nội suy không có điểm; ra khỏi vùng gán thì đặt **Outside (`O`)**. Gộp nhầm thì dùng `Alt+M` để tách.
5. Bật **Color by → Instance** và tua cả khúc để tìm chỗ đổi màu bất thường.
6. Lưu (`Ctrl+S`), lấy `annotations.json` như Phase 1, đặt vào `nop_bai/p2/<số>.json`, chép thêm một bản nguyên vẹn vào `nop_bai/p2/goc/<số>.json` và không sửa bản trong `goc/` nữa.

### Các nút dùng khi làm Track

**Thanh công cụ bên trái** (ba nút dưới công cụ cuboid)

| Nút | Phím | Dùng để |
|---|---|---|
| Merge (hai ô chữ nhật so le) | `M` | Gộp khối ở nhiều frame thành một Track. Bấm `M`, chọn khối ở từng frame, bấm `M` để chốt |
| Group (ô có khung bao) | `G` | Nhóm các vật. **Bài này không dùng**, Group không gán cùng ID |
| Split (ô bị chia đôi) | `Alt+M` | Cắt một Track thành hai tại frame đang xem, dùng khi gộp nhầm |

**Thẻ của một Track** trong bảng Objects bên phải

![Mười nút trên thẻ Track, đánh số từ 1 đến 10](docs/img/nut-track.jpg)

| Số | Nút | Phím | Dùng để |
|---|---|---|---|
| 1 | Keyframe đầu | | Nhảy đến frame đầu tiên đã đặt khối của vật |
| 2 | Keyframe trước | `E` | Lùi đến keyframe liền trước |
| 3 | Keyframe sau | `R` | Tiến đến keyframe liền sau |
| 4 | Keyframe cuối | | Nhảy đến frame cuối cùng đã đặt khối |
| 5 | Outside | `O` | Vật đã ra khỏi vùng gán: Track không còn hiện từ frame này |
| 6 | Lock | `L` | Khóa vật để không sửa nhầm |
| 7 | Occluded | `Q` hoặc `/` | Đánh dấu vật bị che hẳn ở frame này, Track vẫn giữ |
| 8 | Hidden | `H` | Tạm ẩn trên màn hình cho đỡ rối, không đổi dữ liệu |
| 9 | Keyframe | `K` | Sao đặc nghĩa là frame này có khối do bạn đặt. Sửa khối sẽ tự thành keyframe |
| 10 | Pinned | `P` | Ghim khối để không kéo lệch bằng chuột |

Mở `DETAILS` ở cuối thẻ (cả `CUBOID TRACK` lẫn `CUBOID SHAPE` 1-frame) để điền `gid`.

**Di chuyển và sửa sai**

| Phím | Dùng để |
|---|---|
| `F` / `D` | Sang frame sau / lùi frame trước |
| `Ctrl+Z` (Mac: `Cmd+Z`) | Hoàn tác, kể cả một lần gộp |
| `Ctrl+S` (Mac: `Cmd+S`) | Lưu. Lưu thường xuyên, và lưu trước khi Backup task |

Khi gộp, chọn khối ở **mọi frame** vật xuất hiện trong khúc của bạn, đừng bỏ cách frame.

**Ghép Phase 2** (thêm `--track`, truyền đủ 4, 5 hoặc 6 tệp của nhóm):

Windows (PowerShell / CMD):

```powershell
python tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

macOS / Linux:

```bash
python3 tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

Xử lý toàn bộ lỗi trong `khac_biet_p2.csv`, mở `nhom_p2.zip` trong CVAT với **Color by → Instance**, tua cả 25 frame và chú ý các frame nối. Sau khi ổn, chép `nhom_p2.json` thành `nop_bai/p2/nhom.json`.

## 4. Nộp cuối (phút 225–240)

1. Hoàn thiện `TEAM.md`, `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`, báo cáo nhóm `report/team/group_report.md` và báo cáo từng thành viên `report/team/<MSSV>_<HoTen>.md` (xem chi tiết cấu trúc và hạn nộp theo múi giờ `GMT+7` tại [SUBMISSION.md](SUBMISSION.md)).
2. Chạy tự kiểm trước khi push (**nhóm 5 hoặc 6 người bắt buộc đổi `--so-nguoi 4` thành `5` hoặc `6`**):
   - Windows: `python tools/kiem_tra.py --phase 2 --so-nguoi 4`
   - macOS / Linux: `python3 tools/kiem_tra.py --phase 2 --so-nguoi 4`
3. Chạy `git status --short` để bảo đảm không commit tệp `.zip` ngoài `cvat/` hay dữ liệu giải nén CVAT, rồi commit và push lên repo fork public của nhóm.
4. **Từng thành viên** mở kiểm tra link repo trong cửa sổ ẩn danh và tự nộp link repo fork công khai đó trên LMS bằng tài khoản cá nhân trước deadline.
