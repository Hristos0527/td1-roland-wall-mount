#!/usr/bin/env python3
"""Generate mobile-friendly preview diagrams for TD-1 wall bracket."""

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Wedge
from matplotlib.lines import Line2D

OUT = Path(__file__).resolve().parent.parent / "preview"
OUT.mkdir(exist_ok=True)

# Scale: mm to plot units
WALL_X = 0
PLATE_W, PLATE_H, PLATE_T = 100, 72, 6
ARM_LEN, ARM_W, ARM_H = 130, 30, 24
PIPE_OD = 25.4
CLAMP_SHELL = 7
Y_CENTER = 50


def draw_wall(ax, height=140):
    ax.add_patch(Rectangle((-18, 0), 16, height, facecolor="#d0d4dc", edgecolor="#6b7280", lw=1.5))
    ax.text(-10, height - 8, "FAL", ha="center", va="top", fontsize=11, color="#374151", rotation=90)


def draw_hinge_symbol(ax, x, y, size=14):
    ax.add_patch(Wedge((x, y), size, 200, 340, width=size * 0.55, facecolor="#f59e0b", edgecolor="#b45309", lw=1.2))
    ax.plot([x, x], [y - size, y + size], color="#b45309", lw=2)


def draw_plate_side(ax, x0, y0):
    ax.add_patch(Rectangle((x0, y0), PLATE_W, PLATE_T, facecolor="#3b82f6", edgecolor="#1d4ed8", lw=1.5))
    ax.text(x0 + PLATE_W / 2, y0 + PLATE_T / 2, "Fal lemez", ha="center", va="center", fontsize=8, color="white")


def draw_arm_side(ax, x0, y0):
    ax.add_patch(Rectangle((x0, y0), ARM_LEN, ARM_H, facecolor="#60a5fa", edgecolor="#1d4ed8", lw=1.5))
    clamp_x = x0 + ARM_LEN - 8
    clamp_y = y0 - (PIPE_OD / 2 + CLAMP_SHELL)
    clamp_w = CLAMP_SHELL + PIPE_OD / 2 + 4
    clamp_h = PIPE_OD + 2 * CLAMP_SHELL
    ax.add_patch(Rectangle((clamp_x, clamp_y), clamp_w, clamp_h + ARM_H, facecolor="#93c5fd", edgecolor="#1d4ed8", lw=1.2))
    pipe_cy = y0 + ARM_H / 2
    ax.add_patch(Circle((clamp_x + clamp_w / 2, pipe_cy), PIPE_OD / 2, facecolor="white", edgecolor="#1e40af", lw=2))
    ax.text(x0 + ARM_LEN / 2, y0 + ARM_H + 10, "Kar + csőbilincs", ha="center", fontsize=9, color="#1e40af")


def draw_pipe_horizontal(ax, x0, y0, length=200):
    ax.add_patch(Rectangle((x0, y0 - PIPE_OD / 2), length, PIPE_OD, facecolor="#e5e7eb", edgecolor="#4b5563", lw=2))
    ax.text(x0 + length / 2, y0 + 18, "Horizontális cső (Pipe A/B)", ha="center", fontsize=9, color="#374151")


def draw_floor(ax, y=0, x1=-25, x2=320):
    ax.plot([x1, x2], [y, y], color="#374151", lw=2)
    ax.text(x2 - 15, y - 8, "padló", fontsize=8, color="#6b7280", ha="right")


def draw_drum_pad(ax, x, y, w, h, label="", color="#fbbf24", edge="#b45309"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=2",
                                facecolor=color, edgecolor=edge, lw=1.5))
    if label:
        ax.text(x, y, label, ha="center", va="center", fontsize=7, color="#78350f", fontweight="bold")


def draw_cymbal(ax, x, y, r, label=""):
    ax.add_patch(Circle((x, y), r, facecolor="#e2e8f0", edgecolor="#64748b", lw=1.5))
    ax.add_patch(Circle((x, y), r * 0.35, facecolor="#cbd5e1", edgecolor="#94a3b8", lw=0.8))
    if label:
        ax.text(x, y - r - 8, label, ha="center", fontsize=7, color="#475569")


def draw_module(ax, x, y, w=22, h=14):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", facecolor="#1e293b", edgecolor="#0f172a", lw=1.2))
    ax.text(x + w / 2, y + h / 2, "TD-1", ha="center", va="center", fontsize=6, color="white", fontweight="bold")


def draw_pedal(ax, x, y, label):
    ax.add_patch(FancyBboxPatch((x - 10, y - 4), 20, 8, boxstyle="round,pad=0.01", facecolor="#94a3b8", edgecolor="#475569", lw=1))
    ax.text(x, y - 12, label, ha="center", fontsize=7, color="#475569")


