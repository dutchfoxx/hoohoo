#!/usr/bin/env python3
"""Render Natural Earth maps as SVG cards for the Maps category."""

from __future__ import annotations

import json
import math
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(__file__).resolve().parent / "bank" / "maps.json"
SOURCE = Path(__file__).resolve().parent / "source"
OUT = ROOT / "public" / "maps"

FILES = {
    "countries": (
        "ne_50m_admin_0_countries.geojson",
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson",
    ),
    "rivers": (
        "ne_50m_rivers_lake_centerlines.geojson",
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_rivers_lake_centerlines.geojson",
    ),
    "lakes": (
        "ne_50m_lakes.geojson",
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_lakes.geojson",
    ),
    "places": (
        "ne_50m_populated_places.geojson",
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_populated_places.geojson",
    ),
    "regions": (
        "ne_10m_geography_regions_polys.geojson",
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_10m_geography_regions_polys.geojson",
    ),
    "marine": (
        "ne_10m_geography_marine_polys.geojson",
        "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_10m_geography_marine_polys.geojson",
    ),
}

# Lon/lat boxes that read as a continent, not a tight country crop.
CONTINENT_BOUNDS = {
    "Africa": (-19.0, -35.5, 52.0, 38.0),
    "Europe": (-25.0, 34.0, 42.0, 72.0),
    "Asia": (32.0, -11.0, 150.0, 56.0),
    "North America": (-168.0, 5.0, -50.0, 72.0),
    "South America": (-82.0, -56.0, -34.0, 13.0),
    "Oceania": (110.0, -48.0, 180.0, 2.0),
}

CONTINENT_SLUG = {
    "Africa": "africa",
    "Europe": "europe",
    "Asia": "asia",
    "North America": "north-america",
    "South America": "south-america",
    "Oceania": "oceania",
}

PIN_SKIP = {
    "ALD",
    "ABW",
    "CUW",
    "GRL",
    "GGY",
    "HKG",
    "IMN",
    "JEY",
    "MAC",
    "CYN",
    "SXM",
    "SOL",
    "ATA",
}
PIN_WIDTH = 900
PIN_HEIGHT = 640

PAPER = "#f3ead8"
LAND = "#e0d2b4"
LAND_EDGE = "#cbb892"
FOCUS = "#2f6b4f"
FOCUS_EDGE = "#1d1a15"
RIVER = "#8d3542"
LAKE = "#8a6a32"
MARKER = "#8d3542"
INK = "#1d1a15"
SEA = "#3d6b8a"
SEA_EDGE = "#1d3d52"


def load_layer(key: str) -> list[dict]:
    filename, url = FILES[key]
    path = SOURCE / filename
    SOURCE.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        print(f"Downloading {filename}…")
        urllib.request.urlretrieve(url, path)
    return json.loads(path.read_text(encoding="utf-8"))["features"]


def country_code(feature: dict) -> str:
    props = feature["properties"]
    code = props.get("ADM0_A3") or props.get("ISO_A3") or ""
    return "" if code in {"-99", "-1"} else code


def polygons(geom: dict) -> list[list[list[list[float]]]]:
    kind = geom["type"]
    if kind == "Polygon":
        return [geom["coordinates"]]
    if kind == "MultiPolygon":
        return geom["coordinates"]
    return []


def lines(geom: dict) -> list[list[list[float]]]:
    kind = geom["type"]
    if kind == "LineString":
        return [geom["coordinates"]]
    if kind == "MultiLineString":
        return geom["coordinates"]
    return []


def ring_bbox(ring: list[list[float]]) -> tuple[float, float, float, float]:
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    return min(xs), min(ys), max(xs), max(ys)


def union_bbox(boxes: list[tuple[float, float, float, float]]) -> tuple[float, float, float, float]:
    return (
        min(b[0] for b in boxes),
        min(b[1] for b in boxes),
        max(b[2] for b in boxes),
        max(b[3] for b in boxes),
    )


def expand(box: tuple[float, float, float, float], pad: float) -> tuple[float, float, float, float]:
    return box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad


def context_box(
    box: tuple[float, float, float, float], min_span: float = 28.0
) -> tuple[float, float, float, float]:
    """Grow a river/lake crop into a recognisable regional map instead of a tight strip."""
    west, south, east, north = box
    cx = (west + east) / 2
    cy = (south + north) / 2
    side = max(east - west, north - south, min_span) * 1.2
    return cx - side / 2, cy - side / 2, cx + side / 2, cy + side / 2


def overlaps(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> bool:
    return a[0] <= b[2] and a[2] >= b[0] and a[1] <= b[3] and a[3] >= b[1]


def poly_bbox(poly: list[list[list[float]]]) -> tuple[float, float, float, float]:
    return union_bbox([ring_bbox(ring) for ring in poly if ring])


def feature_bbox(feature: dict) -> tuple[float, float, float, float] | None:
    boxes = []
    for poly in polygons(feature["geometry"]):
        boxes.append(poly_bbox(poly))
    for line in lines(feature["geometry"]):
        if line:
            boxes.append(ring_bbox(line))
    if not boxes:
        return None
    return union_bbox(boxes)


def keep_nearby(feature: dict, pad_deg: float) -> list[list[list[list[float]]]]:
    parts = [poly for poly in polygons(feature["geometry"]) if poly and poly[0]]
    if not parts:
        return []
    parts.sort(key=lambda poly: abs((poly_bbox(poly)[2] - poly_bbox(poly)[0]) * (poly_bbox(poly)[3] - poly_bbox(poly)[1])), reverse=True)
    main = expand(poly_bbox(parts[0]), pad_deg)
    return [poly for poly in parts if overlaps(poly_bbox(poly), main)]


def _point_in_ring(lon: float, lat: float, ring: list[list[float]]) -> bool:
    inside = False
    if len(ring) < 3:
        return False
    j = len(ring) - 1
    for i, point in enumerate(ring):
        xi, yi = point[0], point[1]
        xj, yj = ring[j][0], ring[j][1]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi + 1e-18) + xi:
            inside = not inside
        j = i
    return inside


def keep_around_point(
    feature: dict, lon: float, lat: float, pad_deg: float
) -> list[list[list[list[float]]]]:
    """Crop to the landmass that holds (or is nearest) a capital, not the largest scrap."""
    parts = [poly for poly in polygons(feature["geometry"]) if poly and poly[0]]
    if not parts:
        return []

    def part_area(poly: list[list[list[float]]]) -> float:
        box = poly_bbox(poly)
        return abs((box[2] - box[0]) * (box[3] - box[1]))

    containing = [poly for poly in parts if _point_in_ring(lon, lat, poly[0])]
    if containing:
        containing.sort(key=part_area, reverse=True)
        main = containing[0]
    else:
        parts.sort(
            key=lambda poly: (lon - (poly_bbox(poly)[0] + poly_bbox(poly)[2]) / 2) ** 2
            + (lat - (poly_bbox(poly)[1] + poly_bbox(poly)[3]) / 2) ** 2
        )
        main = parts[0]
    frame = expand(poly_bbox(main), pad_deg)
    nearby = [poly for poly in parts if overlaps(poly_bbox(poly), frame)]
    return nearby or [main]


def find_country(countries: list[dict], code: str) -> dict:
    for feature in countries:
        if country_code(feature) == code:
            return feature
    raise SystemExit(f"Unknown country {code}")


def find_rivers(rivers: list[dict], names: list[str]) -> list[dict]:
    wanted = {name.casefold() for name in names}
    hits = []
    for feature in rivers:
        blob = " ".join(
            str(feature["properties"].get(key) or "") for key in ("name", "name_en", "name_alt")
        ).casefold()
        tokens = {token.strip() for token in blob.replace(",", " ").split() if token.strip()}
        if any(name in blob for name in wanted) or wanted & tokens:
            # Prefer exact name_en / name matches when a short name like "Nile" appears inside "Victoria Nile".
            exact = (feature["properties"].get("name_en") or "").casefold() in wanted or (
                feature["properties"].get("name") or ""
            ).casefold() in wanted
            hits.append((0 if exact else 1, feature))
    hits.sort(key=lambda item: item[0])
    chosen = [feature for _, feature in hits]
    if not chosen:
        raise SystemExit(f"No rivers matching {names}")
    if all(item[0] == 1 for item in hits):
        return chosen
    return [feature for rank, feature in hits if rank == 0] or chosen


