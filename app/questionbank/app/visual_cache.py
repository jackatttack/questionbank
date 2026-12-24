"""Window-owned cache for QuestionBank mathematical illustrations.

Role: gather, store · Part of: questionbank/app · Pure

Static collections are generated on first use. Seeded collections retain
Set A and only the most recent alternative seed. The cache is owned by
the application window, never by a permanent module-level singleton.

Limits are based on estimated UTF-8 drawing and caption payload sizes.
These estimates do not include native WebView or Python object overhead.
"""

from collections import OrderedDict
from time import perf_counter

from . import visual_catalogue


# ---- Settings (editable) -----------------------------------------------

MAX_COLLECTIONS = 12       # Maximum retained collection treatments.
MAX_PAYLOAD = 3 * 1024 * 1024   # Approximate SVG and caption bytes.


# ---- Payload estimates -------------------------------------------------

def payload_size(items):
    return sum(
        len(item["svg"].encode("utf-8"))
        + len(item["caption"].encode("utf-8"))
        for item in items
    )


class VisualCache:
    """Bounded least-recently-used cache for one visual library window."""

    def __init__(self, rows, max_collections=MAX_COLLECTIONS,
                 max_payload=MAX_PAYLOAD, loader=None):
        self.rows = rows
        self.max_collections = max_collections
        self.max_payload = max_payload
        self.loader = loader or visual_catalogue.load
        self.entries = OrderedDict()
        self.bytes_used = 0
        self.hits = 0
        self.misses = 0
        self.evictions = 0
        self.build_seconds = 0.0

    def key_for(self, collection, seed, mode):
        """Ignore options which cannot affect a collection's artwork."""
        if collection != "geometry":
            seed = 0
        if collection not in ("fractions", "ratio", "lines"):
            mode = "default"
        return collection, seed, mode

    def discard(self, key):
        if key in self.entries:
            _, size = self.entries.pop(key)
            self.bytes_used -= size
            self.evictions += 1

    def clear(self):
        self.entries.clear()
        self.bytes_used = 0

    def load(self, collection, seed=0, mode="support"):
        key = self.key_for(collection, seed, mode)

        if key in self.entries:
            self.hits += 1
            self.entries.move_to_end(key)
            return self.entries[key][0]

        self.misses += 1
        start = perf_counter()
        items = self.loader(collection, self.rows, seed, mode)
        self.build_seconds += perf_counter() - start

        size = payload_size(items)

        if collection == "geometry" and seed:
            for old in list(self.entries):
                if old[0] == collection and old[1] != 0:
                    self.discard(old)

        if size > self.max_payload or self.max_collections < 1:
            return items

        while self.entries and (
            len(self.entries) >= self.max_collections
            or self.bytes_used + size > self.max_payload
        ):
            self.discard(next(iter(self.entries)))

        self.entries[key] = (items, size)
        self.bytes_used += size
        return items

    def statistics(self):
        return {
            "collections": len(self.entries),
            "payload_kb": round(self.bytes_used / 1024, 1),
            "hits": self.hits,
            "misses": self.misses,
            "evictions": self.evictions,
            "build_ms": round(self.build_seconds * 1000, 2),
        }