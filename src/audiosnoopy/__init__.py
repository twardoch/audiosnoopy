#!/usr/bin/env python3
# this_file: src/audiosnoopy/__init__.py
"""audiosnoopy: introspect audio plugin APIs from Python.

Loads a VST/VST3/AudioUnit plugin through a small JUCE-backed C++ extension
and returns its metadata (name, format, manufacturer, version, parameters)
as a plain Python dict.
"""

from __future__ import annotations

import json
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

# The compiled extension is built and installed alongside this package by CMake.
from . import _audiosnoopy

try:
    __version__ = version("audiosnoopy")
except PackageNotFoundError:  # running from a source tree without install metadata
    __version__ = "0.0.0"

__all__ = ["snoop", "cli", "__version__"]


def snoop(plugin_path: str | Path) -> dict:
    """Introspect an audio plugin and return its API info as a dict.

    Args:
        plugin_path: Filesystem path to the plugin bundle (e.g. a ``.vst3``
            directory or ``.component`` on macOS). Relative paths are resolved
            against the current working directory.

    Returns:
        A dict with keys ``name``, ``format``, ``manufacturer``, ``version``
        and ``parameters`` (a list of ``{"name", "default"}`` entries).

    Raises:
        RuntimeError: If the plugin cannot be loaded or introspected.
    """
    # Resolve to an absolute path so JUCE's format managers can locate the file
    # regardless of the caller's working directory.
    resolved = str(Path(plugin_path).resolve())
    snoopy = _audiosnoopy.AudioSnoopy(resolved)
    return json.loads(snoopy.get_plugin_info())


def cli() -> None:
    """Command-line entry point: ``audiosnoopy <plugin_path>``."""
    import fire

    fire.Fire(snoop)
