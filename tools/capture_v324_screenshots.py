# -*- coding: utf-8 -*-
"""
Capture authentic InterferenceGrindingDressing v3.24.2 UI screenshots
using a temporary clean desensitized D:\\IGD_Workspace directory.

Usage:
  ..\\InterferenceGrindingDressing\\.venv\\Scripts\\python.exe tools\\capture_v324_screenshots.py --prep
  ..\\InterferenceGrindingDressing\\.venv\\Scripts\\python.exe tools\\capture_v324_screenshots.py --login
  ..\\InterferenceGrindingDressing\\.venv\\Scripts\\python.exe tools\\capture_v324_screenshots.py --main
  ..\\InterferenceGrindingDressing\\.venv\\Scripts\\python.exe tools\\capture_v324_screenshots.py --cleanup
"""
import argparse
import ctypes
from ctypes import wintypes
import json
import math
import os
import shutil
import sys
import threading
import time
import traceback
from PIL import Image, ImageDraw, ImageFont

GUIDE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGD_DIR = os.path.join(os.path.dirname(GUIDE_DIR), "InterferenceGrindingDressing")
if not os.path.isdir(IGD_DIR):
    IGD_DIR = os.path.join(os.path.expanduser("~"), "Development", "WorkProgram", "InterferenceGrindingDressing")
IMAGES_DIR = os.path.join(GUIDE_DIR, "images")
WS = r"D:\IGD_Workspace"
CV_DIR = os.path.join(WS, "CV_51_80-50_00-3_50")
USER_IGD_DIR = os.path.expanduser("~/.igd")


def capture_window(hwnd, filepath):
    user32 = ctypes.windll.user32
    gdi32 = ctypes.windll.gdi32
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    w = rect.right - rect.left
    h = rect.bottom - rect.top
    hwndDC = user32.GetWindowDC(hwnd)
    mfcDC = gdi32.CreateCompatibleDC(hwndDC)
    saveBitMap = gdi32.CreateCompatibleBitmap(hwndDC, w, h)
    gdi32.SelectObject(mfcDC, saveBitMap)
    user32.PrintWindow(hwnd, mfcDC, 2)
    bmpinfo = bytearray(40)
    ctypes.c_uint32.from_buffer(bmpinfo, 0).value = 40
    ctypes.c_int32.from_buffer(bmpinfo, 4).value = w
    ctypes.c_int32.from_buffer(bmpinfo, 8).value = -h
    ctypes.c_uint16.from_buffer(bmpinfo, 12).value = 1
    ctypes.c_uint16.from_buffer(bmpinfo, 14).value = 32
    ctypes.c_uint32.from_buffer(bmpinfo, 16).value = 0
    buffer = bytearray(w * h * 4)
    gdi32.GetDIBits(
        mfcDC, saveBitMap, 0, h,
        (ctypes.c_char * len(buffer)).from_buffer(buffer),
        bytes(bmpinfo), 0,
    )
    gdi32.DeleteObject(saveBitMap)
    gdi32.DeleteDC(mfcDC)
    user32.ReleaseDC(hwnd, hwndDC)

    img = Image.frombuffer("RGBA", (w, h), buffer, "raw", "BGRA", 0, 1).convert("RGB")
    img.save(filepath)
    print(f"[Captured] {os.path.basename(filepath)} ({w}x{h})", flush=True)
    return w, h


def backup_user_configs():
    backups = {}
    for fname in ("igd_config_main.json", "igd_config_draw.json", "igd_config_tool.json"):
        p = os.path.join(USER_IGD_DIR, fname)
        if os.path.exists(p):
            with open(p, "rb") as f:
                backups[p] = f.read()
        else:
            backups[p] = None
    return backups


def restore_user_configs(backups):
    for p, data in backups.items():
        if data is None:
            if os.path.exists(p):
                os.remove(p)
        else:
            with open(p, "wb") as f:
                f.write(data)
    print("[Restored] User ~/.igd config JSONs restored.", flush=True)


