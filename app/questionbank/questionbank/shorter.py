"""Shorter ladders made from the stages of a longer one.

Role: plan · Part of: questionbank/ladders · Pure

    Shorter(long, version, rows)      a new edition, with small steps joined
    Part(long, key, title, rows)      a ladder of its own, cut from a long one

A row is one of these:

    7                                        stage 7, as it is
    (title, "7")                             stage 7, with a new title
    (title, "7.1 7.2 7.3 6.4", instruction)  a joined stage

where 7.2 is the second question of the long ladder's stage 7. The long
ladder still makes every question, so Set 17 here asks what Set 17 asked
there, and the questions that belong together still do.

The homework sheets go on drawing from the long ladder (ladders.homework),
because their plans name its stages.
"""


class Shorter:
    """Used by ladders.py, the pages and the reviews like any ladder module."""

    def __init__(self, long, version, rows):
        self.LONG = long
        self.__name__ = long.__name__      # Atlas names the file it is in
        self.PARENT = long.KEY       # whose wording and drawings it uses
        self.KEY = long.KEY
        self.TOPIC = long.TOPIC
        self.VERSION = version
        self.PLACEMENTS = getattr(long, "PLACEMENTS", ())
        self.EARLIER = {long.VERSION: long}      # for sheets saved before
        self.picks = []
        self.STAGES = []
        words_for = getattr(long, "instruction", lambda stage: "")
        kept = {}
        for number, row in enumerate(rows, 1):
            if type(row) is int:
                row = self.plain(long.STAGES[row - 1][0]), str(row)
            if len(row) == 2:
                title, stage = row[0], int(row[1])
                kept[stage] = number
                self.STAGES.append((title, words_for(stage)))
                self.picks.append([(stage, n) for n in (1, 2, 3, 4)])
            else:
                title, places, words = row
                self.STAGES.append((title, words))
                self.picks.append([tuple(map(int, place.split(".")))
                                   for place in places.split()])
        used = [place for picks in self.picks for place in picks]
        if len(set(used)) != len(used):
            raise ValueError("A question is used twice in " + self.KEY)
        # A verdict follows a stage that was kept. A joined one starts again.
        self.MOVED_STAGES = {long.VERSION: kept}

    @staticmethod
    def plain(title):
        return title

    def place(self, stage):
        """The long ladder's stage that this one starts from."""
        return self.picks[stage - 1][0][0]

    def instruction(self, stage):
        return self.STAGES[stage - 1][1]

    def sections(self, seed):
        long = [rows for _, rows in self.LONG.sections(seed)]
        for (title, _), picks in zip(self.STAGES, self.picks):
            yield title, [long[stage - 1][place - 1]
                          for stage, place in picks]


class Part(Shorter):
    """One of the ladders that a long one was split into."""

    def __init__(self, long, key, title, rows):
        super().__init__(long, 1, rows)
        self.KEY = key
        self.TITLE = title
        self.EARLIER = {}
        # Verdicts on the long ladder follow their stage to this one.
        kept = self.MOVED_STAGES.pop(long.VERSION)
        self.CARRIED = {(long.KEY, long.VERSION): kept}
        for version, moved in getattr(long, "MOVED_STAGES", {}).items():
            self.CARRIED[long.KEY, version] = {
                then: kept[now] for then, now in moved.items() if now in kept}

    @staticmethod
    def plain(title):
        """The part says itself that it is Higher."""
        return title.partition(" - ")[2] or title
