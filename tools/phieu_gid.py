"""Liet ke cac vat trong khuc cua mot nguoi de dien SO_ID.csv.

    python tools/phieu_gid.py nop_bai/p2/2.json --chia 4 --nguoi 2

CHI DOC va in bang phieu: moi dong la mot vat theo doi duoc qua cac frame
(noi theo khoang cach giua hai frame lien tiep, cung lop). Ban tu mo CVAT,
kiem lai bang mat roi dien gid. Cong cu KHONG tu cap gid.
"""
from __future__ import annotations

import argparse
import json
import math
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CHIA = {4: [(0, 4), (4, 9), (9, 15), (15, 24)],
        5: [(0, 3), (3, 7), (7, 11), (11, 16), (16, 24)],
        6: [(0, 3), (3, 6), (6, 9), (9, 12), (12, 17), (17, 24)]}

MAX_STEP = 3.5   # m giua hai frame lien tiep moi coi la cung mot vat


def doc(path: Path) -> dict:
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            data = json.loads(z.read("annotations.json"))
    else:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    return data[0] if isinstance(data, list) else data


def phang(doc: dict) -> list[dict]:
    """Moi cuboid co mat o mot frame: (frame, lop, x, y, gid, trong Track?)."""
    out = []
    for s in doc.get("shapes", []):
        gid = next((a.get("value", "") for a in s.get("attributes", []) if a.get("name") == "gid"), "")
        out.append(dict(frame=s["frame"], label=s.get("label", "?"), p=s["points"], gid=gid, track=None))
    for ti, t in enumerate(doc.get("tracks", [])):
        gid = next((a.get("value", "") for a in t.get("attributes", []) if a.get("name") == "gid"), "")
        for s in t.get("shapes", []):
            if s.get("outside"):
                continue
            g = next((a.get("value", gid) for a in s.get("attributes", []) if a.get("name") == "gid"), gid)
            out.append(dict(frame=s["frame"], label=t.get("label", "?"), p=s["points"], gid=g, track=ti))
    return out


def chia_khuc(n_nguoi: int, nguoi: int) -> range:
    """Cac frame cua mot nguoi: gom ca hai dau gioi, khuc giua gop 1 frame."""
    chia = CHIA[n_nguoi]
    k = nguoi - 1
    lo = chia[k][0] if k == 0 else chia[k - 1][1] + 1
    return range(lo, chia[k][1] + 1)


def noi(rows: list[dict]) -> list[dict]:
    """Noi cac cuboid thanh chuoi theo khoang cach, giu nguyen lop."""
    chuoi: list[dict] = []
    for r in sorted(rows, key=lambda r: r["frame"]):
        best = None
        for q in chuoi:
            if q["label"] != r["label"] or r["frame"] in q["frames"]:
                continue
            last_f = max(q["frames"])
            if r["frame"] - last_f > 1:
                continue
            lx, ly = q["frames"][last_f]
            d = math.hypot(lx - r["p"][0], ly - r["p"][1])
            if d <= MAX_STEP and (best is None or d < best[0]):
                best = (d, q)
        if best:
            best[1]["frames"][r["frame"]] = (r["p"][0], r["p"][1])
            best[1]["gid"].add(r["gid"])
            best[1]["track"].add(r["track"])
        else:
            chuoi.append(dict(label=r["label"], frames={r["frame"]: (r["p"][0], r["p"][1])},
                              gid={r["gid"]}, track={r["track"]}))
    return chuoi


def main() -> None:
    ap = argparse.ArgumentParser(description="In phieu de dien SO_ID.csv cho mot khuc.")
    ap.add_argument("tep", type=Path)
    ap.add_argument("--chia", type=int, default=4, help="so nguoi cua nhom")
    ap.add_argument("--nguoi", type=int, required=True, help="so thu tu cua ban (1..n)")
    a = ap.parse_args()

    p = a.tep if a.tep.is_absolute() else ROOT / a.tep
    doc_ann = doc(p)
    rows = phang(doc_ann)
    fr = chia_khuc(a.chia, a.nguoi)
    in_chunk = [r for r in rows if r["frame"] in fr]

    print(f"Tep: {p.name}   khuc nguoi {a.nguoi}/{a.chia}: frame {fr.start}-{fr.stop - 1}")
    print(f"  {len(in_chunk)} cuboid trong khuc, {len(rows)} cuboid ca tep")
    print()

    chuoi = noi(in_chunk)
    chuoi.sort(key=lambda q: (-len(q["frames"]), q["label"]))

    print("  #   lop          frame dau-cuoi  so frame  vi tri dau (x,y)     gid dang co   Track?")
    print("  " + "-" * 92)
    for i, q in enumerate(chuoi, 1):
        fs = sorted(q["frames"])
        gids = ",".join(sorted(g for g in q["gid"] if g)) or "-"
        tr = ",".join(str(t) for t in q["track"] if t is not None) or "shape roi"
        x, y = q["frames"][fs[0]]
        print(f"  {i:2d}  {q['label']:11s}  {fs[0]:2d} - {fs[-1]:2d}        {len(fs):2d}      "
              f"({x:+7.1f},{y:+6.1f})   {gids:12s}    {tr}")

    # vat dang co o frame gioi dau khuc -> phai nhan lai dung gid do
    lo = fr.start
    if lo > 0:
        gioi = [r for r in rows if r["frame"] == lo]
        print()
        print(f"  Vat co mat o frame gioi {lo} (nhan lai gid, dung cap so moi):")
        if gioi:
            for r in sorted(gioi, key=lambda r: (r["gid"] or "zz", r["label"])):
                g = r["gid"] or "(chua co gid)"
                print(f"    {r['label']:11s} ({r['p'][0]:+7.1f},{r['p'][1]:+6.1f})  gid={g}")
        else:
            print("    (khong co)")

    print()
    multi = [q for q in chuoi if len(q["frames"]) >= 2]
    single = [q for q in chuoi if len(q["frames"]) == 1]
    print(f"  {len(multi)} vat o nhieu frame (nen gop Track), {len(single)} vat chi 1 frame (giu Shape).")
    print()
    print("  Moi dong la mot vat ban CAN tu mo CVAT kiem lai. Dong nao da co gid thi")
    print("  nho giu dung gid do khi noi sang nguoi ke tiep.")
    print()
    print("  Dien vao SO_ID.csv: gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap")
    print("  Nho: nguoi 1 cap so truoc; nguoi sau nhan gid cua vat o frame gioi roi moi cap so moi.")


if __name__ == "__main__":
    main()
