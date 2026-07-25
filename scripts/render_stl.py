#!/usr/bin/env python3
"""Render STL parts to PNG (headless, matplotlib)."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.collections import PolyCollection
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

ROOT = Path(__file__).resolve().parent.parent
STL_DIR = ROOT / "stl"
OUT = ROOT / "preview"
OUT.mkdir(exist_ok=True)


def load_mesh(path: Path) -> trimesh.Trimesh:
    mesh = trimesh.load(path, force="mesh")
    if isinstance(mesh, trimesh.Scene):
        mesh = trimesh.util.concatenate(tuple(mesh.geometry.values()))
    return mesh


def combine_meshes(paths: list[Path]) -> trimesh.Trimesh:
    meshes = [load_mesh(p) for p in paths]
    return trimesh.util.concatenate(meshes)


def render_mesh(mesh: trimesh.Trimesh, out_path: Path, title: str, elev: float = 25, azim: float = -60):
    fig = plt.figure(figsize=(10, 7), dpi=150)
    ax = fig.add_subplot(111, projection="3d")

    verts = mesh.vertices
    faces = mesh.faces
    polys = verts[faces]
    mesh_collection = Poly3DCollection(polys, alpha=0.95, linewidths=0.15, edgecolor="#1e3a8a")
    mesh_collection.set_facecolor("#60a5fa")
    ax.add_collection3d(mesh_collection)

    mins = verts.min(axis=0)
    maxs = verts.max(axis=0)
    center = (mins + maxs) / 2
    radius = np.max(maxs - mins) / 2

    ax.set_xlim(center[0] - radius, center[0] + radius)
    ax.set_ylim(center[1] - radius, center[1] + radius)
    ax.set_zlim(center[2] - radius, center[2] + radius)
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10)
    ax.set_axis_off()
    ax.set_box_aspect([1, 1, 1])

    fig.tight_layout()
    fig.savefig(out_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def render_assembly():
    """Full bracket assembly: plate + arm upper + clamp lower."""
    plate = load_mesh(STL_DIR / "hinge_plate.stl")
    arm = load_mesh(STL_DIR / "arm_clamp_upper.stl")

    # Match OpenSCAD layout: plate at origin, arm connector overlaps plate right edge
    arm.apply_translation([100 - 14, (72 - 30) / 2, 6])

    lower = load_mesh(STL_DIR / "pipe_clamp_lower_half.stl")
    lower.apply_translation([100, (72 - 30) / 2, 6])

    combined = trimesh.util.concatenate([plate, arm, lower])

    render_mesh(
        combined,
        OUT / "05_stl_render_assembly.png",
        "3D render — összeszerelt konzol (STL)",
        elev=22,
        azim=-55,
    )

    render_mesh(
        combined,
        OUT / "06_stl_render_side.png",
        "3D render — oldalnézet (STL)",
        elev=5,
        azim=-90,
    )

    render_mesh(
        combined,
        OUT / "07_stl_render_top.png",
        "3D render — felülnézet (STL)",
        elev=85,
        azim=-90,
    )


def render_parts_grid():
    parts = [
        ("hinge_plate.stl", "Fal lemez"),
        ("arm_clamp_upper.stl", "Kar + felső bilincs"),
        ("pipe_clamp_lower_half.stl", "Bilincs alsó fél"),
    ]
    fig = plt.figure(figsize=(12, 4), dpi=150)
    for i, (fname, label) in enumerate(parts):
        mesh = load_mesh(STL_DIR / fname)
        ax = fig.add_subplot(1, 3, i + 1, projection="3d")
        polys = mesh.vertices[mesh.faces]
        col = Poly3DCollection(polys, alpha=0.95, linewidths=0.1, edgecolor="#1e3a8a")
        col.set_facecolor("#60a5fa")
        ax.add_collection3d(col)
        verts = mesh.vertices
        mins, maxs = verts.min(axis=0), verts.max(axis=0)
        c = (mins + maxs) / 2
        r = np.max(maxs - mins) / 2 * 1.2
        ax.set_xlim(c[0] - r, c[0] + r)
        ax.set_ylim(c[1] - r, c[1] + r)
        ax.set_zlim(c[2] - r, c[2] + r)
        ax.view_init(elev=25, azim=-55)
        ax.set_title(label, fontsize=10)
        ax.set_axis_off()
        ax.set_box_aspect([1, 1, 1])
    fig.suptitle("Nyomtatandó STL darabok — 3D render", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "08_stl_parts_grid.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    one = STL_DIR / "horizontal_wall_bracket_arm.stl"
    if one.exists():
        render_mesh(
            load_mesh(one),
            OUT / "05_stl_render_one_piece.png",
            "3D render — egy darabos bracket (STL)",
            elev=22,
            azim=-55,
        )
    render_assembly()
    render_parts_grid()
    print(f"Rendered STL previews to {OUT}")
