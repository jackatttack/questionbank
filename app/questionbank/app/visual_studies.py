"""Read archived mathematical studies without running development labs.

Role: gather, present · Part of: questionbank/app · Pure

The small manifest is read at startup. Each illustration collection
is loaded separately through the existing bounded visual cache.
"""

from pathlib import Path
import json


# ---- Settings ---------------------------------------------------------

ROOT = Path(__file__).resolve().parent / "visual_archive"

COVERS = {
    "indices_studies": "indices.full",
    "probability": "probability.foundations",
    "probability_spaces": "probability.foundations",
    "probability_trees": "probability.foundations",
    "averages_studies": "averages.full",
    "factors_studies": "factors.full",
    "bearings_studies": "bearings.full",
    "pythagoras_studies": "pythagoras.full",
    "connected_angles": "angles.parallel",
    "connected_angles_ghi": "angles.triangles",
    "general_triangles": "trigonometry.right",
    "straight_lines_studies": "straight_lines.full",
    "quadratics_studies": "factorising.full",
    "circle_theorems_studies": "circle.theorems",
    "circle_tangents_studies": "circle.tangents",
    "circle_symmetry_studies": "circle.tangents",
    "circle_radius_studies": "circle.connected",
    "circle_connected_studies": "circle.connected",
    "circle_challenge_studies": "circle.connected",
}

SECTIONS = (
    ("Mathematical notation", (
        "indices_studies",
    )),
    ("Probability", (
        "probability",
        "probability_spaces",
        "probability_trees",
    )),
    ("Number and statistics", (
        "averages_studies",
        "factors_studies",
    )),
    ("Geometry", (
        "bearings_studies",
        "pythagoras_studies",
        "connected_angles",
        "connected_angles_ghi",
        "general_triangles",
    )),
    ("Circle theorems", (
        "circle_theorems_studies",
        "circle_tangents_studies",
        "circle_symmetry_studies",
        "circle_radius_studies",
        "circle_connected_studies",
        "circle_challenge_studies",
    )),
    ("Graphs and coordinates", (
        "straight_lines_studies",
        "quadratics_studies",
    )),
)


# ---- Manifest ---------------------------------------------------------

def manifest():
    path = ROOT / "index.json"
    if not path.exists():
        return {}

    saved = json.loads(path.read_text(encoding="utf-8"))
    if saved.get("version") != 1:
        raise ValueError("Unsupported visual archive version")

    result = {}
    for raw in saved["collections"]:
        key = raw["key"]
        if key in result:
            raise ValueError("Duplicate visual collection " + key)

        if raw["file"] != key + ".json":
            raise ValueError("Unexpected visual archive filename")

        if not key.replace("_", "").isalnum():
            raise ValueError("Invalid visual collection key")

        result[key] = dict(
            raw,
            cover=COVERS.get(key, "indices.full"),
            fresh=False,
            archive=True,
        )
    return result


def load(key, group, make_record):
    path = ROOT / group["file"]
    if not path.exists():
        raise ValueError(
            "Missing visual archive. Run build_visual_archive.py"
        )

    data = json.loads(path.read_text(encoding="utf-8"))

    if len(data) != group["count"]:
        raise ValueError("Incomplete illustration collection " + key)

    result = []
    for entry in data:
        code = entry["code"]

        item = make_record(
            key,
            "archive.%s.%s" % (key, code),
            entry["title"],
            entry["markup"],
            entry["caption"],
            variant="study",
            parameters={
                "code": code,
                "study": entry["study"],
                "format": entry["format"],
                "fingerprint": entry["fingerprint"],
            },
        )

        item["study"] = entry["study"]
        item["code"] = code
        item["format"] = entry["format"]
        item["reference"]["version"] = group["version"]
        result.append(item)

    return result