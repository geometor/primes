"""Cycles PBR & Dark Observatory material library for Blender 5.2."""

# ruff: noqa: ANN401
from __future__ import annotations

from pathlib import Path
from typing import Any

import bpy  # type: ignore[import-not-found]

__all__ = [
    "PALETTE",
    "build_material_library",
    "make_screen_material",
]

#: Linear-friendly RGB colors calibrated to the ``geometor/primes`` Dark Observatory.
PALETTE: dict[str, tuple[float, float, float, float]] = {
    "basalt": (0.012, 0.017, 0.025, 1.0),
    "slate": (0.009, 0.013, 0.020, 1.0),
    "gunmetal": (0.022, 0.030, 0.042, 1.0),
    "brass": (0.64, 0.42, 0.11, 1.0),
    "copper": (0.62, 0.25, 0.10, 1.0),
    "water": (0.002, 0.008, 0.014, 1.0),
    "teal": (0.035, 0.48, 0.85, 1.0),
    "gold": (0.94, 0.56, 0.12, 1.0),
    "emerald": (0.09, 0.82, 0.28, 1.0),
    "rose": (0.95, 0.18, 0.30, 1.0),
    "glass": (0.86, 0.96, 1.0, 1.0),
    "lamp_warm": (1.0, 0.62, 0.28, 1.0),
    "amber_fluid": (0.95, 0.38, 0.05, 1.0),
    "teal_fluid": (0.04, 0.68, 0.85, 1.0),
    "scope_green": (0.14, 0.92, 0.42, 1.0),
    "book_a": (0.10, 0.04, 0.03, 1.0),
    "book_b": (0.03, 0.07, 0.10, 1.0),
    "book_c": (0.09, 0.08, 0.04, 1.0),
    "parchment": (0.72, 0.64, 0.48, 1.0),
}


def _set_input(bsdf: Any, name: str, value: Any) -> None:
    """Safely assign a Principled BSDF input socket across Blender 4/5 versions."""
    sock = bsdf.inputs.get(name)
    if sock is not None:
        sock.default_value = value


def _new_bsdf_material(
    name: str,
    base_color: tuple[float, float, float, float],
    *,
    metallic: float = 0.0,
    roughness: float = 0.5,
    transmission: float = 0.0,
    ior: float = 1.45,
    emission_color: tuple[float, float, float, float] | None = None,
    emission_strength: float = 0.0,
    coat_weight: float = 0.0,
) -> Any:
    """Create and configure a Principled BSDF material."""
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    if bsdf is None:
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    _set_input(bsdf, "Base Color", base_color)
    _set_input(bsdf, "Metallic", metallic)
    _set_input(bsdf, "Roughness", roughness)
    _set_input(bsdf, "IOR", ior)
    if transmission > 0.0:
        _set_input(bsdf, "Transmission Weight", transmission)
    if coat_weight > 0.0:
        _set_input(bsdf, "Coat Weight", coat_weight)
    if emission_color is not None and emission_strength > 0.0:
        _set_input(bsdf, "Emission Color", emission_color)
        _set_input(bsdf, "Emission Strength", emission_strength)
    return mat


