#!/usr/bin/env python3
"""Parametric 2-tier FreeCAD enclosure + BenQ PD2720U VESA 100x100 dock + pre-print fit coupon
for Raspberry Pi 5 + 52Pi P33 (EP-0241) M.2 NVMe PoE+ HAT.

Features:
- 2-tier support-free enclosure (Enclosure_Base + Enclosure_Lid) with canonical 2.40 mm
  uniform walls/floor/roof and R = 3.00 mm outer vertical corner fillets (sharp interior cavity).
- Female-Base Pedestal + 19.00 mm Male-Female Stacking Standoff + Top Locking Plug architecture
  with flat Dia 5.60 mm Lid clamping bosses (0.30 mm clearance above plug caps).
- Option A Segmented Thickened Rabbet Seam Lip (45-deg 1.60 mm inward corbel to 4.00 mm local
  wall, 1.80 x 2.50 mm Base inner lip with 0.80 mm chamfer, 1.90 mm Lid outer skirt with
  0.30 mm radial and +0.40 mm axial clearance) on 3 opposing port-free sides (Y+, Y-, X-).
- Measured port bays: merged Y- Micro-HDMI 0+1 open-seam bay, separate Y- USB-C recovery port
  with 1.20 mm overmold relief, P33 PCIE_PWR/ACT LED window, merged stepped X+ RJ45+USB3+USB2 bay,
  X- MicroSD open-top slot, STAT LED window, and captive PSW tactile plunger.
- Ceiling-molded C-clip cradle for wired Dia 21 x 4.8 mm CR2032 RTC battery above NVMe SSD.
- 1-piece support-free BenQ PD2720U VESA 100x100 right-side quick-release dovetail dock (+Z up),
  2x permanent Y+ dovetail keys, and 1x standalone Y- desk key.
- Combined pre-print Fit_Test_Coupon.stl (Option A 0.25/0.30/0.35 mm rabbet test bar + Lid gauge,
  canonical Dia 2.80/3.00/3.20 mm & Dia 2.00/2.10 mm pin/socket strip, and 15 mm Y- dovetail stub).
"""

from __future__ import annotations

import json
import math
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

from enclosure_primitives import (  # noqa: E402
    DEFAULT_CORNER_FILLET_R,
    DEFAULT_WALL_TH,
    dock_dovetail_key_single,
    dock_dovetail_locking_pin,
    dock_locking_plug,
    dock_stacking_standoff,
    export_assembly_step,
    export_printable_part,
    get_material_profile,
    make_button_plunger,
    make_dovetail_key_pinned,
    make_dovetail_locking_pin,
    make_dovetail_pin_socket,
    make_dovetail_wing,
    make_female_pedestal,
    make_locking_plug,
    make_pin_socket_test_coupon,
    make_plate_grid,
    make_rounded_rect_prism,
    make_stacking_standoff,
    make_tpu_foot_and_cutter,
    orient_dovetail_key_flat,
)

# ---------------------------------------------------------------------------
# Parametric Mechanical Constants (mm)
# ---------------------------------------------------------------------------
MATERIAL_PROFILE = "pla_hw"  # Switch to "engineering_polymer" (UNTESTED) for PETG/ABS/ASA
_PROF = get_material_profile(MATERIAL_PROFILE)

PI5_PCB_L = 85.00
PI5_PCB_W = 56.00
PI5_PCB_TH = 1.40

P33_PCB_L = 88.00               # +3.00 mm front overhang flush with Pi 5 RJ45/USB bezels
P33_PCB_W = 56.00
P33_PCB_TH = 1.50

MOUNT_HOLES = [
    (3.50, 3.50),    # Rear, USB-C side
    (61.50, 3.50),   # Front-61.5, USB-C/RJ45 side
    (3.50, 52.50),   # Rear, GPIO side
    (61.50, 52.50),  # Front-61.5, GPIO/USB2 side
]
PCB_HOLE_R = 1.375              # Dia 2.75 mm M2.5 mounting hole

WALL_TH = DEFAULT_WALL_TH       # 2.40 mm
FLOOR_TH = DEFAULT_WALL_TH      # 2.40 mm
ROOF_TH = DEFAULT_WALL_TH       # 2.40 mm
CORNER_FILLET_R = DEFAULT_CORNER_FILLET_R  # 3.00 mm

# Internal Cavity & Outer Envelope (Base floor bottom at Z = 0.00)
X_IN_MIN = -2.10
X_IN_MAX = 88.50                # Clears 88.00 mm 52Pi P33 front edge
Y_IN_MIN = -2.10
Y_IN_MAX = 58.60

X_OUT_MIN = X_IN_MIN - WALL_TH  # -4.50
X_OUT_MAX = X_IN_MAX + WALL_TH  # 90.90
Y_OUT_MIN = Y_IN_MIN - WALL_TH  # -4.50
Y_OUT_MAX = Y_IN_MAX + WALL_TH  # 61.00

OUT_DX = X_OUT_MAX - X_OUT_MIN  # 95.40
OUT_DY = Y_OUT_MAX - Y_OUT_MIN  # 65.50

# Z-Stack Elevations (2-Tier: Base 0.00..9.80 + Lid 9.80..46.70)
Z_FLOOR_BOT = 0.00
Z_FLOOR_TOP = FLOOR_TH          # 2.40
STANDOFF_H = 6.00               # Clears underside MicroSD (2.0 mm) & cooler push-pins (2.8 mm)
Z_PI5_BOT = Z_FLOOR_TOP + STANDOFF_H        # 8.40
Z_PI5_TOP = Z_PI5_BOT + PI5_PCB_TH          # 9.80
PARTING_Z = Z_PI5_TOP                       # 9.80 (Parting Line flush with RPi 5 PCB top)

SPACER_H = 19.00                # Measured seated header height: RPi 5 -> 52Pi P33
Z_P33_BOT = Z_PI5_TOP + SPACER_H            # 28.80
Z_P33_TOP = Z_P33_BOT + P33_PCB_TH          # 30.30

LID_INNER_H = 14.00             # Clears 10.2 mm TNK PoE + 9.2 mm GPIO + ~9 mm aux + RTC cradle
Z_LID_IN = Z_P33_TOP + LID_INNER_H          # 44.30
Z_LID_OUT = Z_LID_IN + ROOF_TH              # 46.70

# Female-Base Stacking Tolerances (Material Profile)
PED_R = 3.20                    # Dia 6.40 mm Base pedestal
PED_COLLAR_R = 4.00
PED_COLLAR_H = 0.80
SOCK_BORE_R = float(_PROF["standoff_bore_r"])      # 1.40 mm (Dia 2.80 mm)
SOCK_FUNNEL_R = float(_PROF["standoff_funnel_r"])  # 1.90 mm (Dia 3.80 mm mouth)
SOCK_FUNNEL_H = float(_PROF["standoff_funnel_h"])  # 1.00 mm (45-deg lead-in)
SOCK_DEPTH = float(_PROF["standoff_sock_depth"])   # 6.00 mm

PIN_R = float(_PROF["standoff_pin_r"])             # 1.30 mm (Dia 2.60 mm)
PIN_COLLAR_R = float(_PROF["standoff_collar_r"])   # 1.34 mm (Dia 2.68 mm <= 2.68 mm M2.5 guardrail)
PIN_COLLAR_H = float(_PROF["standoff_collar_h"])   # 0.04 mm
PIN_TIP_R = float(_PROF["standoff_pin_tip_r"])     # 0.80 mm (Dia 1.60 mm)
PIN_CONE_H = float(_PROF["standoff_pin_cone_h"])   # 1.20 mm
PIN_ENGAGE = float(_PROF["standoff_pin_engage"])   # 4.20 mm inside socket
PLUG_CAP_R = 2.80               # Dia 5.60 mm cap
PLUG_CAP_H = 2.00               # Cap top at Z = 32.30
LID_BOSS_R = 2.80               # Dia 5.60 mm flat clamping boss
LID_BOSS_CLEARANCE = 0.30       # Boss bottom at Z = 32.60

# Option A Segmented Thickened Rabbet Seam Lip
RABBET_CORBEL_Z0 = 8.20         # 1.60 mm tall 45-deg inward corbel to 4.00 mm local wall
RABBET_LIP_TH = 1.95            # Print-verified Base inner lip thickness
RABBET_LIP_H = 2.50             # Base lip Z: 9.80..12.30
RABBET_LIP_CHAMFER = 0.80       # 0.80 mm x 45-deg top mating chamfer
RABBET_RADIAL_CLR = 0.15        # Print-verified linear radial clearance
RABBET_AXIAL_CLR = 0.40         # Lid skirt pocket Z: 9.80..12.70
RABBET_SKIRT_TH = 1.90          # Outer Lid skirt thickness (2.40 - 0.50 step)
RABBET_LONG_CLR = 0.30          # Longitudinal end clearance inside Lid rabbet cuts