def run_prep():
    """Generate clean desensitized BNS-5250-2S DXF, CV_51_80-50_00-3_50, and rollpath DXFs."""
    os.chdir(IGD_DIR)
    sys.path.insert(0, IGD_DIR)
    os.makedirs(WS, exist_ok=True)
    if os.path.exists(CV_DIR):
        shutil.rmtree(CV_DIR)
    os.makedirs(CV_DIR, exist_ok=True)

    with open(os.path.join(IGD_DIR, "resources", "languagesDev.json"), "r", encoding="utf-8") as f:
        langs = json.load(f)
    zh = langs["zh"]
    version = langs["version"]
    print(f"[Prep] IGD version = v{version}", flush=True)

    from library.draw_shape import create_double_arc_dxf, save_config_to_txt
    from library.calc import (
        add_text_to_dxf,
        calc_gan_distance_from_wheel_diameter,
        create_dxf,
        wheel_curve_to_normal_curve,
    )
    from library.main_cycle import main_cycle

    arc_calc_coe = 1.06
    ball_dia = 7.938
    ball_angle = 45.0
    arc_rad = (ball_dia / 2.0) * arc_calc_coe
    off_h = (arc_rad - ball_dia / 2.0) * math.sin(math.radians(ball_angle))
    off_v = (arc_rad - ball_dia / 2.0) * math.cos(math.radians(ball_angle))

    dxf_path = os.path.join(WS, "BNS-5250-2S.dxf")
    info_path = os.path.join(WS, "BNS-5250-2S-info.txt")

    arc_cfg = {
        "arc_work_type": zh["internal_thread"],
        "arc_calc_coe": arc_calc_coe,
        "ball_dia": ball_dia,
        "ball_angle": ball_angle,
        "arc_rad_right": round(arc_rad, 4),
        "arc_rad_right_fix": 0.0,
        "offset_hori_right": round(off_h, 4),
        "offset_hori_right_fix": 0.0,
        "offset_ver_right": round(off_v, 4),
        "offset_ver_right_fix": 0.0,
        "arc_rad_left": round(arc_rad, 4),
        "arc_rad_left_fix": 0.02,
        "offset_hori_left": round(off_h, 4),
        "offset_hori_left_fix": 0.0,
        "offset_ver_left": round(off_v, 4),
        "offset_ver_left_fix": 0.02,
        "arc_mid_diameter": 51.8,
        "arc_major_minor_diameter": 54.0,
        "arc_work_pitch": 25.0,
        "arc_work_head_number": 2,
        "work_lead": 50.0,
        "arc_save_shape_path": dxf_path,
    }

    ver_diff = create_double_arc_dxf(
        arc_cfg["arc_rad_right"] + arc_cfg["arc_rad_right_fix"],
        arc_cfg["arc_rad_left"] + arc_cfg["arc_rad_left_fix"],
        arc_cfg["offset_hori_right"] + arc_cfg["offset_hori_right_fix"],
        -arc_cfg["offset_ver_right"] - arc_cfg["offset_ver_right_fix"],
        -arc_cfg["offset_hori_left"] - arc_cfg["offset_hori_left_fix"],
        -arc_cfg["offset_ver_left"] - arc_cfg["offset_ver_left_fix"],
        dxf_path,
        abs((arc_cfg["arc_mid_diameter"] - arc_cfg["arc_major_minor_diameter"]) / 2.0),
        0, 0, 0,
    )
    config_info = save_config_to_txt(arc_cfg, zh, info_path, zh["tab3_subtab1_subtab_3"], "zh")
    add_text_to_dxf(dxf_path, config_info)
    print(f"[Prep] Created {dxf_path} (ver_diff={ver_diff:.4f})", flush=True)

    # Run main_cycle (mode 0, BNS-5250-2S)
    print("[Prep] Running main_cycle for CV_51_80-50_00-3_50 ...", flush=True)
    main_cycle(
        16.0, 13.2, 1.0, 3.5,
        0, 90,
        0.5,
        0.0, 0.0, 0, 5.0, 10.0,
        0,
        1, 1, 51.8, 50.0, 0.98, 0.98,
        600, dxf_path, 0,
        CV_DIR, version,
        1, 1.0,
        1,
        0,
        0,
        0, "", 1, 0,
        "DRESSER[24]", "DRESSER[44]", "DRESSER[40]",
        "W", "U",
        -1,
        "full",
        session_license=None,
        progress_callback=None,
        show_origin_angle=True,
        debug=False,
        ball_dia=ball_dia,
        handness_type_index=1,
        is_mirror=0,
        flank_correction_mode=1,
    )
    print("[Prep] main_cycle completed.", flush=True)
    cv_files = sorted(os.listdir(CV_DIR))
    print(f"[Prep] CV files ({len(cv_files)}): {cv_files}", flush=True)

    # Find largest wheel curve DXF
    import re
    wheel_dxfs = [f for f in cv_files if re.match(r"^dxf_dress_wheel_curve_\d+_\d+\.dxf$", f)]
    wheel_dxfs.sort(reverse=True)
    wheel_dxf = os.path.join(CV_DIR, wheel_dxfs[0])
    print(f"[Prep] Using wheel DXF for rollpath: {os.path.basename(wheel_dxf)}", flush=True)

    # Generate rollpath.dxf & rollpath_original.dxf with a realistic small diameter error (-0.5 mm)
    rollpath_orig = os.path.join(WS, "rollpath_original.dxf")
    rollpath_err = os.path.join(WS, "rollpath.dxf")
    wheel_dia_nom = float(os.path.basename(wheel_dxf).replace("dxf_dress_wheel_curve_", "").replace(".dxf", "").replace("_", "."))
    print(f"[Prep] wheel_dia_nom = {wheel_dia_nom}", flush=True)

    pts_orig = wheel_curve_to_normal_curve(1, 1, wheel_dia_nom, 3.5, 54.0, 51.8, 50.0, 0, wheel_dxf, min_y_delete="auto")
    pts_err = wheel_curve_to_normal_curve(1, 1, wheel_dia_nom - 0.5, 3.5, 54.0, 51.8, 50.0, 0, wheel_dxf, min_y_delete="auto")
    create_dxf(pts_orig, filename=rollpath_orig)
    create_dxf(pts_err, filename=rollpath_err)
    print(f"[Prep] Created {rollpath_orig} & {rollpath_err}", flush=True)

    # Save metadata for --main
    with open(os.path.join(WS, "meta.json"), "w", encoding="utf-8") as f:
        json.dump({"wheel_dxf": wheel_dxf, "wheel_dia_nom": wheel_dia_nom}, f, indent=2)


