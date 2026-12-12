"""Ra soat mot tep cuboid cua mot thanh vien. CHI DOC, khong sua gi.

    python tools/kiem_khuc.py nop_bai/p1/2.json

Muc dich: sau khi ban sua tay tren CVAT va xuat lai tep, chay lenh nay de biet
khoi nao con dang ngo. Cong cu chi do hinh hoc tren point cloud that va bao cao
— no KHONG tao, KHONG sua, KHONG goi y cuboid hay Track nao. Moi thay doi van
phai lam tay theo RULES.md.

Cac phep kiem:
  [rong]  khoi khong co du 10 diem LiDAR
  [xa]    khoi nam ngoai ban kinh 40 m
  [co]    kich thuoc lech xa so voi tham khao cua lop
  [thung] than khoi co nhieu cot rong (dai qua hoac vat bi cat, chua ve het)
  [cao]   day khoi khong cham mat duong (lo lung / an xuong dat)
  [om]    khoi om qua it diem cua vat (ve lech tam hoac qua nho)
  [trung] hai khoi cung lop chong len nhau

Cong cu KHONG phat hien vat bi bo sot — viec do phai lam bang mat tren ca ba
hinh chieu, doi chieu voi danh sach da ghi trong KIEM_CHEO.md.
"""

from __future__ import annotations

import argparse
import json
import math
import zipfile
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
BACKUP = ROOT / "cvat" / "d26_nhom_backup.zip"

# label_id khi tep duoc xuat thang tu API (khong qua backup)
LABEL_ID = {344: "Car", 345: "Van", 346: "Truck", 347: "Pedestrian", 348: "Cyclist"}

# kich thuoc tham khao trong GUIDELINE.md, thu tu dai x rong x cao
SIZE_REF = {
    "Car": (4.0, 1.8, 1.5),
    "Van": (4.8, 1.9, 2.0),
    "Truck": (6.0, 2.3, 2.8),
    "Pedestrian": (0.6, 0.6, 1.75),
    "Cyclist": (1.8, 0.7, 1.7),
}

MIN_POINTS = 10        # GUIDELINE.md: tu 10 diem LiDAR tro len
MAX_RANGE = 40.0       # GUIDELINE.md: trong ban kinh 40 m
# Dung sai day khoi: mat duong that co doc va nghieng, mat phang xap xi cang
# sai o xa, nen noi long dan theo ban kinh (do duoc: 90th percentile sai lech
# cua khoi do nhom ve la 0,09 m o 10-19 m va 0,28 m o 30-39 m).
GROUND_TOL_BASE = 0.22
GROUND_TOL_SLOPE = 0.005
# Nguong cot rong dat cao vi LiDAR thua dan theo khoang cach: o 30-40 m, khoi
# ve dung van co the rong 40-50%. Chi bao khi rong bat thuong.
EMPTY_COL_LIMIT = 0.65
COVER_LIMIT = 0.60     # ti le diem cua vat phai nam trong khoi
SIZE_TOL_REL = 0.40    # lech tuong doi so voi tham khao
SIZE_TOL_ABS = 0.30    # va phai lech qua nguong tuyet doi nay moi bao
# Nguoi di bo / cyclist that su dao dong nhieu (mang ba lo, buoc chan, tay vin
# ghi-dong) nen de dung sai rong hon, tranh bao dong.
SIZE_SLACK = {
    "Pedestrian": (0.70, 0.60),
    "Cyclist": (0.60, 0.50),
}


def load_ann(path: Path) -> dict:
    with open(path, encoding="utf-8-sig") as f:
        d = json.load(f)
    d = d[0] if isinstance(d, list) else d
    for s in d.get("shapes", []):
        if not s.get("label"):
            s["label"] = LABEL_ID.get(s.get("label_id"), "?")
    return d


def load_annotations(path: Path) -> list[dict]:
    """Doc annotations tu tep .json hoac tu .zip backup (dang tra ve danh sach)."""
    p = path if path.is_absolute() else ROOT / path
    if p.suffix.lower() == ".zip":
        with zipfile.ZipFile(p) as zf:
            return [load_ann_from_bytes(zf.read("annotations.json"))]
    return [load_ann(p)]


