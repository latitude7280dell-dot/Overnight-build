"""Configuration for the "In This Town" AI video production system."""

import os

# Top-level output directory name, as specified by the task.
OUTPUT_DIR_NAME = "Y videos"

# Sub-directories of the output root.
VIDEOS_SUBDIR = "Videos"
THUMBNAILS_SUBDIR = "Thumbnails"
SCRIPTS_SUBDIR = "Scripts"
RESEARCH_SUBDIR = "Research"
PROJECTS_SUBDIR = "Projects"
DATABASE_SUBDIR = "Database"

# Database file names.
COMPLETED_TOPICS_DB = "completed_topics.json"
ATTEMPTED_TOPICS_DB = "attempted_topics.json"
PRODUCTION_HISTORY_DB = "production_history.json"
PRODUCTION_STATE_DB = "production_state.json"

# File extensions used for generated assets.
VIDEO_EXTENSION = ".mp4"
THUMBNAIL_EXTENSION = ".jpg"
SCRIPT_EXTENSION = ".txt"
SOURCES_EXTENSION = ".txt"

# Production defaults.
DEFAULT_VIDEO_WIDTH = 1920
DEFAULT_VIDEO_HEIGHT = 1080
DEFAULT_FPS = 30
DEFAULT_ASPECT_RATIO = "16:9"


def get_output_root(base_dir=None):
    """Return the absolute path of the output root directory.

    Args:
        base_dir: Optional base directory. Defaults to the current
            working directory.

    Returns:
        Path to the output root (e.g. ``<base>/Y videos``).
    """
    if base_dir is None:
        base_dir = os.getcwd()
    return os.path.join(base_dir, OUTPUT_DIR_NAME)


def get_subdir(name):
    """Return the path of a named output subdirectory.

    Args:
        name: One of VIDEOS_SUBDIR, THUMBNAILS_SUBDIR, etc.

    Returns:
        Path under the output root (absolute).
    """
    return os.path.join(get_output_root(), name)


def get_database_path(filename):
    """Return the absolute path of a database file.

    Args:
        filename: A database file name (e.g. COMPLETED_TOPICS_DB).

    Returns:
        Absolute path to ``<output_root>/<DATABASE_SUBDIR>/<filename>``.
    """
    return os.path.join(get_output_root(), DATABASE_SUBDIR, filename)