def find_lake(lakes: list[dict], name: str) -> dict:
    key = name.casefold()
    exact: dict | None = None
    fuzzy: dict | None = None
    for feature in lakes:
        names = [(feature["properties"].get("name") or ""), (feature["properties"].get("name_en") or "")]
        folded = [value.casefold() for value in names if value]
        if key in folded:
            exact = feature
            break
        if fuzzy is None and any(key in value or value in key for value in folded):
            fuzzy = feature
    if exact:
        return exact
    if fuzzy:
        return fuzzy
    raise SystemExit(f"Unknown lake {name}")


def find_place(places: list[dict], name: str) -> dict:
    key = " ".join(name.casefold().split())
    for feature in places:
        for field in ("NAME", "NAME_EN"):
            value = " ".join(str(feature["properties"].get(field) or "").casefold().split())
            if value == key:
                return feature
    raise SystemExit(f"Unknown place {name}")


def find_capital(places: list[dict], code: str, also: list[str] | None = None) -> dict:
    codes = {code, *(also or [])}
    codes.discard("")
    codes.discard("-99")
    for wanted in ("Admin-0 capital", "Admin-0 capital alt", "Admin-0 region capital"):
        for feature in places:
            if feature["properties"].get("ADM0_A3") in codes and feature["properties"].get("FEATURECLA") == wanted:
                return feature
    raise SystemExit(f"No Admin-0 capital for {code}")


class Projector:
    def __init__(self, box: tuple[float, float, float, float], width: float = 720, height: float = 520) -> None:
        west, south, east, north = box
        pad = 0.08
        span_x = max(east - west, 0.2)
        span_y = max(north - south, 0.2)
        west -= span_x * pad
        east += span_x * pad
        south -= span_y * pad
        north += span_y * pad
        span_x = east - west
        span_y = north - south
        # Keep a mercator-ish vertical stretch at high latitudes without exploding polar maps.
        mid = (south + north) / 2
        stretch = min(2.2, max(1.0, 1 / max(0.35, math.cos(math.radians(mid)))))
        self.west = west
        self.north = north
        self.span_x = span_x
        self.span_y = span_y
        self.width = width
        self.height = height
        fitted = min(width / span_x, height / (span_y * stretch))
        self.scale_x = fitted
        self.scale_y = fitted * stretch
        self.off_x = (width - span_x * self.scale_x) / 2
        self.off_y = (height - span_y * self.scale_y) / 2
        self.width = width
        self.height = height

    def xy(self, lon: float, lat: float) -> tuple[float, float]:
        x = self.off_x + (lon - self.west) * self.scale_x
        y = self.off_y + (self.north - lat) * self.scale_y
        return x, y


def _lerp(a: list[float], b: list[float], t: float) -> list[float]:
    return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]


def _clip_edge(pts: list[list[float]], inside, t_at) -> list[list[float]]:
    if not pts:
        return []
    out: list[list[float]] = []
    prev = pts[-1]
    prev_in = inside(prev)
    for cur in pts:
        cur_in = inside(cur)
        if cur_in:
            if not prev_in:
                out.append(_lerp(prev, cur, t_at(prev, cur)))
            out.append(cur)
        elif prev_in:
            out.append(_lerp(prev, cur, t_at(prev, cur)))
        prev = cur
        prev_in = cur_in
    return out


