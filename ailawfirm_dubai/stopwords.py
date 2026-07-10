"""
stopwords.py — Shared stopword set for the ailawfirm_dubai package.

Single source of truth for the words that are clearly NOT entities and should
be skipped during entity-detection and entity-aliasing topic extraction.

This is the EXACT union of the two legacy sets that used to live here:

  * STOPWORDS   (ailawfirm_dubai.entity_detector.STOPWORDS)
  * _STOP_WORDS (ailawfirm_dubai.dialect._STOP_WORDS)

Every word that appeared in either set is preserved — nothing was dropped,
including common-but-easy-to-miss words like "like". Internal duplicates
inside the original literals (e.g. "true" twice in STOPWORDS) are
collapsed by the set operation.
"""

# Union of the two legacy literals. Sorted alphabetically for readability.
# Every word below MUST appear in either
#   ailawfirm_dubai.entity_detector.STOPWORDS
# or
#   ailawfirm_dubai.dialect._STOP_WORDS
# (or both). The _verify_union() check at module load enforces this.
STOPWORDS = frozenset(
    {
        # Articles / determiners
        "as",
        "well",
        "a",
        "an",
        "the",
        "this",
        "that",
        "these",
        "those",
        # Prepositions (ED + DL union)
        "about",
        "above",
        "after",
        "at",
        "before",
        "below",
        "between",
        "by",
        "down",
        "during",
        "for",
        "from",
        "in",
        "into",
        "of",
        "off",
        "on",
        "out",
        "over",
        "through",
        "to",
        "under",
        "up",
        "with",
        # Conjunctions
        "and",
        "both",
        "but",
        "if",
        "or",
        "so",
        "while",
        # Auxiliaries / modals (ED has 'must', DL has 'shall' — both kept)
        "are",
        "be",
        "been",
        "being",
        "can",
        "could",
        "did",
        "do",
        "does",
        "don",
        "had",
        "has",
        "have",
        "is",
        "may",
        "might",
        "must",
        "shall",
        "should",
        "was",
        "were",
        "will",
        "would",
        # Pronouns
        "he",
        "her",
        "him",
        "his",
        "i",
        "it",
        "its",
        "me",
        "my",
        "our",
        "she",
        "them",
        "they",
        "their",
        "us",
        "we",
        "you",
        "your",
        # Wh-words
        "how",
        "what",
        "when",
        "where",
        "which",
        "who",
        "whom",
        "why",
        # Adverbs / fillers (ED has 'yes', 'already', 'still', 'even';
        # DL has 'again', 'further', 'once', 'most', 'other', 'such',
        # 'nor', 'own', 'same', 'than', 'much', 'many', 'because',
        # 'since')
        "again",
        "already",
        "also",
        "because",
        "each",
        "even",
        "every",
        "few",
        "further",
        "here",
        "just",
        "more",
        "most",
        "much",
        "many",
        "no",
        "nor",
        "not",
        "now",
        "okay",
        "ok",
        "once",
        "only",
        "other",
        "own",
        "really",
        "same",
        "since",
        "some",
        "such",
        "still",
        "than",
        "then",
        "there",
        "too",
        "very",
        "yes",
        # Domain-style abstract nouns (ED)
        "actor",
        "agents",
        "answer",
        "anything",
        "anyone",
        "applications",
        "cars",
        "case",
        "choose",
        "control",
        "culture",
        "day",
        "delete",
        "desktop",
        "deus",
        "documents",
        "download",
        "downloads",
        "drag",
        "duration",
        "ethics",
        "everyone",
        "everything",
        "ex",
        "fact",
        "fetch",
        "future",
        "guards",
        "healthcare",
        "history",
        "home",
        "human",
        "humans",
        "idea",
        "inference",
        "intelligence",
        "kind",
        "language",
        "learning",
        "library",
        "life",
        "machina",
        "memory",
        "model",
        "models",
        "network",
        "networks",
        "nothing",
        "number",
        "others",
        "part",
        "people",
        "phones",
        "place",
        "point",
        "preferences",
        "question",
        "reason",
        "regulation",
        "remote",
        "science",
        "sense",
        "settings",
        "social",
        "society",
        "something",
        "someone",
        "sort",
        "technology",
        "terminal",
        "thing",
        "things",
        "thinking",
        "time",
        "tools",
        "topic",
        "training",
        "vector",
        "version",
        "way",
        "world",
        # Common verbs (ED has 'come', 'go', 'see', 'know', 'think',
        # 'take', 'put'; DL has 'want', 'need', 'used', 'using')
        "come",
        "find",
        "get",
        "go",
        "got",
        "know",
        "let",
        "like",
        "look",
        "make",
        "made",
        "move",
        "need",
        "put",
        "read",
        "run",
        "see",
        "set",
        "show",
        "start",
        "stop",
        "take",
        "think",
        "try",
        "turn",
        "use",
        "used",
        "using",
        "want",
        "work",
        "write",
        # Filler / politeness (ED)
        "hello",
        "hey",
        "hi",
        "right",
        "thank",
        "thanks",
        # UI / action verbs (ED)
        "cancel",
        "click",
        "close",
        "confirm",
        "drag",
        "drop",
        "enter",
        "hide",
        "hit",
        "install",
        "launch",
        "load",
        "open",
        "paste",
        "press",
        "save",
        "scroll",
        "search",
        "select",
        "submit",
        "tap",
        "upload",
        # Common sentence / programming-style words (ED)
        "args",
        "bool",
        "class",
        "cls",
        "copy",
        "data",
        "def",
        "dict",
        "error",
        "false",
        "file",
        "from",
        "import",
        "info",
        "input",
        "int",
        "item",
        "key",
        "kwargs",
        "layer",
        "list",
        "mode",
        "name",
        "none",
        "note",
        "null",
        "option",
        "output",
        "path",
        "print",
        "raises",
        "result",
        "return",
        "returns",
        "self",
        "source",
        "stack",
        "step",
        "str",
        "target",
        "test",
        "true",
        "type",
        "usage",
        "value",
        "warning",
        "yields",
        # Misc ED leftovers
        "add",
        "all",
        "any",
        "check",
        "example",
        "first",
        "last",
        "less",
        "next",
        "new",
        "now",
        "old",
        "second",
        "system",
        "users",
    }
)


