#!/usr/bin/env python3
r"""Parametric Blender 5.2 builder for **The Prime Observatory** ("Wizard's Lair").

Builds a regular octagonal dark-basalt and brushed-brass chamber whose 8 facets
host real ``geometor/primes`` Dark Observatory plates alongside mathematically
exact 3D instruments — converging via golden filaments onto Mac Baconai's
hovering Three-Surfaced Stone above the One Ring dark-water basin.

Example::

    blender-5.2 --background --python stage_3d/build_observatory.py -- \\
        --render-previews --samples 32 --res 1280x720
"""

# ruff: noqa: ANN401
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from typing import Any

import bmesh  # type: ignore[import-not-found]
import bpy  # type: ignore[import-not-found]
from mathutils import Euler, Matrix, Vector  # type: ignore[import-not-found]

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from geometry_math import (  # noqa: E402
    atg_stone_vertices,
    ford_spheres_data,
    gaussian_lattice_points,
    jagged_profile_odd,
    one_ring_ripples,
    parabola_chords_data,
    riemann_spectral_curve,
    sacks_spiral_points,
)
from materials import build_material_library, make_screen_material  # noqa: E402

__all__ = ["build_scene", "main"]

# Octagonal chamber dimensions (meters)
R_IN = 5.40
W_HALF = R_IN * math.tan(math.pi / 8.0)  # ~2.2368 m per wall half-width
R_OUT = R_IN / math.cos(math.pi / 8.0)  # ~5.8449 m corner radius
H_WALL = 3.90
H_DOME = 5.55
BENCH_Z = 0.85
BENCH_DEPTH = 0.88
BENCH_THICK = 0.06
BASIN_R = 1.45
STONE_BASE_Z = 1.28
STONE_HEIGHT = 1.35
STONE_CENTER = Vector((0.0, 0.0, STONE_BASE_Z + 0.50 * STONE_HEIGHT))

DOCSRC = REPO_ROOT / "docsrc"

# Wall & console screen plate mapping for Facets 0..7
FACET_PLATES: dict[int, tuple[str, Path, Path]] = {
    0: (
        "OneRing_Phase",
        DOCSRC / "studies/one_ring/plate_02_beat12_vs_beat13.png",
        DOCSRC / "studies/one_ring/plate_01_pool_evolution.png",
    ),
    1: (
        "Ford_Farey",
        DOCSRC / "catalog/crossroads/bridge_04_ford_rosetta.png",
        DOCSRC / "catalog/01-wave-and-circle-sieves/03-ford-circles/ford_circles_plate.png",
    ),
    2: (
        "Parabola_Sieve",
        DOCSRC / "catalog/02-parabolic-and-classical-sieves/02-parabola-sieve/"
        "parabola_sieve_plate.png",
        DOCSRC / "catalog/crossroads/bridge_01_hyperbola_triad.png",
    ),
    3: (
        "Spirals_Quadratics",
        DOCSRC / "catalog/03-spirals-and-quadratics/03-sacks-spiral/sacks_spiral.png",
        DOCSRC / "catalog/03-spirals-and-quadratics/02-ulam-spiral/ulam_spiral.png",
    ),
    4: (
        "ATG_Stone_Water",
        DOCSRC / "catalog/crossroads/bridge_05_stone_water_hpim.png",
        DOCSRC / "catalog/04-square-root-gap-bounds/03-atg-jagged-surface/"
        "atg_jagged_surface_plate.png",
    ),
    5: (
        "Complex_Lattices",
        DOCSRC / "catalog/05-complex-lattices-and-spectral/01-complex-primes-moat/"
        "complex_primes_moat.png",
        DOCSRC / "catalog/crossroads/bridge_02_sqrt_clock.png",
    ),
    6: (
        "Hofstadter_Butterfly",
        DOCSRC / "catalog/05-complex-lattices-and-spectral/03-hofstadter-butterfly/"
        "hofstadter_ford_plate.png",
        DOCSRC / "catalog/crossroads/bridge_04_ford_rosetta.png",
    ),
    7: (
        "Riemann_Spectral",
        DOCSRC / "catalog/crossroads/bridge_03_farey_riemann_spectral.png",
        DOCSRC / "catalog/05-complex-lattices-and-spectral/02-riemann-explicit-formula/"
        "riemann_spectral_dual.png",
    ),
}


def _make_collection(name: str) -> Any:
    """Create and link a fresh Blender collection."""
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def _link_obj(obj: Any, col: Any) -> Any:
    """Move ``obj`` exclusively into collection ``col``."""
    for existing in list(obj.users_collection):
        existing.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def _new_mesh_obj(name: str, bm: Any, mat: Any, col: Any, *, smooth: bool = False) -> Any:
    """Create a mesh object from a BMesh, assign material, and link to ``col``."""
    mesh = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        for poly in mesh.polygons:
            poly.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    if mat is not None:
        obj.data.materials.append(mat)
    col.objects.link(obj)
    return obj


def _facet_matrix(index: int) -> Matrix:
    """Return the local-to-world transform for regular octagon facet ``index``.

    Local coordinates ``(u, d, z)``:
    - ``u`` runs left-to-right across the wall as seen from the room center.
    - ``d = 0`` is the inner wall face; negative ``d`` protrudes into the room.
    - ``z`` runs vertically from the floor ``z = 0`` upward.
    """
    ang = math.pi / 2.0 - index * (math.pi / 4.0)
    origin = Vector((R_IN * math.cos(ang), R_IN * math.sin(ang), 0.0))
    local_x = Vector((math.sin(ang), -math.cos(ang), 0.0))
    local_y = Vector((math.cos(ang), math.sin(ang), 0.0))
    local_z = Vector((0.0, 0.0, 1.0))
    rot = Matrix(
        (
            (local_x.x, local_y.x, local_z.x, origin.x),
            (local_x.y, local_y.y, local_z.y, origin.y),
            (local_x.z, local_y.z, local_z.z, origin.z),
            (0.0, 0.0, 0.0, 1.0),
        )
    )
    return rot