def load_ann_from_bytes(raw: bytes) -> dict:
    d = json.loads(raw.decode("utf-8-sig"))
    d = d[0] if isinstance(d, list) else d
    for s in d.get("shapes", []):
        if not s.get("label"):
            s["label"] = LABEL_ID.get(s.get("label_id"), "?")
    return d


class Clouds:
    """Doc point cloud tung frame tu backup, co cache."""

    def __init__(self, zip_path: Path = BACKUP) -> None:
        self.zip_path = zip_path
        self.zf = zipfile.ZipFile(zip_path) if zip_path.exists() else None
        self.names: dict[int, str] = {}
        if self.zf:
            for n in self.zf.namelist():
                if n.endswith(".pcd"):
                    self.names[int(Path(n).stem)] = n
        self.cache: dict[int, np.ndarray] = {}

    def get(self, frame: int) -> np.ndarray | None:
        if frame in self.cache:
            return self.cache[frame]
        if self.zf is None or frame not in self.names:
            return None
        raw = self.zf.read(self.names[frame])
        i = raw.find(b"DATA binary\n")
        if i < 0:
            return None
        body = raw[i + len(b"DATA binary\n"):]
        usable = len(body) - len(body) % 16
        pts = np.frombuffer(body[:usable], dtype=np.float32).reshape(-1, 4)[:, :3]
        self.cache[frame] = pts
        return pts


def ground_model(pts: np.ndarray, seed: int = 0) -> tuple[np.ndarray, float] | None:
    """Mat phang mat duong z = a*x + b*y + c, kem kiem chung.

    RANSAC co the bat nham mai nha / tuong o vai frame, nen ket qua duoc doi
    chieu voi phan vi 5 cua z; lech qua 1,0 m thi coi nhu that bai.
    """
    if len(pts) < 50:
        return None
    low = pts[pts[:, 2] < np.percentile(pts[:, 2], 45)]
    if len(low) < 40:
        return None
    rng = np.random.default_rng(seed)
    best, best_n = None, -1
    for _ in range(400):
        idx = rng.choice(len(low), 3, replace=False)
        p = low[idx]
        n = np.cross(p[1] - p[0], p[2] - p[0])
        nn = np.linalg.norm(n)
        if nn < 1e-6:
            continue
        n = n / nn
        if abs(n[2]) < 0.9:
            continue
        d = -n.dot(p[0])
        cnt = int((np.abs(low.dot(n) + d) < 0.10).sum())
        if cnt > best_n:
            best_n, best = cnt, (n, d)
    if best is None:
        return None
    n, d = best
    if n[2] < 0:
        n, d = -n, -d
    a, b = -n[0] / n[2], -n[1] / n[2]
    c = -d / n[2]

    # kiem chung: mat phang phai gan voi lop diem thap nhat cua dam may
    cand = pts[pts[:, 2] < np.percentile(pts[:, 2], 12)]
    if len(cand) < 20:
        return None
    resid = np.abs(cand[:, 2] - (a * cand[:, 0] + b * cand[:, 1] + c))
    if float((resid < 0.20).mean()) < 0.55:
        return None            # RANSAC bat nham mat phang -> bo, khong bao [cao]
    return np.array([a, b]), float(c)


def ground_z(g: tuple[np.ndarray, float], x: float, y: float) -> float:
    ab, c = g
    return float(ab[0] * x + ab[1] * y + c)


def box_mask(pts: np.ndarray, p, pad: float = 0.05) -> np.ndarray:
    """Diem nam trong khoi. points = [x y z rx ry rz dai rong cao ...]."""
    c, s = math.cos(-p[5]), math.sin(-p[5])
    dx, dy, dz = pts[:, 0] - p[0], pts[:, 1] - p[1], pts[:, 2] - p[2]
    lx = c * dx - s * dy
    ly = s * dx + c * dy
    return (
        (np.abs(lx) <= p[6] / 2 + pad)
        & (np.abs(ly) <= p[7] / 2 + pad)
        & (np.abs(dz) <= p[8] / 2 + pad)
    )