def clip_ring(ring: list[list[float]], box: tuple[float, float, float, float]) -> list[list[float]]:
    west, south, east, north = box
    pts = [[float(p[0]), float(p[1])] for p in ring]
    if len(pts) >= 2 and pts[0] == pts[-1]:
        pts = pts[:-1]
    if ring_bbox(pts)[2] - ring_bbox(pts)[0] > 180:
        return []

    def tx(a: list[float], b: list[float], x: float) -> float:
        dx = b[0] - a[0]
        return 0.0 if abs(dx) < 1e-12 else (x - a[0]) / dx

    def ty(a: list[float], b: list[float], y: float) -> float:
        dy = b[1] - a[1]
        return 0.0 if abs(dy) < 1e-12 else (y - a[1]) / dy

    pts = _clip_edge(pts, lambda p: p[0] >= west, lambda a, b: tx(a, b, west))
    pts = _clip_edge(pts, lambda p: p[0] <= east, lambda a, b: tx(a, b, east))
    pts = _clip_edge(pts, lambda p: p[1] >= south, lambda a, b: ty(a, b, south))
    pts = _clip_edge(pts, lambda p: p[1] <= north, lambda a, b: ty(a, b, north))
    return pts if len(pts) >= 3 else []


def clip_segment(
    p: list[float], q: list[float], box: tuple[float, float, float, float]
) -> tuple[list[float], list[float]] | None:
    west, south, east, north = box
    x0, y0 = p[0], p[1]
    x1, y1 = q[0], q[1]
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p_num, p_den in (
        (-dx, x0 - west),
        (dx, east - x0),
        (-dy, y0 - south),
        (dy, north - y0),
    ):
        if abs(p_den) < 1e-12 and abs(p_num) < 1e-12:
            continue
        if p_num == 0:
            if p_den < 0:
                return None
            continue
        t = p_den / p_num
        if p_num < 0:
            if t > t1:
                return None
            if t > t0:
                t0 = t
        else:
            if t < t0:
                return None
            if t < t1:
                t1 = t
    return [x0 + t0 * dx, y0 + t0 * dy], [x0 + t1 * dx, y0 + t1 * dy]


def clip_line(line: list[list[float]], box: tuple[float, float, float, float]) -> list[list[list[float]]]:
    if ring_bbox(line)[2] - ring_bbox(line)[0] > 180:
        return []
    segments: list[list[list[float]]] = []
    current: list[list[float]] = []
    for start, end in zip(line, line[1:]):
        clipped = clip_segment([start[0], start[1]], [end[0], end[1]], box)
        if clipped is None:
            if current:
                segments.append(current)
                current = []
            continue
        a, b = clipped
        if not current:
            current = [a, b]
        else:
            current.append(b)
    if len(current) >= 2:
        segments.append(current)
    return segments


def path_polygons(
    polys: list[list[list[list[float]]]],
    proj: Projector,
    clip: tuple[float, float, float, float] | None = None,
) -> str:
    chunks: list[str] = []
    for poly in polys:
        for ring in poly:
            if len(ring) < 3:
                continue
            pts = clip_ring(ring, clip) if clip is not None else ring
            if len(pts) < 3:
                continue
            cmds: list[str] = []
            for index, point in enumerate(pts):
                x, y = proj.xy(point[0], point[1])
                cmds.append(f"{'M' if index == 0 else 'L'}{x:.1f},{y:.1f}")
            cmds.append("Z")
            chunks.append("".join(cmds))
    return "".join(chunks)


def path_lines(
    line_list: list[list[list[float]]],
    proj: Projector,
    clip: tuple[float, float, float, float] | None = None,
) -> str:
    chunks: list[str] = []
    for line in line_list:
        pieces = clip_line(line, clip) if clip is not None else ([line] if len(line) >= 2 else [])
        for piece in pieces:
            if len(piece) < 2:
                continue
            cmds: list[str] = []
            for index, point in enumerate(piece):
                x, y = proj.xy(point[0], point[1])
                cmds.append(f"{'M' if index == 0 else 'L'}{x:.1f},{y:.1f}")
            chunks.append("".join(cmds))
    return "".join(chunks)