def run_prep_rollpath_only():
    os.chdir(IGD_DIR)
    sys.path.insert(0, IGD_DIR)
    import re
    from library.calc import create_dxf, load_dxf_curve, wheel_curve_to_normal_curve
    cv_files = sorted(os.listdir(CV_DIR))
    wheel_dxfs = [f for f in cv_files if re.match(r"^dxf_dress_wheel_curve_\d+_\d+\.dxf$", f)]
    wheel_dxfs.sort(reverse=True)
    wheel_dxf = os.path.join(CV_DIR, wheel_dxfs[0])
    wheel_dia_nom = float(os.path.basename(wheel_dxf).replace("dxf_dress_wheel_curve_", "").replace(".dxf", "").replace("_", "."))
    dn = load_dxf_curve(os.path.join(CV_DIR, "dxf_normal.dxf"))
    major_real = round(51.8 + 2.0 * float(dn[:, 1].max()), 4)
    min_y = float(dn[:, 1].min())
    print(f"[Prep] wheel_dxf={os.path.basename(wheel_dxf)}, wheel_dia_nom={wheel_dia_nom}, major_real={major_real}", flush=True)
    rollpath_orig = os.path.join(WS, "rollpath_original.dxf")
    rollpath_err = os.path.join(WS, "rollpath.dxf")
    pts_orig = wheel_curve_to_normal_curve(1, 1, wheel_dia_nom, 3.5, major_real, 51.8, 50.0, 0, wheel_dxf, min_y_delete=min_y)
    pts_err = wheel_curve_to_normal_curve(1, 1, wheel_dia_nom - 0.5, 3.5, major_real, 51.8, 50.0, 0, wheel_dxf, min_y_delete=min_y)
    create_dxf(pts_orig, filename=rollpath_orig)
    create_dxf(pts_err, filename=rollpath_err)
    with open(os.path.join(WS, "meta.json"), "w", encoding="utf-8") as f:
        json.dump({"wheel_dxf": wheel_dxf, "wheel_dia_nom": wheel_dia_nom, "major_real": major_real}, f, indent=2)
    print("[Prep] rollpath DXFs and meta.json created.", flush=True)