def empty_columns(pts: np.ndarray, p, samples: int = 24) -> float:
    """Ti le cot mau doc than khoi khong co diem LiDAR nao."""
    c, s = math.cos(p[5]), math.sin(p[5])
    zlo = p[2] - p[8] / 2 - 0.25
    zhi = p[2] + p[8] / 2 + 0.25
    hit = 0
    for t in np.linspace(-p[6] / 2, p[6] / 2, samples):
        cx, cy = p[0] + t * c, p[1] + t * s
        d = np.hypot(pts[:, 0] - cx, pts[:, 1] - cy)
        m = (d < max(0.30, p[7] / 2)) & (pts[:, 2] > zlo) & (pts[:, 2] < zhi)
        if m.sum() < 3:
            hit += 1
    return hit / samples


def coverage(pts: np.ndarray, p, g, others: list, rad_pad: float = 1.2):
    """Ti le diem cua vat nam trong khoi.

    Vung lay mau = hinh tron quanh khoi, da loai diem thuoc cac khoi khac
    (neu khong, hai vat dung canh nhau se lam nhieu ket qua). Khoi ve dung
    phai om phan lon so diem con lai.
    """
    rad = max(2.0, 0.5 * math.hypot(p[6], p[7]) + rad_pad)
    d = np.hypot(pts[:, 0] - p[0], pts[:, 1] - p[1])
    m = d < rad
    if g is not None:
        gz = ground_z(g, p[0], p[1])
        m &= (pts[:, 2] > gz + 0.20) & (pts[:, 2] < gz + 3.0)
    for o in others:
        op = o["points"]
        if math.hypot(op[0] - p[0], op[1] - p[1]) > rad + 6:
            continue
        m &= ~box_mask(pts, op, pad=0.15)
    near = int(m.sum())
    if near < 20:
        return None            # qua it diem de ket luan
    ins = int(box_mask(pts[m], p, pad=0.0).sum())
    return ins / near, ins, near


def phang(doc: dict) -> list[dict]:
    """Gop cuboid roi va cuboid trong Track thanh mot danh sach de soat.

    Track o Phase 2 chua cac shape theo frame; shape bi danh dau outside thi
    khong con vat o frame do nen bo qua.
    """
    out = [s for s in doc.get("shapes", [])]
    for tr in doc.get("tracks", []):
        for s in tr.get("shapes", []):
            if s.get("outside"):
                continue
            s = dict(s)
            s.setdefault("label", tr.get("label", "?"))
            out.append(s)
    return out


