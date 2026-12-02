# Raspberry Pi 5 + 52Pi P33 (EP-0241) Office Monitor-Mount Enclosure

Parametric, 100% support-free, zero-hardware 3D-printable 2-tier enclosure (`Enclosure_Base` + `Enclosure_Lid`) with a **1-piece BenQ PD2720U VESA 100×100 right-side quick-release dovetail dock**, **Option A segmented thickened rabbet seam lip**, **Female-Base Pedestal + 19.00 mm Stacking Standoff + Top Locking Plug** mounting stack, and a pre-print **Combined Fit-Test Coupon**.

![RPi 5 + 52Pi P33 enclosure installed behind BenQ PD2720U monitor](images/rpi-p33-monitor-mount-enclosure-installed.jpg)

![Exploded Assembly View](renders/render_exploded_view.png)

## Monitor-Mounted Orientation (`+Z` = Monitor UP)

The enclosure mounts vertically behind the monitor on the right-hand VESA 100×100 side via a gravity-seated vertical sliding dovetail (`+Z` up):

- **Bottom (`Base` floor, `Z = 0.00`):** 7× rectilinear intake vents (`3.0 × 5.5 mm`) + 4× snap-in 95A TPU foot pockets (for optional desk use).
- **Top (`Lid` roof, `Z = 46.70`):** 8× main + 3× front natural-convection exhaust vents (`3.0 × 5.5 mm`) over PoE transformer & Patriot P310 NVMe SSD, plus ceiling-molded C-clip cradle (`R_in = 10.80 mm`) holding the wired `Ø21 × 4.8 mm` CR2032 RTC battery.
- **Rearward (`+X`):** Single merged stepped bay for PoE RJ45 + USB 3.0 + USB 2.0 (`6×` upper cooling slots above).
- **Left toward Monitor Inputs (`-Y`):** Merged open-seam Micro-HDMI 0+1 bay (`X = 19.50..45.50 mm`, clears `10.5 × 7.0 mm` straight plug noses), separate USB-C recovery cutout (`X = 5.95..16.45 mm` + `1.20 mm` outer relief, `3.05 mm` pillar), `P33 PCIE_PWR`/`PCIE_ACT` LED window (`X = 4.00..20.00 mm`), and vertical `Y-` quick-release dovetail wing (`X = 68.00 mm`, open bottom, `2.40 mm` top stop cap at `Z = 44.30..46.70`).
- **Monitor Side (`-X`, behind `15.0 mm` VESA recess step-out):** Open-top MicroSD slot (`Y = 21.50..34.50 mm`), `STAT` LED window (`Y = 12.90..15.90 mm`), captive `PSW` tactile button plunger (`Ø3.90` in `Ø4.50 mm` bore at `Y = 18.75, Z = 11.35 mm`), and `2 × 7` upper chimney vents.
- **Outer Right (`+Y`):** `2×` permanent sliding dovetail keys (`X = 20.00, 68.00 mm`) + `3×` chimney vents (`X = 36.50..50.50 mm`).

![BenQ PD2720U VESA 100x100 Quick-Release Dock](renders/render_vesa_dock_assembly.png)