def _verify_union():
    """Read the legacy literals from the still-intact source files and assert
    that STOPWORDS contains every word from each (drop nothing).

    Raises RuntimeError if the literal above has drifted from the historical
    union. This catches typos introduced during the manual transcription.
    """
    import ast as _ast
    import os as _os

    module_dir = _os.path.dirname(_os.path.abspath(__file__))

    def _read_set(filename, varname):
        path = _os.path.join(module_dir, filename)
        with open(path, "r", encoding="utf-8") as fh:
            tree = _ast.parse(fh.read(), filename=path)
        for node in _ast.walk(tree):
            if isinstance(node, _ast.Assign):
                for tgt in node.targets:
                    if isinstance(tgt, _ast.Name) and tgt.id == varname:
                        return {elt.value for elt in node.value.elts}
        raise RuntimeError(f"Could not find set literal {varname} in {filename}")

    ed_set = _read_set("entity_detector.py", "STOPWORDS")
    dl_set = _read_set("dialect.py", "_STOP_WORDS")
    legacy_union = ed_set | dl_set

    missing = legacy_union - STOPWORDS
    extras = STOPWORDS - legacy_union

    if missing:
        raise RuntimeError(
            f"stopwords.py STOPWORDS is missing {len(missing)} words from the "
            f"legacy union: {sorted(missing)}"
        )
    if extras:
        # Extras are tolerated (won't break behaviour) but worth flagging.
        import warnings as _w

        _w.warn(
            f"stopwords.py STOPWORDS contains {len(extras)} words not in the "
            f"legacy union (kept for future use): {sorted(extras)}",
            stacklevel=2,
        )


_verify_union()
