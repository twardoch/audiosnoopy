# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/) and the project uses semantic
versioning derived from git tags.

## [Unreleased]

### Fixed

- **Repository history repaired.** The `JUCE` submodule pinned a commit
  (`a0f967a`) that no longer exists on the JUCE remote, which broke every fresh
  clone and every CI build. Re-pinned to the JUCE `8.0.14` release tag.
- **JUCE 8 API break.** `AudioPluginFormatManager::addDefaultFormats()` was
  deleted in JUCE 8; switched to the `juce::addDefaultFormatsToManager()`
  helper so the extension compiles again.
- **Broken CLI entry point.** `cli()` called an undefined `audiosnoopy` symbol;
  it now correctly wires Fire to `snoop()`.
- **Broken test.** The single test imported a non-existent `audiosnoopy`
  function and required a real plugin. Replaced with tests that exercise the
  public API and the error path without needing a plugin installed.

### Changed

- **Build system migrated to `scikit-build-core`** with `setuptools_scm` for
  tag-based versioning. `setup.py` removed.
- **Package restructured** into `src/audiosnoopy/` and shipped with a
  `py.typed` marker plus a `_audiosnoopy.pyi` stub for the C++ extension.
- **CI modernized.** The three per-OS build workflows and the release workflow
  now use `cibuildwheel` with pinned actions, build+test wheels for CPython
  3.9–3.13, and publish to PyPI via Trusted Publishing.
- Removed the redundant vendored `pybind11` submodule; pybind11 is now taken
  from the build environment via `find_package`.

### Removed

- Committed build artifacts (`_skbuild/`) and the 47 MB `llms.txt` snapshot are
  untracked and ignored.
- `REFACTOR_SPLITTING.md` internal planning note.

## [1.0.0]

- Initial tagged release: JUCE-backed plugin introspection with a Python API
  and CLI.