> **VESA Bracket Fit & Bottom Support Cradle:**
> - **BenQ PD2720U + Ergotron VESA 100×100 Fit:** Verified `100.00 mm` vertical alignment, `15.0 mm` step-out proud of the rear monitor casing, and full screw-head clearance past the spine wall using `M4 × 12–14 mm` DIN 912 socket-head cap screws (`4.30 mm` U-slots).
> - **Twin-Rail Bottom Support Cradle (`Z = -8.00..0.00 mm`):** Rigid `8.00 mm` thick twin bottom rails (`X = 4.00..23.00` and `65.00..80.00 mm`, plus `Y-` wing support pad) seat directly beneath `Enclosure_Base` (`Z = 0.00 mm`) so gravity carries the full RPi 5 + P33 weight on the bottom cradle while leaving all 7 `Base` floor vents (`X = 27..63 mm`) and the entire `Y-` Micro-HDMI / USB-C / P33 LED wall (`Z = 0..46.7 mm`) completely unobstructed. The vertical male dovetail rail ends at `Z = 43.80 mm` (`0.50 mm` headroom under `Enclosure_Lid`'s `Z = 44.30..46.70` stop cap) so `Enclosure_Base` always seats flush on the cradle and `Enclosure_Lid` seats flush on `Enclosure_Base`.
> - **Upright Keyhole Mounting (No Enclosure Reprint Needed):** Lower M4 slot opens at `Z = -8.00 mm` (`VESA_BOT_Z = -2.00 mm`); upper M4 slot uses a support-free teardrop keyhole (`Ø10.50 mm` pass-through at `Z = 90.00 mm`, `45°` taper to `4.30 mm` slot at `VESA_TOP_Z = 98.00 mm`) for an `8.00 mm` vertical drop onto both `M4` screws. **Only `stl/VESA_BenQ_PD2720U_Dock_PrintOrientation.stl` needs to be reprinted** — existing `Enclosure_Base`, `Enclosure_Lid`, standoffs, locking plugs, and `Y+` keys remain unchanged.

## Physical Print & Build Gallery

| | |
| :---: | :---: |
| ![Assembled enclosure on twin-rail VESA 100x100 dock](images/rpi-p33-monitor-mount-enclosure-assembled.jpg)<br>*Assembled enclosure seated on the twin-rail VESA 100×100 bottom cradle* | ![Complete support-free printed part set](images/rpi-p33-monitor-mount-enclosure-set.jpg)<br>*Complete support-free printed part set (dock, Base, Lid, keys, standoffs, plugs, feet)* |
| ![Open internal stack and ceiling CR2032 cradle](images/rpi-p33-monitor-mount-enclosure-open.jpg)<br>*Open RPi 5 + 52Pi P33 + NVMe stack and Lid ceiling CR2032 C-clip cradle* | ![Sliding Y+ dovetail locking keys and side chimney vents](images/rpi-p33-monitor-mount-enclosure-locking.jpg)<br>*Sliding `Y+` dovetail locking keys and side chimney vents* |
| ![Merged front PoE RJ45, USB 3.0, USB 2.0 bay and upper vents](images/rpi-p33-monitor-mount-enclosure-ethernet.jpg)<br>*Merged stepped front PoE RJ45 + USB 3.0 + USB 2.0 bay & upper vents* | ![Side Y- USB-C relief pocket, merged Micro-HDMI bay, P33 LED window, and Y- wing](images/rpi-p33-monitor-mount-enclosure-usb.jpg)<br>*`Y-` USB-C relief pocket, merged Micro-HDMI 0+1 bay, P33 LED window & `Y-` dovetail wing* |

## Hardware Stack & Z-Elevations

Outer shell envelope: **`95.40 × 65.50 × 46.70 mm`** (excluding `+5.00 mm` dovetail wings), `2.40 mm` uniform walls/floor/roof, `R = 3.00 mm` outer vertical fillets, sharp interior cavity (`X: -2.10..88.50 mm`, `Y: -2.10..58.60 mm`).

| Layer | Component | Z Range (mm) | Notes |
| :--- | :--- | :--- | :--- |
| **Base Floor** | `Enclosure_Base` floor | `0.00 – 2.40` | `2.40 mm` solid (6 perimeters @ `0.40 mm`); 4× **`Ø5.20 mm` through-floor snap-foot bores** |
| **Base Pedestals** | 4× Female Pedestals | `2.40 – 8.40` | `Ø6.40 mm` OD, upward **`Ø2.80 × 6.00 mm`** blind sockets (`Ø3.80 × 1.00 mm` `45°` funnel) |
| **Tier 0** | **Raspberry Pi 5** + Active Cooler | `8.40 – 9.80` | `85.0 × 56.0 × 1.40 mm`; `Parting Line = 9.80 mm` |
| **Tier 1 Standoffs** | 4× `19.00 mm` Male-Female Standoffs | `9.80 – 28.80` | **`Ø2.30 mm`** bottom pin through Pi 5 into Base socket; **`Ø2.80 mm`** top socket |
| **Tier 1** | **52Pi P33 (EP-0241)** + P310 NVMe + PoE+ | `28.80 – 30.30` | `88.0 × 56.0 × 1.50 mm` (`+3.00 mm` overhang cleared by `X_in_max = 88.50 mm`) |
| **Top Retention** | 4× Flanged Locking Plugs | `30.30 – 32.30` | `Ø5.60 × 2.00 mm` cap; **`Ø2.30 mm`** pin through P33 into `19.00 mm` standoff socket |
| **Lid Roof** | `Enclosure_Lid` + Flat Clamping Bosses | `9.80 – 46.70` | `14.00 mm` upper cavity (`30.30 – 44.30 mm`); `Ø5.60 mm` flat bosses stop at `Z = 32.60 mm` (`0.30 mm` above plug caps) |

### Option A Segmented Thickened Rabbet Seam Lip

Positive `X`/`Y` shell alignment on 3 opposing port-free sides (`Y+`: `X 2.0..86.0`, `Y-`: `X 48.0..86.0`, `X-`: `Y 2.0..10.0` & `37.0..56.5`):
- **Base Corbel & Lip:** `45°` inward corbel (`Z = 8.20..9.80`, `1.60 mm` inward to `4.00 mm` local wall) + **`1.95 × 2.50 mm`** inner lip (`Z = 9.80..12.30`) with `0.80 mm × 45°` top mating chamfer.
- **Lid Outer Skirt:** `1.90 mm` outer skirt (`Z = 9.80..12.70`), giving **`0.15 mm` print-verified radial clearance**, `+0.40 mm` axial headroom, and `±0.30 mm` longitudinal end clearance with zero overhangs when printed roof-down.

![Option A Rabbet Lip and Stacking Column Cutaway](renders/render_rabbet_and_stacking_detail.png)

## Pre-Print Fit-Test Coupons (`stl/Fit_Test_Coupon.stl` & [enclosure-test-prints](https://github.com/Plopli/enclosure-test-prints))

Print `stl/Fit_Test_Coupon.stl` (~10–15 min, also published as [`Combined_Enclosure_Fit_Test_Coupon.stl`](https://github.com/Plopli/enclosure-test-prints/blob/main/stl/Combined_Enclosure_Fit_Test_Coupon.stl) in **[enclosure-test-prints](https://github.com/Plopli/enclosure-test-prints)**) first to dial in printer tolerances across all 3 enclosure interfaces on one plate:
1. **Option A Rabbet Mini-Pair:** 5× `14 mm` Base bar segments testing `1.85 / 1.80 / 1.75 / 1.95 / 2.10 mm` lips (`0.25 / 0.30 / 0.35 / 0.15 / 0.00 mm` radial clearance, marked with 1–5 notches; `1.95 mm / 0.15 mm` print-verified) + `12 mm` inverted roof-down Lid test gauge.
2. **Pin & Socket Calibration Strip:** Marked female bores (`Ø2.80 / 3.00 / 3.20 mm`) + 6 marked male pins (`Ø2.00 – Ø2.50 mm`; `Ø2.30` in `Ø2.80 mm` print-verified).
3. **`15 mm` `Y-` Dovetail Wing + Male Rail Stub:** Validates `tol_k = 0.40 mm`, `tol_y = 0.30 mm`, `0.80 mm` lead-in chamfer, and `0.30 mm` backing-plate clearance.

Additional standalone calibration plates in **[enclosure-test-prints](https://github.com/Plopli/enclosure-test-prints)**:
- **VESA 100×100 M4 Screw Fitting:** [`VESA_M4_Slot_Width_Gauge.stl`](https://github.com/Plopli/enclosure-test-prints/blob/main/stl/VESA_M4_Slot_Width_Gauge.stl) (`4.30 / 4.60 / 5.00 mm` U-slots + `15 mm` recess step-out walls; `4.30 mm` print-verified, use `M4 × 12–14 mm` screws) and [`VESA_100mm_Dual_Ear_Fit_Jig.stl`](https://github.com/Plopli/enclosure-test-prints/blob/main/stl/VESA_100mm_Dual_Ear_Fit_Jig.stl) (`100.00 mm` dual-ear pitch jig).
- **Snap-In Desk Feet (95A TPU & Rigid PLA/PETG/ABS):** [`Feet_Pocket_Test_Block.stl`](https://github.com/Plopli/enclosure-test-prints/blob/main/stl/Feet_Pocket_Test_Block.stl), [`Feet_Test_TPU_95A.stl`](https://github.com/Plopli/enclosure-test-prints/blob/main/stl/Feet_Test_TPU_95A.stl), and [`Feet_Test_Rigid_PLA_PETG_ABS.stl`](https://github.com/Plopli/enclosure-test-prints/blob/main/stl/Feet_Test_Rigid_PLA_PETG_ABS.stl).

![Combined Fit-Test Coupon](renders/render_fit_test_coupon.png)

## Print Plates (`stl/` + `step/`, All 100% Support-Free, `ZMin = 0.00 mm`)

Every 3D-printable part is exported as both a tessellated `.stl` (`0.08 mm` deflection in `stl/`) and an exact B-Rep `.step` (`step/`) from the identical build-plate-oriented solid, plus an AP214 assembled reference (`RPi5_P33_MonitorMount_Enclosure_Assembly.step`):

| Part Stem (`stl/<name>.stl` + `step/<name>.step`) | Orientation | Material | Notes |
| :--- | :--- | :--- | :--- |
| `Fit_Test_Coupon` | Flat on plate | PETG / ABS / ASA | Print first to verify clearances ([test-print library](https://github.com/Plopli/enclosure-test-prints)) |
| `Enclosure_Base` | Upright (floor down) | PETG / ABS / ASA | Zero supports |
| `Enclosure_Lid_PrintOrientation` | Inverted (roof down) | PETG / ABS / ASA | Zero supports; bridges vents cleanly |
| `VESA_BenQ_PD2720U_Dock_PrintOrientation` | Upright (cradle flat on plate) | PETG / ABS / ASA | Twin-rail bottom support cradle, `4.30 mm` M4 slots (`M4 × 12–14 mm` screws), zero supports |
| `Standoffs_19mm_Plate_4x` | Female socket down | PETG / ABS / ASA | `0.12 – 0.16 mm` layers |
| `Locking_Plugs_Plate_4x` | Flat cap down | PETG / ABS / ASA | `0.12 – 0.16 mm` layers |
| `PSW_Button_Plunger` | Flange down | PETG / ABS / ASA | `0.12 – 0.16 mm` layers |
| `Dovetail_Keys_YPlus_Plate_2x` | Back face / upright | PETG / ABS / ASA | Permanent `+Y` interlock keys |
| `Dovetail_Key_YMinus_Desk` | Upright / back face | PETG / ABS / ASA | Optional flush `-Y` key for desk use |
| `TPU_Feet_Plate_4x` | Flat pad down | 95A TPU | Optional barbed through-floor snap feet (`Ø4.80 mm` neck in `Ø5.20 mm` floor bore) |
| `Rigid_Feet_Plate_4x` | Flat pad down | PLA / PETG / ABS / ASA | Print-verified split-prong through-floor snap clips (`Ø4.70 mm` neck, `1.10 mm` kerf) |

## Verification Summary (`verification_report.json`)

Verified via `verify_enclosure.py check` after the final build:
- **Manifold Errors:** `0` (`is_closed = true`, `is_valid = true` on all shells, docked hardware, VESA dock, and `Fit_Test_Coupon`)
- **Boolean Collisions:** `0` across shells, boards, docked standoffs, locking plugs, `PSW` plunger, `Y+` dovetail keys, and docked VESA bracket
- **Blocked Ports / Vents:** `0` across all 9 I/O probes (including `VESA_BenQ_PD2720U_Dock_Docked` clear of `Side_MicroHDMI_Bay`, `Side_Pi5_USBC`, `Side_P33_LEDs`, and all 7 `Base_Floor_Vent` corridors down to `Z = -8.5 mm`) and 41 ventilation corridors
- **Bed-Adhesion Flatness:** `Enclosure_Base.ZMin = 0.0000 mm`, `Enclosure_Lid.ZMax = 46.7000 mm`
- **Minimum Clearances:** Dovetail & VESA rail flanks `0.2600 mm` (`≥ 0.25 mm`); `PSW` plunger `0.3000 mm` to shells / `0.4000 mm` to `Board_RPi5`; `Board_RTC_Battery_Stowed` `0.3000 mm` to `Enclosure_Lid`; pin-to-socket `0.2500 mm` (`≥ 0.24 mm`); Lid bosses `0.3000 mm` above plug caps (`≥ 0.28 mm`)
- **Base Floor Integrity:** `0.0000 mm³` missing beneath all 4 female sockets
- **STL ↔ STEP Parity:** `11/11` paired `stl/` + `step/` files (`isValid() = true`, `Volume > 0`, bounding-box delta `≤ 0.0031 mm` across all parts)

## Regenerate & Verify

Shared FreeCAD runner, primitives, verifier, and renderer scripts are vendored in `scripts/` from [enclosure-cad-tools](https://github.com/Plopli/enclosure-cad-tools) (requires Python 3.10+ and FreeCAD 1.0+):

```bash
python scripts/freecad_runner.py run --script build_rpi5_p33_monitor_mount_enclosure.py
python scripts/freecad_runner.py run --script scripts/verify_enclosure.py -- check \
  --fcstd RPi5_P33_MonitorMount_Enclosure.FCStd \
  --pairs-json verify_pairs.json \
  --ports-spec verify_ports.json \
  --min-clearance-json verify_clearance.json \
  --post-integrity-json verify_post_integrity.json \
  --stl-dir stl --step-dir step \
  --base-zmin 0.0 --lid-zmax 46.7 \
  --output verification_report.json
python scripts/freecad_runner.py run --script scripts/render_views.py -- render \
  --fcstd RPi5_P33_MonitorMount_Enclosure.FCStd --out-dir renders --views exploded single front side rear top
python scripts/freecad_runner.py run --script render_details.py
```

## AI-Assisted Creation

The artifacts in this repository (parametric CAD scripts, 3D models, STL/STEP exports, verification scripts, renders, and documentation) were created using AI — specifically **Antigravity** with **Gemini** — under human direction and review.

## License & Support

Copyright © 2026 **Plopli**

This enclosure design (CAD models, STLs, renders, and generation scripts) is licensed under the **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](LICENSE)** license:

- **Free for personal use & non-commercial remixes:** You may download, 3D-print, modify, and share derivatives for non-commercial purposes, provided you give appropriate credit to **Plopli** and distribute any derivatives under the same **CC BY-NC-SA 4.0** license.
- **Commercial licensing:** Commercial reproduction, sales of prints/kits/files, or commercial adaptations are **not** permitted under this license. Companies or individuals interested in a paid commercial license (with attribution) are welcome to contact [@Plopli](https://github.com/Plopli) on GitHub.
- **Support the project:** This design is shared free of charge. If you print it and find it useful, you can support future enclosure designs and test prints via [GitHub Sponsors](https://github.com/sponsors/Plopli) or [Ko-fi](https://ko-fi.com/plopli).
