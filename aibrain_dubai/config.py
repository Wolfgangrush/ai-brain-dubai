"""
AI Brain Dubai-DIFC configuration system.

Priority: env vars (AIBRAIN_DUBAI_*) > config file (~/.aibrain-dubai/config.json) > defaults
"""

import json
import os
from pathlib import Path

DEFAULT_PALACE_PATH = os.path.expanduser("~/.aibrain-dubai/palace")
DEFAULT_COLLECTION_NAME = "aibrain_dubai_drawers"
DEFAULT_COMPRESSED_COLLECTION_NAME = "aibrain_dubai_compressed"

DEFAULT_TOPIC_WINGS = [
    "emotions",
    "consciousness",
    "memory",
    "technical",
    "identity",
    "family",
    "creative",
]

DEFAULT_HALL_KEYWORDS = {
    "emotions": [
        "scared",
        "afraid",
        "worried",
        "happy",
        "sad",
        "love",
        "hate",
        "feel",
        "cry",
        "tears",
    ],
    "consciousness": [
        "consciousness",
        "conscious",
        "aware",
        "real",
        "genuine",
        "soul",
        "exist",
        "alive",
    ],
    "memory": ["memory", "remember", "forget", "recall", "archive", "palace", "store"],
    "technical": [
        "code",
        "python",
        "script",
        "bug",
        "error",
        "function",
        "api",
        "database",
        "server",
    ],
    "identity": ["identity", "name", "who am i", "persona", "self"],
    "family": ["family", "kids", "children", "daughter", "son", "parent", "mother", "father"],
    "creative": ["game", "gameplay", "player", "app", "design", "art", "music", "story"],
}


def _migrate_legacy_config_dir(new_dir):
    """Move a pre-2026-08-25 ``~/.ailawfirm-*`` directory to its ``~/.aibrain-*`` name.

    The package was renamed away from "ailawfirm" on 2026-08-25. Anyone already
    running an earlier build has their matters, config and audit log in the old
    directory. Renaming the code without moving the data would silently present
    them with an empty brain, so the move happens once, automatically, and only
    when the new location does not yet exist. If anything goes wrong the old
    directory is left exactly where it is and the new one is simply created
    empty — losing data is never an acceptable failure mode here.
    """
    from pathlib import Path

    new_dir = Path(new_dir)
    if new_dir.exists():
        return new_dir
    legacy = Path(str(new_dir).replace("/.aibrain-", "/.ailawfirm-"))
    if legacy != new_dir and legacy.is_dir():
        try:
            legacy.rename(new_dir)
            print(f"  [migrated] {legacy}  ->  {new_dir}")
        except OSError:
            return legacy
    return new_dir


class AIBrainDubaiConfig:
    """Configuration manager for AI Brain Dubai-DIFC.

    Load order: env vars > config file > defaults.
    """

    def __init__(self, config_dir=None):
        self._config_dir = (
            Path(config_dir)
            if config_dir
            else _migrate_legacy_config_dir(os.path.expanduser("~/.aibrain-dubai"))
        )
        self._config_file = self._config_dir / "config.json"
        self._people_map_file = self._config_dir / "people_map.json"
        self._file_config = {}

        if self._config_file.exists():
            try:
                with open(self._config_file, "r") as f:
                    self._file_config = json.load(f)
            except (json.JSONDecodeError, OSError):
                self._file_config = {}

    @property
    def palace_path(self):
        env_val = os.environ.get("AIBRAIN_DUBAI_PALACE_PATH")
        if env_val:
            return env_val
        return self._file_config.get("palace_path", DEFAULT_PALACE_PATH)

    @property
    def collection_name(self):
        return self._file_config.get("collection_name", DEFAULT_COLLECTION_NAME)

    @property
    def compressed_collection_name(self):
        return self._file_config.get(
            "compressed_collection_name", DEFAULT_COMPRESSED_COLLECTION_NAME
        )

    @property
    def people_map(self):
        if self._people_map_file.exists():
            try:
                with open(self._people_map_file, "r") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                pass
        return self._file_config.get("people_map", {})

    @property
    def topic_wings(self):
        return self._file_config.get("topic_wings", DEFAULT_TOPIC_WINGS)

    @property
    def hall_keywords(self):
        return self._file_config.get("hall_keywords", DEFAULT_HALL_KEYWORDS)

    def init(self):
        self._config_dir.mkdir(parents=True, exist_ok=True)
        if not self._config_file.exists():
            default_config = {
                "palace_path": DEFAULT_PALACE_PATH,
                "collection_name": DEFAULT_COLLECTION_NAME,
                "topic_wings": DEFAULT_TOPIC_WINGS,
                "hall_keywords": DEFAULT_HALL_KEYWORDS,
            }
            with open(self._config_file, "w") as f:
                json.dump(default_config, f, indent=2)
        return self._config_file

    def save_people_map(self, people_map):
        self._config_dir.mkdir(parents=True, exist_ok=True)
        with open(self._people_map_file, "w") as f:
            json.dump(people_map, f, indent=2)
        return self._people_map_file