def kiem(path: Path) -> int:
    docs = load_annotations(path)
    clouds = Clouds()
    total = 0
    warn_total = 0

    for doc in docs:
        shapes = phang(doc)
        tracks = doc.get("tracks", [])
        name = path if path.is_absolute() else ROOT / path
        print(f"Tep: {name}")
        print(f"  {len(doc.get('shapes', []))} cuboid roi, {len(tracks)} Track")
        print(f"  {len(shapes)} cuboid co mat (da gop tu Track)")
        if not shapes:
            print("  Tep rong — chua co gi de soat.")
            total += 1
            warn_total += 1
            continue

        frames = sorted({s["frame"] for s in shapes})
        print(f"  Frame co mat: {frames}")
        print(f"  Theo lop: {dict(Counter(s['label'] for s in shapes))}")
        if tracks:
            no_gid = sum(
                1
                for tr in tracks
                if not any(
                    a.get("name") == "gid" and str(a.get("value", "")).strip()
                    for a in tr.get("attributes", [])
                )
            )
            print(f"  Track chua co gid: {no_gid}/{len(tracks)}")
        print()

        for fr in frames:
            boxes = [s for s in shapes if s["frame"] == fr]
            pts = clouds.get(fr)
            if pts is None:
                print(f"  Frame {fr}: khong co point cloud trong backup — bo qua")
                continue
            g = ground_model(pts)
            lines: list[str] = []

            for i, s in enumerate(boxes):
                p, lab = s["points"], s["label"]
                n = int(box_mask(pts, p).sum())
                tag = f"#{i} {lab} ({p[0]:.1f},{p[1]:.1f})"
                r = math.hypot(p[0], p[1])

                if n < MIN_POINTS:
                    lines.append(f"    [rong]  {tag}: chi {n} diem LiDAR (<{MIN_POINTS})")
                if r > MAX_RANGE:
                    lines.append(f"    [xa]    {tag}: r={r:.1f} m > {MAX_RANGE:.0f} m")

                if g is not None:
                    bot = p[2] - p[8] / 2
                    gz = ground_z(g, p[0], p[1])
                    tol = GROUND_TOL_BASE + GROUND_TOL_SLOPE * r
                    if abs(bot - gz) > tol:
                        kind = "lo lung" if bot > gz else "an xuong dat"
                        lines.append(
                            f"    [cao]   {tag}: day {bot:.2f} vs mat duong {gz:.2f}"
                            f" -> {kind} {abs(bot - gz):.2f} m (dung sai {tol:.2f})"
                        )

                if n >= MIN_POINTS and r <= 25.0:
                    # chi kiem o gan, noi LiDAR du day de "cot rong" co nghia
                    frac = empty_columns(pts, p)
                    if frac > EMPTY_COL_LIMIT:
                        lines.append(
                            f"    [thung] {tag}: {frac*100:.0f}% cot rong doc than"
                            f" (dai {p[6]:.2f} m) — chua ve het vat"
                        )

                cov = coverage(pts, p, g, [o for o in boxes if o is not s])
                if cov is not None:
                    c, ins, near = cov
                    if c < COVER_LIMIT:
                        lines.append(
                            f"    [om]    {tag}: chi om {c*100:.0f}% diem cua vat"
                            f" ({ins}/{near} diem) — khoi lech hoac qua nho"
                        )

                ref = SIZE_REF.get(lab)
                if ref:
                    rel_tol, abs_tol = SIZE_SLACK.get(lab, (SIZE_TOL_REL, SIZE_TOL_ABS))
                    for k, nm in enumerate(("dai", "rong", "cao")):
                        got, exp = p[6 + k], ref[k]
                        diff = abs(got - exp)
                        if diff > abs_tol and diff / exp > rel_tol:
                            lines.append(
                                f"    [co]    {tag}: {nm} {got:.2f} m lech {diff:.2f} m"
                                f" so voi {exp:.2f} m cua {lab}"
                            )
                            break

            for i in range(len(boxes)):
                for j in range(i + 1, len(boxes)):
                    if boxes[i]["label"] != boxes[j]["label"]:
                        continue
                    a, b = boxes[i]["points"], boxes[j]["points"]
                    d = math.hypot(a[0] - b[0], a[1] - b[1])
                    if d < 0.5 * min(a[6], b[6], a[7], b[7]):
                        lines.append(
                            f"    [trung] #{i} va #{j} cung lop {boxes[i]['label']},"
                            f" tam cach {d:.2f} m"
                        )

            if lines:
                print(f"  Frame {fr}: {len(boxes)} khoi, {len(lines)} cho can xem")
                for ln in lines:
                    print(ln)
                warn_total += len(lines)
            else:
                print(f"  Frame {fr}: {len(boxes)} khoi, khong thay van de")
        total += 1

    print()
    print("=" * 74)
    if warn_total:
        print(f"TONG: {warn_total} cho can xem.")
        print("Cong cu chi bao theo hinh hoc; moi cho van phai mo CVAT kiem lai bang mat.")
    else:
        print("TONG: khong thay van de hinh hoc nao.")
    print()
    print("Luu y: cong cu nay KHONG phat hien vat bi bo sot. Viec do phai lam bang mat")
    print("      tren ca ba hinh chieu, doi chieu voi danh sach da ghi trong KIEM_CHEO.md.")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description="Ra soat mot tep cuboid (chi doc).")
    ap.add_argument("tep", type=Path, help="vi du nop_bai/p1/2.json hoac .zip backup")
    a = ap.parse_args()
    p = a.tep if a.tep.is_absolute() else (ROOT / a.tep)
    if not p.exists():
        raise SystemExit(f"Khong thay tep {p}")
    raise SystemExit(kiem(p))


if __name__ == "__main__":
    main()