# Captive PSW Tactile Plunger (X- rear wall)
PSW_Y = 18.75
PSW_Z = 11.35
PSW_BORE_R = 2.25               # Dia 4.50 mm
PSW_SHAFT_R = 1.95              # Dia 3.90 mm (0.60 mm diametral slip-fit)
PSW_FLANGE_R = 2.95             # Dia 5.90 mm captive flange
PSW_FLANGE_H = 1.40
PSW_TOTAL_H = 5.60              # Flange X: -1.80..-0.40; shaft exits to X = -6.00 (1.5 mm proud)

# Stowed CR2032 Wired RTC Battery + Ceiling C-Clip Cradle (above Patriot P310 NVMe SSD)
RTC_CX = 74.50
RTC_CY = 36.00
RTC_R = 10.50                   # Dia 21.00 mm wrapped coin cell
RTC_H = 4.80
RTC_Z_BOT = 39.20               # 2.70 mm above SSD top (36.50), 0.30 mm below roof (44.30)
RTC_CLIP_R_IN = 10.80           # +0.30 mm radial clearance around Dia 21.0 mm cell
RTC_CLIP_R_OUT = 12.80          # 2.00 mm radial clip wall
RTC_CLIP_Z_BOT = 38.50          # Strictly below battery Z_bot (39.20) for zero collision

# Sliding Dovetails (+Y flush pinned keys; -Y vertical quick-release dock unpinned)
DT_WING_W = 22.00
DT_DX = 5.00
DT_W_IN = 8.00
DT_W_OUT = 12.00
DT_TOL_K = float(_PROF["dovetail_tol_k"])          # 0.20 mm -> exact 11.60 mm outer key width
DT_TOL_Y = float(_PROF["dovetail_tol_y"])          # 0.30 mm
DT_CHAMFER = float(_PROF["dovetail_chamfer"])      # 0.80 mm
DT_BASE_STOP_Z = FLOOR_TH       # 2.40 mm Y+ bottom stop shelf
DT_KEY_YP_H = Z_LID_OUT - DT_BASE_STOP_Z           # 44.30 mm flush key (no pull tab)
DT_YPLUS_XS = [20.00, 68.00]
DT_YMINUS_X = 68.00
DT_PIN_Z_BASE = 7.40                               # Local Z = 5.00; boss stays <= PARTING_Z (9.80)
DT_PIN_Z_LID = 38.50                               # Local Z = 36.10; clear of roof (44.30) & vents

# 1-Piece BenQ PD2720U VESA 100x100 Quick-Release Dock (+Z = Monitor UP)
VESA_CRADLE_TH = 8.00           # Rigid bottom support cradle & reach spine (Z = -8.00..0.00)
VESA_PLATE_X = -23.50           # Ergotron steel plate face (15.0 mm step-out before X = -8.50)
VESA_SCREW_Y = -28.00           # Right-side Ergotron M4 socket-head screw centerline
VESA_PITCH_Z = 100.00           # VESA 100x100 vertical spacing
VESA_BOT_Z = -2.00              # Lower M4 screw centerline (bracket bottom Z = -8.00)
VESA_TOP_Z = VESA_BOT_Z + VESA_PITCH_Z  # 98.00 (bracket top Z = 105.00)
VESA_SLOT_W = 4.30              # Print-verified 0.15 mm per flank over M4 (Dia 4.00 mm)
VESA_SLOT_DEPTH = 6.00          # Vertical drop onto thumbscrews
VESA_TH = 3.00                  # Bracket structural wall thickness
VESA_DOCK_TOP_Z = Z_LID_IN - 0.50  # 43.80 (0.50 mm headroom under Lid 44.30..46.70 stop cap)

# TPU Foot Positions (strictly inside 2.40 mm floor, clear of pedestals and floor vents)
FOOT_POSITIONS = [
    (16.00, 12.00),
    (76.00, 12.00),
    (16.00, 44.00),
    (76.00, 44.00),
]

# Design assertions so tolerances cannot silently regress
assert SOCK_BORE_R - PIN_R >= 0.10 - 1e-6, "Diametral clearance must be >= 0.20 mm"
assert PIN_COLLAR_R <= 1.34 + 1e-6, "M2.5 pass-through collar must stay <= Dia 2.68 mm"
assert SOCK_DEPTH - PIN_ENGAGE >= 1.80 - 1e-6, "Axial socket headroom must be >= 1.80 mm"
assert SOCK_DEPTH <= STANDOFF_H + 1e-6, "Base socket must not pierce Base floor"
assert abs((WALL_TH + 1.60) - (RABBET_SKIRT_TH + RABBET_RADIAL_CLR + RABBET_LIP_TH)) < 1e-6


def make_box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> Part.Shape:
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, FreeCAD.Vector(x0, y0, z0))


def make_pcb_with_holes(length: float, width: float, th: float, z0: float) -> Part.Shape:
    """Build a rectangular PCB solid with 4x Dia 2.75 mm M2.5 mounting holes."""
    pcb = make_box(0.0, length, 0.0, width, z0, z0 + th)
    z_axis = FreeCAD.Vector(0, 0, 1)
    for mx, my in MOUNT_HOLES:
        if mx < length - 1.5 and my < width - 1.5:
            hole = Part.makeCylinder(PCB_HOLE_R, th + 0.4, FreeCAD.Vector(mx, my, z0 - 0.2), z_axis)
            pcb = pcb.cut(hole)
    return pcb


def build_hardware_mockups() -> dict[str, Part.Shape]:
    """Create bounding solids for RPi 5, 52Pi P33 (EP-0241), cooler, SSD, and wired CR2032 RTC."""
    z_axis = FreeCAD.Vector(0, 0, 1)

    # 1. Raspberry Pi 5 PCB + Ports + Official Active Cooler
    pi5_pcb = make_pcb_with_holes(PI5_PCB_L, PI5_PCB_W, PI5_PCB_TH, Z_PI5_BOT)
    pi5_parts = [
        pi5_pcb,
        # Front (+X) RJ45, USB 3.0, USB 2.0 (overhang to X = 88.0)
        make_box(67.00, 88.00, 2.20, 18.20, Z_PI5_TOP, Z_PI5_TOP + 13.60),
        make_box(71.00, 88.00, 21.85, 36.35, Z_PI5_TOP, Z_PI5_TOP + 15.80),
        make_box(71.00, 88.00, 39.75, 54.25, Z_PI5_TOP, Z_PI5_TOP + 15.80),
        # Side (-Y) USB-C, Micro-HDMI0, Micro-HDMI1
        make_box(6.70, 15.70, -1.25, 7.50, Z_PI5_TOP, Z_PI5_TOP + 3.30),
        make_box(22.55, 29.05, -1.43, 6.50, Z_PI5_TOP, Z_PI5_TOP + 3.20),
        make_box(35.95, 42.45, -1.43, 6.50, Z_PI5_TOP, Z_PI5_TOP + 3.20),
        # Rear (-X) MicroSD (underside), PSW tactile switch, STAT LED
        make_box(-2.50, 13.00, 22.00, 34.00, Z_PI5_BOT - 2.00, Z_PI5_BOT),
        make_box(0.00, 3.50, 17.15, 20.35, Z_PI5_TOP, Z_PI5_TOP + 3.10),
        make_box(0.00, 2.00, 12.90, 15.90, Z_PI5_TOP, Z_PI5_TOP + 1.70),
        # Official Active Cooler + diagonal underside push-pins
        make_box(14.00, 66.00, 8.00, 48.00, Z_PI5_TOP, Z_PI5_TOP + 13.50),
        Part.makeCylinder(2.20, 2.80, FreeCAD.Vector(10.0, 10.6, Z_PI5_BOT - 2.80), z_axis),
        Part.makeCylinder(2.20, 2.80, FreeCAD.Vector(67.0, 45.4, Z_PI5_BOT - 2.80), z_axis),
    ]
    pi5_solid = pi5_parts[0]
    for p in pi5_parts[1:]:
        pi5_solid = pi5_solid.fuse(p)

    # 2. 52Pi P33 (EP-0241) M.2 NVMe M-Key 2280 + PoE+ HAT
    p33_pcb = make_pcb_with_holes(P33_PCB_L, P33_PCB_W, P33_PCB_TH, Z_P33_BOT)
    p33_parts = [
        p33_pcb,
        make_box(0.00, 84.00, 26.00, 48.00, Z_P33_TOP, Z_P33_TOP + 6.20),    # Patriot P310 NVMe SSD
        make_box(28.00, 48.00, 8.00, 24.50, Z_P33_TOP, Z_P33_TOP + 10.20),   # TNK PoE transformer
        make_box(7.10, 57.90, 50.00, 55.00, Z_PI5_TOP, Z_P33_BOT),           # 40-pin GPIO riser
        make_box(7.10, 57.90, 50.00, 55.00, Z_P33_TOP, Z_P33_TOP + 9.20),    # Top pass-through pins
        make_box(65.50, 70.50, 7.00, 12.50, Z_PI5_TOP, Z_P33_BOT),           # 4-pin PoE riser
        make_box(65.50, 70.50, 7.00, 12.50, Z_P33_TOP, Z_P33_TOP + 9.00),    # Top aux header
    ]
    p33_solid = p33_parts[0]
    for p in p33_parts[1:]:
        p33_solid = p33_solid.fuse(p)

    # 3. Stowed Wired CR2032 RTC Battery inside ceiling-molded C-clip over NVMe SSD
    rtc_battery = Part.makeCylinder(
        RTC_R, RTC_H, FreeCAD.Vector(RTC_CX, RTC_CY, RTC_Z_BOT), z_axis
    )

    return {
        "Board_RPi5": pi5_solid,
        "HAT_52Pi_P33": p33_solid,
        "Board_RTC_Battery_Stowed": rtc_battery,
    }