def _add_box_local(
    name: str,
    size: tuple[float, float, float],
    pos: tuple[float, float, float],
    mat: Any,
    col: Any,
    facet_mat: Matrix | None = None,
    rot_euler: tuple[float, float, float] = (0.0, 0.0, 0.0),
) -> Any:
    """Create a box in local facet coordinates (or world coordinates if ``facet_mat`` is None)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)))
    obj = _new_mesh_obj(name, bm, mat, col)
    local_xf = Matrix.Translation(pos) @ Euler(rot_euler, "XYZ").to_matrix().to_4x4()
    obj.matrix_world = (facet_mat @ local_xf) if facet_mat is not None else local_xf
    return obj


def _add_cylinder_between(
    name: str,
    p0: Vector,
    p1: Vector,
    radius: float,
    mat: Any,
    col: Any,
    segments: int = 12,
) -> Any:
    """Create a smooth cylinder spanning world points ``p0`` to ``p1``."""
    vec = p1 - p0
    length = vec.length
    if length < 1e-6:
        return None
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm,
        cap_ends=True,
        cap_tris=False,
        segments=segments,
        radius1=radius,
        radius2=radius,
        depth=length,
    )
    obj = _new_mesh_obj(name, bm, mat, col, smooth=True)
    mid = 0.5 * (p0 + p1)
    quat = Vector((0.0, 0.0, 1.0)).rotation_difference(vec.normalized())
    obj.matrix_world = Matrix.Translation(mid) @ quat.to_matrix().to_4x4()
    return obj


def _add_uv_quad_local(
    name: str,
    width: float,
    height: float,
    pos: tuple[float, float, float],
    mat: Any,
    col: Any,
    facet_mat: Matrix,
    tilt_deg: float = 0.0,
) -> Any:
    """Create an inward-facing quad with exact upright, unmirrored UVs in facet space."""
    hw, hh = 0.5 * width, 0.5 * height
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    v0 = bm.verts.new((-hw, 0.0, -hh))
    v1 = bm.verts.new((hw, 0.0, -hh))
    v2 = bm.verts.new((hw, 0.0, hh))
    v3 = bm.verts.new((-hw, 0.0, hh))
    face = bm.faces.new((v0, v1, v2, v3))
    uvs = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))
    for loop, uv in zip(face.loops, uvs):
        loop[uv_layer].uv = uv
    obj = _new_mesh_obj(name, bm, mat, col)
    # Negative X tilt tilts the top edge back into the wall so the screen faces upward.
    rot = Euler((-math.radians(tilt_deg), 0.0, 0.0), "XYZ").to_matrix().to_4x4()
    obj.matrix_world = facet_mat @ Matrix.Translation(pos) @ rot
    return obj


def _add_sphere(
    name: str,
    pos: Vector,
    radius: float,
    mat: Any,
    col: Any,
    segments: int = 28,
    rings: int = 18,
) -> Any:
    """Create a smooth UV sphere at world coordinates ``pos``."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=rings, radius=radius)
    obj = _new_mesh_obj(name, bm, mat, col, smooth=True)
    obj.location = pos
    return obj


def _add_torus_ring(
    name: str,
    center: Vector,
    major_r: float,
    minor_r: float,
    mat: Any,
    col: Any,
    *,
    rot_matrix: Matrix | None = None,
    segments: int = 72,
    tube_segs: int = 12,
) -> Any:
    """Create a smooth torus ring centered at ``center``."""
    bm = bmesh.new()
    verts_grid: list[list[Any]] = []
    for i in range(segments):
        theta = 2.0 * math.pi * i / segments
        ct, st = math.cos(theta), math.sin(theta)
        ring: list[Any] = []
        for j in range(tube_segs):
            phi = 2.0 * math.pi * j / tube_segs
            cp, sp_v = math.cos(phi), math.sin(phi)
            rr = major_r + minor_r * cp
            ring.append(bm.verts.new((rr * ct, rr * st, minor_r * sp_v)))
        verts_grid.append(ring)
    for i in range(segments):
        ni = (i + 1) % segments
        for j in range(tube_segs):
            nj = (j + 1) % tube_segs
            bm.faces.new(
                (
                    verts_grid[i][j],
                    verts_grid[ni][j],
                    verts_grid[ni][nj],
                    verts_grid[i][nj],
                )
            )
    obj = _new_mesh_obj(name, bm, mat, col, smooth=True)
    obj.matrix_world = Matrix.Translation(center) @ (rot_matrix or Matrix.Identity(4))
    return obj


