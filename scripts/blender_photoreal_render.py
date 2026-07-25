#!/usr/bin/env python3
"""Photorealistic Blender Cycles renders — TD-1 wall bracket."""

import argparse
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector, Euler


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat_plastic(name, rgb, rough=0.38):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    return m


def import_stl(path: Path, name: str, scale=0.001):
    bpy.ops.wm.stl_import(filepath=str(path))
    o = bpy.context.selected_objects[0]
    o.name = name
    o.data = o.data.copy()
    o.scale = (scale, scale, scale)
    return o


def setup_render(w, h, samples=512):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = samples
    s.cycles.use_denoising = False
    s.render.resolution_x = w
    s.render.resolution_y = h
    s.view_settings.view_transform = "Filmic"
    s.view_settings.exposure = -0.35
    wld = bpy.data.worlds.new("W")
    s.world = wld
    wld.use_nodes = True
    wld.node_tree.nodes["Background"].inputs[0].default_value = (0.15, 0.16, 0.18, 1)
    wld.node_tree.nodes["Background"].inputs[1].default_value = 1.0


def light_area(name, loc, rot, power, size=0.5):
    d = bpy.data.lights.new(name, "AREA")
    d.energy = power
    d.size = size
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = Euler([math.radians(r) for r in rot], "XYZ")


def camera_at(loc, rot, lens=50):
    c = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    bpy.context.collection.objects.link(c)
    c.location = loc
    c.rotation_euler = Euler([math.radians(r) for r in rot], "XYZ")
    c.data.lens = lens
    bpy.context.scene.camera = c


def load_assembly(stl_dir, m_light, m_dark):
    plate = import_stl(stl_dir / "hinge_plate.stl", "plate")
    plate.data.materials.append(m_dark)
    arm = import_stl(stl_dir / "arm_clamp_upper.stl", "arm")
    arm.location = (0.086, 0.021, 0.006)
    arm.data.materials.append(m_light)
    low = import_stl(stl_dir / "pipe_clamp_lower_half.stl", "lower")
    low.location = (0.1, 0.021, 0.006)
    low.data.materials.append(m_light)
    return plate, arm, low


def render(path: Path):
    bpy.context.scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    print(f"OK {path}")


def shot_bracket_wall(stl_dir, out):
    reset_scene()
    setup_render(1920, 1080)
    ml = mat_plastic("blue", (0.25, 0.52, 0.88))
    md = mat_plastic("dkblue", (0.12, 0.28, 0.55))
    load_assembly(stl_dir, ml, md)

    # Wall plane behind
    mw = mat_plastic("wall", (0.38, 0.39, 0.41), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=1.2, location=(-0.05, 0.04, 0.08))
    wall = bpy.context.active_object
    wall.rotation_euler = (0, math.radians(90), 0)
    wall.data.materials.append(mw)

    mf = mat_plastic("floor", (0.14, 0.15, 0.17), 0.85)
    bpy.ops.mesh.primitive_plane_add(size=2, location=(0.12, 0.04, -0.02))
    fl = bpy.context.active_object
    fl.rotation_euler = (math.radians(90), 0, 0)
    fl.data.materials.append(mf)

    light_area("k", (0.5, -0.45, 0.35), (55, 0, 40), 95, 0.8)
    light_area("f", (-0.2, 0.5, 0.2), (60, 0, -30), 45, 1.0)
    light_area("r", (0.1, -0.7, 0.25), (70, 0, 0), 70, 0.4)
    camera_at((0.42, -0.38, 0.16), (72, 0, 50), 48)
    render(out)


def shot_parts(stl_dir, out):
    reset_scene()
    setup_render(1920, 1080)
    ml = mat_plastic("blue", (0.25, 0.52, 0.88))
    md = mat_plastic("dkblue", (0.12, 0.28, 0.55))
    mp = mat_plastic("ped", (0.1, 0.11, 0.13), 0.55)

    for i, (fn, mat) in enumerate([
        ("hinge_plate.stl", md),
        ("arm_clamp_upper.stl", ml),
        ("pipe_clamp_lower_half.stl", ml),
    ]):
        x = i * 0.24
        bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.03, location=(x, 0, 0.015))
        bpy.context.active_object.data.materials.append(mp)
        o = import_stl(stl_dir / fn, fn)
        o.location = (x, 0, 0.035)
        o.data.materials.append(mat)

    light_area("k", (0.6, -0.5, 0.4), (58, 0, 35), 280, 0.9)
    light_area("f", (-0.4, 0.4, 0.3), (55, 0, -25), 130, 1.2)
    light_area("r", (0.2, -0.8, 0.35), (68, 0, 0), 150, 0.5)
    camera_at((0.28, -0.42, 0.18), (70, 0, 15), 55)
    render(out)