def svg(body: str, width: float = 720, height: float = 520, attrs: str = "") -> str:
    extra = f" {attrs.strip()}" if attrs.strip() else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" '
        f'role="img" aria-hidden="true" overflow="hidden"{extra}>'
        f'<rect width="100%" height="100%" fill="{PAPER}"/>'
        f"{body}</svg>\n"
    )


def land_path(countries: list[dict], box: tuple[float, float, float, float], proj: Projector) -> str:
    parts: list[str] = []
    view = expand(box, 1.5)
    for feature in countries:
        d = path_polygons(polygons(feature["geometry"]), proj, clip=view)
        if d:
            parts.append(
                f'<path fill="{LAND}" stroke="{LAND_EDGE}" stroke-width="1" fill-rule="evenodd" d="{d}"/>'
            )
    return "".join(parts)


def render_silhouette(countries: list[dict], code: str, pad: float) -> str:
    feature = find_country(countries, code)
    polys = keep_nearby(feature, pad)
    box = union_bbox([poly_bbox(poly) for poly in polys])
    proj = Projector(box)
    d = path_polygons(polys, proj)
    return svg(
        f'<path fill="{FOCUS}" stroke="{FOCUS_EDGE}" stroke-width="2.2" stroke-linejoin="round" '
        f'fill-rule="evenodd" d="{d}"/>'
    )


def continent_view(
    feature: dict,
    polys: list[list[list[list[float]]]],
    min_frac: float = 0.045,
) -> tuple[float, float, float, float]:
    """Frame a country on its continent, zooming in only when the highlight would vanish."""
    fbox = union_bbox([poly_bbox(poly) for poly in polys])
    continent = str(feature["properties"].get("CONTINENT") or "")
    canned = CONTINENT_BOUNDS.get(continent)
    if canned is None:
        return context_box(fbox, 22)
    west, south, east, north = canned
    pad = 6.0
    west = min(west, fbox[0] - pad)
    south = min(south, fbox[1] - pad)
    east = max(east, fbox[2] + pad)
    north = max(north, fbox[3] + pad)
    vw = max(east - west, 0.5)
    vh = max(north - south, 0.5)
    fw = max(fbox[2] - fbox[0], 0.25)
    fh = max(fbox[3] - fbox[1], 0.25)
    frac = min(fw / vw, fh / vh)
    if frac < min_frac:
        target_w = min(vw, max(fw / min_frac, fw * 6))
        target_h = min(vh, max(fh / min_frac, fh * 6))
        cx = (fbox[0] + fbox[2]) / 2
        cy = (fbox[1] + fbox[3]) / 2
        west, east = cx - target_w / 2, cx + target_w / 2
        south, north = cy - target_h / 2, cy + target_h / 2
    return west, south, east, north


def render_highlight(countries: list[dict], code: str, pad: float) -> str:
    feature = find_country(countries, code)
    polys = keep_nearby(feature, pad)
    box = continent_view(feature, polys)
    proj = Projector(box)
    body = land_path(countries, box, proj)
    d = path_polygons(polys, proj, clip=expand(box, 1))
    body += (
        f'<path fill="{FOCUS}" stroke="{FOCUS_EDGE}" stroke-width="2.2" stroke-linejoin="round" '
        f'fill-rule="evenodd" d="{d}"/>'
    )
    return svg(body)


def render_river(countries: list[dict], rivers: list[dict], names: list[str]) -> str:
    hits = find_rivers(rivers, names)
    boxes = [feature_bbox(feature) for feature in hits]
    box = context_box(expand(union_bbox([b for b in boxes if b]), 2), 26)
    proj = Projector(box)
    body = land_path(countries, box, proj)
    for feature in hits:
        d = path_lines(lines(feature["geometry"]), proj, clip=expand(box, 1))
        if d:
            body += (
                f'<path fill="none" stroke="{RIVER}" stroke-width="3.4" stroke-linecap="round" '
                f'stroke-linejoin="round" d="{d}"/>'
            )
    return svg(body)


