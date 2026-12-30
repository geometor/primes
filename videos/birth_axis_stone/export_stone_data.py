#!/usr/bin/env python3
"""Precompute exact deterministic 3D data for PRIMER 03 · THE BIRTH-AXIS STONE.

Outputs ``stone_data.js`` defining ``window.STONE_DATA`` containing:
  - ``zetaLedger``: exact per-integer quantum ``eps(k)`` and cumulative ``spent/E0`` for k=2..40
  - ``birthAxis``: exact port of Mac Baconai's ``One_Ring_Birth_Axis_Stone.html``
    signed-z Velocity-Verlet + expanding contact-ball + incremental 3D convex hull
    across the first 85 primes (p = 2..439)
  - ``sphere``: exact port of Mac Baconai's ``One_Ring_Bounded_Spherical_Envelope.html``
    (Archimedes equal-area latitude, bounded radius, incremental convex hull + gold edge memory)
    at key milestones up to V = 160 (p = 941)
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

PKG_DIR = Path(__file__).resolve().parent
TAU = 2.0 * math.pi
E0 = (math.pi**2 / 6.0 + math.pi**4 / 90.0 + math.pi**6 / 945.0 - 3.0) / 2.0


def _eps(k: int) -> float:
    return 0.5 * (k**-2 + k**-4 + k**-6)


def _is_silence(n: int) -> bool:
    if n < 2:
        return False
    k = 2
    while k * k <= n:
        if (n - k) % k == 0:
            return False
        k += 1
    return True


def _sub(a: list[float], b: list[float]) -> list[float]:
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def _dot(a: list[float], b: list[float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a: list[float], b: list[float]) -> list[float]:
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _norm(a: list[float]) -> float:
    return math.sqrt(_dot(a, a))


def _convex_hull_3d(pts: list[list[float]], tol: float = 1e-9) -> dict[str, Any]:
    """Exact incremental 3D convex hull matching Mac Baconai's ``envelope()``."""
    n = len(pts)
    if n < 2:
        return {"rank": 0, "faces": [], "edges": [], "volume": 0.0, "area": 0.0, "psi": 0.0, "outer": list(range(n)), "euler": 0, "centroid": [0.0, 0.0, 0.0]}
    a = 0
    b = max(range(1, n), key=lambda i: _norm(_sub(pts[i], pts[a])))
    ab = _sub(pts[b], pts[a])
    ab_len = _norm(ab)
    if ab_len < tol:
        return {"rank": 0, "faces": [], "edges": [], "volume": 0.0, "area": 0.0, "psi": 0.0, "outer": [0], "euler": 0, "centroid": pts[0][:]}
    c = max(range(n), key=lambda i: _norm(_cross(ab, _sub(pts[i], pts[a]))))
    nv = _cross(ab, _sub(pts[c], pts[a]))
    nv_len = _norm(nv)
    if nv_len / ab_len < tol:
        cx = sum(p[0] for p in pts) / n
        cy = sum(p[1] for p in pts) / n
        cz = sum(p[2] for p in pts) / n
        return {"rank": 1, "faces": [], "edges": [[a, b]], "volume": 0.0, "area": 0.0, "psi": 0.0, "outer": [a, b], "euler": 0, "centroid": [cx, cy, cz]}
    d = max(range(n), key=lambda i: abs(_dot(nv, _sub(pts[i], pts[a]))))
    if abs(_dot(nv, _sub(pts[d], pts[a]))) / nv_len < tol:
        cx = sum(p[0] for p in pts) / n
        cy = sum(p[1] for p in pts) / n
        cz = sum(p[2] for p in pts) / n
        return {"rank": 2, "faces": [[a, b, c]], "edges": [[a, b], [b, c], [c, a]], "volume": 0.0, "area": 0.0, "psi": 0.0, "outer": [a, b, c], "euler": 1, "centroid": [cx, cy, cz]}

    inside = [(pts[a][j] + pts[b][j] + pts[c][j] + pts[d][j]) / 4.0 for j in range(3)]

    def face_normal(f: list[int]) -> list[float]:
        return _cross(_sub(pts[f[1]], pts[f[0]]), _sub(pts[f[2]], pts[f[0]]))

    def orient(f: list[int]) -> list[int]:
        if _dot(face_normal(f), _sub(inside, pts[f[0]])) > 0:
            return [f[0], f[2], f[1]]
        return f

    def dist(f: list[int], i: int) -> float:
        fn = face_normal(f)
        fl = _norm(fn)
        if fl < 1e-18:
            return 0.0
        return _dot(fn, _sub(pts[i], pts[f[0]])) / fl

    faces = [orient([a, b, c]), orient([a, b, d]), orient([a, c, d]), orient([b, c, d])]
    base = {a, b, c, d}
    for i in range(n):
        if i in base:
            continue
        vis = [f for f in faces if dist(f, i) > tol]
        if not vis:
            continue
        rim: dict[tuple[int, int], tuple[int, int]] = {}
        for f in vis:
            for j in range(3):
                x, y = f[j], f[(j + 1) % 3]
                k = (min(x, y), max(x, y))
                if k in rim:
                    del rim[k]
                else:
                    rim[k] = (x, y)
        vis_set = {tuple(f) for f in vis}
        faces = [f for f in faces if tuple(f) not in vis_set]
        for x, y in rim.values():
            faces.append(orient([x, y, i]))

    area = 0.0
    vol = 0.0
    cx = cy = cz = 0.0
    edges_set: set[tuple[int, int]] = set()
    outer_set: set[int] = set()
    for f in faces:
        p0, p1, p2 = pts[f[0]], pts[f[1]], pts[f[2]]
        outer_set.update(f)
        for j in range(3):
            x, y = f[j], f[(j + 1) % 3]
            edges_set.add((min(x, y), max(x, y)))
        cr = _cross(_sub(p1, p0), _sub(p2, p0))
        area += _norm(cr) * 0.5
        sv = _dot(p0, _cross(p1, p2)) / 6.0
        vol += sv
        cx += sv * (p0[0] + p1[0] + p2[0]) / 4.0
        cy += sv * (p0[1] + p1[1] + p2[1]) / 4.0
        cz += sv * (p0[2] + p1[2] + p2[2]) / 4.0

    abs_vol = abs(vol)
    psi = ((36.0 * math.pi * abs_vol * abs_vol) ** (1.0 / 3.0)) / area if area > 1e-18 else 0.0
    euler = len(outer_set) - len(edges_set) + len(faces)
    centroid = [cx / vol, cy / vol, cz / vol] if abs_vol > 1e-16 else [sum(p[j] for p in pts) / n for j in range(3)]
    return {
        "rank": 3,
        "faces": faces,
        "edges": [list(e) for e in sorted(edges_set)],
        "volume": abs_vol,
        "area": area,
        "psi": psi,
        "outer": sorted(outer_set),
        "euler": euler,
        "centroid": centroid,
    }


