import logging
import math
from io import BytesIO

import matplotlib

matplotlib.use("Agg")
matplotlib.set_loglevel("warning")
logging.getLogger("matplotlib").setLevel(logging.WARNING)

import matplotlib.patches as patches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def fmt(value, digits=3):
    text = f"{value:.{digits}f}"
    return text.rstrip("0").rstrip(".") if "." in text else text


def finite(value, default=0.0):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return default
    return value if math.isfinite(value) else default


def cable_curve(span_length, left_height, right_height, sag):
    x = np.linspace(0, span_length, 260)
    chord = left_height + (right_height - left_height) * (x / span_length)
    y = chord - 4 * sag * (x / span_length) * (1 - x / span_length)
    return x, chord, y


def add_dimension(ax, start, end, label, *, label_pos=None, color="#475569", rotation=0):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops={"arrowstyle": "<->", "color": color, "lw": 1.2, "shrinkA": 0, "shrinkB": 0},
    )
    if label_pos is None:
        label_pos = ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
    ax.text(
        label_pos[0],
        label_pos[1],
        label,
        color=color,
        fontsize=9,
        ha="center",
        va="center",
        rotation=rotation,
        bbox={"boxstyle": "round,pad=0.22", "facecolor": "white", "edgecolor": "#cbd5e1", "alpha": 0.96},
    )


def add_support(ax, x, height, span_length):
    support_width = max(span_length * 0.018, 1.1)
    crossarm_width = max(span_length * 0.065, 4.5)
    ax.plot([x, x], [0, height], color="#2563eb", lw=3.0, solid_capstyle="round", zorder=3)
    ax.plot(
        [x - crossarm_width / 2, x + crossarm_width / 2],
        [height, height],
        color="#2563eb",
        lw=3.0,
        solid_capstyle="round",
        zorder=3,
    )
    ax.add_patch(
        patches.Rectangle(
            (x - support_width, -0.18),
            support_width * 2,
            0.36,
            facecolor="#dbeafe",
            edgecolor="#2563eb",
            lw=1.2,
            zorder=4,
        )
    )
    ax.scatter([x], [height], s=36, color="#ffffff", edgecolor="#2563eb", linewidth=1.5, zorder=5)


def generate_span_scheme(cable):
    return generate_span_plot(
        span_length=cable.L,
        pole_height=cable.height,
        sag=cable.S,
        suspended_length=cable.L_cab,
        height_difference=cable.h,
        tension=cable.H,
        cable_weight=cable.Weight,
        ice_weight=cable.Weight_ice,
        wind_load=cable.Weight_wind,
        outer_diameter=cable.Dcab,
        ice_wall_thickness=cable.C,
    )