def _make_rabbet_lip_segment(
    wall: str,
    span_0: float,
    span_1: float,
    lip_th: float = RABBET_LIP_TH,
    lip_h: float = RABBET_LIP_H,
    chamfer: float = RABBET_LIP_CHAMFER,
) -> Part.Shape:
    """Build a 45-deg corbeled Base inner rabbet lip segment with top outer mating chamfer."""
    z_c0 = RABBET_CORBEL_Z0
    z_p = PARTING_Z
    z_top = z_p + lip_h
    corbel_in = 1.60  # Matches 2.40 + 1.60 = 4.00 mm local wall thickness

    if wall == "Y+":
        # Outer wall at Y_OUT_MAX = 61.00, inner at Y_IN_MAX = 58.60, inward is -Y
        y_wall_in = Y_IN_MAX
        y_corbel = y_wall_in - corbel_in  # 57.00
        y_lip_out = y_corbel + lip_th     # 58.80
        pts = [
            FreeCAD.Vector(0.0, y_wall_in + 0.15, z_c0),
            FreeCAD.Vector(0.0, y_corbel, z_p),
            FreeCAD.Vector(0.0, y_corbel, z_top),
            FreeCAD.Vector(0.0, y_lip_out - chamfer, z_top),
            FreeCAD.Vector(0.0, y_lip_out, z_top - chamfer),
            FreeCAD.Vector(0.0, y_lip_out, z_p),
            FreeCAD.Vector(0.0, y_wall_in + 0.15, z_p),
        ]
        pts.append(pts[0])
        prof = Part.Face(Part.makePolygon(pts))
        prof.translate(FreeCAD.Vector(span_0, 0.0, 0.0))
        return prof.extrude(FreeCAD.Vector(span_1 - span_0, 0.0, 0.0))

    if wall == "Y-":
        # Outer wall at Y_OUT_MIN = -4.50, inner at Y_IN_MIN = -2.10, inward is +Y
        y_wall_in = Y_IN_MIN
        y_corbel = y_wall_in + corbel_in  # -0.50
        y_lip_out = y_corbel - lip_th     # -2.30
        pts = [
            FreeCAD.Vector(0.0, y_wall_in - 0.15, z_c0),
            FreeCAD.Vector(0.0, y_corbel, z_p),
            FreeCAD.Vector(0.0, y_corbel, z_top),
            FreeCAD.Vector(0.0, y_lip_out + chamfer, z_top),
            FreeCAD.Vector(0.0, y_lip_out, z_top - chamfer),
            FreeCAD.Vector(0.0, y_lip_out, z_p),
            FreeCAD.Vector(0.0, y_wall_in - 0.15, z_p),
        ]
        pts.append(pts[0])
        prof = Part.Face(Part.makePolygon(pts))
        prof.translate(FreeCAD.Vector(span_0, 0.0, 0.0))
        return prof.extrude(FreeCAD.Vector(span_1 - span_0, 0.0, 0.0))

    if wall == "X-":
        # Outer wall at X_OUT_MIN = -4.50, inner at X_IN_MIN = -2.10, inward is +X
        x_wall_in = X_IN_MIN
        x_corbel = x_wall_in + corbel_in  # -0.50
        x_lip_out = x_corbel - lip_th     # -2.30
        pts = [
            FreeCAD.Vector(x_wall_in - 0.15, 0.0, z_c0),
            FreeCAD.Vector(x_corbel, 0.0, z_p),
            FreeCAD.Vector(x_corbel, 0.0, z_top),
            FreeCAD.Vector(x_lip_out + chamfer, 0.0, z_top),
            FreeCAD.Vector(x_lip_out, 0.0, z_top - chamfer),
            FreeCAD.Vector(x_lip_out, 0.0, z_p),
            FreeCAD.Vector(x_wall_in - 0.15, 0.0, z_p),
        ]
        pts.append(pts[0])
        prof = Part.Face(Part.makePolygon(pts))
        prof.translate(FreeCAD.Vector(0.0, span_0, 0.0))
        return prof.extrude(FreeCAD.Vector(0.0, span_1 - span_0, 0.0))

    raise ValueError(f"Unsupported rabbet wall: {wall}")


def _build_rtc_ceiling_cradle() -> Part.Shape:
    """Build a ceiling-molded 250-deg C-clip cradle with printable 45-deg retention lip."""
    z_top = Z_LID_IN + 0.15
    z_bot = RTC_CLIP_Z_BOT
    z_bead_mid = z_bot + 0.25
    z_bead_top = z_bot + 0.50

    # Revolve a 250-deg C-profile (-125 deg to +125 deg around Z; open 110 deg toward -X for wires)
    # Profile lies in local X-Z plane with inner 45-deg retention ridge strictly below RTC_Z_BOT (39.20)
    r_in = RTC_CLIP_R_IN
    r_out = RTC_CLIP_R_OUT
    r_bead = r_in - 0.25  # 10.55 mm (> 10.50 mm battery radius)
    pts = [
        FreeCAD.Vector(r_in, 0.0, z_top),
        FreeCAD.Vector(r_out, 0.0, z_top),
        FreeCAD.Vector(r_out, 0.0, z_bot),
        FreeCAD.Vector(r_in, 0.0, z_bot),
        FreeCAD.Vector(r_bead, 0.0, z_bead_mid),
        FreeCAD.Vector(r_in, 0.0, z_bead_top),
        FreeCAD.Vector(r_in, 0.0, z_top),
    ]
    face = Part.Face(Part.makePolygon(pts))
    c_ring = face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 250.0)
    c_ring.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), -125.0)
    c_ring.translate(FreeCAD.Vector(RTC_CX, RTC_CY, 0.0))
    return c_ring