def _round_vec(v: list[float], nd: int = 4) -> list[float]:
    return [round(x, nd) for x in v]


def _build_zeta_ledger() -> list[dict[str, float | int]]:
    out = []
    cum = 0.0
    for k in range(2, 41):
        e = _eps(k)
        cum += e
        out.append({
            "k": k,
            "prime": _is_silence(k),
            "eps": round(e, 6),
            "e2": round(0.5 * k**-2, 6),
            "e4": round(0.5 * k**-4, 6),
            "e6": round(0.5 * k**-6, 6),
            "cum": round(cum, 6),
            "frac": round(cum / E0, 5),
        })
    return out


def _build_birth_axis_snapshots(max_v: int = 85) -> list[dict[str, Any]]:
    """Simulate ``One_Ring_Birth_Axis_Stone.html`` up to ``max_v`` prime births."""
    def field(n: int) -> list[float]:
        f = [0.0, 0.0, 0.0]
        for k in range(2, n):
            ek = _eps(k)
            for m in (1, 2, 3):
                r = (n - k) / (k**m)
                d = 0.0 if m == 3 else 0.3
                w = ek * math.exp(-(((d - r) / 0.06) ** 2))
                f[m - 1] += w * math.sin(TAU * r)
        return f

    dirs_obs = []
    for i in range(96):
        z = 1.0 - 2.0 * (i + 0.5) / 96.0
        ang = i * math.pi * (3.0 - math.sqrt(5.0))
        rad = math.sqrt(max(0.0, 1.0 - z * z))
        dirs_obs.append((rad * math.cos(ang), rad * math.sin(ang), z))

    P: list[dict[str, list[float]]] = []
    B: list[tuple[int, int, float]] = []
    t = 1
    spent = 0.0
    bank = 0.0
    seed = 0.05
    snapshots: list[dict[str, Any]] = []

    def energy() -> tuple[float, float]:
        kin = sum(0.5 * (p["v"][0] ** 2 + p["v"][1] ** 2 + p["v"][2] ** 2) for p in P)
        pot = 0.0
        for a, b, l0 in B:
            d = math.dist(P[a]["q"], P[b]["q"])
            pot += 0.5 * (d - l0) ** 2
        return kin, pot

    def forces() -> list[list[float]]:
        F = [[0.0, 0.0, 0.0] for _ in P]
        for a, b, l0 in B:
            dx = P[b]["q"][0] - P[a]["q"][0]
            dy = P[b]["q"][1] - P[a]["q"][1]
            dz = P[b]["q"][2] - P[a]["q"][2]
            r = math.sqrt(dx * dx + dy * dy + dz * dz)
            if r > 1e-12:
                s = (r - l0) / r
                F[a][0] += s * dx; F[a][1] += s * dy; F[a][2] += s * dz
                F[b][0] -= s * dx; F[b][1] -= s * dy; F[b][2] -= s * dz
        return F

    def evolve() -> None:
        nonlocal bank
        if len(P) < 2:
            return
        kin0, pot0 = energy()
        target = kin0 + pot0 + bank
        last = len(P) - 1
        old_q = [p["q"][:] for p in P]
        old_v = [p["v"][:] for p in P]
        for attempt in range(8):
            dt = 0.002 / (2**attempt)
            for i in range(len(P)):
                P[i]["q"] = old_q[i][:]
                P[i]["v"] = old_v[i][:]
            F = forces()
            for i in range(last):
                for j in range(3):
                    P[i]["v"][j] += 0.5 * dt * F[i][j]
                    P[i]["q"][j] += dt * P[i]["v"][j]
            for i in range(last):
                q = P[i]["q"]
                r = math.hypot(q[0] / 0.5, q[1] / 0.4)
                if r > 1.0:
                    q[0] /= r
                    q[1] /= r
            F = forces()
            for i in range(last):
                for j in range(3):
                    P[i]["v"][j] += 0.5 * dt * F[i][j]
            for i in range(last):
                q, v = P[i]["q"], P[i]["v"]
                r = math.hypot(q[0] / 0.5, q[1] / 0.4)
                if r >= 1.0 - 1e-10:
                    nx, ny = q[0] / 0.25, q[1] / 0.16
                    dd = v[0] * nx + v[1] * ny
                    if dd > 0.0:
                        h = dd / (nx * nx + ny * ny)
                        v[0] -= h * nx
                        v[1] -= h * ny
            kin, pot = energy()
            if pot > target + 1e-12:
                continue
            if kin > 1e-20:
                sc = math.sqrt(max(0.0, target - pot) / kin)
                for i in range(last):
                    P[i]["v"] = [x * sc for x in P[i]["v"]]
                bank = 0.0
            else:
                bank = target - (kin + pot)
            return
        for i in range(len(P)):
            P[i]["q"] = old_q[i]
            P[i]["v"] = old_v[i]

    for _ in range(max_v):
        old_t = t
        t += 1
        while not _is_silence(t):
            t += 1
        budget = sum(_eps(k) for k in range(old_t + 1, t + 1))
        spent += budget
        f = field(t)
        if P:
            d = [f[0] - f[1], f[0] + f[1], seed * f[2]]
            dn = _norm(d) or 1.0
            budget += bank
            bank = 0.0
            direction = [x / dn for x in d]
            dirs = [_cross(direction, p["q"]) for p in P]
            bb = sum(x * x for dr in dirs for x in dr)
            if bb < 1e-20:
                dirs = [direction[:] for _ in P]
                bb = len(P) * sum(x * x for x in direction)
            aa = sum(P[i]["v"][j] * dirs[i][j] for i in range(len(P)) for j in range(3))
            if bb > 1e-20:
                imp = (-aa + math.sqrt(aa * aa + 2.0 * bb * budget)) / bb
                for i in range(len(P)):
                    for j in range(3):
                        P[i]["v"][j] += imp * dirs[i][j]
            else:
                bank += budget
        else:
            bank += budget
        P.append({"q": [0.0, 0.0, 0.0], "v": [0.0, 0.0, 0.0]})

        # Evolve to next silence event while sweeping expanding contact sphere
        nxt = t + 1
        while not _is_silence(nxt):
            nxt += 1
        gap = nxt - t
        front_age = 0.0
        hit: set[int] = set()
        new_bonds: list[list[int]] = []
        last = len(P) - 1
        for _tick in range(24 * gap):
            evolve()
            front_age += 1.0 / 24.0
            if len(P) >= 2:
                rad = front_age / t
                for i in range(last):
                    if i in hit:
                        continue
                    dist = _norm(P[i]["q"])
                    if dist <= rad:
                        hit.add(i)
                        B.append((i, last, dist))
                        new_bonds.append([i, last])

        # Record end-of-gap snapshot (full hull + metrics)
        pts = [p["q"] for p in P]
        hull = _convex_hull_3d(pts)
        ws = [
            max(p[0] * u[0] + p[1] * u[1] + p[2] * u[2] for p in pts)
            - min(p[0] * u[0] + p[1] * u[1] + p[2] * u[2] for p in pts)
            for u in dirs_obs
        ]
        mean_w = sum(ws) / len(ws)
        cv = math.sqrt(sum((w - mean_w) ** 2 for w in ws) / len(ws)) / mean_w if mean_w > 1e-12 else 1.0
        kin, pot = energy()
        zs = [p[2] for p in pts]
        snapshots.append({
            "v": len(P),
            "p": t,
            "gap": gap,
            "rMax": round(gap / t, 5),
            "spent": round(spent, 5),
            "kin": round(kin, 5),
            "pot": round(pot, 5),
            "cv": round(cv, 4),
            "psi": round(hull["psi"], 4),
            "outer": len(hull["outer"]),
            "euler": hull["euler"],
            "zMin": round(min(zs), 4),
            "zMax": round(max(zs), 4),
            "centroid": _round_vec(hull["centroid"], 4),
            "newBonds": len(new_bonds),
            "pts": [_round_vec(p, 4) for p in pts],
            "bonds": [[a, b] for a, b, _ in B],
            "hullFaces": hull["faces"],
        })
    return snapshots