def render_lake(countries: list[dict], lakes: list[dict], name: str) -> str:
    feature = find_lake(lakes, name)
    box = context_box(expand(feature_bbox(feature) or (0, 0, 1, 1), 4), 18)
    proj = Projector(box)
    body = land_path(countries, box, proj)
    view = expand(box, 2)
    for lake in lakes:
        lb = feature_bbox(lake)
        if lb is None or not overlaps(lb, view):
            continue
        d = path_polygons(polygons(lake["geometry"]), proj, clip=view)
        if not d:
            continue
        focus = lake is feature
        fill = LAKE if focus else "#c4b894"
        stroke = FOCUS_EDGE if focus else LAND_EDGE
        width = "2.2" if focus else "1"
        body += f'<path fill="{fill}" stroke="{stroke}" stroke-width="{width}" fill-rule="evenodd" d="{d}"/>'
    return svg(body)


def render_city(
    countries: list[dict],
    places: list[dict],
    name: str | None = None,
    code: str | None = None,
    also: list[str] | None = None,
) -> str:
    place = find_capital(places, code, also) if code else find_place(places, name or "")
    lon = float(place["properties"]["LONGITUDE"])
    lat = float(place["properties"]["LATITUDE"])
    polygon_code = code or place["properties"].get("ADM0_A3") or ""
    feature = find_country(countries, polygon_code)
    polys = keep_nearby(feature, 6)
    box = expand(union_bbox([poly_bbox(poly) for poly in polys]), 1.5)
    proj = Projector(box)
    body = land_path(countries, box, proj)
    d = path_polygons(polys, proj)
    body += (
        f'<path fill="{FOCUS}" fill-opacity="0.35" stroke="{FOCUS_EDGE}" stroke-width="1.6" '
        f'fill-rule="evenodd" d="{d}"/>'
    )
    x, y = proj.xy(lon, lat)
    body += capital_arrow(x, y, proj.width, proj.height)
    body += (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{MARKER}" stroke="{PAPER}" stroke-width="3"/>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{PAPER}"/>'
    )
    return svg(body)


def capital_arrow(x: float, y: float, width: float, height: float) -> str:
    """Callout arrow that makes the capital marker read as a point, not the country fill."""
    length = 86.0
    directions = (
        (0.0, -1.0),
        (0.72, -0.7),
        (-0.72, -0.7),
        (1.0, 0.12),
        (-1.0, 0.12),
        (0.55, 0.84),
        (-0.55, 0.84),
        (0.0, 1.0),
    )
    ux, uy = directions[0]
    for dx, dy in directions:
        mag = math.hypot(dx, dy) or 1.0
        cand_x, cand_y = dx / mag, dy / mag
        sx = x + cand_x * length
        sy = y + cand_y * length
        if 22 <= sx <= width - 22 and 22 <= sy <= height - 22:
            ux, uy = cand_x, cand_y
            break
    sx = min(width - 18, max(18, x + ux * length))
    sy = min(height - 18, max(18, y + uy * length))
    tip_gap = 17.0
    tx = x + ux * tip_gap
    ty = y + uy * tip_gap
    vx, vy = tx - sx, ty - sy
    mag = math.hypot(vx, vy) or 1.0
    fx, fy = vx / mag, vy / mag
    px, py = -fy, fx
    head = 18.0
    half = 9.6
    base_x = tx - fx * head
    base_y = ty - fy * head
    shaft_x = tx - fx * (head - 1.2)
    shaft_y = ty - fy * (head - 1.2)
    left_x, left_y = base_x + px * half, base_y + py * half
    right_x, right_y = base_x - px * half, base_y - py * half
    return (
        f'<g class="capital-arrow" pointer-events="none">'
        f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{shaft_x:.1f}" y2="{shaft_y:.1f}" '
        f'stroke="{PAPER}" stroke-width="9" stroke-linecap="round"/>'
        f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{shaft_x:.1f}" y2="{shaft_y:.1f}" '
        f'stroke="{MARKER}" stroke-width="4.4" stroke-linecap="round"/>'
        f'<polygon points="{tx:.1f},{ty:.1f} {left_x:.1f},{left_y:.1f} {right_x:.1f},{right_y:.1f}" '
        f'fill="{MARKER}" stroke="{PAPER}" stroke-width="2.2" stroke-linejoin="round"/>'
        f"</g>"
    )


