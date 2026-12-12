"""Dien gid vao tep Phase 2 theo phieu do BAN quyet dinh.

    python tools/dien_gid.py nop_bai/p2/2.json --chia 4 --nguoi 2 --mau
    python tools/dien_gid.py nop_bai/p2/2.json --chia 4 --nguoi 2 --ap

--mau  tao phieu `phieu_gid.csv` (cac dong la cac vat trong khuc cua ban, cot
       gid de trong).
--ap   doc phieu da dien: ghi gid vao tep annotations cho dung tung vat, roi
       bo sung dong tuong ung vao SO_ID.csv.

Cong cu KHONG tu chon gid: no chi ap dung cac so ban da viet vao phieu, va tu
choi neu phieu co gid trung, gid khong phai so nguyen duong, hay dong bo trong.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHIA = {4: [(0, 4), (4, 9), (9, 15), (15, 24)],
        5: [(0, 3), (3, 7), (7, 11), (11, 16), (16, 24)],
        6: [(0, 3), (3, 6), (6, 9), (9, 12), (12, 17), (17, 24)]}

MAX_STEP = 3.5      # m giua hai frame lien tiep moi coi la cung mot vat
MATCH_TOL = 0.06    # m khi tim lai cuboid trong tep
PHIEU = ROOT / "phieu_gid.csv"
SO_ID = ROOT / "SO_ID.csv"
SO_ID_COLS = ["gid", "lop", "mo_ta", "frame_dau", "frame_cuoi", "nguoi_cap"]


def doc(path: Path) -> dict:
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            data = json.loads(z.read("annotations.json"))
    else:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    return data[0] if isinstance(data, list) else data


def chia_khuc(n_nguoi: int, nguoi: int) -> range:
    """Frame cua mot nguoi, cung quy uoc voi tools/ghep.py (khuc giua gop 1 frame)."""
    chia = CHIA[n_nguoi]
    k = nguoi - 1
    lo = chia[k][0] if k == 0 else chia[k - 1][1] + 1
    return range(lo, chia[k][1] + 1)


def nguoi_so_huu(frame: int, n_nguoi: int) -> int:
    for p in range(1, n_nguoi + 1):
        if frame in chia_khuc(n_nguoi, p):
            return p
    return 0


def gid_cua(attrs) -> str:
    return next((a.get("value", "") for a in attrs or [] if a.get("name") == "gid"), "")


def dat_gid(attrs, gid: str) -> None:
    for a in attrs or []:
        if a.get("name") == "gid":
            a["value"] = gid
            return
    if attrs is not None:
        attrs.append({"name": "gid", "value": gid})


def vat(doc_ann: dict) -> list[dict]:
    """Danh sach vat theo doi duoc: Track va cac chuoi Shape noi theo khoang cach."""
    items: list[dict] = []
    for ti, t in enumerate(doc_ann.get("tracks", [])):
        key = f"T{ti}"
        frames = {}
        for s in t.get("shapes", []):
            if s.get("outside"):
                continue
            frames[s["frame"]] = s
        if frames:
            items.append(dict(key=key, label=t.get("label", "?"), frames=frames,
                              track_idx=ti, attrs=t.setdefault("attributes", [])))

    seqs: list[dict] = []
    for s in doc_ann.get("shapes", []):
        best = None
        for q in seqs:
            if q["label"] != s.get("label") or s["frame"] in q["frames"]:
                continue
            last = max(q["frames"])
            if s["frame"] - last != 1:
                continue
            lp = q["frames"][last]["points"]
            d = math.hypot(lp[0] - s["points"][0], lp[1] - s["points"][1])
            if d <= MAX_STEP and (best is None or d < best[0]):
                best = (d, q)
        if best:
            best[1]["frames"][s["frame"]] = s
        else:
            seqs.append(dict(label=s.get("label", "?"), frames={s["frame"]: s},
                             track_idx=None, attrs=None))
    for q in seqs:
        f0 = min(q["frames"])
        p = q["frames"][f0]["points"]
        q["key"] = f"S{q['label']}_{f0}_{p[0]:+.1f}_{p[1]:+.1f}"
        items.append(q)
    return items


def trong_khuc(items: list[dict], fr: range) -> list[dict]:
    return [it for it in items if any(f in fr for f in it["frames"])]


def tao_mau(items: list[dict], fr: range) -> None:
    rows = []
    for it in sorted(items, key=lambda z: (min(f for f in z["frames"] if f in fr), z["label"])):
        fs = sorted(f for f in it["frames"] if f in fr)
        p = it["frames"][fs[0]]["points"]
        kind = "Track" if it["track_idx"] is not None else (
            "Shape nhieu frame" if len(it["frames"]) > 1 else "Shape 1 frame")
        rows.append(dict(khoa=it["key"], lop=it["label"], frame_dau=fs[0], frame_cuoi=fs[-1],
                         x=round(p[0], 1), y=round(p[1], 1), hien_trang=kind, gid=""))
    with open(PHIEU, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["khoa", "lop", "frame_dau", "frame_cuoi", "x", "y",
                                         "hien_trang", "gid"])
        w.writeheader()
        w.writerows(rows)
    print(f"Da tao {PHIEU.name} voi {len(rows)} dong. Dien cot gid (so nguyen duong) roi chay lai voi --ap.")
    print("Chi dien gid cho vat ban thay ro; de trong dong nao ban chua chac.")


def ap(tep: Path, doc_ann: dict, items: list[dict], fr: range, n_nguoi: int) -> None:
    if not PHIEU.exists():
        raise SystemExit(f"Chua co {PHIEU.name}. Chay lai voi --mau de tao phieu.")
    by_key = {it["key"]: it for it in items}

    lo, hong = [], []
    gids = {}
    with open(PHIEU, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            g = (r.get("gid") or "").strip()
            if not g:
                continue
            k = r["khoa"]
            if k not in by_key:
                hong.append(f"{k}: khong con vat nay trong tep (tep da doi?)")
                continue
            if not g.isdigit() or g.startswith("0"):
                hong.append(f"{k}: gid {g!r} khong phai so nguyen duong (khong duoc co so 0 dau)")
                continue
            if g in gids:
                hong.append(f"{k}: gid {g} da dung cho {gids[g]}")
                continue
            gids[g] = k
            lo.append((k, g, by_key[k]))

    if hong:
        print("Phieu co cho sai, chua ghi gi:")
        for h in hong:
            print("  -", h)
        raise SystemExit(1)

    for k, g, it in lo:
        if it["track_idx"] is not None:
            dat_gid(it["attrs"], g)
        else:
            for s in it["frames"].values():
                dat_gid(s.setdefault("attributes", []), g)

    tep.write_text(json.dumps([doc_ann], ensure_ascii=False), encoding="utf-8")
    print(f"Da ghi {len(lo)} gid vao {tep}.")

    # SO_ID.csv: chi them gid chua co, khong xoa dong cua nguoi khac
    rows = []
    if SO_ID.exists():
        with open(SO_ID, encoding="utf-8-sig", newline="") as f:
            rd = csv.DictReader(f)
            if rd.fieldnames != SO_ID_COLS:
                raise SystemExit(f"SO_ID.csv sai cot tieu de: {rd.fieldnames}")
            rows = [r for r in rd if any((v or "").strip() for v in r.values())]
    da_co = {r["gid"] for r in rows}

    them = []
    for k, g, it in lo:
        if g in da_co:
            continue
        fs = sorted(it["frames"])
        p = it["frames"][fs[0]]["points"]
        them.append(dict(gid=g, lop=it["label"],
                         mo_ta=f"{it['label']} tai ({p[0]:.1f},{p[1]:.1f})",
                         frame_dau=fs[0], frame_cuoi=fs[-1],
                         nguoi_cap=nguoi_so_huu(fs[0], n_nguoi)))
    if them:
        with open(SO_ID, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=SO_ID_COLS)
            w.writeheader()
            w.writerows(sorted(rows + them, key=lambda r: int(r["gid"])))
        print(f"Da them {len(them)} dong vao SO_ID.csv.")
        for r in them:
            print(f"    {r['gid']:>3}  {r['lop']:11s} frame {r['frame_dau']:2d}-{r['frame_cuoi']:2d}"
                  f"  nguoi cap: {r['nguoi_cap']}")
    else:
        print("SO_ID.csv khong co gi moi.")

    da_gan = {k for k, g, it in lo}
    con_lai = [it for it in trong_khuc(items, fr) if it["key"] not in da_gan]
    print()
    print(f"Con {len(con_lai)} vat trong khuc chua co gid:")
    for it in con_lai:
        fs = sorted(f for f in it["frames"] if f in fr)
        p = it["frames"][fs[0]]["points"]
        print(f"    {it['key']:32s} {it['label']:11s} frame {fs[0]:2d}-{fs[-1]:2d}  ({p[0]:+7.1f},{p[1]:+6.1f})")


def main() -> None:
    ap_ = argparse.ArgumentParser(description="Dien gid theo phieu do nguoi dung quyet dinh.")
    ap_.add_argument("tep", type=Path)
    ap_.add_argument("--chia", type=int, default=4)
    ap_.add_argument("--nguoi", type=int, required=True)
    g = ap_.add_mutually_exclusive_group(required=True)
    g.add_argument("--mau", action="store_true", help="tao phieu trong")
    g.add_argument("--ap", action="store_true", help="ap dung phieu da dien")
    a = ap_.parse_args()

    tep = a.tep if a.tep.is_absolute() else ROOT / a.tep
    doc_ann = doc(tep)
    items = vat(doc_ann)
    fr = chia_khuc(a.chia, a.nguoi)
    if a.mau:
        tao_mau(trong_khuc(items, fr), fr)
    else:
        ap(tep, doc_ann, items, fr, a.chia)


if __name__ == "__main__":
    main()