def _build_room_shell(mats: dict[str, Any], col: Any) -> None:
    """Build the regular octagonal dark-basalt room, skylight dome, brass grid, and benches."""
    # Floor annulus (BASIN_R .. R_OUT + 0.35)
    bm = bmesh.new()
    segs = 64
    outer_r = R_OUT + 0.35
    inner_ring = [
        bm.verts.new((BASIN_R * math.cos(2 * math.pi * i / segs),
                      BASIN_R * math.sin(2 * math.pi * i / segs), 0.0))
        for i in range(segs)
    ]
    outer_ring = [
        bm.verts.new((outer_r * math.cos(2 * math.pi * i / segs),
                      outer_r * math.sin(2 * math.pi * i / segs), 0.0))
        for i in range(segs)
    ]
    for i in range(segs):
        ni = (i + 1) % segs
        bm.faces.new((inner_ring[i], outer_ring[i], outer_ring[ni], inner_ring[ni]))
    _new_mesh_obj("Floor_Slate", bm, mats["slate"], col)

    # Radial brass compass inlays and concentric floor rings
    for r_ring, minor in ((2.45, 0.014), (3.85, 0.012)):
        _add_torus_ring(
            f"Floor_Brass_Ring_{int(r_ring * 100)}",
            Vector((0.0, 0.0, 0.004)),
            r_ring,
            minor,
            mats["brass"],
            col,
            segments=96,
            tube_segs=8,
        )
    for i in range(8):
        ang = math.pi / 2.0 - i * (math.pi / 4.0) + math.pi / 8.0
        p0 = Vector((BASIN_R * math.cos(ang), BASIN_R * math.sin(ang), 0.005))
        p1 = Vector((R_OUT * math.cos(ang), R_OUT * math.sin(ang), 0.005))
        _add_cylinder_between(f"Floor_Spoke_{i}", p0, p1, 0.012, mats["brass"], col, segments=8)

    # 8 trapezoidal basalt walls, brass miter ribs, soffit, skylight dome, and workbenches
    r_oculus = 2.65
    r_mid = 3.95
    z_mid = H_WALL + 0.92
    for i in range(8):
        fm = _facet_matrix(i)
        # Main wall panel
        _add_box_local(
            f"Wall_Facet_{i}",
            (2.0 * W_HALF + 0.08, 0.14, H_WALL),
            (0.0, 0.07, 0.5 * H_WALL),
            mats["basalt"],
            col,
            fm,
        )
        # Baseboard, dado rail, upper frieze, cornice brass inlays
        for tag, z_val, th in (
            ("Base", 0.08, 0.024),
            ("Dado", BENCH_Z + 0.04, 0.018),
            ("Frieze", 3.18, 0.016),
            ("Cornice", H_WALL - 0.03, 0.032),
        ):
            _add_box_local(
                f"Brass_{tag}_{i}",
                (2.0 * W_HALF + 0.02, 0.032, th),
                (0.0, -0.012, z_val),
                mats["brass"],
                col,
                fm,
            )
        # Vertical brass corner miter rib at right edge of facet
        _add_box_local(
            f"Brass_Corner_{i}",
            (0.038, 0.048, H_WALL),
            (W_HALF, -0.015, 0.5 * H_WALL),
            mats["brass"],
            col,
            fm,
        )
        # Continuous cantilevered slate workbench with brass edge trim
        _add_box_local(
            f"Bench_Top_{i}",
            (2.0 * W_HALF + 0.25, BENCH_DEPTH, BENCH_THICK),
            (0.0, -0.5 * BENCH_DEPTH, BENCH_Z - 0.5 * BENCH_THICK),
            mats["slate"],
            col,
            fm,
        )
        _add_box_local(
            f"Bench_Trim_{i}",
            (2.0 * W_HALF - 0.58, 0.026, BENCH_THICK + 0.010),
            (0.0, -BENCH_DEPTH, BENCH_Z - 0.5 * BENCH_THICK),
            mats["brass"],
            col,
            fm,
        )
        # Underside cantilevered gunmetal gusset brackets
        for ux in (-1.35, 1.35):
            _add_box_local(
                f"Bench_Bracket_{i}_{'L' if ux < 0 else 'R'}",
                (0.06, 0.62, 0.22),
                (ux, -0.34, BENCH_Z - 0.16),
                mats["gunmetal"],
                col,
                fm,
                rot_euler=(math.radians(18.0), 0.0, 0.0),
            )

        # Sloped octagonal ceiling soffit & faceted polyhedral skylight dome
        a0 = math.pi / 2.0 - i * (math.pi / 4.0) - math.pi / 8.0
        a1 = a0 + math.pi / 4.0
        p_out0 = Vector((R_OUT * math.cos(a0), R_OUT * math.sin(a0), H_WALL))
        p_out1 = Vector((R_OUT * math.cos(a1), R_OUT * math.sin(a1), H_WALL))
        p_mid0 = Vector((r_mid * math.cos(a0), r_mid * math.sin(a0), z_mid))
        p_mid1 = Vector((r_mid * math.cos(a1), r_mid * math.sin(a1), z_mid))
        p_top0 = Vector((r_oculus * math.cos(a0), r_oculus * math.sin(a0), H_DOME))
        p_top1 = Vector((r_oculus * math.cos(a1), r_oculus * math.sin(a1), H_DOME))

        bm_soff = bmesh.new()
        bm_soff.faces.new(
            (
                bm_soff.verts.new(p_out0),
                bm_soff.verts.new(p_out1),
                bm_soff.verts.new(p_mid1),
                bm_soff.verts.new(p_mid0),
            )
        )
        _new_mesh_obj(f"Soffit_Facet_{i}", bm_soff, mats["basalt"], col)

        bm_sky = bmesh.new()
        bm_sky.faces.new(
            (
                bm_sky.verts.new(p_mid0),
                bm_sky.verts.new(p_mid1),
                bm_sky.verts.new(p_top1),
                bm_sky.verts.new(p_top0),
            )
        )
        _new_mesh_obj(f"Skylight_Pane_{i}", bm_sky, mats["skylight_glass"], col)

        # Structural steel ribs + brass upper ring
        _add_cylinder_between(f"Dome_Rib_Low_{i}", p_out0, p_mid0, 0.055, mats["gunmetal"], col)
        _add_cylinder_between(f"Dome_Rib_High_{i}", p_mid0, p_top0, 0.045, mats["gunmetal"], col)
        _add_cylinder_between(f"Dome_Ring_Mid_{i}", p_mid0, p_mid1, 0.045, mats["gunmetal"], col)
        _add_cylinder_between(f"Dome_Ring_Top_{i}", p_top0, p_top1, 0.042, mats["brass"], col)

    # Central skylight glass cap & radial spire hub
    bm_cap = bmesh.new()
    top_verts = [
        bm_cap.verts.new(
            (
                r_oculus * math.cos(math.pi / 2.0 - i * math.pi / 4.0 - math.pi / 8.0),
                r_oculus * math.sin(math.pi / 2.0 - i * math.pi / 4.0 - math.pi / 8.0),
                H_DOME,
            )
        )
        for i in range(8)
    ]
    bm_cap.faces.new(top_verts)
    _new_mesh_obj("Skylight_Cap", bm_cap, mats["skylight_glass"], col)
    hub = Vector((0.0, 0.0, H_DOME + 0.35))
    for i in range(8):
        a0 = math.pi / 2.0 - i * (math.pi / 4.0) - math.pi / 8.0
        p0 = Vector((r_oculus * math.cos(a0), r_oculus * math.sin(a0), H_DOME))
        _add_cylinder_between(f"Skylight_Spoke_{i}", p0, hub, 0.032, mats["gunmetal"], col)