def write_demo_configs():
    os.makedirs(USER_IGD_DIR, exist_ok=True)
    with open(os.path.join(WS, "meta.json"), "r", encoding="utf-8") as f:
        meta = json.load(f)

    main_cfg = {
        "language_code": "zh",
        "ui_scaling": 1.0,
        "work_type_index": 1,
        "handness_type_index": 1,
        "mid_dia": 51.8,
        "work_lead": 50.0,
        "gan_distance_min": 13.2,
        "gan_distance_max": 16.0,
        "step_dia": 1.0,
        "gan_angle": 3.5,
        "angle_checkbox_state": 0,
        "distance_input_mode_index": 0,
        "external_mode_index": 1,
        "dxf_shape_type_index": 0,
        "shape_type_mirror_checkbox_state": 0,
        "dxf_file": os.path.join(WS, "BNS-5250-2S.dxf"),
        "save_path": WS,
        "auto_open_folder_index": 1,
        "dresser_r_right": 0.98,
        "dresser_r_left": 0.98,
        "shape_num": 600,
        "helix_angle": 90,
        "extend_length_tangent": 0.5,
        "root_arc_radius_right": 0.0,
        "root_arc_radius_left": 0.0,
        "extension_horizontal_index": 0,
        "wheel_width": 5.0,
        "extension_angle": 10.0,
        "fit_arc_choice_index": 1,
        "fit_arcs_g_code_reverse_checkbox_state": 1,
        "fit_arcs_choice_accuracy": 1.0,
        "siemens_encryption_checkbox_state": 0,
        "flank_correction_mode": 1,
        "normal_as_wheel_profile_index": 0,
        "translation_normal_index": 0,
        "head_content": "",
        "load_shape_info_index": 1,
        "program_mode_index": 0,
        "current_wheel_dia_parameter": "DRESSER[24]",
        "current_dress_side_parameter": "DRESSER[44]",
        "read_program_info_parameter": "DRESSER[40]",
        "axis_name_hori": "W",
        "axis_name_vert": "U",
        "feed_direction_index": -1,
    }
    with open(os.path.join(USER_IGD_DIR, "igd_config_main.json"), "w", encoding="utf-8") as f:
        json.dump(main_cfg, f, ensure_ascii=False, indent=4)

    tool_cfg = {
        "work_type_index": 1,
        "wheel_external_mode_index": 1,
        "wheel_work_major_or_minor_dia": meta.get("major_real", 59.8707),
        "wheel_work_major_or_minor_dia_fix": 0.0,
        "wheel_work_pitch_dia": 51.8,
        "wheel_work_pitch_dia_fix": 0.0,
        "wheel_work_lead": 50.0,
        "wheel_work_wheel_dia": meta["wheel_dia_nom"],
        "wheel_work_wheel_dia_fix": -0.5,
        "wheel_work_wheel_angle": 3.5,
        "gan_length_move": 0.0,
        "wheel_ball_dia": 7.938,
        "wheel_dxf_file": meta["wheel_dxf"],
        "wheel_save_shape_path": os.path.join(WS, "rollpath.dxf"),
    }
    with open(os.path.join(USER_IGD_DIR, "igd_config_tool.json"), "w", encoding="utf-8") as f:
        json.dump(tool_cfg, f, ensure_ascii=False, indent=4)


