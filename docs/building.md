---
title: Building
layout: default
nav_order: 3
---

# Building from source

The C++ extension links against [JUCE](https://juce.com/), pinned as a git submodule.

```bash
git clone --recurse-submodules https://github.com/twardoch/audiosnoopy.git
cd audiosnoopy
pip install .
```

## Requirements

- A C++17 compiler (Clang, GCC, or MSVC)

- CMake 3.15 or newer

- On **Linux**: ALSA and X11 development headers, e.g. on RHEL/Fedora:

  ```bash
  sudo dnf install alsa-lib-devel libX11-devel libXext-devel \
    libXinerama-devel libXrandr-devel libXcursor-devel \
    libXcomposite-devel freetype-devel mesa-libGL-devel
  ```

## Build system

The project uses [scikit-build-core](https://scikit-build-core.readthedocs.io/) as its build backend. The version is derived from the latest git tag via `setuptools_scm`, so tagged releases produce clean version numbers and untagged trees get a dev suffix.

If the JUCE submodule is missing, CMake stops with a clear message. Fetch it with:

```bash
git submodule update --init --depth 1 JUCE
```

## Wheels

Continuous integration builds and tests wheels with [cibuildwheel](https://cibuildwheel.readthedocs.io/) for macOS, Linux, and Windows. Publishing to PyPI happens on a GitHub release via Trusted Publishing.