def _build_center_basin_and_stone(
    mats: dict[str, Any],
    col: Any,
    *,
    beat: int = 13,
    stone_n: int = 113,
) -> None:
    """Build the One Ring dark-water basin and Mac's hovering ATG Three-Surfaced Stone."""
    # Recessed basin floor & dark mirror water sheet
    bm_bf = bmesh.new()
    bmesh.ops.create_cone(
        bm_bf,
        cap_ends=True,
        segments=64,
        radius1=BASIN_R + 0.05,
        radius2=BASIN_R + 0.05,
        depth=0.22,
    )
    bf = _new_mesh_obj("Basin_Shell", bm_bf, mats["basalt"], col)
    bf.location = Vector((0.0, 0.0, -0.26))

    bm_w = bmesh.new()
    bmesh.ops.create_circle(bm_w, cap_ends=True, radius=BASIN_R, segments=96)
    water = _new_mesh_obj("Basin_Water", bm_w, mats["water"], col, smooth=True)
    water.location = Vector((0.0, 0.0, -0.02))

    # Machined brushed-brass rim with bevel lip
    _add_torus_ring(
        "Basin_Brass_Rim",
        Vector((0.0, 0.0, 0.025)),
        BASIN_R + 0.07,
        0.085,
        mats["brass"],
        col,
        segments=96,
        tube_segs=20,
    )
    _add_torus_ring(
        "Basin_Brass_Lip",
        Vector((0.0, 0.0, 0.075)),
        BASIN_R + 0.02,
        0.022,
        mats["brass"],
        col,
        segments=96,
        tube_segs=12,
    )

    # Exact One Ring concentric ripple rings in the basin
    ripples = one_ring_ripples(beat)
    has_return = any(r["direction"] == "return" for r in ripples)
    for rp in ripples:
        rad = max(0.0, float(rp["radius"])) * (BASIN_R * 1.92)
        if rp["direction"] == "return":
            mat_r = mats["glow_rose"]
            rad = 0.065
        elif rp["direction"] == "rim":
            mat_r = mats["glow_gold"]
        else:
            mat_r = mats["glow_cyan"]
        if rad > 0.03:
            _add_torus_ring(
                f"Basin_Ripple_k{rp['k']}",
                Vector((0.0, 0.0, -0.012)),
                rad,
                0.008 if rp["direction"] != "return" else 0.014,
                mat_r,
                col,
                segments=84,
                tube_segs=8,
            )

    # Center singularity bead (emerald silence at prime, rose collision at composite)
    _add_sphere(
        "Basin_Center_Pulse",
        Vector((0.0, 0.0, -0.008)),
        0.042,
        mats["glow_rose"] if has_return else mats["glow_emerald"],
        col,
    )

    # Hovering ATG Three-Surfaced Stone (exact convex hull of K_n)
    verts = atg_stone_vertices(stone_n, height=STONE_HEIGHT, xy_span=1.62)
    bm = bmesh.new()
    for pt in verts:
        bm.verts.new(pt)
    bm.verts.ensure_lookup_table()
    bmesh.ops.convex_hull(bm, input=bm.verts)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()

    # Assign rose-coral glowing cap strictly to the horizontal waterline roof (z near top);
    # keep the flanking inclined surfaces translucent sea-glass teal.
    mesh = bpy.data.meshes.new(f"ATG_Stone_K{stone_n}")
    bm.to_mesh(mesh)
    bm.free()
    stone_obj = bpy.data.objects.new(f"ATG_Stone_K{stone_n}", mesh)
    stone_obj.data.materials.append(mats["stone_submerged"])
    stone_obj.data.materials.append(mats["stone_cap"])
    for poly in stone_obj.data.polygons:
        is_roof = poly.normal.z > 0.65 and poly.center.z > 0.72 * STONE_HEIGHT
        poly.material_index = 1 if is_roof else 0
        poly.use_smooth = False
    stone_obj.location = Vector((0.0, 0.0, STONE_BASE_Z))
    stone_obj.rotation_euler = Euler((0.0, 0.0, math.radians(-18.0)), "XYZ")
    col.objects.link(stone_obj)

    # Duplicate crisp golden wireframe shell taking shape around the Stone
    wire_obj = stone_obj.copy()
    wire_obj.name = f"ATG_Stone_Wireframe_K{stone_n}"
    wire_obj.data = stone_obj.data.copy()
    wire_obj.data.materials.clear()
    wire_obj.data.materials.append(mats["glow_gold"])
    col.objects.link(wire_obj)
    mod = wire_obj.modifiers.new("Wireframe", type="WIREFRAME")
    mod.thickness = 0.0085
    mod.use_even_offset = True
    mod.use_replace = True


def _build_framed_screen(
    name: str,
    width: float,
    height: float,
    pos: tuple[float, float, float],
    img_path: Path,
    mats: dict[str, Any],
    col: Any,
    facet_mat: Matrix,
    *,
    tilt_deg: float = 0.0,
    strength: float = 1.45,
) -> Any:
    """Build a gunmetal-framed screen housing an emissive Dark Observatory plate."""
    rot = Euler((-math.radians(tilt_deg), 0.0, 0.0), "XYZ").to_matrix().to_4x4()
    frame_xf = Matrix.Translation(pos) @ rot
    bm = bmesh.new()
    bmesh.ops.create_cube(
        bm,
        size=1.0,
        matrix=Matrix.Diagonal((width + 0.09, 0.06, height + 0.09, 1.0)),
    )
    frame_obj = _new_mesh_obj(f"{name}_Bezel", bm, mats["gunmetal"], col)
    frame_obj.matrix_world = facet_mat @ frame_xf @ Matrix.Translation((0.0, 0.036, 0.0))

    # Thin brass inner reveal border
    bm_br = bmesh.new()
    bmesh.ops.create_cube(
        bm_br,
        size=1.0,
        matrix=Matrix.Diagonal((width + 0.032, 0.025, height + 0.032, 1.0)),
    )
    br_obj = _new_mesh_obj(f"{name}_Trim", bm_br, mats["brass"], col)
    br_obj.matrix_world = facet_mat @ frame_xf @ Matrix.Translation((0.0, 0.014, 0.0))

    screen_mat = make_screen_material(f"mat_{name}", img_path, strength=strength)
    return _add_uv_quad_local(name, width, height, pos, screen_mat, col, facet_mat, tilt_deg)


def _add_filament_from_facet(
    index: int,
    local_anchor: tuple[float, float, float],
    mats: dict[str, Any],
    col: Any,
) -> None:
    """Link a facet station anchor straight into the hovering Stone centroid."""
    fm = _facet_matrix(index)
    p0 = fm @ Vector(local_anchor)
    _add_cylinder_between(
        f"Filament_Facet_{index}",
        p0,
        STONE_CENTER,
        0.0022,
        mats["glow_filament"],
        col,
        segments=8,
    )


def _build_facet_0_one_ring(fm: Matrix, mats: dict[str, Any], col: Any, beat: int) -> None:
    """Facet 0 (N): upright Euler Phase Ring + 4 brass observer dials."""
    center = fm @ Vector((-0.68, -0.34, BENCH_Z + 0.42))
    rx90 = Euler((math.radians(90.0), 0.0, 0.0), "XYZ").to_matrix().to_4x4()
    rot_face = fm.to_3x3().to_4x4() @ rx90
    _add_torus_ring(
        "Euler_Phase_Ring", center, 0.34, 0.016, mats["brass"], col, rot_matrix=rot_face
    )
    # Stand stem
    _add_cylinder_between(
        "Euler_Ring_Stem",
        fm @ Vector((-0.68, -0.34, BENCH_Z)),
        fm @ Vector((-0.68, -0.34, BENCH_Z + 0.08)),
        0.032,
        mats["gunmetal"],
        col,
    )
    # Target point 1 = (1, 0) on right side of Euler ring
    p_one = fm @ Vector((-0.68 + 0.34, -0.34, BENCH_Z + 0.42))
    _add_sphere("Euler_Target_One", p_one, 0.022, mats["glow_emerald"], col)

    for rp in one_ring_ripples(beat):
        px = -0.68 + 0.34 * float(rp["cos_phase"])
        pz = BENCH_Z + 0.42 + 0.34 * float(rp["sin_phase"])
        pt_w = fm @ Vector((px, -0.34, pz))
        q_val = float(rp["quadrance"])
        mat_q = (
            mats["glow_rose"]
            if q_val < 0.01
            else (mats["glow_gold"] if q_val < 1.5 else mats["glow_cyan"])
        )
        _add_sphere(f"Euler_Node_k{rp['k']}", pt_w, 0.014, mat_q, col, segments=16, rings=10)
        _add_cylinder_between(f"Euler_Chord_k{rp['k']}", pt_w, p_one, 0.004, mat_q, col, segments=6)

    # Four brass observer dials beside the phase ring
    for idx in range(4):
        du = 0.25 + idx * 0.26
        dc = fm @ Vector((du, -0.14, BENCH_Z + 0.36))
        _add_torus_ring(
            f"Observer_Dial_{idx}", dc, 0.095, 0.014, mats["copper"], col, rot_matrix=rot_face
        )
        _add_sphere(f"Observer_Core_{idx}", dc, 0.022, mats["glow_gold"], col, segments=14, rings=8)