def _pin_clickable(feature: dict, continent: str) -> bool:
    props = feature["properties"]
    code = country_code(feature)
    if not code or code in PIN_SKIP:
        return False
    if str(props.get("CONTINENT") or "") != continent:
        return False
    if props.get("CONTINENT") == "Antarctica":
        return False
    kind = props.get("TYPE")
    return kind in {"Sovereign country", "Country", "Sovereignty", "Disputed"} or code == "PSX"


def render_pin_capital(
    countries: list[dict],
    places: list[dict],
    code: str,
    also: list[str] | None = None,
) -> str:
    place = find_capital(places, code, also)
    lon = float(place["properties"]["LONGITUDE"])
    lat = float(place["properties"]["LATITUDE"])
    feature = find_country(countries, code)
    polys = keep_around_point(feature, lon, lat, 6)
    box = union_bbox([poly_bbox(poly) for poly in polys])
    # Fit the country to the card. Degree padding made Singapore a speck and Russia a poster.
    proj = Projector(box)
    d = path_polygons(polys, proj)
    body = (
        f'<path fill="{LAND}" stroke="{LAND_EDGE}" stroke-width="2.2" stroke-linejoin="round" '
        f'fill-rule="evenodd" d="{d}"/>'
    )
    cx, cy = proj.xy(lon, lat)
    farthest = 24.0
    for poly in polys:
        for ring in poly:
            for point in ring:
                x, y = proj.xy(point[0], point[1])
                farthest = max(farthest, math.hypot(x - cx, y - cy))
    attrs = f'data-capital-x="{cx:.2f}" data-capital-y="{cy:.2f}" data-max-r="{farthest:.2f}"'
    return svg(body, attrs=attrs)


def render_pin(countries: list[dict], continent: str) -> str:
    box = CONTINENT_BOUNDS.get(continent)
    if box is None:
        raise SystemExit(f"No continent frame for pin map {continent}")
    proj = Projector(box, PIN_WIDTH, PIN_HEIGHT)
    view = expand(box, 1.2)
    body: list[str] = []
    hits: list[str] = []
    for feature in countries:
        d = path_polygons(polygons(feature["geometry"]), proj, clip=view)
        if not d:
            continue
        if _pin_clickable(feature, continent):
            code = country_code(feature)
            name = str(feature["properties"].get("NAME") or code).replace('"', "")
            body.append(
                f'<path class="pin-country" data-code="{code}" data-name="{name}" '
                f'fill="{LAND}" stroke="{LAND_EDGE}" stroke-width="1" fill-rule="evenodd" d="{d}"/>'
            )
            fbox = feature_bbox(feature)
            if fbox is not None:
                x0, y0 = proj.xy(fbox[0], fbox[3])
                x1, y1 = proj.xy(fbox[2], fbox[1])
                if min(abs(x1 - x0), abs(y1 - y0)) < 10:
                    cx = (x0 + x1) / 2
                    cy = (y0 + y1) / 2
                    hits.append(
                        f'<circle class="pin-country pin-hit" data-code="{code}" data-name="{name}" '
                        f'cx="{cx:.1f}" cy="{cy:.1f}" r="8" fill="{LAND}" fill-opacity="0.01" '
                        f'stroke="{INK}" stroke-width="1.2"/>'
                    )
        else:
            body.append(
                f'<path fill="{LAND}" stroke="{LAND_EDGE}" stroke-width="1" fill-rule="evenodd" d="{d}"/>'
            )
    return svg("".join(body) + "".join(hits), PIN_WIDTH, PIN_HEIGHT)