def build_base() -> tuple[Part.Shape, Part.Shape]:
    """Build Enclosure_Base (0.00..9.80) with female pedestals, Option A rabbet lips, and wings."""
    outer = make_rounded_rect_prism(
        X_OUT_MIN, X_OUT_MAX, Y_OUT_MIN, Y_OUT_MAX, Z_FLOOR_BOT, PARTING_Z, CORNER_FILLET_R
    )
    cavity = make_box(X_IN_MIN, X_IN_MAX, Y_IN_MIN, Y_IN_MAX, Z_FLOOR_TOP, PARTING_Z + 1.0)
    base = outer.cut(cavity)

    # 4x Female Pedestals + upward blind sockets (Dia 3.00 mm bore, Dia 4.00 mm funnel)
    ped_solids = []
    sock_cutters = []
    for mx, my in MOUNT_HOLES:
        ped, pocket = make_female_pedestal(
            mx,
            my,
            Z_FLOOR_TOP,
            STANDOFF_H,
            ped_r=PED_R,
            base_collar_r=PED_COLLAR_R,
            base_collar_h=PED_COLLAR_H,
            bore_r=SOCK_BORE_R,
            funnel_r=SOCK_FUNNEL_R,
            funnel_h=SOCK_FUNNEL_H,
            sock_depth=SOCK_DEPTH,
        )
        ped_solids.append(ped)
        sock_cutters.append(pocket)
    for ped in ped_solids:
        base = base.fuse(ped)
    for pocket in sock_cutters:
        base = base.cut(pocket)

    # Option A Segmented Thickened Rabbet Seam Lips on Y+, Y-, X-
    for wall, s0, s1 in [
        ("Y+", 2.00, 86.00),
        ("Y-", 48.00, 86.00),
        ("X-", 2.00, 10.00),
        ("X-", 37.00, 56.50),
    ]:
        base = base.fuse(_make_rabbet_lip_segment(wall, s0, s1))

    # Side (-Y) open-seam merged Micro-HDMI 0+1 bay + USB-C lower notch + overmold relief
    y_s0, y_s1 = Y_OUT_MIN - 0.6, Y_IN_MIN + 0.15
    base = base.cut(make_box(19.50, 45.50, y_s0, y_s1, 7.10, PARTING_Z + 0.5))
    base = base.cut(make_box(5.95, 16.45, y_s0, y_s1, 8.20, PARTING_Z + 0.5))
    base = base.cut(make_box(4.20, 18.20, y_s0, Y_OUT_MIN + 1.20, 7.00, PARTING_Z + 0.5))

    # Rear (-X) MicroSD open-top slot + PSW captive plunger lower arch cradle
    x_r0, x_r1 = X_OUT_MIN - 0.6, X_IN_MIN + 0.15
    base = base.cut(make_box(x_r0, x_r1, 21.50, 34.50, 5.40, PARTING_Z + 0.5))
    psw_bore = Part.makeCylinder(
        PSW_BORE_R, WALL_TH + 1.2, FreeCAD.Vector(X_OUT_MIN - 0.6, PSW_Y, PSW_Z), FreeCAD.Vector(1, 0, 0)
    )
    base = base.cut(psw_bore)

    # Bottom floor rectilinear ventilation slots (7x 3.0 mm @ 5.5 mm pitch)
    for ix in range(7):
        vx = 27.00 + ix * 5.50
        base = base.cut(make_box(vx, vx + 3.00, 14.00, 42.00, -0.5, Z_FLOOR_TOP + 0.5))

    # Snap-in TPU foot pockets strictly < FLOOR_TH
    tpu_foot = None
    for fx, fy in FOOT_POSITIONS:
        foot_cutter, tpu_foot = make_tpu_foot_and_cutter(
            fx, fy, Z_FLOOR_BOT, floor_th=FLOOR_TH, peg_hole_depth=2.00
        )
        base = base.cut(foot_cutter)

    # Y+ Dovetail wings (2.40 mm bottom stop shelf, wing bottom flush at Z = 0.00) + Flush Pin Sockets
    for xc in DT_YPLUS_XS:
        base = base.fuse(
            make_dovetail_wing(xc, Y_OUT_MAX, side=1, z_wing_min=0.0, z_slot_min=DT_BASE_STOP_Z, z_top=PARTING_Z)
        )
        boss, pc = make_dovetail_pin_socket(
            xc,
            Y_OUT_MAX,
            DT_PIN_Z_BASE,
            side=1,
            axis="y",
            wall_th=WALL_TH,
            bore_depth=3.90,
            rear_backing=0.80,
            boss_w=8.00,
            boss_h=4.80,
            corbel_dir="down",
            z_floor_clamp=Z_FLOOR_TOP,
            z_roof_clamp=PARTING_Z,
            material_profile=MATERIAL_PROFILE,
        )
        if boss is not None:
            base = base.fuse(boss)
        base = base.cut(pc)

    # Y- Quick-release dovetail wing (open bottom at Z = 0.00 for vertical drop onto VESA rail)
    base = base.fuse(
        make_dovetail_wing(DT_YMINUS_X, Y_OUT_MIN, side=-1, z_wing_min=0.0, z_slot_min=-0.50, z_top=PARTING_Z)
    )

    return base, tpu_foot


def build_mid_not_used():
    return None


def build_lid() -> Part.Shape:
    """Build Enclosure_Lid (9.80..46.70) with rabbet pockets, clamping bosses, C-clip, vents, and wings."""
    outer = make_rounded_rect_prism(
        X_OUT_MIN, X_OUT_MAX, Y_OUT_MIN, Y_OUT_MAX, PARTING_Z, Z_LID_OUT, CORNER_FILLET_R
    )
    cavity = make_box(X_IN_MIN, X_IN_MAX, Y_IN_MIN, Y_IN_MAX, PARTING_Z - 1.0, Z_LID_IN)
    lid = outer.cut(cavity)

    # 4x Flat Clamping Bosses (Dia 5.60 mm, stops at Z = 32.60 -> 0.30 mm above Locking Plug caps)
    z_boss_bot = Z_P33_TOP + PLUG_CAP_H + LID_BOSS_CLEARANCE  # 32.60
    z_axis = FreeCAD.Vector(0, 0, 1)
    for mx, my in MOUNT_HOLES:
        boss = Part.makeCylinder(
            LID_BOSS_R,
            (Z_LID_IN + 0.15) - z_boss_bot,
            FreeCAD.Vector(mx, my, z_boss_bot),
            z_axis,
        )
        lid = lid.fuse(boss)

    # Ceiling-molded C-clip cradle for stowed wired CR2032 RTC battery
    lid = lid.fuse(_build_rtc_ceiling_cradle())

    # Option A Lid outer rabbet skirt cuts (0.50 mm step, Z: 9.80..12.70, +-0.30 mm end clearance)
    z_rab_bot = PARTING_Z - 0.50
    z_rab_top = PARTING_Z + RABBET_LIP_H + RABBET_AXIAL_CLR  # 12.70
    step_d = WALL_TH - RABBET_SKIRT_TH  # 0.50 mm
    lid = lid.cut(make_box(2.00 - RABBET_LONG_CLR, 86.00 + RABBET_LONG_CLR, Y_IN_MAX - 0.15, Y_IN_MAX + step_d, z_rab_bot, z_rab_top))
    lid = lid.cut(make_box(48.00 - RABBET_LONG_CLR, 86.00 + RABBET_LONG_CLR, Y_IN_MIN - step_d, Y_IN_MIN + 0.15, z_rab_bot, z_rab_top))
    lid = lid.cut(make_box(X_IN_MIN - step_d, X_IN_MIN + 0.15, 2.00 - RABBET_LONG_CLR, 10.00 + RABBET_LONG_CLR, z_rab_bot, z_rab_top))
    lid = lid.cut(make_box(X_IN_MIN - step_d, X_IN_MIN + 0.15, 37.00 - RABBET_LONG_CLR, 56.50 + RABBET_LONG_CLR, z_rab_bot, z_rab_top))

    # Front (+X) single merged stepped port bay (RJ45 PoE + USB 3.0 + USB 2.0)
    x_f0, x_f1 = X_IN_MAX - 0.15, X_OUT_MAX + 0.6
    lid = lid.cut(make_box(x_f0, x_f1, 1.20, 19.20, PARTING_Z - 0.5, Z_PI5_TOP + 14.80))   # RJ45
    lid = lid.cut(make_box(x_f0, x_f1, 19.00, 55.10, PARTING_Z - 0.5, Z_PI5_TOP + 17.00))  # USB3 + USB2

    # Front (+X) upper cooling slots (6x 3.0 mm @ 5.5 mm pitch)
    for iy in range(6):
        vy = 13.00 + iy * 5.50
        lid = lid.cut(make_box(x_f0, x_f1, vy, vy + 3.00, 33.00, 41.00))

    # Side (-Y) Micro-HDMI 0+1 bay, USB-C recovery + relief, P33 LED window
    y_s0, y_s1 = Y_OUT_MIN - 0.6, Y_IN_MIN + 0.15
    lid = lid.cut(make_box(19.50, 45.50, y_s0, y_s1, PARTING_Z - 0.5, 15.70))
    lid = lid.cut(make_box(5.95, 16.45, y_s0, y_s1, PARTING_Z - 0.5, 14.80))
    lid = lid.cut(make_box(4.20, 18.20, y_s0, Y_OUT_MIN + 1.20, PARTING_Z - 0.5, 16.00))
    lid = lid.cut(make_box(4.00, 20.00, y_s0, y_s1, Z_P33_TOP, Z_P33_TOP + 3.80))

    # Rear (-X) STAT LED window + Captive PSW tactile plunger bore + upper chimney vents
    x_r0, x_r1 = X_OUT_MIN - 0.6, X_IN_MIN + 0.15
    lid = lid.cut(make_box(x_r0, x_r1, 12.90, 15.90, PARTING_Z - 0.5, 12.40))
    psw_bore = Part.makeCylinder(
        PSW_BORE_R, WALL_TH + 1.2, FreeCAD.Vector(X_OUT_MIN - 0.6, PSW_Y, PSW_Z), FreeCAD.Vector(1, 0, 0)
    )
    lid = lid.cut(psw_bore)
    for iy in range(7):
        vy = 10.50 + iy * 5.50
        lid = lid.cut(make_box(x_r0, x_r1, vy, vy + 3.00, 17.00, 26.50))
        lid = lid.cut(make_box(x_r0, x_r1, vy, vy + 3.00, 32.50, 41.00))

    # Side (+Y) chimney vents between dovetail wings (X = 36.5..50.5, >= 5 mm clear of wings)
    y_p0, y_p1 = Y_IN_MAX - 0.15, Y_OUT_MAX + 0.6
    for ix in range(3):
        vx = 36.50 + ix * 5.50
        lid = lid.cut(make_box(vx, vx + 3.00, y_p0, y_p1, 18.00, 39.00))

    # Top roof rectilinear ventilation slots (8x over PoE/SSD + 3x front-side clear of C-clip)
    for ix in range(8):
        vx = 14.00 + ix * 5.50
        lid = lid.cut(make_box(vx, vx + 3.00, 12.00, 44.00, Z_LID_IN - 0.5, Z_LID_OUT + 0.5))
    for ix in range(3):
        vx = 66.00 + ix * 5.50
        lid = lid.cut(make_box(vx, vx + 3.00, 11.00, 20.00, Z_LID_IN - 0.5, Z_LID_OUT + 0.5))

    # Y+ Dovetail wings extending flush to Z_LID_OUT + Flush Pin Sockets
    for xc in DT_YPLUS_XS:
        lid = lid.fuse(
            make_dovetail_wing(
                xc, Y_OUT_MAX, side=1, z_wing_min=PARTING_Z, z_slot_min=PARTING_Z - 0.5, z_top=Z_LID_OUT
            )
        )
        boss, pc = make_dovetail_pin_socket(
            xc,
            Y_OUT_MAX,
            DT_PIN_Z_LID,
            side=1,
            axis="y",
            wall_th=WALL_TH,
            boss_w=8.00,
            boss_h=5.60,
            corbel_dir="up",
            z_roof_clamp=Z_LID_IN,
            material_profile=MATERIAL_PROFILE,
        )
        if boss is not None:
            lid = lid.fuse(boss)
        lid = lid.cut(pc)

    # Y- Quick-release dovetail wing (open 9.80..44.30, capped by solid 2.40 mm top stop at 44.30..46.70)
    ym_wing = make_dovetail_wing(
        DT_YMINUS_X, Y_OUT_MIN, side=-1, z_wing_min=PARTING_Z, z_slot_min=PARTING_Z - 0.5, z_top=Z_LID_IN
    )
    ym_top_cap = make_box(
        DT_YMINUS_X - DT_WING_W / 2.0,
        DT_YMINUS_X + DT_WING_W / 2.0,
        Y_OUT_MIN - DT_DX,
        Y_OUT_MIN + 0.20,
        Z_LID_IN,
        Z_LID_OUT,
    )
    lid = lid.fuse(ym_wing).fuse(ym_top_cap)

    return lid