def _build_facet_1_ford_gallery(fm: Matrix, mats: dict[str, Any], col: Any, comb_n: int) -> None:
    """Facet 1 (NE): exact tangent blown-glass Ford spheres, gold sparks & Prime Comb."""
    span = 1.92  # 1.0 unit of [0, 1] maps to 1.92 m along the straightedge
    u_center = -0.20
    u_left = u_center - 0.5 * span
    base_z = BENCH_Z + 0.18
    depth_d = -0.38

    # Machined illuminated brass straightedge resting on twin stanchions
    _add_box_local(
        "Ford_Straightedge",
        (span + 0.18, 0.14, 0.034),
        (u_center, depth_d, base_z - 0.017),
        mats["brass"],
        col,
        fm,
    )
    for tag, ux in (("L", u_center - 0.72), ("R", u_center + 0.72)):
        _add_cylinder_between(
            f"Ford_Stanchion_{tag}",
            fm @ Vector((ux, depth_d, BENCH_Z)),
            fm @ Vector((ux, depth_d, base_z - 0.03)),
            0.028,
            mats["gunmetal"],
            col,
        )

    data = ford_spheres_data(max_q=8, comb_n=comb_n)
    # Interior exact tangent glass Ford spheres C(p/q) for 0 < p < q <= 8
    for c in data["circles"]:
        if c["is_boundary"]:
            continue
        r_m = float(c["r"]) * span
        if r_m < 0.012:
            continue
        cx_local = u_left + float(c["x"]) * span
        cz_local = base_z + r_m
        _add_sphere(
            f"Ford_Sphere_{c['p']}_{c['q']}",
            fm @ Vector((cx_local, depth_d, cz_local)),
            r_m,
            mats["ford_glass"],
            col,
            segments=32 if c["q"] <= 4 else 20,
            rings=20 if c["q"] <= 4 else 14,
        )

    # Framing brass arcs representing boundary giant circles C(0/1) & C(1/1)
    for tag, fx in (("0_1", 0.0), ("1_1", 1.0)):
        pillar_u = u_left + fx * span
        _add_cylinder_between(
            f"Ford_Boundary_Post_{tag}",
            fm @ Vector((pillar_u, depth_d, base_z)),
            fm @ Vector((pillar_u, depth_d, base_z + 0.54)),
            0.016,
            mats["brass"],
            col,
        )

    # Exact pairwise tangency golden sparks |p1*q2 - p2*q1| == 1
    for t in data["tangencies"]:
        tx = u_left + float(t["x"]) * span
        ty = base_z + float(t["y"]) * span
        if ty > base_z + 0.55 or ty < base_z + 0.01:
            continue
        if tx < u_left + 0.03 or tx > u_left + span - 0.03:
            continue
        _add_sphere(
            f"Ford_Tangent_{t['f1'][0]}_{t['f1'][1]}__{t['f2'][0]}_{t['f2'][1]}",
            fm @ Vector((tx, depth_d, ty)),
            0.011,
            mats["glow_gold"],
            col,
            segments=12,
            rings=8,
        )

    # Prime Comb pins right along the front face of the straightedge
    for slot in data["comb"]:
        su = u_left + float(slot["x"]) * span
        mat_s = mats["glow_emerald"] if slot["is_fresh"] else mats["glow_rose"]
        pin_h = 0.065 if slot["is_fresh"] else 0.035
        _add_cylinder_between(
            f"Ford_Comb_{comb_n}_{slot['k']}",
            fm @ Vector((su, depth_d - 0.065, base_z - 0.01)),
            fm @ Vector((su, depth_d - 0.065, base_z + pin_h)),
            0.008,
            mat_s,
            col,
            segments=8,
        )


def _build_facet_2_parabola_harp(fm: Matrix, mats: dict[str, Any], col: Any) -> None:
    """Facet 2 (E): upright brass parabola chord harp x = y^2."""
    data = parabola_chords_data(max_n=16)
    x_scale = 0.092
    y_scale = 0.095
    u0 = -0.78
    d0 = -0.32
    z0 = BENCH_Z + 0.48

    def to_world(px: float, py: float) -> Vector:
        return fm @ Vector((u0 + px * x_scale, d0, z0 + py * y_scale))

    curve = data["curve"]
    for i in range(len(curve) - 1):
        _add_cylinder_between(
            f"Parabola_Arc_{i}",
            to_world(*curve[i]),
            to_world(*curve[i + 1]),
            0.010,
            mats["brass"],
            col,
            segments=8,
        )
    _add_cylinder_between(
        "Parabola_Axis",
        to_world(0.0, 0.0),
        to_world(16.5, 0.0),
        0.008,
        mats["gunmetal"],
        col,
    )
    for idx, (p1, p2, prod) in enumerate(data["chords"]):
        if prod in (6, 8, 9, 10, 12, 14, 15, 16):
            _add_cylinder_between(
                f"Parabola_Chord_{idx}_{prod}",
                to_world(*p1),
                to_world(*p2),
                0.0045,
                mats["glow_rose"],
                col,
                segments=6,
            )
    for pin in data["pins"]:
        mat_p = mats["glow_emerald"] if pin["is_prime"] else mats["glow_rose"]
        _add_sphere(
            f"Parabola_Pin_{pin['n']}",
            to_world(float(pin["n"]), 0.0),
            0.014 if pin["is_prime"] else 0.009,
            mat_p,
            col,
            segments=12,
            rings=8,
        )


def _build_facet_3_sacks_orrery(fm: Matrix, mats: dict[str, Any], col: Any) -> None:
    """Facet 3 (SE): tilted 3D Sacks spiral orrery disc (N = 144)."""
    pts = sacks_spiral_points(max_n=144)
    center = fm @ Vector((0.0, -0.44, BENCH_Z + 0.16))
    tilt = fm.to_3x3().to_4x4() @ Euler((math.radians(-26.0), 0.0, 0.0), "XYZ").to_matrix().to_4x4()
    _add_torus_ring("Sacks_Rim", center, 0.44, 0.018, mats["brass"], col, rot_matrix=tilt)
    scale = 0.033
    for pt in pts:
        if not (pt["is_prime"] or pt["is_square"]):
            continue
        local = Vector((pt["x"] * scale, pt["y"] * scale, 0.02))
        pw = center + (tilt.to_3x3() @ local)
        mat_p = mats["glow_gold"] if pt["is_square"] else mats["glow_emerald"]
        _add_sphere(
            f"Sacks_Pt_{pt['n']}",
            pw,
            0.013 if pt["is_square"] else 0.009,
            mat_p,
            col,
            segments=10,
            rings=8,
        )