def _add_noise_bump(
    mat: Any,
    *,
    scale: float = 28.0,
    detail: float = 6.0,
    strength: float = 0.08,
    distance: float = 0.008,
) -> None:
    """Wire a subtle procedural noise bump into a material's Principled BSDF."""
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    if bsdf is None or bsdf.inputs.get("Normal") is None:
        return
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = detail
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = distance
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def _make_water_material() -> Any:
    """Create mirror-dark obsidian water with gentle concentric ripple bump."""
    mat = _new_bsdf_material(
        "mat_dark_water",
        PALETTE["water"],
        metallic=0.0,
        roughness=0.025,
        ior=1.333,
        coat_weight=0.8,
    )
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "RINGS"
    wave.rings_direction = "Z"
    wave.inputs["Scale"].default_value = 9.0
    wave.inputs["Distortion"].default_value = 0.35
    wave.inputs["Detail"].default_value = 1.5
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.07
    bump.inputs["Distance"].default_value = 0.006
    nt.links.new(tex_coord.outputs["Object"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_screen_material(name: str, image_path: Path, strength: float = 1.45) -> Any:
    """Create an emissive monitor screen material displaying a real PNG plate."""
    mat = _new_bsdf_material(
        name,
        (0.006, 0.008, 0.012, 1.0),
        roughness=0.14,
        coat_weight=0.4,
    )
    if not image_path.exists():
        raise FileNotFoundError(f"Missing screen plate image: {image_path}")
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(str(image_path), check_existing=True)
    img.pack()
    tex.image = img
    tex.extension = "CLIP"
    _set_input(bsdf, "Emission Strength", strength)
    em_sock = bsdf.inputs.get("Emission Color")
    if em_sock is not None:
        nt.links.new(tex.outputs["Color"], em_sock)
    base_sock = bsdf.inputs.get("Base Color")
    if base_sock is not None:
        nt.links.new(tex.outputs["Color"], base_sock)
    return mat


def build_material_library() -> dict[str, Any]:
    """Build and return the complete Observatory material dictionary."""
    basalt = _new_bsdf_material("mat_basalt_wall", PALETTE["basalt"], roughness=0.72)
    _add_noise_bump(basalt, scale=14.0, detail=7.0, strength=0.12, distance=0.010)

    slate = _new_bsdf_material(
        "mat_slate_floor", PALETTE["slate"], roughness=0.38, coat_weight=0.15
    )
    _add_noise_bump(slate, scale=9.0, detail=5.0, strength=0.05, distance=0.006)

    brass = _new_bsdf_material(
        "mat_brass", PALETTE["brass"], metallic=0.94, roughness=0.26
    )
    _add_noise_bump(brass, scale=65.0, detail=4.0, strength=0.03, distance=0.002)

    copper = _new_bsdf_material(
        "mat_copper", PALETTE["copper"], metallic=0.92, roughness=0.28
    )

    gunmetal = _new_bsdf_material(
        "mat_gunmetal", PALETTE["gunmetal"], metallic=0.84, roughness=0.36
    )

    stone_sub = _new_bsdf_material(
        "mat_stone_submerged",
        (0.05, 0.58, 0.76, 1.0),
        roughness=0.08,
        transmission=0.82,
        ior=1.46,
        coat_weight=0.6,
        emission_color=(0.03, 0.42, 0.58, 1.0),
        emission_strength=0.22,
    )

    stone_cap = _new_bsdf_material(
        "mat_stone_cap",
        (0.72, 0.14, 0.22, 1.0),
        roughness=0.16,
        transmission=0.35,
        ior=1.48,
        coat_weight=0.6,
        emission_color=PALETTE["rose"],
        emission_strength=0.55,
    )

    ford_glass = _new_bsdf_material(
        "mat_ford_glass",
        PALETTE["glass"],
        roughness=0.02,
        transmission=0.96,
        ior=1.52,
        coat_weight=0.5,
    )

    skylight_glass = _new_bsdf_material(
        "mat_skylight_glass",
        (0.42, 0.62, 0.88, 1.0),
        roughness=0.08,
        transmission=0.90,
        ior=1.48,
        emission_color=(0.14, 0.24, 0.42, 1.0),
        emission_strength=0.55,
    )

    return {
        "basalt": basalt,
        "slate": slate,
        "brass": brass,
        "copper": copper,
        "gunmetal": gunmetal,
        "water": _make_water_material(),
        "stone_submerged": stone_sub,
        "stone_cap": stone_cap,
        "ford_glass": ford_glass,
        "skylight_glass": skylight_glass,
        "glow_gold": _new_bsdf_material(
            "mat_glow_gold",
            PALETTE["gold"],
            roughness=0.2,
            emission_color=PALETTE["gold"],
            emission_strength=3.6,
        ),
        "glow_filament": _new_bsdf_material(
            "mat_glow_filament",
            PALETTE["gold"],
            roughness=0.1,
            emission_color=PALETTE["gold"],
            emission_strength=1.25,
        ),
        "glow_cyan": _new_bsdf_material(
            "mat_glow_cyan",
            PALETTE["teal"],
            roughness=0.15,
            emission_color=PALETTE["teal"],
            emission_strength=2.8,
        ),
        "glow_emerald": _new_bsdf_material(
            "mat_glow_emerald",
            PALETTE["emerald"],
            roughness=0.15,
            emission_color=PALETTE["emerald"],
            emission_strength=3.2,
        ),
        "glow_rose": _new_bsdf_material(
            "mat_glow_rose",
            PALETTE["rose"],
            roughness=0.15,
            emission_color=PALETTE["rose"],
            emission_strength=3.2,
        ),
        "lamp_warm": _new_bsdf_material(
            "mat_lamp_warm",
            PALETTE["lamp_warm"],
            emission_color=PALETTE["lamp_warm"],
            emission_strength=8.0,
        ),
        "fluid_amber": _new_bsdf_material(
            "mat_fluid_amber",
            PALETTE["amber_fluid"],
            roughness=0.12,
            transmission=0.55,
            emission_color=PALETTE["amber_fluid"],
            emission_strength=2.4,
        ),
        "fluid_teal": _new_bsdf_material(
            "mat_fluid_teal",
            PALETTE["teal_fluid"],
            roughness=0.12,
            transmission=0.55,
            emission_color=PALETTE["teal_fluid"],
            emission_strength=2.4,
        ),
        "scope_green": _new_bsdf_material(
            "mat_scope_green",
            PALETTE["scope_green"],
            roughness=0.12,
            emission_color=PALETTE["scope_green"],
            emission_strength=2.8,
        ),
        "book_a": _new_bsdf_material("mat_book_a", PALETTE["book_a"], roughness=0.78),
        "book_b": _new_bsdf_material("mat_book_b", PALETTE["book_b"], roughness=0.76),
        "book_c": _new_bsdf_material("mat_book_c", PALETTE["book_c"], roughness=0.75),
        "parchment": _new_bsdf_material(
            "mat_parchment", PALETTE["parchment"], roughness=0.82
        ),
    }