def draw_throne(ax, x, y):
    ax.add_patch(Circle((x, y), 14, facecolor="#64748b", edgecolor="#334155", lw=1.2))
    ax.add_patch(Circle((x, y), 5, facecolor="#475569"))
    ax.text(x, y - 22, "szék", ha="center", fontsize=7, color="#475569")


def draw_wall_arm(ax, hinge_x, hinge_y, arm_len, angle_deg, label=""):
    """Foldable wall arm: 0° = into room, 90° = up along wall."""
    rad = math.radians(angle_deg)
    ex = hinge_x + arm_len * math.cos(rad)
    ey = hinge_y + arm_len * math.sin(rad)
    ax.plot([hinge_x, ex], [hinge_y, ey], color="#2563eb", lw=10, solid_capstyle="round", zorder=3)
    ax.add_patch(Circle((hinge_x, hinge_y), 7, facecolor="#f59e0b", edgecolor="#b45309", lw=2, zorder=4))
    ax.text(hinge_x - 12, hinge_y, "csukó", fontsize=7, color="#b45309", rotation=90, va="center")
    # pipe clamp block at arm end
    px, py = ex, ey
    ax.add_patch(Rectangle((px - 4, py - 10), 8, 20, facecolor="#60a5fa", edgecolor="#1d4ed8", lw=1.2, zorder=3))
    if label:
        ax.text(px + 14, py, label, fontsize=8, color="#1e40af", va="center")
    return ex, ey


def draw_cross_rod(ax, x0, y0, x1, y1, label=""):
    ax.plot([x0, x1], [y0, y1], color="#4b5563", lw=6, solid_capstyle="round", zorder=2)
    if label:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        ax.text(mx, my + 14, label, ha="center", fontsize=8, color="#374151", fontweight="bold")


def draw_guest_bed(ax, x, y, w=120, h=35, label="vendégágy", color="#a78bfa"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=4",
                                facecolor=color, edgecolor="#6d28d9", lw=2, alpha=0.85))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=9, color="#4c1d95", fontweight="bold")