def generate_span_plot(
    span_length,
    pole_height,
    sag,
    *,
    suspended_length=None,
    height_difference=0.0,
    tension=None,
    cable_weight=None,
    ice_weight=None,
    wind_load=None,
    outer_diameter=None,
    ice_wall_thickness=None,
):
    span_length = max(finite(span_length, 1.0), 1.0)
    pole_height = max(finite(pole_height, 1.0), 0.1)
    sag = max(finite(sag), 0.0)
    height_difference = finite(height_difference)

    left_height = pole_height
    right_height = max(pole_height + height_difference, 0.1)
    max_height = max(left_height, right_height)
    x, chord, cable_y = cable_curve(span_length, left_height, right_height, sag)

    bottom_curve = finite(np.min(cable_y))
    margin_x = max(span_length * 0.15, 12)
    margin_y = max(max_height * 0.18, 3)
    dim_y = min(-margin_y * 0.42, bottom_curve - margin_y * 0.55)
    y_min = min(dim_y - margin_y * 0.30, -1.0)
    y_max = max(max_height + margin_y, np.max(chord) + margin_y)

    fig, ax = plt.subplots(figsize=(11.5, 5.8), dpi=140)
    fig.patch.set_facecolor("#fbfcff")
    ax.set_facecolor("#fbfcff")

    ax.fill_between([-margin_x, span_length + margin_x], y_min, 0, color="#f1f5f9", zorder=0)
    ax.plot([-margin_x, span_length + margin_x], [0, 0], color="#64748b", lw=1.4, zorder=1)
    ax.text(
        span_length + margin_x * 0.72,
        0.24,
        "земля",
        color="#64748b",
        fontsize=9,
        ha="right",
        va="bottom",
    )

    add_support(ax, 0, left_height, span_length)
    add_support(ax, span_length, right_height, span_length)

    ax.plot(x, chord, color="#94a3b8", lw=1.2, ls=(0, (5, 4)), zorder=2, label="линия подвеса")
    if finite(ice_wall_thickness) > 0:
        ax.plot(x, cable_y, color="#93c5fd", lw=9, alpha=0.28, solid_capstyle="round", zorder=3)
    ax.plot(x, cable_y, color="#ff5c00", lw=2.8, solid_capstyle="round", zorder=4, label="кабель")

    mid_x = span_length / 2
    chord_mid = np.interp(mid_x, x, chord)
    cable_mid = np.interp(mid_x, x, cable_y)
    add_dimension(
        ax,
        (mid_x, cable_mid),
        (mid_x, chord_mid),
        f"S = {fmt(sag)} м",
        label_pos=(mid_x + margin_x * 0.18, (cable_mid + chord_mid) / 2),
    )

    add_dimension(
        ax,
        (0, dim_y),
        (span_length, dim_y),
        f"L = {fmt(span_length)} м",
        label_pos=(mid_x, dim_y - margin_y * 0.22),
    )
    ax.plot([0, 0], [dim_y + margin_y * 0.16, 0], color="#cbd5e1", lw=1)
    ax.plot([span_length, span_length], [dim_y + margin_y * 0.16, 0], color="#cbd5e1", lw=1)

    height_dim_x = -margin_x * 0.52
    add_dimension(
        ax,
        (height_dim_x, 0),
        (height_dim_x, left_height),
        f"H = {fmt(left_height)} м",
        label_pos=(height_dim_x - margin_x * 0.10, left_height / 2),
        rotation=90,
    )
    ax.plot([height_dim_x + margin_x * 0.12, 0], [left_height, left_height], color="#cbd5e1", lw=1)

    if abs(height_difference) > 1e-6:
        diff_dim_x = span_length + margin_x * 0.42
        add_dimension(
            ax,
            (diff_dim_x, left_height),
            (diff_dim_x, right_height),
            f"h = {fmt(height_difference)} м",
            label_pos=(diff_dim_x + margin_x * 0.11, (left_height + right_height) / 2),
            rotation=90,
        )

    lowest_index = int(np.argmin(cable_y))
    clearance = cable_y[lowest_index]
    if clearance > 0:
        clearance_x = x[lowest_index] - margin_x * 0.14
        add_dimension(
            ax,
            (clearance_x, 0),
            (clearance_x, clearance),
            f"просвет {fmt(clearance)} м",
            label_pos=(clearance_x - margin_x * 0.10, clearance / 2),
            rotation=90,
            color="#16a34a",
        )

    info_lines = [
        "Автоматическая схема пролета",
        f"Lкаб = {fmt(suspended_length if suspended_length is not None else span_length)} м",
    ]
    if tension is not None:
        info_lines.append(f"Hт = {fmt(tension, 0)} Н")
    if cable_weight is not None:
        info_lines.append(f"q = {fmt(cable_weight)} Н/м")
    if ice_weight is not None:
        info_lines.append(f"qгол = {fmt(ice_weight)} Н/м")
    if wind_load is not None:
        info_lines.append(f"Wветр = {fmt(wind_load)} Н/м")
    if outer_diameter is not None:
        info_lines.append(f"Dкаб = {fmt(outer_diameter)} мм")
    if finite(ice_wall_thickness) > 0:
        info_lines.append(f"Cгол = {fmt(ice_wall_thickness, 1)} мм")

    ax.text(
        0.02,
        0.96,
        "\n".join(info_lines),
        transform=ax.transAxes,
        ha="left",
        va="top",
        color="#0f172a",
        fontsize=9,
        linespacing=1.35,
        bbox={"boxstyle": "round,pad=0.45", "facecolor": "#ffffff", "edgecolor": "#cbd5e1", "alpha": 0.97},
    )
    ax.text(
        0.98,
        0.96,
        "По методике:\nS = qL² / (8Hт)\nLкаб = L + 4/3·(S₁²/L₁ + S₂²/L₂)",
        transform=ax.transAxes,
        ha="right",
        va="top",
        color="#475569",
        fontsize=9,
        linespacing=1.35,
        bbox={"boxstyle": "round,pad=0.45", "facecolor": "#ffffff", "edgecolor": "#e2e8f0", "alpha": 0.94},
    )

    ax.set_title("Схема подвеса кабеля", fontsize=14, color="#111827", weight="bold", pad=12)
    ax.set_xlim(-margin_x, span_length + margin_x)
    ax.set_ylim(y_min, y_max)
    ax.axis("off")

    buf = BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    buf.seek(0)
    return buf
