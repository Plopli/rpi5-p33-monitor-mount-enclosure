#!/usr/bin/env python3
"""Render custom detail views for the RPi 5 + 52Pi P33 Monitor-Mount enclosure."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import FreeCAD
import Part

for _scripts_dir in (
    os.environ.get("FREECAD_ENCLOSURE_SCRIPTS"),
    str(Path(__file__).resolve().parent / "scripts"),
):
    if _scripts_dir and Path(_scripts_dir).is_dir() and _scripts_dir not in sys.path:
        sys.path.insert(0, _scripts_dir)

import render_views  # noqa: E402


def main() -> int:
    proj = Path(__file__).resolve().parent
    doc = FreeCAD.openDocument(str(proj / "RPi5_P33_MonitorMount_Enclosure.FCStd"))
    out_dir = proj / "renders"
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        # 1. Enclosure + Docked BenQ PD2720U VESA 100x100 Quick-Release Dock
        vesa_items = [
            ("Enclosure_Base", 0.0, 0.0, 0.0, "#d35400", 0.95),
            ("Enclosure_Lid", 0.0, 0.0, 0.0, "#2980b9", 0.88),
            ("Dovetail_Key_Docked_YP0", 0.0, 0.0, 0.0, "#f39c12", 1.0),
            ("Dovetail_Key_Docked_YP1", 0.0, 0.0, 0.0, "#f39c12", 1.0),
            ("PSW_Button_Plunger_Docked", 0.0, 0.0, 0.0, "#e74c3c", 1.0),
            ("VESA_BenQ_PD2720U_Dock_Docked", 0.0, 0.0, 0.0, "#16a085", 0.92),
        ]
        ok1 = render_views._render_scene(
            doc,
            vesa_items,
            out_dir / "render_vesa_dock_assembly.png",
            "BenQ PD2720U VESA 100x100 Right-Side Quick-Release Dock",
            elev=18,
            azim=-130,
            figsize=(13, 10),
        )

        # 2. Sectioned cutaway: Option A Rabbet Seam Lip + Female-Base Stacking Column @ (3.5, 3.5)
        cut_box = Part.makeBox(20.0, 20.0, 50.0, FreeCAD.Vector(-6.0, -6.0, -1.0))
        slice_box = Part.makeBox(12.0, 9.5, 50.0, FreeCAD.Vector(3.5, -6.0, -1.0))

        def add_cut(src_name: str, dst_name: str, clip_half: bool = True) -> None:
            shp = doc.getObject(src_name).Shape.common(cut_box)
            if clip_half:
                shp = shp.cut(slice_box)
            doc.addObject("Part::Feature", dst_name).Shape = shp

        add_cut("Enclosure_Base", "Detail_Base", clip_half=True)
        add_cut("Board_RPi5", "Detail_Pi5", clip_half=False)
        add_cut("Standoff_T1_Docked_0", "Detail_ST1", clip_half=True)
        add_cut("HAT_52Pi_P33", "Detail_P33", clip_half=False)
        add_cut("Locking_Plug_Docked_0", "Detail_Plug", clip_half=False)
        add_cut("Enclosure_Lid", "Detail_Lid", clip_half=True)
        doc.recompute()

        detail_items = [
            ("Detail_Base", 0.0, 0.0, 0.0, "#d35400", 0.95),
            ("Detail_Pi5", 0.0, 0.0, 4.0, "#27ae60", 0.72),
            ("Detail_ST1", 0.0, 0.0, 10.0, "#f39c12", 0.95),
            ("Detail_P33", 0.0, 0.0, 16.0, "#8e44ad", 0.72),
            ("Detail_Plug", 0.0, 0.0, 24.0, "#f1c40f", 1.0),
            ("Detail_Lid", 0.0, 0.0, 30.0, "#2980b9", 0.88),
        ]
        ok2 = render_views._render_scene(
            doc,
            detail_items,
            out_dir / "render_rabbet_and_stacking_detail.png",
            "Option A Rabbet Lip + Female-Base Stacking Column (Sectioned)",
            elev=22,
            azim=-38,
            figsize=(11, 12),
        )

        # 3. Pre-Print Combined Fit-Test Coupon
        ok3 = render_views._render_scene(
            doc,
            [("Fit_Test_Coupon", 0.0, 0.0, 0.0, "#16a085", 0.96)],
            out_dir / "render_fit_test_coupon.png",
            "Pre-Print Combined Fit-Test Coupon (Rabbet + Pin/Socket + Y- Dovetail)",
            elev=34,
            azim=-58,
            figsize=(12, 9),
        )

        print(f"Detail renders: vesa={ok1}, rabbet={ok2}, coupon={ok3}")
        return 0 if (ok1 and ok2 and ok3) else 1
    finally:
        FreeCAD.closeDocument(doc.Name)


if __name__ == "__main__":
    sys.exit(main())