def annotate_overview_from_widgets(raw_path, out_path, boxes):
    im = Image.open(raw_path)
    w, h = im.size
    target_w = 1920
    scale = target_w / float(w)
    target_h = int(round(h * scale))
    im_resized = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(im_resized)

    try:
        font_b = ImageFont.truetype("msyhbd.ttc", 18)
    except Exception:
        font_b = ImageFont.load_default()

    def sbox(b):
        return (int(b[0] * scale), int(b[1] * scale), int(b[2] * scale), int(b[3] * scale))

    def draw_pill(text, rx, ry, col):
        tb = draw.textbbox((0, 0), text, font=font_b)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        pad_x, pad_y = 10, 5
        rect = [rx, ry, rx + tw + pad_x * 2, ry + th + pad_y * 2]
        draw.rounded_rectangle(rect, radius=6, fill=col, outline="#ffffff", width=2)
        draw.text((rx + pad_x - tb[0], ry + pad_y - tb[1]), text, fill="#ffffff", font=font_b)

    def pill_size(text):
        tb = draw.textbbox((0, 0), text, font=font_b)
        return (tb[2] - tb[0] + 20, tb[3] - tb[1] + 10)

    b_menu = sbox(boxes["menu"])
    b_tabs = sbox(boxes["tabs"])
    b_param = sbox(boxes["params"])
    b_btn = sbox(boxes["buttons"])
    b_canvas = sbox(boxes["canvas"])
    b_views = sbox(boxes["views"])

    pw_param, _ = pill_size("③ 参数输入与微调区")
    specs = [
        ("① 顶部菜单栏", b_menu, (b_menu[2] + 18, b_menu[1] - 2), "#2563eb"),
        ("② 四大功能选项卡", b_tabs, (b_param[0] + 12, b_tabs[1] - 36), "#0284c7"),
        ("③ 参数输入与微调区", b_param, (b_param[2] - pw_param - 20, b_param[1] + 36), "#0ea5e9"),
        ("④ 执行保存与进度条", b_btn, (b_btn[0] + 12, b_btn[1] + 10), "#059669"),
        ("⑤ 交互式矢量画布", b_canvas, (b_canvas[0] + 18, b_canvas[1] + 12), "#dc2626"),
        ("⑥ 六大结果视图", b_views, (b_views[0] + 12, b_views[1] + 12), "#7c3aed"),
    ]

    for label, rect, (rx, ry), col in specs:
        pw, ph = pill_size(label)
        rx = max(12, min(rx, target_w - pw - 12))
        ry = max(8, min(ry, target_h - ph - 8))
        draw.rounded_rectangle(rect, radius=6, outline=col, width=3)
        draw_pill(label, rx, ry, col)

    im_resized.save(out_path, quality=95)
    print(f"[Saved] {os.path.basename(out_path)} with measured boxes: {boxes}", flush=True)


def run_login_mode():
    os.chdir(IGD_DIR)
    sys.path.insert(0, IGD_DIR)
    import library.ui_config as uic
    import library.main_window as mw

    mw.UI_CONFIG = uic.full

    def worker():
        try:
            for _ in range(150):
                lw = getattr(mw, "login_window", None)
                if lw is not None and lw.winfo_exists():
                    break
                time.sleep(0.1)
            time.sleep(1.0)
            lw = getattr(mw, "login_window", None)
            if lw is not None and lw.winfo_exists():
                hwnd = ctypes.windll.user32.GetParent(lw.winfo_id()) or lw.winfo_id()
                capture_window(hwnd, os.path.join(IMAGES_DIR, "ui_login_activation.png"))
                lw.after(100, lw.destroy)
            else:
                print("[WARN] login_window not opened!", flush=True)
        except Exception:
            traceback.print_exc()

    threading.Thread(target=worker, daemon=True).start()
    mw.main()


