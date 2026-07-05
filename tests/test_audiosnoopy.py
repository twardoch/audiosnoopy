# this_file: tests/test_audiosnoopy.py
"""Tests that do not require a real audio plugin to be installed.

Loading an actual plugin is an environment-specific, hardware-adjacent
operation, so the suite exercises the public surface and the error path
instead of asserting on any particular plugin's metadata.
"""

import pytest

import audiosnoopy


def test_public_api() -> None:
    assert callable(audiosnoopy.snoop)
    assert callable(audiosnoopy.cli)
    assert isinstance(audiosnoopy.__version__, str)


def test_extension_is_importable() -> None:
    # The compiled extension must be present and expose the AudioSnoopy class.
    assert hasattr(audiosnoopy._audiosnoopy, "AudioSnoopy")


def test_snoop_missing_plugin_raises() -> None:
    # A path that is not a loadable plugin must fail loudly, not return junk.
    # The C++ layer throws std::runtime_error, surfaced here as RuntimeError.
    with pytest.raises(RuntimeError):
        audiosnoopy.snoop("does/not/exist.vst3")