def fig_use_case_playing():
    """Two wall arms hold cross rods — NO center spine, NO feet."""
    fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
    ax.set_xlim(-40, 360)
    ax.set_ylim(-30, 150)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(
        "JÁTÉK — két fali kar tartja a keresztirányú rudakat (nincs középső láb)",
        fontsize=13, fontweight="bold", pad=12,
    )

    draw_wall(ax, height=145)
    draw_floor(ax, 0, -35, 350)
    ax.text(-28, 75, "FAL", fontsize=10, color="#374151", rotation=90)

    # Upper arm + cymbal cross rod
    hx, hy = 8, 105
    ex, ey = draw_wall_arm(ax, hx, hy, 55, 0, "felső kar")
    draw_cross_rod(ax, ex, ey, 280, ey + 15, "keresztirányú rúd — cintányér")
    draw_cymbal(ax, 240, ey + 22, 14, "crash")
    draw_cymbal(ax, 270, ey + 12, 12, "ride")

    # Lower arm + snare/tom rod
    hx2, hy2 = 8, 58
    ex2, ey2 = draw_wall_arm(ax, hx2, hy2, 50, 0, "alsó kar")
    draw_cross_rod(ax, ex2, ey2, 250, ey2, "keresztirányú rúd — snare / tom")
    draw_drum_pad(ax, 200, ey2 - 8, 20, 14, "snare")
    draw_drum_pad(ax, 230, ey2 - 5, 14, 12, "tom")

    # REMOVED center spine
    ax.plot([120, 120], [20, 95], color="#dc2626", lw=2, linestyle="--")
    ax.text(125, 60, "Pipe C + láb\nKIVEVE", fontsize=9, color="#dc2626", fontweight="bold")

    draw_pedal(ax, 140, 8, "kick / HH pedál")
    ax.text(140, -18, "pedálok a földön (kick pad)", ha="center", fontsize=8, color="#6b7280")

    # Guest bed stored folded against wall (low)
    draw_guest_bed(ax, 25, 5, 90, 22, "vendégágy\n(összecsukva)", color="#c4b5fd")

    ax.add_patch(FancyBboxPatch((10, 125), 320, 18, boxstyle="round", facecolor="#ecfdf5", edgecolor="#059669", lw=1.5))
    ax.text(165, 134, "Nincs álló gerinc a szoba közepén — a fal melletti sáv szabad", ha="center", fontsize=9, color="#047857")

    fig.tight_layout()
    fig.savefig(OUT / "20_use_case_playing.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_use_case_stowed_guest_bed():
    """Folded arms — floor clear, guest bed pulled out."""
    fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
    ax.set_xlim(-40, 360)
    ax.set_ylim(-30, 150)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(
        "ÖSSZECSUKVA — fali karok felhajtva, vendégágy kihúzható alá / a szabad helyre",
        fontsize=13, fontweight="bold", pad=12,
    )

    draw_wall(ax, height=145)
    draw_floor(ax, 0, -35, 350)

    # Arms folded UP along wall (90°)
    draw_wall_arm(ax, 8, 40, 55, 90, "")
    draw_wall_arm(ax, 8, 75, 50, 90, "")

    # Cross rods along wall (folded with arms)
    ax.plot([12, 12], [35, 130], color="#4b5563", lw=6)
    ax.text(22, 100, "rudak a\nfal mellett", fontsize=8, color="#4b5563")

    # Guest bed PULLED OUT into room
    draw_guest_bed(ax, 80, 8, 200, 32, "vendégágy kihúzva")
    ax.annotate("", xy=(180, 45), xytext=(50, 45), arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=2.5))
    ax.text(115, 52, "kihúzás", ha="center", fontsize=9, color="#7c3aed", fontweight="bold")

    ax.add_patch(FancyBboxPatch((55, 5), 250, 38, fill=False, edgecolor="#7c3aed", lw=2, linestyle=":"))
    ax.text(170, -12, "teljes padló szabad — nincs állvány láb", ha="center", fontsize=10, color="#6d28d9", fontweight="bold")

    ax.add_patch(FancyBboxPatch((10, 125), 330, 18, boxstyle="round", facecolor="#fef3c7", edgecolor="#d97706", lw=1.5))
    ax.text(170, 134, "Cél: dobolás után felhajtod → vendégágy befér", ha="center", fontsize=9, color="#92400e")

    fig.tight_layout()
    fig.savefig(OUT / "21_use_case_stowed_guest_bed.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_use_case_wall_arms_diagram():
    """Technical: what you print and mount (2× bracket)."""
    fig, ax = plt.subplots(figsize=(10, 8), dpi=150)
    ax.set_xlim(-30, 200)
    ax.set_ylim(-20, 180)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Mit szerelsz a falra (2× nyomtatott konzol)", fontsize=13, fontweight="bold", pad=12)

    draw_wall(ax, height=170)
    ax.text(-22, 90, "FAL", fontsize=11, rotation=90, color="#374151")

    # Upper bracket set
    y1 = 110
    draw_plate_side(ax, 0, y1 - 3)
    draw_hinge_symbol(ax, PLATE_W, y1)
    ax.plot([PLATE_W, PLATE_W + 70], [y1, y1], color="#2563eb", lw=8)
    ax.plot([PLATE_W + 70, 170], [y1, y1 + 8], color="#4b5563", lw=5)
    ax.text(120, y1 + 22, "felső keresztirányú rúd", ha="center", fontsize=8, color="#374151")

    # Lower bracket set
    y2 = 55
    draw_plate_side(ax, 0, y2 - 3)
    draw_hinge_symbol(ax, PLATE_W, y2)
    ax.plot([PLATE_W, PLATE_W + 65], [y2, y2], color="#2563eb", lw=8)
    ax.plot([PLATE_W + 65, 160], [y2, y2], color="#4b5563", lw=5)
    ax.text(115, y2 + 18, "alsó keresztirányú rúd", ha="center", fontsize=8, color="#374151")

    ax.plot([90, 90], [30, 140], color="#dc2626", lw=2, linestyle="--")
    ax.text(95, 85, "Pipe C\nNINCS", fontsize=10, color="#dc2626", fontweight="bold")

    ax.text(100, 10, "× 2 nyomtatott konzol (felső + alsó rúd)\n+ fém csukópánt gerendába", ha="center", fontsize=9, color="#047857")

    fig.tight_layout()
    fig.savefig(OUT / "22_use_case_wall_arms_diagram.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_full_kit_mockup_side():
    """TD-1K-style full kit side elevation mockup with wall bracket."""
    fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
    ax.set_xlim(-35, 340)
    ax.set_ylim(-25, 145)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("TELJES MOCKUP — TD-1K oldalnézet (fal konzol + dob)", fontsize=14, fontweight="bold", pad=14)

    draw_floor(ax, 0)
    draw_wall(ax, height=140)

    # Bracket ~95 cm scaled to y~95
    bracket_y = 72
    plate_y = bracket_y - PLATE_T / 2
    draw_plate_side(ax, WALL_X, plate_y)
    draw_hinge_symbol(ax, WALL_X + PLATE_W, bracket_y)
    arm_x = WALL_X + PLATE_W
    arm_y = bracket_y - ARM_H / 2
    draw_arm_side(ax, arm_x, arm_y)

    pipe_x = arm_x + ARM_LEN - 25
    # Upper horizontal (cymbal bar)
    ax.plot([pipe_x, 300], [105, 105], color="#4b5563", lw=5, solid_capstyle="round")
    ax.text(200, 112, "felső cső — cintányér", ha="center", fontsize=8, color="#374151")
    # Lower horizontal (snare/tom bar)
    ax.plot([pipe_x, 280], [55, 55], color="#4b5563", lw=5, solid_capstyle="round")
    ax.text(180, 62, "alsó cső — snare / tom", ha="center", fontsize=8, color="#374151")

    # Vertical connector between bars (short stub)
    ax.plot([pipe_x + 30, pipe_x + 30], [55, 105], color="#9ca3af", lw=2, linestyle="--")

    # Cymbals
    draw_cymbal(ax, 250, 118, 14, "crash")
    draw_cymbal(ax, 290, 108, 12, "ride")
    draw_cymbal(ax, 200, 115, 11, "hi-hat")

    # Toms (stacked on lower bar)
    draw_drum_pad(ax, 220, 48, 18, 14, "tom3", color="#fcd34d")
    draw_drum_pad(ax, 195, 52, 16, 13, "tom2", color="#fde68a")
    draw_drum_pad(ax, 170, 50, 16, 13, "tom1", color="#fde68a")

    # Snare
    draw_drum_pad(ax, 140, 42, 22, 16, "snare", color="#f59e0b")

    # Module
    draw_module(ax, 115, 95)

    # Kick (floor)
    draw_drum_pad(ax, 95, 18, 28, 20, "kick*", color="#fca5a5", edge="#dc2626")
    ax.text(95, 5, "*KV: KD-9 a vázn", ha="center", fontsize=7, color="#dc2626")

    # Pedals
    draw_pedal(ax, 130, 8, "hi-hat")
    draw_pedal(ax, 75, 8, "kick")

    # Player / throne
    draw_throne(ax, 155, -8)

    ax.text(310, 130, "FAL", fontsize=9, color="#6b7280", rotation=90)
    ax.add_patch(FancyBboxPatch((5, 125), 130, 12, boxstyle="round", facecolor="#ecfdf5", edgecolor="#059669", lw=1))
    ax.text(70, 131, "Nincs álló középső gerinc — csak fal konzol", ha="center", fontsize=8, color="#047857")

    fig.tight_layout()
    fig.savefig(OUT / "00_mockup_hero_side.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_full_kit_mockup_room():
    """Top-down room mockup — full TD-1K layout."""
    fig, ax = plt.subplots(figsize=(11, 8), dpi=150)
    ax.set_xlim(-50, 350)
    ax.set_ylim(-150, 150)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("TELJES MOCKUP — felülnézet (szoba + TD-1K dob)", fontsize=14, fontweight="bold", pad=14)

    # Room outline hint
    ax.add_patch(Rectangle((-40, -140), 380, 280, fill=False, edgecolor="#e5e7eb", lw=2, linestyle="--"))
    ax.text(150, 135, "szoba", ha="center", fontsize=9, color="#9ca3af")

    # Wall
    ax.add_patch(Rectangle((-40, -130), 18, 260, facecolor="#d1d5db", edgecolor="#6b7280", lw=2))
    ax.text(-31, 120, "FAL", ha="center", fontsize=10, color="#374151", rotation=90)

    # Bracket
    _draw_bracket_symbol(ax, -22, 0, 45)
    ax.add_patch(Rectangle((-22, -36), 22, 72, facecolor="#3b82f6", edgecolor="#1d4ed8", alpha=0.3))

    # Rack pipes (top view = lines)
    ax.plot([0, 280], [0, 0], color="#4b5563", lw=5)  # main horizontal
    ax.plot([80, 80], [-70, 70], color="#4b5563", lw=4)  # cross toward player

    # Hi-hat left
    draw_cymbal(ax, 60, 55, 16, "hi-hat")
    # Crash / ride right
    draw_cymbal(ax, 220, 40, 15, "crash")
    draw_cymbal(ax, 260, -20, 14, "ride")

    # Toms along cross bar
    for x, lab in [(100, "tom1"), (130, "tom2"), (160, "tom3")]:
        draw_drum_pad(ax, x, -35, 16, 14, lab)

    # Snare
    draw_drum_pad(ax, 90, -70, 22, 16, "snare")

    # Module
    draw_module(ax, 25, 25, 24, 16)

    # Kick
    draw_drum_pad(ax, 50, -110, 30, 22, "kick", color="#fca5a5", edge="#dc2626")

    # Pedals
    draw_pedal(ax, 70, -125, "HH")
    draw_pedal(ax, 35, -125, "kick")

    # Throne + player
    draw_throne(ax, 120, -95)
    ax.add_patch(FancyBboxPatch((100, -75), 50, 35, boxstyle="round", facecolor="#bfdbfe", edgecolor="#3b82f6", alpha=0.5, lw=1))
    ax.text(125, -57, "dobos", ha="center", fontsize=8, color="#1d4ed8")

    # Footprint
    ax.add_patch(Rectangle((0, -120), 280, 130, fill=False, edgecolor="#059669", lw=2, linestyle=":"))
    ax.text(140, -128, "~1000 × 1200 mm (teljes setup)", ha="center", fontsize=8, color="#059669")

    ax.annotate("", xy=(200, 0), xytext=(50, 0), arrowprops=dict(arrowstyle="->", color="#059669", lw=2))
    ax.text(125, 15, "kifordul a szobába", ha="center", fontsize=9, color="#059669")

    fig.tight_layout()
    fig.savefig(OUT / "13_full_kit_mockup_room.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_full_kit_mockup_folded():
    """Side view folded with kit elements tucked to wall."""
    fig, ax = plt.subplots(figsize=(10, 7), dpi=150)
    ax.set_xlim(-35, 90)
    ax.set_ylim(-25, 160)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("MOCKUP — felhajtva (dob a fal mellett)", fontsize=13, fontweight="bold", pad=12)

    draw_floor(ax, 0, -30, 85)
    draw_wall(ax, height=155)

    hinge_x = WALL_X + PLATE_W
    hinge_y = 80
    ax.add_patch(Rectangle((WALL_X, hinge_y - PLATE_T / 2), PLATE_W, PLATE_T, facecolor="#3b82f6", edgecolor="#1d4ed8"))
    draw_hinge_symbol(ax, hinge_x, hinge_y)
    ax.add_patch(Rectangle((hinge_x - ARM_W / 2, hinge_y), ARM_W, ARM_LEN, facecolor="#60a5fa", edgecolor="#1d4ed8"))

    # Pads stacked along wall (simplified)
    for i, (y, lab) in enumerate([(130, "cym"), (105, "tom"), (80, "snare")]):
        draw_drum_pad(ax, hinge_x, y, 18, 12, lab, color="#fde68a")
    ax.text(hinge_x + 28, 100, "felhajtva", ha="left", fontsize=9, color="#059669")

    draw_pedal(ax, 45, 8, "pedálok")
    ax.text(45, -15, "kick/pedál: földön", ha="center", fontsize=8, color="#6b7280")

    fig.tight_layout()
    fig.savefig(OUT / "14_full_kit_mockup_folded.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_side_playing():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=150)
    ax.set_xlim(-30, 280)
    ax.set_ylim(-20, 120)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Oldalnézet — játék pozíció (cső kinyitva)", fontsize=13, fontweight="bold", pad=12)

    draw_wall(ax)
    plate_y = Y_CENTER - PLATE_T / 2
    draw_plate_side(ax, WALL_X, plate_y)
    draw_hinge_symbol(ax, WALL_X + PLATE_W, Y_CENTER)

    arm_x = WALL_X + PLATE_W
    arm_y = Y_CENTER - ARM_H / 2
    draw_arm_side(ax, arm_x, arm_y)

    pipe_x = arm_x + ARM_LEN - 20
    draw_pipe_horizontal(ax, pipe_x, Y_CENTER, 170)

    ax.annotate("", xy=(pipe_x + 80, Y_CENTER + 35), xytext=(pipe_x + 20, Y_CENTER + 35),
                arrowprops=dict(arrowstyle="->", color="#059669", lw=2))
    ax.text(pipe_x + 50, Y_CENTER + 42, "szabadon kifordul", ha="center", fontsize=8, color="#059669")

    ax.annotate("", xy=(WALL_X - 5, 20), xytext=(WALL_X - 5, 90),
                arrowprops=dict(arrowstyle="<->", color="#6b7280", lw=1.5))
    ax.text(-28, 55, "magasság\nállítás", ha="center", fontsize=8, color="#6b7280")

    fig.tight_layout()
    fig.savefig(OUT / "01_side_playing.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_side_folded():
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=150)
    ax.set_xlim(-30, 120)
    ax.set_ylim(-20, 160)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Oldalnézet — felhajtva (a fal mellett)", fontsize=13, fontweight="bold", pad=12)

    draw_wall(ax, height=160)

    # Rotated arm upward along wall
    hinge_x = WALL_X + PLATE_W
    hinge_y = Y_CENTER

    ax.add_patch(Rectangle((WALL_X, hinge_y - PLATE_T / 2), PLATE_W, PLATE_T, facecolor="#3b82f6", edgecolor="#1d4ed8", lw=1.5))
    draw_hinge_symbol(ax, hinge_x, hinge_y)

    # Arm vertical
    ax.add_patch(Rectangle((hinge_x - ARM_W / 2, hinge_y), ARM_W, ARM_LEN, facecolor="#60a5fa", edgecolor="#1d4ed8", lw=1.5))
    ax.text(hinge_x, hinge_y + ARM_LEN / 2, "Kar", ha="center", va="center", rotation=90, fontsize=9, color="#1e40af")

    clamp_y = hinge_y + ARM_LEN - 8
    ax.add_patch(Rectangle((hinge_x - (PIPE_OD / 2 + CLAMP_SHELL), clamp_y), PIPE_OD + 2 * CLAMP_SHELL, 20, facecolor="#93c5fd", edgecolor="#1d4ed8", lw=1.2))
    ax.add_patch(Circle((hinge_x, clamp_y + 10), PIPE_OD / 2, facecolor="white", edgecolor="#1e40af", lw=2))

  # pipe along wall
    ax.add_patch(Rectangle((hinge_x - PIPE_OD / 2, clamp_y - 60), PIPE_OD, 55, facecolor="#e5e7eb", edgecolor="#4b5563", lw=2))

    ax.text(55, 145, "Felhajtva: kevesebb hely", ha="center", fontsize=10, color="#059669", style="italic")

    fig.tight_layout()
    fig.savefig(OUT / "02_side_folded.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_top_view():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.set_xlim(-40, 320)
    ax.set_ylim(-120, 120)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Felülnézet — hogyan áll a szobában", fontsize=13, fontweight="bold", pad=12)

    draw_wall(ax, height=200)
    ax.plot([-18, -18], [-100, 100], color="#6b7280", lw=3)

    plate_y = -PLATE_H / 2
    ax.add_patch(Rectangle((WALL_X, plate_y), PLATE_W, PLATE_H, facecolor="#3b82f6", edgecolor="#1d4ed8", lw=1.5))
    ax.text(WALL_X + PLATE_W / 2, 0, "Lemez", ha="center", va="center", fontsize=8, color="white")

    arm_x = WALL_X + PLATE_W
    ax.add_patch(Rectangle((arm_x, -ARM_W / 2), ARM_LEN, ARM_W, facecolor="#60a5fa", edgecolor="#1d4ed8", lw=1.5))

    pipe_start = arm_x + ARM_LEN - 25
    ax.add_patch(Rectangle((pipe_start, -PIPE_OD / 2), 200, PIPE_OD, facecolor="#e5e7eb", edgecolor="#4b5563", lw=2))
    ax.add_patch(Rectangle((pipe_start + 40, -70), PIPE_OD, 140, facecolor="#e5e7eb", edgecolor="#4b5563", lw=2, angle=0))
    ax.plot([pipe_start + 52, pipe_start + 52], [-70, 70], color="#4b5563", lw=2)

    ax.add_patch(Circle((pipe_start + 180, 0), 22, facecolor="#fef3c7", edgecolor="#d97706", lw=1.5))
    ax.text(pipe_start + 180, 0, "padok", ha="center", va="center", fontsize=7)
    ax.add_patch(Circle((pipe_start + 52, 55), 18, facecolor="#fde68a", edgecolor="#d97706", lw=1.2))
    ax.add_patch(Circle((pipe_start + 52, -55), 18, facecolor="#fde68a", edgecolor="#d97706", lw=1.2))

    ax.annotate("", xy=(arm_x + ARM_LEN + 100, 0), xytext=(arm_x + 10, 0),
                arrowprops=dict(arrowstyle="->", color="#059669", lw=2))
    ax.text(arm_x + ARM_LEN + 55, 12, "szoba közepébe nyílik ki", ha="center", fontsize=9, color="#059669")

    ax.text(200, -105, "Kick / pedál továbbra is a földön", ha="center", fontsize=9, color="#6b7280")

    fig.tight_layout()
    fig.savefig(OUT / "03_top_view.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_parts():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=150)
    ax.set_xlim(0, 300)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.set_title("Nyomtatandó darabok (30×30 cm asztalra)", fontsize=13, fontweight="bold", pad=12)

    items = [
        (10, 55, 100, 72, "#3b82f6", "hinge_plate\n100×72 mm"),
        (120, 60, 130, 30, "#60a5fa", "arm_clamp_upper\n255×54 mm"),
        (10, 10, 48, 24, "#93c5fd", "bilincs alsó\n48×24 mm"),
        (70, 10, 255, 96, "#2563eb", "VAGY egy darab\n255×96 mm"),
    ]
    for x, y, w, h, color, label in items:
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", facecolor=color, edgecolor="#1e3a8a", lw=1.5, alpha=0.9)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=8, color="white", fontweight="bold")

    ax.add_patch(Rectangle((0, 0), 300, 100, fill=False, edgecolor="#9ca3af", lw=2, linestyle="--"))
    ax.text(150, 2, "300 mm nyomtatóasztal", ha="center", fontsize=9, color="#6b7280")

    fig.tight_layout()
    fig.savefig(OUT / "04_print_layout.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _draw_bracket_symbol(ax, wall_x=0, y=0, arm_len=55):
    ax.add_patch(Rectangle((wall_x - 14, y - 35), 14, 70, facecolor="#d0d4dc", edgecolor="#6b7280"))
    ax.add_patch(Rectangle((wall_x, y - 8), 22, 16, facecolor="#3b82f6", edgecolor="#1d4ed8"))
    ax.add_patch(Rectangle((wall_x + 22, y - 5), arm_len, 10, facecolor="#60a5fa", edgecolor="#1d4ed8"))
    ax.add_patch(Wedge((wall_x + 22, y), 8, 200, 340, width=4, facecolor="#f59e0b", edgecolor="#b45309"))


def fig_model_td1k():
    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    ax.set_xlim(-30, 220)
    ax.set_ylim(-100, 100)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("TD-1K — kompakt T-váz", fontsize=11, fontweight="bold")

    _draw_bracket_symbol(ax, 0, 0, 50)
    # Horizontal cross (Pipe A/B) — wall bracket clamps here
    ax.plot([22, 180], [0, 0], color="#4b5563", lw=5, solid_capstyle="round")
    ax.text(100, 12, "Pipe A / B (horizontális, ~25,4 mm)", ha="center", fontsize=8, color="#374151")
    # Short stub Pipe C removed — optional T-joint only
    ax.plot([70, 70], [0, 35], color="#9ca3af", lw=3, linestyle="--")
    ax.text(70, 42, "Pipe C stub\n(nem ér a földet)", ha="center", fontsize=7, color="#6b7280")
    # Pads
    for x, y in [(120, 0), (150, 45), (150, -45)]:
        ax.add_patch(Circle((x, y), 12, facecolor="#fde68a", edgecolor="#d97706"))
    ax.text(180, -85, "1 fal konzol · lábak nélkül\n800×700 mm alaprajz", fontsize=8, color="#059669")
    ax.text(180, 75, "Kick/pedál: földön", fontsize=8, color="#6b7280")
    fig.tight_layout()
    fig.savefig(OUT / "09_model_td1k.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_model_td1kv():
    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    ax.set_xlim(-30, 240)
    ax.set_ylim(-120, 100)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("TD-1KV — kick pad (KD-9) a vázn", fontsize=11, fontweight="bold")

    _draw_bracket_symbol(ax, 0, 10, 55)
    ax.plot([22, 200], [10, 10], color="#4b5563", lw=5)
    ax.text(110, 24, "Horizontális cső (~25,4 mm)", ha="center", fontsize=8)
    # Kick pad tower left
    ax.add_patch(Rectangle((35, -90), 28, 55, facecolor="#fca5a5", edgecolor="#dc2626", lw=1.5))
    ax.text(49, -62, "KD-9\nkick", ha="center", va="center", fontsize=7, color="#991b1b")
    ax.plot([49, 49], [-35, 10], color="#dc2626", lw=3)
    ax.text(49, -105, "Kick pad a vázn — nem falra", ha="center", fontsize=7, color="#dc2626")
    for x, y in [(140, 10), (170, 50), (170, -35)]:
        ax.add_patch(Circle((x, y), 11, facecolor="#fde68a", edgecolor="#d97706"))
    ax.text(200, -100, "1 fal konzol (felső cső)\n~1000×1200 mm", fontsize=8, color="#059669")
    fig.tight_layout()
    fig.savefig(OUT / "10_model_td1kv.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_model_td1dmk():
    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    ax.set_xlim(-30, 260)
    ax.set_ylim(-110, 110)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("TD-1DMK — négyoszlopos rack", fontsize=11, fontweight="bold")

    # Four posts (front pair dashed = floor, back pair wall)
    for x in [60, 200]:
        ax.plot([x, x], [-80, 60], color="#9ca3af", lw=2, linestyle="--")
    ax.plot([60, 200], [60, 60], color="#4b5563", lw=4)
    ax.plot([60, 200], [-20, -20], color="#4b5563", lw=4)
    ax.text(130, 72, "Straight pipe L / R (~38,1 mm!)", ha="center", fontsize=8, color="#374151")
    # Wall brackets on back
    _draw_bracket_symbol(ax, -5, 60, 40)
    _draw_bracket_symbol(ax, -5, -20, 40)
    ax.text(-22, 45, "FAL", fontsize=8, color="#374151", rotation=90)
    ax.text(130, -95, "2 fal konzol ajánlott\n38 mm bilincs kell (nem 25 mm!)", fontsize=8, color="#dc2626")
    ax.plot([200, 230], [30, 30], color="#4b5563", lw=4)
    ax.add_patch(Circle((240, 30), 10, facecolor="#fde68a", edgecolor="#d97706"))
    ax.text(240, 50, "snare pipe", ha="center", fontsize=7)
    ax.text(220, -100, "1200×1100 mm alaprajz", fontsize=8, color="#059669")
    fig.tight_layout()
    fig.savefig(OUT / "11_model_td1dmk.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_model_comparison():
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.5), dpi=150)
    models = [
        ("TD-1K", "09_model_td1k.png", "1 konzol · 25,4 mm"),
        ("TD-1KV", "10_model_td1kv.png", "1 konzol · kick a vázn"),
        ("TD-1DMK", "11_model_td1dmk.png", "2 konzol · 38,1 mm"),
    ]
    for ax, (name, _, note) in zip(axes, models):
        ax.set_title(f"{name}\n{note}", fontsize=9, fontweight="bold")
        ax.text(0.5, 0.5, "→ lásd nagyítás", ha="center", va="center", transform=ax.transAxes, fontsize=8, color="#6b7280")
        ax.axis("off")
    fig.suptitle("Modell összehasonlítás — fal konzol igény", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "12_model_comparison.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    # Re-build with actual mini diagrams inline
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.5), dpi=150)
    for ax, title in zip(axes, ["TD-1K", "TD-1KV", "TD-1DMK"]):
        ax.set_xlim(-20, 200)
        ax.set_ylim(-80, 80)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=10, fontweight="bold")
        _draw_bracket_symbol(ax, 0, 0, 40)
        ax.plot([22, 160], [0, 0], color="#4b5563", lw=4)
    axes[0].text(80, -60, "1× konzol, 25,4 mm", ha="center", fontsize=8, color="#059669")
    axes[1].add_patch(Rectangle((40, -55), 20, 35, facecolor="#fca5a5", edgecolor="#dc2626"))
    axes[1].text(80, -60, "1× konzol + KD-9 láb", ha="center", fontsize=8, color="#059669")
    axes[2].plot([50, 150], [30, 30], color="#4b5563", lw=3)
    axes[2].plot([50, 150], [-15, -15], color="#4b5563", lw=3)
    _draw_bracket_symbol(axes[2], 0, 30, 30)
    _draw_bracket_symbol(axes[2], 0, -15, 30)
    axes[2].text(80, -60, "2× konzol, 38,1 mm", ha="center", fontsize=8, color="#dc2626")
    fig.suptitle("TD-1K / KV / DMK — fal konzol különbségek", fontsize=11, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "12_model_comparison.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def write_html():
    """PNG-only gallery (no SVG). Prefer PREVIEW.md on GitHub."""
    html = """<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Roland TD-1 fal konzol előnézet</title>
  <style>
    * { box-sizing: border-box; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; margin: 0; padding: 16px; background: #f3f4f6; color: #111; }
    h1 { font-size: 1.25rem; margin: 0 0 8px; }
    p { font-size: 0.9rem; color: #4b5563; margin: 0 0 16px; line-height: 1.45; }
    .card { background: #fff; border-radius: 12px; padding: 12px; margin-bottom: 16px; box-shadow: 0 1px 3px rgba(0,0,0,.08); }
    .card h2 { font-size: 1rem; margin: 0 0 10px; color: #1e40af; }
    img { width: 100%; height: auto; border-radius: 8px; display: block; }
    .legend { font-size: 0.8rem; color: #6b7280; margin-top: 8px; }
  </style>
</head>
<body>
  <h1>Roland TD-1 fal konzol</h1>
  <p>Csak PNG előnézetek. GitHubon: PREVIEW.md</p>

  <div class="card">
    <h2>3D fotoreal — teljes dob mockup</h2>
    <img src="18_photoreal_full_kit_3d.png" alt="Teljes dob 3D">
  </div>

  <div class="card">
    <h2>3D fotoreal — konzol a falon</h2>
    <img src="15_photoreal_bracket_wall.png" alt="Konzol fal">
  </div>

  <div class="card">
    <h2>3D fotoreal — nyomtatott alkatrészek</h2>
    <img src="16_photoreal_parts_hero.png" alt="Alkatrészek">
  </div>

  <div class="card">
    <h2>Mockup oldalnézet</h2>
    <img src="00_mockup_hero_side.png" alt="Mockup oldal">
  </div>

  <div class="card">
    <h2>Mockup felülnézet</h2>
    <img src="13_full_kit_mockup_room.png" alt="Mockup szoba">
  </div>
</body>
</html>
"""
    (OUT / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    fig_use_case_playing()
    fig_use_case_stowed_guest_bed()
    fig_use_case_wall_arms_diagram()
    fig_full_kit_mockup_side()
    fig_full_kit_mockup_room()
    fig_full_kit_mockup_folded()
    fig_side_playing()
    fig_side_folded()
    fig_top_view()
    fig_parts()
    fig_model_td1k()
    fig_model_td1kv()
    fig_model_td1dmk()
    fig_model_comparison()
    write_html()
    print(f"Preview files written to {OUT}")