def _make_dovetail_male_prism(
    height: float,
    w_inner: float = DT_W_IN,
    w_outer: float = DT_W_OUT,
    dx_wing: float = DT_DX,
    tol_k: float = DT_TOL_K,
    tol_y: float = DT_TOL_Y,
    top_chamfer: float = DT_CHAMFER,
) -> Part.Shape:
    """Build a vertical male dovetail rail section centered at X=0 in local Y=[0..dx_wing-tol_y]."""
    half_in = (w_inner - 2.0 * tol_k) / 2.0   # 3.60 mm
    half_out = (w_outer - 2.0 * tol_k) / 2.0  # 5.60 mm
    y_outer_face = dx_wing - tol_y            # 4.70 mm (inside wing root)
    y_neck_face = tol_y                       # 0.30 mm (inside wing mouth)

    pts = [
        FreeCAD.Vector(-half_in, -0.40, 0.0),
        FreeCAD.Vector(-half_in, y_neck_face, 0.0),
        FreeCAD.Vector(-half_out, y_outer_face, 0.0),
        FreeCAD.Vector(half_out, y_outer_face, 0.0),
        FreeCAD.Vector(half_in, y_neck_face, 0.0),
        FreeCAD.Vector(half_in, -0.40, 0.0),
    ]
    pts.append(pts[0])
    rail = Part.Face(Part.makePolygon(pts)).extrude(FreeCAD.Vector(0.0, 0.0, height))

    if top_chamfer > 0:
        top_edges = [
            e for e in rail.Edges
            if abs(e.BoundBox.ZMin - height) < 0.01 and abs(e.BoundBox.ZMax - height) < 0.01
            and e.BoundBox.YMax > 0.0
        ]
        if top_edges:
            rail = rail.makeChamfer(top_chamfer, top_edges)
    return rail


def build_vesa_dock_docked() -> Part.Shape:
    """Build 1-piece support-free BenQ PD2720U VESA 100x100 dock with twin-rail bottom cradle."""
    x_plate_out = VESA_PLATE_X                  # -23.50 (faces Ergotron steel plate)
    x_plate_in = VESA_PLATE_X + VESA_TH         # -20.50
    x_step_in = x_plate_out + 15.00             # -8.50 (clears tapered 8..14 mm BenQ VESA recess)
    x_step_back = x_step_in - VESA_TH           # -11.50

    y_ear_min = VESA_SCREW_Y - 11.00            # -39.00
    y_ear_max = VESA_SCREW_Y + 9.00             # -19.00
    y_step_wall_min = y_ear_max - VESA_TH       # -22.00
    y_spine_out = Y_OUT_MIN - DT_DX - 0.30      # -9.80 (0.30 mm clear of Y- wing outer face)
    y_spine_back = y_spine_out - 6.00           # -15.80 (6.0 mm wide rigid bottom spine)

    z_cradle_bot = -VESA_CRADLE_TH              # -8.00 (flat build-plate face)
    z_cradle_top = 0.00                         # Seats directly beneath Enclosure_Base floor
    z_flange_top = VESA_TOP_Z + 7.00            # 105.00
    z_rail_top = VESA_DOCK_TOP_Z                # 43.80 (0.50 mm below Lid 44.30..46.70 stop cap)

    # 1. Continuous Vertical VESA Flange (Z = -8.00..105.00) + 15.0 mm Step-Out Spine
    flange = make_box(x_plate_out, x_plate_in, y_ear_min, y_ear_max, z_cradle_bot, z_flange_top)
    vert_spine = make_box(x_plate_out, x_step_in, y_step_wall_min, y_ear_max, z_cradle_bot, z_flange_top)

    # Lower M4 U-slot (open at Z = -8.00, seats at VESA_BOT_Z = -2.00)
    bot_slot_rect = make_box(
        x_plate_out - 0.5, x_plate_in + 0.5,
        VESA_SCREW_Y - VESA_SLOT_W / 2.0, VESA_SCREW_Y + VESA_SLOT_W / 2.0,
        z_cradle_bot - 0.5, VESA_BOT_Z,
    )
    bot_slot_arc = Part.makeCylinder(
        VESA_SLOT_W / 2.0, VESA_TH + 1.0,
        FreeCAD.Vector(x_plate_out - 0.5, VESA_SCREW_Y, VESA_BOT_Z), FreeCAD.Vector(1, 0, 0)
    )

    # Upper M4 teardrop keyhole U-slot (Dia 10.5 mm bore at Z = 90.0 -> 45-deg taper -> 4.30 mm U-slot at Z = 98.0)
    kh_r = 5.25
    kh_z = VESA_TOP_Z - 8.00                    # 90.00 (exact 8.00 mm drop matching lower slot)
    taper_h = kh_r - (VESA_SLOT_W / 2.0)        # 3.10 mm @ 45 deg
    top_kh_bore = Part.makeCylinder(
        kh_r, VESA_TH + 1.0,
        FreeCAD.Vector(x_plate_out - 0.5, VESA_SCREW_Y, kh_z), FreeCAD.Vector(1, 0, 0)
    )
    taper_pts = [
        FreeCAD.Vector(0.0, VESA_SCREW_Y - kh_r, kh_z),
        FreeCAD.Vector(0.0, VESA_SCREW_Y + kh_r, kh_z),
        FreeCAD.Vector(0.0, VESA_SCREW_Y + VESA_SLOT_W / 2.0, kh_z + taper_h),
        FreeCAD.Vector(0.0, VESA_SCREW_Y - VESA_SLOT_W / 2.0, kh_z + taper_h),
    ]
    taper_pts.append(taper_pts[0])
    top_kh_taper = Part.Face(Part.makePolygon(taper_pts)).extrude(FreeCAD.Vector(VESA_TH + 1.0, 0.0, 0.0))
    top_kh_taper.translate(FreeCAD.Vector(x_plate_out - 0.5, 0.0, 0.0))
    top_slot_rect = make_box(
        x_plate_out - 0.5, x_plate_in + 0.5,
        VESA_SCREW_Y - VESA_SLOT_W / 2.0, VESA_SCREW_Y + VESA_SLOT_W / 2.0,
        kh_z + taper_h - 0.2, VESA_TOP_Z,
    )
    top_slot_arc = Part.makeCylinder(
        VESA_SLOT_W / 2.0, VESA_TH + 1.0,
        FreeCAD.Vector(x_plate_out - 0.5, VESA_SCREW_Y, VESA_TOP_Z), FreeCAD.Vector(1, 0, 0)
    )

    flange = (
        flange.cut(bot_slot_rect)
        .cut(bot_slot_arc)
        .cut(top_kh_bore)
        .cut(top_kh_taper)
        .cut(top_slot_rect)
        .cut(top_slot_arc)
    )

    # 2. Flat Bottom Bridge Arm, Reach Spine & Twin-Rail Cradle (Z = -8.00..0.00, clears all 7 floor vents!)
    right_arm = make_box(x_step_back, x_step_in, y_step_wall_min, y_spine_out + 0.1, z_cradle_bot, z_cradle_top)
    reach_spine = make_box(x_step_back, 80.00, y_spine_back, y_spine_out, z_cradle_bot, z_cradle_top)
    rear_cradle_rail = make_box(4.00, 23.00, -12.80, 56.00, z_cradle_bot, z_cradle_top)
    front_cradle_rail = make_box(65.00, 80.00, -12.80, 56.00, z_cradle_bot, z_cradle_top)
    wing_support_pad = make_box(57.00, 65.50, -12.80, 10.00, z_cradle_bot, z_cradle_top)

    # 3. Vertical Rail Backing Plate + Male Dovetail Rail (0-deg overhang rising off solid bottom cradle!)
    rail_back = make_box(
        DT_YMINUS_X - DT_WING_W / 2.0,
        DT_YMINUS_X + DT_WING_W / 2.0,
        -12.80,
        y_spine_out,
        z_cradle_bot,
        z_rail_top,
    )
    male_rail = _make_dovetail_male_prism(height=z_rail_top)
    male_rail.translate(FreeCAD.Vector(DT_YMINUS_X, Y_OUT_MIN - DT_DX, 0.0))

    dock = (
        flange.fuse(vert_spine)
        .fuse(right_arm)
        .fuse(reach_spine)
        .fuse(rear_cradle_rail)
        .fuse(front_cradle_rail)
        .fuse(wing_support_pad)
        .fuse(rail_back)
        .fuse(male_rail)
    )
    return dock


