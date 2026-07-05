# audiosnoopy

Point it at a plugin. Get back its guts as JSON.

`audiosnoopy` loads an audio plugin through a small JUCE-backed C++ extension and hands you its metadata — name, format, manufacturer, version, and every parameter — as a plain Python dict. No DAW, no GUI, no session. Just the facts a plugin declares about itself.

## Install

```bash
pip install audiosnoopy
```

Wheels are published for macOS, Linux, and Windows on CPython 3.9–3.13. On macOS the wheel is universal2 (Apple Silicon and Intel).

## What it can read

- **VST3** on all platforms
- **AudioUnit** on macOS

The set of formats mirrors what JUCE's plugin host supports on the current platform.

## Use it from Python

```python
from audiosnoopy import snoop

info = snoop("/Library/Audio/Plug-Ins/VST3/MyPlugin.vst3")
print(info["name"], info["manufacturer"], info["version"])

for param in info["parameters"]:
    print(param["name"], "->", param["default"])
```

`snoop` returns a dict shaped like this:

```json
{
  "name": "Plugin Name",
  "format": "VST3",
  "manufacturer": "Plugin Manufacturer",
  "version": "1.0.0",
  "parameters": [
    { "name": "Gain", "default": 0.5 },
    { "name": "Mix", "default": 0.0 }
  ]
}
```

If the path is not a plugin the current platform can load, `snoop` raises `RuntimeError` with the reason — it never returns a half-filled dict.

## Use it from the shell

```bash
audiosnoopy /Library/Audio/Plug-Ins/VST3/MyPlugin.vst3
```

The CLI prints the same metadata as JSON.

## Build from source

The extension links against [JUCE](https://juce.com/), pinned as a git submodule, so clone with submodules:

```bash
git clone --recurse-submodules https://github.com/twardoch/audiosnoopy.git
cd audiosnoopy
pip install .
```

Requirements: a C++17 compiler and CMake 3.15+. Linux additionally needs ALSA and X11 development headers (`alsa-lib-devel`, `libX11-devel`, and friends). See `docs/` for details.

## License

[GNU General Public License v3.0](LICENSE).