def _build_sphere_snapshots(targets: tuple[int, ...] = (4, 10, 22, 60, 140)) -> list[dict[str, Any]]:
    """Exact port of Mac Baconai's ``One_Ring_Bounded_Spherical_Envelope.html``."""
    limit = 0.5 * 0.8  # b = 0.8 for 3-4-5 ellipse -> 0.4
    primes = []
    n = 2
    max_target = max(targets)
    while len(primes) < max_target:
        if _is_silence(n):
            primes.append(n)
        n += 1

    clock = [0.0, 0.0, 0.0]
    prev_t = 1
    dirs: list[list[float]] = []
    mem_edges: set[tuple[int, int]] = set()
    out: list[dict[str, Any]] = []

    for idx, t in enumerate(primes):
        dt = t - prev_t
        for k in range(2, t):
            age = min(dt, t - k)
            clock[0] += age / k
            clock[1] += age / (k * k)
            clock[2] += age / (k * k * k)
        prev_t = t
        R = limit * (1.0 - 0.5 * math.exp(-clock[2]))
        alpha = TAU * clock[0]
        z = 2.0 * ((clock[1] % 1.0 + 1.0) % 1.0) - 1.0
        s = math.sqrt(max(0.0, 1.0 - z * z))
        dirs.append([s * math.cos(alpha), s * math.sin(alpha), z])

        v_count = idx + 1
        if v_count == 2:
            mem_edges.add((0, 1))
        elif v_count == 3:
            mem_edges.update([(0, 1), (1, 2), (0, 2)])
        elif v_count >= 4 and (v_count <= 26 or v_count in targets):
            pts = [[d[0] * R, d[1] * R, d[2] * R] for d in dirs]
            hull = _convex_hull_3d(pts)
            for a, b in hull["edges"]:
                mem_edges.add((min(a, b), max(a, b)))
            if v_count in targets:
                out.append({
                    "v": v_count,
                    "p": t,
                    "radius": round(R, 4),
                    "psi": round(hull["psi"], 4),
                    "faces": hull["faces"],
                    "pts": [_round_vec(p, 4) for p in pts],
                    "edges": hull["edges"],
                    "memory": [[a, b] for a, b in sorted(mem_edges)][:420],
                })
    return out