def _build_facet_4_jagged_calipers(fm: Matrix, mats: dict[str, Any], col: Any) -> None:
    """Facet 4 (S): 3D odd jagged-surface caliper bars (t = 113) + fluid columns."""
    rows = jagged_profile_odd(113)
    for i, row in enumerate(rows):
        u = -0.70 + i * 0.22
        bar_h = 0.12 + max(0.0, (row["z_k"] - 95) / 25.0) * 0.42
        _add_box_local(
            f"Jagged_Bar_k{row['k']}",
            (0.075, 0.075, bar_h),
            (u, -0.32, BENCH_Z + 0.5 * bar_h),
            mats["glow_gold"] if row["is_shadow"] else mats["fluid_teal"],
            col,
            fm,
        )
    # Glowing rose tilted ruler connecting top tips
    _add_cylinder_between(
        "Jagged_Tilted_Ruler",
        fm @ Vector((-0.78, -0.32, BENCH_Z + 0.56)),
        fm @ Vector((0.28, -0.32, BENCH_Z + 0.42)),
        0.009,
        mats["glow_rose"],
        col,
    )
    # Twin amber/teal laboratory fluid columns on right wing
    for tag, ux, fmat in (("Amber", 0.72, mats["fluid_amber"]), ("Teal", 0.96, mats["fluid_teal"])):
        _add_cylinder_between(
            f"Fluid_Col_{tag}",
            fm @ Vector((ux, -0.26, BENCH_Z)),
            fm @ Vector((ux, -0.26, BENCH_Z + 0.68)),
            0.068,
            fmat,
            col,
            segments=24,
        )
        _add_torus_ring(
            f"Fluid_Cap_{tag}",
            fm @ Vector((ux, -0.26, BENCH_Z + 0.68)),
            0.072,
            0.012,
            mats["brass"],
            col,
            segments=28,
        )


def _build_facet_5_gaussian_plinth(fm: Matrix, mats: dict[str, Any], col: Any) -> None:
    """Facet 5 (SW): 3D Gaussian Z[i] prime crystal lattice plinth."""
    _add_box_local(
        "Gaussian_Plinth",
        (1.05, 0.68, 0.06),
        (0.0, -0.44, BENCH_Z + 0.03),
        mats["gunmetal"],
        col,
        fm,
    )
    for pt in gaussian_lattice_points(radius=5):
        if not pt["is_prime"]:
            continue
        u = pt["a"] * 0.085
        d = -0.44 + pt["b"] * 0.056
        h = 0.08 + 0.018 * math.hypot(pt["a"], pt["b"])
        _add_box_local(
            f"Gauss_{pt['a']}_{pt['b']}",
            (0.026, 0.026, h),
            (u, d, BENCH_Z + 0.06 + 0.5 * h),
            mats["glow_cyan"] if (pt["a"] == 0 or pt["b"] == 0) else mats["glow_emerald"],
            col,
            fm,
        )


def _build_facet_6_hofstadter_bench(fm: Matrix, mats: dict[str, Any], col: Any) -> None:
    """Facet 6 (W): magnetic flux brass ring & spectral fluid columns."""
    rx90 = Euler((math.radians(90.0), 0.0, 0.0), "XYZ").to_matrix().to_4x4()
    rot_face = fm.to_3x3().to_4x4() @ rx90
    _add_torus_ring(
        "Flux_Vernier_Ring",
        fm @ Vector((-0.62, -0.28, BENCH_Z + 0.36)),
        0.28,
        0.020,
        mats["brass"],
        col,
        rot_matrix=rot_face,
    )
    for idx, x_off in enumerate((-0.24, -0.06, 0.12, 0.30, 0.48)):
        bh = 0.20 + 0.18 * abs(math.sin(idx * 1.15))
        _add_box_local(
            f"Flux_Band_{idx}",
            (0.06, 0.04, bh),
            (x_off, -0.28, BENCH_Z + 0.5 * bh),
            mats["glow_cyan"] if idx % 2 == 0 else mats["glow_gold"],
            col,
            fm,
        )


def _build_facet_7_spectral_prism(fm: Matrix, mats: dict[str, Any], col: Any) -> None:
    """Facet 7 (NW): optical glass prism + 30-zero harmonic wave rail."""
    # Triangular glass prism on bench pedestal
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm, cap_ends=True, segments=3, radius1=0.14, radius2=0.14, depth=0.34
    )
    prism = _new_mesh_obj("Spectral_Prism", bm, mats["ford_glass"], col)
    prism.matrix_world = (
        fm
        @ Matrix.Translation((-0.78, -0.34, BENCH_Z + 0.24))
        @ Euler((0.0, 0.0, math.radians(18.0)), "XYZ").to_matrix().to_4x4()
    )

    # 30-zero harmonic standing wave spline with emerald prime spikes
    curve, primes = riemann_spectral_curve(2.0, 40.0, steps=110)
    u_start, u_span = -0.45, 1.48
    z_mid = BENCH_Z + 0.32
    amp = 0.16

    def wave_pt(x_val: float, y_val: float) -> Vector:
        u = u_start + ((x_val - 2.0) / 38.0) * u_span
        return fm @ Vector((u, -0.28, z_mid + y_val * amp))

    for i in range(len(curve) - 1):
        _add_cylinder_between(
            f"Riemann_Wave_{i}",
            wave_pt(*curve[i]),
            wave_pt(*curve[i + 1]),
            0.006,
            mats["glow_cyan"],
            col,
            segments=6,
        )
    for p in primes:
        px = u_start + ((p - 2.0) / 38.0) * u_span
        _add_cylinder_between(
            f"Riemann_Prime_{p}",
            fm @ Vector((px, -0.28, BENCH_Z + 0.05)),
            fm @ Vector((px, -0.28, BENCH_Z + 0.50)),
            0.0045,
            mats["glow_emerald"],
            col,
            segments=6,
        )