def build_combined_fit_test_coupon() -> Part.Shape:
    """Build combined Fit_Test_Coupon.stl:
    (a) 5-step Option A rabbet lip mini-pair (1.85/1.80/1.75/1.95/2.10 mm + 12 mm Lid gauge),
    (b) extended pin/socket calibration strip (Dia 2.80/3.00/3.20 bores + Dia 2.00..2.50 mm pins),
    (c) 15 mm tall Y- dovetail wing + male rail dock stub.
    """
    # --- (a1) Option A Stepped Rabbet Base Bar (5x 14.0 mm segments = 70.0 mm, X: 0..70) ---
    seg_w = 14.00
    lip_ths = (1.85, 1.80, 1.75, 1.95, 2.10)  # 0.25, 0.30, 0.35, 0.15, 0.00 mm nominal clr
    base_floor_h = 2.40
    bar_corbel_h = 1.60
    bar_z_part = base_floor_h + bar_corbel_h  # 4.00
    bar_lip_h = RABBET_LIP_H                  # 2.50 (total Z = 6.50)

    bar_parts = [make_box(0.0, len(lip_ths) * seg_w, -4.40, 0.40, 0.0, base_floor_h - 0.05)]
    for idx, lip_th in enumerate(lip_ths):
        x0 = idx * seg_w + (0.20 if idx > 0 else 0.0)
        x1 = (idx + 1) * seg_w - (0.20 if idx < len(lip_ths) - 1 else 0.0)
        pts = [
            FreeCAD.Vector(0.0, -4.50, 0.0),
            FreeCAD.Vector(0.0, 0.50, 0.0),
            FreeCAD.Vector(0.0, 0.50, base_floor_h),
            FreeCAD.Vector(0.0, -2.10, base_floor_h),
            FreeCAD.Vector(0.0, -0.50, bar_z_part),
            FreeCAD.Vector(0.0, -0.50, bar_z_part + bar_lip_h),
            FreeCAD.Vector(0.0, -0.50 - lip_th + RABBET_LIP_CHAMFER, bar_z_part + bar_lip_h),
            FreeCAD.Vector(0.0, -0.50 - lip_th, bar_z_part + bar_lip_h - RABBET_LIP_CHAMFER),
            FreeCAD.Vector(0.0, -0.50 - lip_th, bar_z_part),
            FreeCAD.Vector(0.0, -4.50, bar_z_part),
        ]
        pts.append(pts[0])
        seg = Part.Face(Part.makePolygon(pts)).extrude(FreeCAD.Vector(x1 - x0, 0.0, 0.0))
        seg.translate(FreeCAD.Vector(x0, 0.0, 0.0))
        bar_parts.append(seg)

    rabbet_bar = bar_parts[0]
    for p in bar_parts[1:]:
        rabbet_bar = rabbet_bar.fuse(p)
    # 1..5 identification notches along outer back face (Y = -4.50)
    for idx in range(len(lip_ths)):
        cx = (idx + 0.5) * seg_w
        for n in range(idx + 1):
            nx = cx + (n - idx * 0.5) * 1.8 - 0.45
            rabbet_bar = rabbet_bar.cut(make_box(nx, nx + 0.90, -4.8, -3.7, -0.1, 1.5))
    rabbet_bar.translate(FreeCAD.Vector(0.0, 35.00, 0.0))

    # --- (a2) Option A Inverted Roof-Down Lid Gauge (12.0 mm wide, sits flat at Z = 0.00) ---
    gauge_w = 12.00
    gauge_roof = 2.40
    gauge_cavity_h = 3.60
    gauge_skirt_h = RABBET_LIP_H + RABBET_AXIAL_CLR  # 2.90 mm
    g_pts = [
        FreeCAD.Vector(0.0, 0.0, 0.0),
        FreeCAD.Vector(0.0, 10.0, 0.0),
        FreeCAD.Vector(0.0, 10.0, gauge_roof),
        FreeCAD.Vector(0.0, WALL_TH, gauge_roof),
        FreeCAD.Vector(0.0, WALL_TH, gauge_roof + gauge_cavity_h),
        FreeCAD.Vector(0.0, RABBET_SKIRT_TH, gauge_roof + gauge_cavity_h),
        FreeCAD.Vector(0.0, RABBET_SKIRT_TH, gauge_roof + gauge_cavity_h + gauge_skirt_h),
        FreeCAD.Vector(0.0, 0.0, gauge_roof + gauge_cavity_h + gauge_skirt_h),
    ]
    g_pts.append(g_pts[0])
    gauge = Part.Face(Part.makePolygon(g_pts)).extrude(FreeCAD.Vector(gauge_w, 0.0, 0.0))
    gauge.translate(FreeCAD.Vector(74.00, 28.00, 0.0))

    # --- (b) Extended Pin/Socket Calibration Strip (Y: -13.2..16, X: 0..49.7) ---
    pin_sock = make_pin_socket_test_coupon(
        bore_radii=(1.40, 1.50, 1.60),
        pin_radii=(1.00, 1.05, 1.10, 1.15, 1.20, 1.25, 1.30),
        sock_depth=SOCK_DEPTH,
        pin_total_h=PI5_PCB_TH + PIN_ENGAGE,
    )
    pin_sock.translate(FreeCAD.Vector(0.0, 10.00, 0.0))

    # --- (c) 15 mm Tall Y- Dovetail Wing + Male Rail Dock Stub (X: 54..80, Y: 0..22) ---
    wing_block = make_box(0.0, DT_WING_W, -DT_DX, 3.00, 0.0, 15.00)
    wing_slot_pts = [
        FreeCAD.Vector(DT_WING_W / 2.0 - 6.20, 0.50, 2.40),
        FreeCAD.Vector(DT_WING_W / 2.0 - 3.80, -DT_DX - 0.50, 2.40),
        FreeCAD.Vector(DT_WING_W / 2.0 + 3.80, -DT_DX - 0.50, 2.40),
        FreeCAD.Vector(DT_WING_W / 2.0 + 6.20, 0.50, 2.40),
    ]
    wing_slot_pts.append(wing_slot_pts[0])
    wing_slot = Part.Face(Part.makePolygon(wing_slot_pts)).extrude(FreeCAD.Vector(0.0, 0.0, 13.50))
    wing_assembly = wing_block.cut(wing_slot)
    wing_assembly.translate(FreeCAD.Vector(54.00, 16.00, 0.0))

    rail_stub_back = make_box(-8.00, 8.00, -3.30, -0.30, 0.0, 15.00)
    rail_stub_male = _make_dovetail_male_prism(height=15.00, top_chamfer=0.80)
    rail_stub = rail_stub_back.fuse(rail_stub_male)
    rail_stub.translate(FreeCAD.Vector(65.00, 3.30, 0.0))

    combined = rabbet_bar.fuse(gauge).fuse(pin_sock).fuse(wing_assembly).fuse(rail_stub)
    return combined