def run_main_mode(rollpath_only=False):
    os.chdir(IGD_DIR)
    sys.path.insert(0, IGD_DIR)

    backups = backup_user_configs()
    try:
        write_demo_configs()
        import library.ui_config as uic
        import library.main_window as mw

        mw.UI_CONFIG = uic.full
        mw.apply_app_theme()
        mw.g_plot_libs_preloaded = True

        def measure_boxes(hwnd):
            user32 = ctypes.windll.user32
            wr = wintypes.RECT()
            user32.GetWindowRect(hwnd, ctypes.byref(wr))
            cr = wintypes.RECT()
            user32.GetClientRect(hwnd, ctypes.byref(cr))
            pt = wintypes.POINT(0, 0)
            user32.ClientToScreen(hwnd, ctypes.byref(pt))

            cx_phys = pt.x - wr.left
            cy_phys = pt.y - wr.top
            tk_w = max(1, mw.root.winfo_width())
            dpi = cr.right / float(tk_w)

            def box(wd):
                lx = wd.winfo_rootx() - mw.root.winfo_rootx()
                ly = wd.winfo_rooty() - mw.root.winfo_rooty()
                x1 = int(round(cx_phys + lx * dpi))
                y1 = int(round(cy_phys + ly * dpi))
                x2 = int(round(x1 + wd.winfo_width() * dpi))
                y2 = int(round(y1 + wd.winfo_height() * dpi))
                return (x1, y1, x2, y2)

            b_tv = box(mw.tabview)
            b_seg = box(mw.tabview._segmented_button)
            b_cf = box(mw.canvas.get_tk_widget().master.master)
            b_pbc = box(mw.plot_button_frames[mw.current_language["tabview_1"]].master)
            b_bf = box(mw.submit_button.master.master)
            menu_h = max(int(round(24 * dpi)), 28)
            return {
                "menu": (cx_phys + 2, max(2, cy_phys - menu_h), cx_phys + int(round(160 * dpi)), cy_phys - 2),
                "tabs": (b_seg[0] - 4, b_seg[1] - 2, b_seg[2] + 4, b_seg[3] + 2),
                "params": (b_tv[0] + 4, b_seg[3] + 4, b_tv[2] - 4, b_tv[3] - 4),
                "buttons": b_bf,
                "canvas": (b_cf[0] + 4, b_cf[1] + 4, b_cf[2] - 4, b_pbc[1] - 6),
                "views": b_pbc,
            }

        def build_steps(hwnd):
            steps = []

            def add_step(label, prep_fn, trigger_plot_fn, out_name, extra_fn=None):
                steps.append((label, prep_fn, trigger_plot_fn, out_name, extra_fn))

            if rollpath_only:
                add_step(
                    "tab4:rollpath",
                    lambda: (
                        mw.tabview.set(mw.current_language["tabview_4"]),
                        mw.tab4_sub_tabview.set(mw.current_language["tab4_subtab_2"]),
                        mw.on_tab_change(),
                    ),
                    lambda cb: mw.plot_window_4("", on_complete=cb),
                    "ui_tab4_rollpath.png",
                )
                return steps

            views = [
                ("view_1_load_plot.png", "import_dxf"),
                ("view_2_interval_change.png", "interval_change"),
                ("view_3_fit_arcs.png", "fit_arcs"),
                ("view_4_interference.png", "interference"),
                ("view_5_dress_plot.png", "dress"),
                ("view_6_simulate_plot.png", "simulator_calc"),
            ]
            for i, (fname, act) in enumerate(views):
                def _prep(first=(i == 0)):
                    if first:
                        mw.tabview.set(mw.current_language["tabview_1"])
                        mw.on_tab_change()
                def _plot(cb, action=act):
                    return mw.plot_window_1(action, on_complete=cb)
                def _extra(raw_path, do_tab1=(act == "simulator_calc")):
                    if do_tab1:
                        tab1_path = os.path.join(IMAGES_DIR, "ui_tab1_basic_params.png")
                        shutil.copy2(raw_path, tab1_path)
                        print("[Captured] ui_tab1_basic_params.png (from view_6)", flush=True)
                        boxes = measure_boxes(hwnd)
                        annotate_overview_from_widgets(
                            tab1_path,
                            os.path.join(IMAGES_DIR, "ui_overview_annotated.png"),
                            boxes,
                        )
                add_step(f"view:{act}", _prep, _plot, fname, _extra)

            add_step(
                "tab2:init_config",
                lambda: (
                    mw.tabview.set(mw.current_language["tabview_2"]),
                    mw.tab2_sub_tabview.set(mw.current_language["tab2_subtab_1"]),
                    mw.on_tab_change(),
                ),
                lambda cb: mw.plot_window_1("simulator_calc", on_complete=cb),
                "ui_tab2_subtab1_init_config.png",
            )
            add_step(
                "tab2:program_data",
                lambda: (
                    mw.tab2_sub_tabview.set(mw.current_language["tab2_subtab_2"]),
                    mw.on_tab_change(),
                ),
                lambda cb: mw.plot_window_1("simulator_calc", on_complete=cb),
                "ui_tab2_subtab2_program_data.png",
            )
            add_step(
                "tab4:rollpath",
                lambda: (
                    mw.tabview.set(mw.current_language["tabview_4"]),
                    mw.tab4_sub_tabview.set(mw.current_language["tab4_subtab_2"]),
                    mw.on_tab_change(),
                ),
                lambda cb: mw.plot_window_4("", on_complete=cb),
                "ui_tab4_rollpath.png",
            )
            return steps

        def start_state_machine():
            if not mw.plot_window_loaded:
                mw.root.after(150, start_state_machine)
                return

            hwnd = ctypes.windll.user32.GetParent(mw.root.winfo_id()) or mw.root.winfo_id()
            steps = build_steps(hwnd)
            idx_box = [0]

            def run_step():
                i = idx_box[0]
                if i >= len(steps):
                    print("[DONE] All v3.24.2 screenshots captured!", flush=True)
                    mw.root.after(200, mw.root.destroy)
                    return

                label, prep_fn, trigger_plot_fn, out_name, extra_fn = steps[i]
                print(f"[STEP {i+1}/{len(steps)}] {label} -> {out_name}", flush=True)
                try:
                    prep_fn()
                except Exception:
                    traceback.print_exc()

                def after_prep():
                    done_flag = [False]
                    def _on_plot_done():
                        if done_flag[0]:
                            return
                        done_flag[0] = True
                        def _do_cap():
                            out_path = os.path.join(IMAGES_DIR, out_name)
                            try:
                                mw.root.update_idletasks()
                                capture_window(hwnd, out_path)
                                if extra_fn:
                                    extra_fn(out_path)
                            except Exception:
                                traceback.print_exc()
                            idx_box[0] += 1
                            mw.root.after(150, run_step)
                        mw.root.after(650, _do_cap)

                    wd_id = mw.root.after(15000, lambda: (print(f"[WARN] timeout on {label}", flush=True), _on_plot_done()))
                    try:
                        started = trigger_plot_fn(lambda: (mw.root.after_cancel(wd_id), _on_plot_done()))
                        if not started:
                            mw.root.after_cancel(wd_id)
                            _on_plot_done()
                    except Exception:
                        traceback.print_exc()
                        mw.root.after_cancel(wd_id)
                        _on_plot_done()

                mw.root.after(400, after_prep)

            mw.root.after(900, run_step)

        def _kick_once():
            while getattr(mw, "root", None) is None or not mw.plot_window_loaded:
                time.sleep(0.1)
            mw.root.after(600, start_state_machine)

        threading.Thread(target=_kick_once, daemon=True).start()
        mw.show_main_window()
    finally:
        restore_user_configs(backups)


def run_cleanup():
    if os.path.exists(WS):
        shutil.rmtree(WS)
        print(f"[Cleanup] Removed {WS}", flush=True)
    else:
        print(f"[Cleanup] {WS} already absent.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prep", action="store_true")
    parser.add_argument("--prep-rollpath", action="store_true")
    parser.add_argument("--login", action="store_true")
    parser.add_argument("--main", action="store_true")
    parser.add_argument("--rollpath", action="store_true")
    parser.add_argument("--cleanup", action="store_true")
    args = parser.parse_args()
    if args.prep:
        run_prep()
    elif args.prep_rollpath:
        run_prep_rollpath_only()
    elif args.login:
        run_login_mode()
    elif args.main or args.rollpath:
        run_main_mode(rollpath_only=args.rollpath)
    elif args.cleanup:
        run_cleanup()
    else:
        print("Specify --prep, --login, --main, or --cleanup")
