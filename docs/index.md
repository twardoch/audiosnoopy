---
title: Home
layout: default
nav_order: 1
---

# audiosnoopy

Point it at a plugin. Get back its guts as JSON.

`audiosnoopy` loads an audio plugin through a small JUCE-backed C++ extension and returns its metadata — name, format, manufacturer, version, and every parameter — as a plain Python dict. No DAW, no GUI, no session.

## Install

```bash
pip install audiosnoopy
```

Wheels ship for macOS (universal2), Linux, and Windows on CPython 3.9–3.13.

## At a glance

```python
from audiosnoopy import snoop

info = snoop("/Library/Audio/Plug-Ins/VST3/MyPlugin.vst3")
print(info["name"], info["version"])
```

See \[Usage\]({{ site.baseurl }}/usage) for the full API and \[Building\]({{ site.baseurl }}/building) to compile from source.