def main() -> int:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)

    doc = FreeCAD.newDocument("RPi5_P33_MonitorMount_Enclosure")

    # 1. Hardware Mockups
    mockups = build_hardware_mockups()
    for name, shp in mockups.items():
        obj = doc.addObject("Part::Feature", name)
        obj.Shape = shp

    # 2. Enclosure Shells + TPU Foot
    base_shp, foot_shp = build_base()
    lid_shp = build_lid()

    obj_base = doc.addObject("Part::Feature", "Enclosure_Base")
    obj_base.Shape = base_shp
    obj_lid = doc.addObject("Part::Feature", "Enclosure_Lid")
    obj_lid.Shape = lid_shp

    # 3. 19.00 mm Stacking Male-Female Standoffs + Top Locking Plugs + Captive PSW Plunger
    standoff_19 = make_stacking_standoff(
        height=SPACER_H,
        lower_pcb_th=PI5_PCB_TH,
        pin_engage=PIN_ENGAGE,
        bore_r=SOCK_BORE_R,
        funnel_r=SOCK_FUNNEL_R,
        funnel_h=SOCK_FUNNEL_H,
        sock_depth=SOCK_DEPTH,
        pin_r=PIN_R,
        collar_r=PIN_COLLAR_R,
        collar_h=PIN_COLLAR_H,
        tip_r=PIN_TIP_R,
        cone_h=PIN_CONE_H,
        pcb_hole_r=PCB_HOLE_R,
        material_profile=MATERIAL_PROFILE,
    )
    plug_single = make_locking_plug(
        pcb_th=P33_PCB_TH,
        shaft_below_pcb=PIN_ENGAGE,
        shaft_r=PIN_R,
        tip_r=PIN_TIP_R,
        cone_h=PIN_CONE_H,
        cap_r=PLUG_CAP_R,
        cap_h=PLUG_CAP_H,
        collar_r=PIN_COLLAR_R,
        collar_h=PIN_COLLAR_H,
        pcb_hole_r=PCB_HOLE_R,
        material_profile=MATERIAL_PROFILE,
    )
    psw_plunger = make_button_plunger(
        shaft_r=PSW_SHAFT_R,
        flange_r=PSW_FLANGE_R,
        flange_h=PSW_FLANGE_H,
        total_h=PSW_TOTAL_H,
    )

    doc.addObject("Part::Feature", "Standoff_19mm_Single").Shape = standoff_19
    doc.addObject("Part::Feature", "Locking_Plug_Single").Shape = plug_single
    doc.addObject("Part::Feature", "PSW_Button_Plunger_Single").Shape = psw_plunger

    st_plate = make_plate_grid(standoff_19, cols=2, rows=2, pitch_x=12.0, pitch_y=12.0)
    plug_plate = make_plate_grid(plug_single, cols=2, rows=2, pitch_x=12.0, pitch_y=12.0)
    doc.addObject("Part::Feature", "Standoffs_19mm_Plate_4x").Shape = st_plate
    doc.addObject("Part::Feature", "Locking_Plugs_Plate_4x").Shape = plug_plate

    docked_st_names, docked_plug_names = [], []
    for idx, (mx, my) in enumerate(MOUNT_HOLES):
        sn = f"Standoff_T1_Docked_{idx}"
        doc.addObject("Part::Feature", sn).Shape = dock_stacking_standoff(standoff_19, mx, my, Z_P33_BOT)
        docked_st_names.append(sn)

        pn = f"Locking_Plug_Docked_{idx}"
        doc.addObject("Part::Feature", pn).Shape = dock_locking_plug(
            plug_single, mx, my, Z_P33_TOP, cap_h=PLUG_CAP_H
        )
        docked_plug_names.append(pn)

    plunger_docked = psw_plunger.copy()
    plunger_docked.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 1, 0), -90.0)
    plunger_docked.translate(FreeCAD.Vector(-0.40, PSW_Y, PSW_Z))
    doc.addObject("Part::Feature", "PSW_Button_Plunger_Docked").Shape = plunger_docked

    # 4. Dovetail Keys (2x flush pinned Y+ keys + 4x locking pins + 1x standalone Y- desk key)
    key_yp = make_dovetail_key_pinned(
        height=DT_KEY_YP_H,
        pin_zs=[DT_PIN_Z_BASE - DT_BASE_STOP_Z, DT_PIN_Z_LID - DT_BASE_STOP_Z],
        w_inner=DT_W_IN,
        w_outer=DT_W_OUT,
        dx_wing=DT_DX,
        material_profile=MATERIAL_PROFILE,
    )
    doc.addObject("Part::Feature", "Dovetail_Key_YPlus_Pinned").Shape = key_yp
    key_yp_plate = make_plate_grid(
        orient_dovetail_key_flat(key_yp), cols=2, rows=1, pitch_x=16.0, pitch_y=12.0
    )
    doc.addObject("Part::Feature", "Dovetail_Keys_YPlus_Plate_2x").Shape = key_yp_plate

    dovetail_pin = make_dovetail_locking_pin(material_profile=MATERIAL_PROFILE)
    doc.addObject("Part::Feature", "Dovetail_Locking_Pin").Shape = dovetail_pin
    dovetail_pin_plate = make_plate_grid(dovetail_pin, cols=2, rows=2, pitch_x=10.0, pitch_y=10.0)
    doc.addObject("Part::Feature", "Dovetail_Locking_Pins_Plate_4x").Shape = dovetail_pin_plate

    docked_key_names = []
    docked_pin_names = []
    pin_to_key_pairs = []
    for idx, xc in enumerate(DT_YPLUS_XS):
        kn = f"Dovetail_Key_Docked_YP{idx}"
        doc.addObject("Part::Feature", kn).Shape = dock_dovetail_key_single(
            key_yp, xc, Y_OUT_MAX, side=1, z_slot=DT_BASE_STOP_Z, axis="y"
        )
        docked_key_names.append(kn)
        for tag, zp in (("Base", DT_PIN_Z_BASE), ("Lid", DT_PIN_Z_LID)):
            pn = f"Dovetail_Locking_Pin_Docked_YP{idx}_{tag}"
            doc.addObject("Part::Feature", pn).Shape = dock_dovetail_locking_pin(
                dovetail_pin, xc, Y_OUT_MAX, zp, side=1, axis="y"
            )
            docked_pin_names.append(pn)
            pin_to_key_pairs.append((pn, kn, "Enclosure_Base" if tag == "Base" else "Enclosure_Lid"))

    # Standalone Y- desk key (44.00 mm tall, top lead-in chamfer, flush bottom for desk stand)
    key_ym_desk = _make_dovetail_male_prism(height=44.00, top_chamfer=DT_CHAMFER)
    key_ym_desk = key_ym_desk.cut(make_box(-5.00, 5.00, -1.00, 0.00, -0.50, 45.00))
    doc.addObject("Part::Feature", "Dovetail_Key_YMinus_Desk").Shape = key_ym_desk

    # 5. 1-Piece BenQ PD2720U VESA 100x100 Quick-Release Dock
    vesa_dock_docked = build_vesa_dock_docked()
    doc.addObject("Part::Feature", "VESA_BenQ_PD2720U_Dock_Docked").Shape = vesa_dock_docked

    vesa_dock_print = vesa_dock_docked.copy()
    vesa_dock_print.translate(FreeCAD.Vector(0.0, 0.0, VESA_CRADLE_TH))
    doc.addObject("Part::Feature", "VESA_BenQ_PD2720U_Dock_PrintOrientation").Shape = vesa_dock_print

    # 6. Snap-In Feet (95A TPU + Rigid PLA/PETG/ABS) + Pre-Print Combined Fit-Test Coupon
    doc.addObject("Part::Feature", "TPU_Foot_Single").Shape = foot_shp
    foot_plate = make_plate_grid(foot_shp, cols=2, rows=2, pitch_x=14.0, pitch_y=14.0)
    doc.addObject("Part::Feature", "TPU_Feet_Plate_4x").Shape = foot_plate

    _, rigid_foot_shp = make_tpu_foot_and_cutter(0.0, 0.0, 0.0, floor_th=FLOOR_TH, rigid=True)
    doc.addObject("Part::Feature", "Rigid_Foot_Single").Shape = rigid_foot_shp
    rigid_foot_plate = make_plate_grid(rigid_foot_shp, cols=2, rows=2, pitch_x=14.0, pitch_y=14.0)
    doc.addObject("Part::Feature", "Rigid_Feet_Plate_4x").Shape = rigid_foot_plate

    fit_coupon = build_combined_fit_test_coupon()
    doc.addObject("Part::Feature", "Fit_Test_Coupon").Shape = fit_coupon

    doc.recompute()

    # Save .FCStd LAST after all parts exist
    fcstd_path = out_dir / "RPi5_P33_MonitorMount_Enclosure.FCStd"
    doc.saveAs(str(fcstd_path))

    step_path = out_dir / "RPi5_P33_MonitorMount_Enclosure_Assembly.step"
    export_assembly_step(
        [
            obj_base,
            obj_lid,
            doc.getObject("Standoff_19mm_Single"),
            doc.getObject("Locking_Plug_Single"),
            doc.getObject("PSW_Button_Plunger_Single"),
            doc.getObject("Dovetail_Key_YPlus_Pinned"),
            doc.getObject("Dovetail_Locking_Pin"),
            doc.getObject("Dovetail_Key_YMinus_Desk"),
            doc.getObject("VESA_BenQ_PD2720U_Dock_Docked"),
        ],
        step_path,
    )

    # Export print-oriented STLs + STEPs (all resting flat on Z = 0.00)
    stl_dir = out_dir / "stl"
    step_dir = out_dir / "step"
    stl_dir.mkdir(parents=True, exist_ok=True)
    step_dir.mkdir(parents=True, exist_ok=True)

    export_printable_part(base_shp, stl_dir, step_dir, "Enclosure_Base")

    lid_print = lid_shp.copy()
    lid_print.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(1, 0, 0), 180.0)
    lid_print.translate(FreeCAD.Vector(0.0, Y_OUT_MAX + Y_OUT_MIN, Z_LID_OUT))
    export_printable_part(lid_print, stl_dir, step_dir, "Enclosure_Lid_PrintOrientation")

    export_printable_part(st_plate, stl_dir, step_dir, "Standoffs_19mm_Plate_4x")
    export_printable_part(plug_plate, stl_dir, step_dir, "Locking_Plugs_Plate_4x")
    export_printable_part(psw_plunger, stl_dir, step_dir, "PSW_Button_Plunger")
    export_printable_part(key_yp_plate, stl_dir, step_dir, "Dovetail_Keys_YPlus_Plate_2x")
    export_printable_part(dovetail_pin_plate, stl_dir, step_dir, "Dovetail_Locking_Pins_Plate_4x")
    export_printable_part(key_ym_desk, stl_dir, step_dir, "Dovetail_Key_YMinus_Desk")
    export_printable_part(vesa_dock_print, stl_dir, step_dir, "VESA_BenQ_PD2720U_Dock_PrintOrientation")
    export_printable_part(foot_plate, stl_dir, step_dir, "TPU_Feet_Plate_4x")
    export_printable_part(rigid_foot_plate, stl_dir, step_dir, "Rigid_Feet_Plate_4x")
    export_printable_part(fit_coupon, stl_dir, step_dir, "Fit_Test_Coupon")

    # Verification specs: pairs, ports/vents, min-clearance, post-integrity
    shells = ["Enclosure_Base", "Enclosure_Lid"]
    pairs = [["Enclosure_Base", "Enclosure_Lid"]]
    for s in shells:
        for b in mockups:
            pairs.append([s, b])
    docked_parts = (
        docked_key_names
        + docked_pin_names
        + docked_st_names
        + docked_plug_names
        + ["PSW_Button_Plunger_Docked", "VESA_BenQ_PD2720U_Dock_Docked"]
    )
    for d in docked_parts:
        for s in shells:
            pairs.append([d, s])
        for b in mockups:
            pairs.append([d, b])
    for pn, kn, _ in pin_to_key_pairs:
        pairs.append([pn, kn])
    for idx in range(len(MOUNT_HOLES)):
        pairs.append([docked_st_names[idx], docked_plug_names[idx]])
    (out_dir / "verify_pairs.json").write_text(json.dumps(pairs, indent=2), encoding="utf-8")

    # Port & Ventilation Wall Penetration Probes
    ports_spec = [
        {"name": "Front_RJ45", "box_min": [88.0, 2.2, 10.2], "box_max": [91.5, 18.2, 23.8]},
        {"name": "Front_USB3", "box_min": [88.0, 21.8, 10.2], "box_max": [91.5, 36.4, 26.0]},
        {"name": "Front_USB2", "box_min": [88.0, 39.7, 10.2], "box_max": [91.5, 54.3, 26.0]},
        {
            "name": "Side_MicroHDMI_Bay",
            "box_min": [20.5, -10.5, 7.6],
            "box_max": [44.5, -1.6, 15.2],
            "targets": ["Enclosure_Base", "Enclosure_Lid", "VESA_BenQ_PD2720U_Dock_Docked"],
        },
        {
            "name": "Side_Pi5_USBC",
            "box_min": [6.5, -10.5, 8.8],
            "box_max": [15.9, -1.6, 14.2],
            "targets": ["Enclosure_Base", "Enclosure_Lid", "VESA_BenQ_PD2720U_Dock_Docked"],
        },
        {
            "name": "Side_P33_LEDs",
            "box_min": [5.0, -13.2, 30.8],
            "box_max": [19.0, -1.6, 33.8],
            "targets": ["Enclosure_Base", "Enclosure_Lid", "VESA_BenQ_PD2720U_Dock_Docked"],
        },
        {"name": "Rear_MicroSD", "box_min": [-5.2, 22.0, 5.8], "box_max": [-1.6, 34.0, 9.6]},
        {"name": "Rear_Pi5_STAT_LED", "box_min": [-5.2, 13.1, 9.9], "box_max": [-1.6, 15.7, 12.1]},
        {"name": "Rear_Pi5_PSW_Plunger", "start": [-5.2, PSW_Y, PSW_Z], "end": [-1.6, PSW_Y, PSW_Z]},
    ]
    for ix in range(7):
        vx = 27.3 + ix * 5.5
        ports_spec.append(
            {
                "name": f"Base_Floor_Vent_{ix}",
                "box_min": [vx, 14.5, -8.5],
                "box_max": [vx + 2.4, 41.5, 2.9],
                "targets": ["Enclosure_Base", "Enclosure_Lid", "VESA_BenQ_PD2720U_Dock_Docked"],
            }
        )
    for iy in range(6):
        vy = 13.3 + iy * 5.5
        ports_spec.append(
            {"name": f"Front_Upper_Vent_{iy}", "box_min": [88.0, vy, 33.5], "box_max": [91.5, vy + 2.4, 40.5]}
        )
    for iy in range(7):
        vy = 10.8 + iy * 5.5
        ports_spec.append(
            {"name": f"Rear_Lower_Vent_{iy}", "box_min": [-5.0, vy, 17.5], "box_max": [-1.6, vy + 2.4, 26.0]}
        )
        ports_spec.append(
            {"name": f"Rear_Upper_Vent_{iy}", "box_min": [-5.0, vy, 33.0], "box_max": [-1.6, vy + 2.4, 40.5]}
        )
    for ix in range(3):
        vx = 36.8 + ix * 5.5
        ports_spec.append(
            {"name": f"Side_YPlus_Vent_{ix}", "box_min": [vx, 58.0, 18.5], "box_max": [vx + 2.4, 61.5, 38.5]}
        )
    for ix in range(8):
        vx = 14.3 + ix * 5.5
        ports_spec.append(
            {"name": f"Lid_Roof_Vent_Main_{ix}", "box_min": [vx, 12.5, 43.8], "box_max": [vx + 2.4, 43.5, 47.2]}
        )
    for ix in range(3):
        vx = 66.3 + ix * 5.5
        ports_spec.append(
            {"name": f"Lid_Roof_Vent_Front_{ix}", "box_min": [vx, 11.5, 43.8], "box_max": [vx + 2.4, 19.5, 47.2]}
        )
    (out_dir / "verify_ports.json").write_text(json.dumps(ports_spec, indent=2), encoding="utf-8")

    # Min clearance checks
    clearance_checks = []
    for kn in docked_key_names:
        clearance_checks.append([kn, "Enclosure_Lid", 0.07])
    for pn, kn, sh in pin_to_key_pairs:
        clearance_checks.append([pn, sh, 0.14])
        clearance_checks.append([pn, kn, 0.015])
    clearance_checks.append(["VESA_BenQ_PD2720U_Dock_Docked", "Enclosure_Lid", 0.07])
    clearance_checks.append(["PSW_Button_Plunger_Docked", "Enclosure_Base", 0.25])
    clearance_checks.append(["PSW_Button_Plunger_Docked", "Enclosure_Lid", 0.25])
    clearance_checks.append(["PSW_Button_Plunger_Docked", "Board_RPi5", 0.35])
    clearance_checks.append(["Board_RTC_Battery_Stowed", "Enclosure_Lid", 0.25])
    for idx in range(len(MOUNT_HOLES)):
        clearance_checks.append([docked_st_names[idx], "Enclosure_Base", 0.09])
        clearance_checks.append([docked_plug_names[idx], docked_st_names[idx], 0.09])
        clearance_checks.append([docked_plug_names[idx], "Enclosure_Lid", 0.28])
    (out_dir / "verify_clearance.json").write_text(json.dumps(clearance_checks, indent=2), encoding="utf-8")

    # Floor solid integrity beneath all 4 Base female sockets
    post_checks = [
        {"shell": "Enclosure_Base", "x": mx, "y": my, "r": 2.00, "z0": 0.00, "z1": Z_FLOOR_TOP}
        for mx, my in MOUNT_HOLES
    ]
    (out_dir / "verify_post_integrity.json").write_text(json.dumps(post_checks, indent=2), encoding="utf-8")

    print(f"Generated FCStd: {fcstd_path}")
    print(f"Generated STEP:  {step_path}")
    print(f"Exported STLs:   {stl_dir}")
    print(f"Exported STEPs:  {step_dir}")
    FreeCAD.closeDocument(doc.Name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