def shot_one_piece(stl_dir, out):
    reset_scene()
    setup_render(1600, 1200)
    m = mat_plastic("blue", (0.22, 0.5, 0.86))
    o = import_stl(stl_dir / "horizontal_wall_bracket_arm.stl", "one")
    o.data.materials.append(m)
    light_area("k", (0.5, -0.4, 0.3), (60, 0, 42), 260, 0.8)
    light_area("f", (-0.3, 0.35, 0.2), (58, 0, -28), 110, 1.0)
    camera_at((0.38, -0.35, 0.14), (74, 0, 38), 52)
    render(out)


def shot_full_kit(stl_dir, out):
    reset_scene()
    setup_render(1920, 1080)
    ml = mat_plastic("blue", (0.25, 0.52, 0.88))
    md = mat_plastic("dkblue", (0.12, 0.28, 0.55))
    mm = mat_plastic("metal", (0.35, 0.37, 0.4), 0.3)
    mm.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.8
    mp = mat_plastic("pad", (0.93, 0.58, 0.15), 0.5)
    mc = mat_plastic("cym", (0.72, 0.75, 0.8), 0.2)
    mc.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.85
    mk = mat_plastic("kick", (0.78, 0.3, 0.3), 0.45)

    load_assembly(stl_dir, ml, md)

    # Metal rack pipes
    def tube(a, b, r=0.0127):
        d = Vector(b) - Vector(a)
        bpy.ops.mesh.primitive_cylinder_add(
            radius=r, depth=d.length,
            location=((a[0]+b[0])/2, (a[1]+b[1])/2, (a[2]+b[2])/2),
        )
        p = bpy.context.active_object
        p.rotation_mode = "QUATERNION"
        p.rotation_quaternion = d.to_track_quat("Z", "Y")
        p.data.materials.append(mm)

    tube((0.22, 0.06, 0.28), (0.48, 0.18, 0.28))
    tube((0.22, 0.06, 0.06), (0.42, 0.06, 0.06))
    tube((0.26, 0.06, 0.06), (0.26, 0.06, 0.28))

    for x, y, z, r, h in [
        (0.35, 0.14, 0.02, 0.1, 0.035),
        (0.4, 0.09, 0.04, 0.07, 0.028),
        (0.44, 0.07, 0.03, 0.065, 0.025),
        (0.3, 0.16, -0.02, 0.11, 0.038),
    ]:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(x, y, z))
        bpy.context.active_object.data.materials.append(mp)

    for x, y, z in [(0.46, 0.2, 0.32), (0.5, 0.14, 0.3), (0.38, 0.22, 0.31)]:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.095, depth=0.004, location=(x, y, z))
        c = bpy.context.active_object
        c.rotation_euler = (math.radians(10), math.radians(6), 0)
        c.data.materials.append(mc)

    bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.045, location=(0.26, 0.2, -0.08))
    bpy.context.active_object.data.materials.append(mk)

    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.2, 0.14, 0.22))
    mod = bpy.context.active_object
    mod.scale = (0.035, 0.02, 0.05)
    mod.data.materials.append(mat_plastic("mod", (0.05, 0.05, 0.07)))

    mw = mat_plastic("wall", (0.28, 0.29, 0.31), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=1.5, location=(-0.06, 0.08, 0.15))
    wall = bpy.context.active_object
    wall.rotation_euler = (0, math.radians(90), 0)
    wall.data.materials.append(mw)

    mf = mat_plastic("floor", (0.12, 0.13, 0.15), 0.85)
    bpy.ops.mesh.primitive_plane_add(size=2.5, location=(0.25, 0.1, -0.12))
    fl = bpy.context.active_object
    fl.rotation_euler = (math.radians(90), 0, 0)
    fl.data.materials.append(mf)

    light_area("k", (0.7, -0.55, 0.45), (56, 0, 42), 110, 1.0)
    light_area("f", (-0.3, 0.55, 0.3), (58, 0, -28), 55, 1.3)
    light_area("r", (0.15, -0.85, 0.4), (65, 0, 0), 75, 0.5)
    camera_at((0.55, -0.5, 0.28), (68, 0, 48), 46)
    render(out)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--stl-dir", type=Path, required=True)
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--only", nargs="*", default=["all"], help="wall parts one kit")
    a = p.parse_args(argv)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    shots = a.only
    if "all" in shots or "wall" in shots:
        shot_bracket_wall(a.stl_dir, a.out_dir / "15_photoreal_bracket_wall.png")
    if "all" in shots or "parts" in shots:
        shot_parts(a.stl_dir, a.out_dir / "16_photoreal_parts_hero.png")
    if "all" in shots or "one" in shots:
        shot_one_piece(a.stl_dir, a.out_dir / "17_photoreal_one_piece.png")
    if "all" in shots or "kit" in shots:
        shot_full_kit(a.stl_dir, a.out_dir / "18_photoreal_full_kit_3d.png")


if __name__ == "__main__":
    main()
