---
title: Usage
layout: default
nav_order: 2
---

# Usage

## Python API

The package exposes one function, `snoop`.

```python
from audiosnoopy import snoop

info = snoop("/path/to/plugin.vst3")
```

`snoop(plugin_path)` accepts a `str` or `pathlib.Path`. Relative paths resolve against the current working directory. It returns a dict:

| Key            | Type   | Meaning                                       |
| -------------- | ------ | --------------------------------------------- |
| `name`         | `str`  | Plugin display name                           |
| `format`       | `str`  | `VST3`, `AudioUnit`, ...                      |
| `manufacturer` | `str`  | Vendor name                                   |
| `version`      | `str`  | Plugin version string                         |
| `parameters`   | `list` | One `{"name", "default"}` entry per parameter |

If the file cannot be loaded as a plugin on the current platform, `snoop` raises `RuntimeError` with the underlying reason. It never returns a partial result.

## Command line

```bash
audiosnoopy /path/to/plugin.vst3
```

Prints the same metadata as JSON. The CLI is powered by [Fire](https://github.com/google/python-fire), so `audiosnoopy --help` lists the options.

## Supported formats

- **VST3** — all platforms
- **AudioUnit** — macOS only

The available formats track whatever JUCE's plugin host supports on the host platform.