def _build_workshop_props(mats: dict[str, Any], col: Any) -> None:
    """Populate benches with warm 2700K architect lamps, oscilloscopes, books & scrolls."""
    for i in range(8):
        fm = _facet_matrix(i)
        # Warm 2700K architect task lamp on alternating facet corners
        lamp_u = 1.62 if i % 2 == 0 else -1.62
        _add_cylinder_between(
            f"Lamp_Base_{i}",
            fm @ Vector((lamp_u, -0.42, BENCH_Z)),
            fm @ Vector((lamp_u, -0.42, BENCH_Z + 0.04)),
            0.085,
            mats["brass"],
            col,
        )
        _add_cylinder_between(
            f"Lamp_Arm_{i}",
            fm @ Vector((lamp_u, -0.42, BENCH_Z + 0.04)),
            fm @ Vector((lamp_u * 0.92, -0.34, BENCH_Z + 0.52)),
            0.012,
            mats["brass"],
            col,
        )
        bulb_pos = fm @ Vector((lamp_u * 0.88, -0.36, BENCH_Z + 0.46))
        _add_sphere(f"Lamp_Bulb_{i}", bulb_pos, 0.036, mats["lamp_warm"], col, segments=12, rings=8)

        # Gentle warm desk pool light
        ldata = bpy.data.lights.new(name=f"Light_Desk_{i}", type="POINT")
        ldata.energy = 34.0
        ldata.color = (1.0, 0.68, 0.36)
        ldata.shadow_soft_size = 0.22
        lobj = bpy.data.objects.new(name=f"Light_Desk_{i}", object_data=ldata)
        lobj.location = bulb_pos + Vector((0.0, 0.0, -0.05))
        col.objects.link(lobj)

        # Compact reference book stack on opposite bench corner
        bu = -lamp_u
        for b_idx, mat_key in enumerate(("book_a", "book_b", "book_c")):
            _add_box_local(
                f"Book_{i}_{b_idx}",
                (0.24 - 0.015 * b_idx, 0.17, 0.034),
                (bu, -0.50, BENCH_Z + 0.017 + b_idx * 0.035),
                mats[mat_key],
                col,
                fm,
                rot_euler=(0.0, 0.0, math.radians((b_idx - 1) * 9.0)),
            )

        # Vintage green-phosphor oscilloscope on odd facets
        if i in (1, 3, 5, 7):
            _add_box_local(
                f"Scope_Box_{i}",
                (0.30, 0.24, 0.19),
                (1.52, -0.34, BENCH_Z + 0.095),
                mats["gunmetal"],
                col,
                fm,
                rot_euler=(0.0, 0.0, math.radians(-16.0)),
            )
            _add_box_local(
                f"Scope_Face_{i}",
                (0.18, 0.012, 0.12),
                (1.48, -0.46, BENCH_Z + 0.105),
                mats["scope_green"],
                col,
                fm,
                rot_euler=(0.0, 0.0, math.radians(-16.0)),
            )
        else:
            # Rolled drafting parchment tubes on even facets
            for s_idx in range(2):
                p0 = fm @ Vector((1.42 + s_idx * 0.06, -0.62, BENCH_Z + 0.025))
                p1 = fm @ Vector((1.56 + s_idx * 0.06, -0.26, BENCH_Z + 0.025))
                _add_cylinder_between(f"Scroll_{i}_{s_idx}", p0, p1, 0.024, mats["parchment"], col)


def _setup_lighting_and_world(col: Any) -> None:
    """Configure cool twilight procedural world sky and dramatic observatory key lighting."""
    world = bpy.data.worlds.new("Observatory_World")
    bpy.context.scene.world = world
    if hasattr(world, "node_tree") and world.node_tree is None:
        world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg is not None:
        bg.inputs["Color"].default_value = (0.045, 0.075, 0.135, 1.0)
        bg.inputs["Strength"].default_value = 0.85

    # Cool twilight skylight shaft descending onto the Stone & Basin
    key_data = bpy.data.lights.new("Light_Skylight_Key", type="AREA")
    key_data.shape = "DISK"
    key_data.size = 3.2
    key_data.energy = 420.0
    key_data.color = (0.64, 0.82, 1.0)
    key_obj = bpy.data.objects.new("Light_Skylight_Key", key_data)
    key_obj.location = Vector((0.0, 0.0, H_DOME - 0.18))
    col.objects.link(key_obj)

    # Subtle teal uplight emerging from the One Ring basin beneath the Stone
    up_data = bpy.data.lights.new("Light_Basin_Up", type="POINT")
    up_data.energy = 95.0
    up_data.color = (0.14, 0.78, 0.96)
    up_data.shadow_soft_size = 0.55
    up_obj = bpy.data.objects.new("Light_Basin_Up", up_data)
    up_obj.location = Vector((0.0, 0.0, 0.52))
    col.objects.link(up_obj)

    # Subtle warm gold core light inside the hovering Stone
    core_data = bpy.data.lights.new("Light_Stone_Core", type="POINT")
    core_data.energy = 32.0
    core_data.color = (1.0, 0.72, 0.34)
    core_data.shadow_soft_size = 0.25
    core_obj = bpy.data.objects.new("Light_Stone_Core", core_data)
    core_obj.location = STONE_CENTER
    col.objects.link(core_obj)


def _create_camera(name: str, loc: Vector, target: Vector, lens: float, col: Any) -> Any:
    """Create a camera located at ``loc`` aimed cleanly at ``target``."""
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens
    cam_data.clip_start = 0.05
    cam_data.clip_end = 100.0
    cam_obj = bpy.data.objects.new(name, cam_data)
    cam_obj.location = loc
    direction = target - loc
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col.objects.link(cam_obj)
    return cam_obj


def _setup_cameras(col: Any) -> dict[str, Any]:
    """Create named inspection cameras and a 360-frame orbiting fly-through camera."""
    cams: dict[str, Any] = {}
    cams["wide"] = _create_camera(
        "CAM_01_WIDE",
        Vector((0.0, -4.18, 2.04)),
        Vector((0.0, 1.35, 1.72)),
        lens=21.0,
        col=col,
    )
    cams["stone"] = _create_camera(
        "CAM_02_STONE_BASIN",
        Vector((-2.65, -2.85, 1.62)),
        Vector((0.0, 0.0, 1.56)),
        lens=26.0,
        col=col,
    )
    fm1 = _facet_matrix(1)
    cams["ford"] = _create_camera(
        "CAM_03_FORD_GALLERY",
        fm1 @ Vector((-0.18, -2.95, 1.66)),
        fm1 @ Vector((-0.10, -0.22, 1.62)),
        lens=28.0,
        col=col,
    )
    cams["top"] = _create_camera(
        "CAM_04_TOP_OCTAGON",
        Vector((0.0, -1.65, 4.72)),
        Vector((0.0, 0.45, 0.90)),
        lens=18.0,
        col=col,
    )

    # Animated 360-frame smooth orbital fly-through camera
    orbit = _create_camera(
        "CAM_ORBIT",
        Vector((0.0, -3.45, 1.95)),
        STONE_CENTER,
        lens=24.0,
        col=col,
    )
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 360
    scene.render.fps = 30
    target_empty = bpy.data.objects.new("CAM_ORBIT_TARGET", None)
    target_empty.location = STONE_CENTER
    col.objects.link(target_empty)
    track = orbit.constraints.new(type="TRACK_TO")
    track.target = target_empty
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"
    for f_idx in range(0, 13):
        frame = 1 + int(f_idx * 359 / 12)
        ang = -math.pi / 2.0 + (2.0 * math.pi * f_idx / 12.0)
        orbit.location = Vector(
            (3.45 * math.cos(ang), 3.45 * math.sin(ang), 1.88 + 0.34 * math.sin(ang * 2.0))
        )
        orbit.keyframe_insert(data_path="location", frame=frame)
    cams["orbit"] = orbit
    scene.camera = cams["wide"]
    return cams


