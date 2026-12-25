"""Visual collections and individual rendering routes for QuestionBank.

Role: gather, present · Part of: questionbank/app

The visual catalogue identifies mathematical illustrations independently
of ladder approval. Existing Studio renderers supply their own drawings.
This first collection includes live, reference and illustration artwork.
"""

from . import covers
from . import visual_feedback as feedback
from . import visual_studies


# ---- Collections -------------------------------------------------------

COLLECTIONS = {
    "geometry": {
        "title": "Perimeter and shapes",
        "cover": "perimeter.linear",
        "origin": "Worksheet Studio",
        "status": "Production",
        "source": "projects/worksheet_studio/studio/diagram_gallery.py",
        "description": "Straight edges, curves and composite shapes",
        "fresh": True,
    },
    "angles": {
        "title": "Angle studies",
        "cover": "angles.foundations",
        "origin": "Worksheet Studio",
        "status": "Study",
        "source": "projects/worksheet_studio/angles_gallery_lab.py",
        "description": "Crossings, symmetry, triangles and polygons",
        "fresh": False,
    },
    "fractions": {
        "title": "Fractions",
        "cover": "fractions.full",
        "origin": "Worksheet Studio",
        "status": "Available",
        "source": "projects/worksheet_studio/studio/fraction_scene.py",
        "description": "Partitions, equivalence and number lines",
        "fresh": False,
    },
    "ratio": {
        "title": "Ratio",
        "cover": "ratio.sharing",
        "origin": "Worksheet Studio",
        "status": "Available",
        "source": "projects/worksheet_studio/studio/ratio_scene.py",
        "description": "Counters, grouped quantities and bar models",
        "fresh": False,
    },
    "lines": {
        "title": "Coordinate geometry",
        "cover": "straight_lines.full",
        "origin": "Worksheet Studio",
        "status": "Available",
        "source": "projects/worksheet_studio/studio/coordinate_scene.py",
        "description": "Grids, straight lines and gradients",
        "fresh": False,
    },
    "covers": {
        "title": "Topic illustrations",
        "cover": "algebraic_fractions.full",
        "origin": "QuestionBank",
        "status": "Production",
        "source": "projects/questionbank/app/covers.py",
        "description": "The illustrated teaching library collection",
        "fresh": False,
    },
}


# ---- Development archive -----------------------------------------------

CORE_COLLECTIONS = tuple(COLLECTIONS)

try:
    ARCHIVE = visual_studies.manifest()
    ARCHIVE_ERROR = ""
except Exception as error:
    ARCHIVE = {}
    ARCHIVE_ERROR = str(error)

COLLECTIONS.update(ARCHIVE)


# ---- Public illustration records ---------------------------------------

def record(collection, key, title, svg, caption="", seed=None,
           variant="default", parameters=None):
    group = COLLECTIONS[collection]
    ref = feedback.reference(
        key=key,
        title=title,
        collection=group["title"],
        source=group["source"],
        variant=variant,
        seed=seed,
        version=1,
        parameters=parameters,
    )
    return {
        "collection": collection,
        "reference": ref,
        "svg": svg,
        "caption": caption,
        "origin": group["origin"],
        "status": group["status"],
    }


def cover_rows(rows):
    return [
        record(
            "covers",
            "cover." + item["key"],
            item["title"],
            covers.illustration(item["key"], item["title"]),
            item["area"] + " · Teaching library illustration",
        )
        for item in rows
        if item["key"] in covers.ARTWORK
    ]


def geometry_rows(seed):
    from studio import diagram_gallery, geometry_svg

    result = []
    for example in diagram_gallery.examples(seed):
        result.append(record(
            "geometry",
            "perimeter.q%d" % example["number"],
            example["name"],
            geometry_svg.render(example["scene"]),
            example["stage_title"],
            seed=seed,
            parameters={
                "question": example["number"],
                "stage": example["stage"],
                "category": example["category"],
            },
        ))
    return result


def angle_rows():
    from studio import angles_gallery

    result = []
    for example in angles_gallery.EXAMPLES:
        code, study, title, caption = example[:4]
        result.append(record(
            "angles",
            "angles.study." + code,
            title,
            angles_gallery.illustration(example),
            study + " · " + caption,
            parameters={"study": code},
        ))
    return result


def reference_rows(collection, mode):
    from studio import geometry_svg
    from studio import fraction_gallery, fraction_scene
    from studio import ratio_gallery, ratio_scene
    from studio import lines_gallery, coordinate_scene

    adapters = {
        "fractions": (fraction_gallery, fraction_scene),
        "ratio": (ratio_gallery, ratio_scene),
        "lines": (lines_gallery, coordinate_scene),
    }

    if mode not in ("support", "explain"):
        raise ValueError("Unknown illustration treatment")

    gallery, renderer = adapters[collection]
    result = []
    for index, example in enumerate(gallery.EXAMPLES):
        kind, title, essential, prompt, explanation, answer = example
        scene = renderer.layout(kind, explain=mode == "explain")
        result.append(record(
            collection,
            "%s.%s.%02d" % (collection, kind, index + 1),
            title,
            geometry_svg.render(scene),
            explanation if mode == "explain" else prompt,
            variant=mode,
            parameters={
                "kind": kind,
                "essential": essential,
                "example": index + 1,
            },
        ))
    return result


def load(collection, catalogue_rows, seed=0, mode="support"):
    if collection in ARCHIVE:
        return visual_studies.load(
            collection, ARCHIVE[collection], record
        )
    if collection == "covers":
        return cover_rows(catalogue_rows)
    if collection == "geometry":
        return geometry_rows(seed)
    if collection == "angles":
        return angle_rows()
    if collection in ("fractions", "ratio", "lines"):
        return reference_rows(collection, mode)
    raise ValueError("Unknown visual collection: " + collection)