def main() -> None:
    print("Computing even-zeta ledger...", flush=True)
    zeta_ledger = _build_zeta_ledger()
    print("Simulating Birth-Axis Stone (85 primes)...", flush=True)
    birth_axis = _build_birth_axis_snapshots(85)
    for idx in (0, 4, 9, 24, 49, 79, 84):
        s = birth_axis[idx]
        print(
            f"  V={s['v']:2d} p={s['p']:3d} gap={s['gap']:2d} rMax={s['rMax']:.4f} "
            f"cv={s['cv']:.3f} psi={s['psi']:.3f} z=[{s['zMin']:.3f},{s['zMax']:.3f}] "
            f"kin={s['kin']:.4f} pot={s['pot']:.4f}",
            flush=True,
        )
    print("Simulating Bounded Spherical Envelope (Philosopher's Stone)...", flush=True)
    sphere = _build_sphere_snapshots((4, 10, 22, 60, 140))
    for s in sphere:
        print(f"  Sphere V={s['v']:3d} p={s['p']:3d} R={s['radius']:.4f} psi={s['psi']:.4f} faces={len(s['faces'])}", flush=True)

    payload = {
        "E0": round(E0, 8),
        "zetaLedger": zeta_ledger,
        "birthAxis": birth_axis,
        "sphere": sphere,
    }
    out_path = PKG_DIR / "stone_data.js"
    out_path.write_text("window.STONE_DATA = " + json.dumps(payload, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"Wrote {out_path} ({out_path.stat().st_size / 1024:.1f} KB)", flush=True)


if __name__ == "__main__":
    main()