def _configure_render(samples: int, width: int, height: int) -> None:
    """Configure Cycles (OPTIX/CUDA if available, clean CPU fallback) and AgX color."""
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 8
    scene.cycles.transparent_max_bounces = 6

    gpu_found = False
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for backend in ("OPTIX", "CUDA"):
            try:
                prefs.compute_device_type = backend
                prefs.get_devices()
                gpu_devs = [d for d in prefs.devices if d.type == backend]
                if gpu_devs:
                    for d in prefs.devices:
                        d.use = d.type == backend
                    scene.cycles.device = "GPU"
                    scene.cycles.denoising_use_gpu = True
                    gpu_found = True
                    print(f"[PrimeObservatory] Using Cycles GPU backend: {backend}")
                    break
            except Exception:
                continue
    except Exception:
        pass

    if not gpu_found:
        scene.cycles.device = "CPU"
        print("[PrimeObservatory] Using Cycles CPU backend (OIDN CPU denoising).")

    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    scene.view_settings.exposure = 0.35


def build_scene(
    *,
    beat: int = 13,
    stone_n: int = 113,
    samples: int = 32,
    width: int = 1280,
    height: int = 720,
) -> dict[str, Any]:
    """Clear Blender and construct the complete Prime Observatory scene."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    col_shell = _make_collection("00_Room_Shell")
    col_center = _make_collection("01_Center_Basin_And_Stone")
    col_stations = _make_collection("02_Facet_Stations")
    col_props = _make_collection("03_Workshop_Props")
    col_filaments = _make_collection("04_Projection_Filaments")
    col_cams = _make_collection("05_Cameras_And_Lights")

    mats = build_material_library()
    _build_room_shell(mats, col_shell)
    _build_center_basin_and_stone(mats, col_center, beat=beat, stone_n=stone_n)

    # Recessed Dark Observatory wall & console screens + 3D instruments on all 8 facets
    station_builders = {
        0: lambda fm: _build_facet_0_one_ring(fm, mats, col_stations, beat),
        1: lambda fm: _build_facet_1_ford_gallery(fm, mats, col_stations, beat),
        2: lambda fm: _build_facet_2_parabola_harp(fm, mats, col_stations),
        3: lambda fm: _build_facet_3_sacks_orrery(fm, mats, col_stations),
        4: lambda fm: _build_facet_4_jagged_calipers(fm, mats, col_stations),
        5: lambda fm: _build_facet_5_gaussian_plinth(fm, mats, col_stations),
        6: lambda fm: _build_facet_6_hofstadter_bench(fm, mats, col_stations),
        7: lambda fm: _build_facet_7_spectral_prism(fm, mats, col_stations),
    }
    filament_anchors = {
        0: (-1.08, -0.05, 2.38),
        1: (-1.16, -0.38, BENCH_Z + 0.72),
        2: (-1.08, -0.05, 2.38),
        3: (-1.08, -0.05, 2.38),
        4: (-1.08, -0.05, 2.98),
        5: (-1.08, -0.05, 2.38),
        6: (-1.08, -0.05, 2.38),
        7: (1.08, -0.05, 2.38),
    }

    for i in range(8):
        fm = _facet_matrix(i)
        label, wall_png, desk_png = FACET_PLATES[i]
        _build_framed_screen(
            f"Screen_Wall_{i}_{label}",
            2.12,
            1.22,
            (0.0, -0.05, 2.38),
            wall_png,
            mats,
            col_stations,
            fm,
            strength=1.35,
        )
        _build_framed_screen(
            f"Screen_Console_{i}_{label}",
            0.70,
            0.40,
            (1.26, -0.58, BENCH_Z + 0.14),
            desk_png,
            mats,
            col_stations,
            fm,
            tilt_deg=34.0,
            strength=1.25,
        )
        station_builders[i](fm)
        _add_filament_from_facet(i, filament_anchors[i], mats, col_filaments)

    _build_workshop_props(mats, col_props)
    _setup_lighting_and_world(col_cams)
    cams = _setup_cameras(col_cams)
    _configure_render(samples, width, height)
    return cams


def _parse_args() -> argparse.Namespace:
    """Parse CLI arguments passed after ``--`` to Blender."""
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Build & render The Prime Observatory in Blender.")
    parser.add_argument("--beat", type=int, default=13, help="One Ring & Ford Comb integer.")
    parser.add_argument("--stone-n", type=int, default=113, help="ATG convex-hull height n.")
    parser.add_argument("--samples", type=int, default=32, help="Cycles samples per preview frame.")
    parser.add_argument("--res", default="1280x720", help="Preview resolution WxH.")
    parser.add_argument("--render-previews", action="store_true", help="Render 4 preview stills.")
    parser.add_argument(
        "--blend-out",
        default=str(SCRIPT_DIR / "prime_observatory.blend"),
        help="Output .blend path.",
    )
    return parser.parse_args(argv)


def main() -> None:
    """Entry point executed by Blender ``--python``."""
    args = _parse_args()
    w_str, h_str = args.res.lower().split("x", 1)
    width, height = int(w_str), int(h_str)

    cams = build_scene(
        beat=args.beat,
        stone_n=args.stone_n,
        samples=args.samples,
        width=width,
        height=height,
    )

    blend_path = Path(args.blend_out).resolve()
    blend_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    print(f"[PrimeObservatory] Saved blend file: {blend_path}")

    if args.render_previews:
        renders_dir = SCRIPT_DIR / "renders"
        renders_dir.mkdir(parents=True, exist_ok=True)
        jobs = (
            ("wide", "cam_01_wide.png"),
            ("stone", "cam_02_stone_basin.png"),
            ("ford", "cam_03_ford_gallery.png"),
            ("top", "cam_04_top_octagon.png"),
        )
        scene = bpy.context.scene
        for key, filename in jobs:
            scene.camera = cams[key]
            out_path = renders_dir / filename
            scene.render.filepath = str(out_path)
            bpy.ops.render.render(write_still=True)
            print(f"[PrimeObservatory] Rendered preview: {out_path}")
        scene.camera = cams["wide"]


if __name__ == "__main__":
    main()