def render_feature(countries: list[dict], hits: list[dict], marine: bool) -> str:
    boxes = [box for box in (feature_bbox(feature) for feature in hits) if box]
    if not boxes:
        raise SystemExit("Geographical feature has no extent")
    raw = union_bbox(boxes)
    if raw[2] - raw[0] > 200:
        raise SystemExit("Geographical feature crosses the antimeridian")
    box = context_box(expand(raw, 1.5), 12)
    proj = Projector(box)
    body = land_path(countries, box, proj)
    polys: list[list[list[list[float]]]] = []
    for feature in hits:
        polys.extend(polygons(feature["geometry"]))
    drawing = path_polygons(polys, proj, clip=expand(box, 1))
    if not drawing:
        raise SystemExit("Geographical feature drew nothing")
    if marine:
        fill, stroke, width = SEA, SEA_EDGE, "1.6"
    else:
        fill, stroke, width = FOCUS, FOCUS_EDGE, "2.2"
    body += (
        f'<path fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" '
        f'fill-rule="evenodd" d="{drawing}"/>'
    )
    return svg(body)


def render_spec(spec: dict, layers: dict[str, list[dict]]) -> str:
    kind = spec["type"]
    if kind == "silhouette":
        return render_silhouette(layers["countries"], spec["country"], float(spec.get("pad", 6)))
    if kind == "highlight":
        return render_highlight(layers["countries"], spec["country"], float(spec.get("pad", 6)))
    if kind == "river":
        return render_river(layers["countries"], layers["rivers"], spec["names"])
    if kind == "lake":
        return render_lake(layers["countries"], layers["lakes"], spec["name"])
    if kind == "city":
        return render_city(
            layers["countries"],
            layers["places"],
            name=spec.get("name"),
            code=spec.get("country"),
            also=spec.get("also") or [],
        )
    if kind == "pin":
        return render_pin(layers["countries"], spec["continent"])
    if kind == "pin-capital":
        return render_pin_capital(
            layers["countries"],
            layers["places"],
            spec["country"],
            spec.get("also") or [],
        )
    if kind == "feature":
        from geo_features import index_features

        layer = spec["layer"]
        source = layers["marine"] if layer == "marine" else layers["regions"]
        hits = index_features(source, layer).get(str(spec["name"]).casefold())
        if not hits:
            raise SystemExit(f"No geometry for feature {spec['name']!r}")
        return render_feature(layers["countries"], hits, layer == "marine")
    raise SystemExit(f"Unknown map type {kind}")


def render_pin_maps(countries: list[dict]) -> list[str]:
    OUT.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    for continent, slug in CONTINENT_SLUG.items():
        filename = f"pin-{slug}.svg"
        (OUT / filename).write_text(render_pin(countries, continent), encoding="utf-8")
        written.append(filename)
    return written


def main() -> None:
    pin_only = "--pin-only" in sys.argv
    if pin_only:
        countries = load_layer("countries")
        written = render_pin_maps(countries)
        print(f"Wrote {len(written)} pin maps to {OUT}: {', '.join(written)}")
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from unpack_maps import pack

        pack()
        return

    bank = json.loads(BANK.read_text(encoding="utf-8"))
    layers = {key: load_layer(key) for key in FILES}
    OUT.mkdir(parents=True, exist_ok=True)
    written = 0
    wanted: set[str] = set()
    rendered: set[str] = set()
    for entry in bank:
        spec = entry.get("map")
        image = entry.get("image")
        if not spec or not image:
            raise SystemExit(f"Maps entry missing map/image: {entry.get('prompt')}")
        filename = Path(image).name
        wanted.add(filename)
        if filename in rendered:
            continue
        dest = OUT / filename
        if dest.is_file() and spec.get("type") != "pin-capital":
            if spec.get("type") != "city" or "capital-arrow" in dest.read_text(encoding="utf-8"):
                rendered.add(filename)
                continue
        svg_text = render_spec(spec, layers)
        dest.write_text(svg_text, encoding="utf-8")
        written += 1
        rendered.add(filename)
    for leftover in OUT.glob("*.svg"):
        if leftover.name not in wanted:
            leftover.unlink()
    print(f"Wrote {written} maps to {OUT}")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from unpack_maps import pack

    pack()


if __name__ == "__main__":
    main()
