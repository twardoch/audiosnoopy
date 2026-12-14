# Plan

## Purpose

`audiosnoopy` is a thin, fast bridge from Python to JUCE's plugin host: give it
a plugin path, get back the metadata the plugin declares. It deliberately does
not process audio.

## Near-term

1. **Ship wheels.** The `cibuildwheel` matrix and Trusted Publishing are in
   place. Create the PyPI project and cut a GitHub release so `wheels.yml`
   builds and uploads macOS / Linux / Windows wheels for CPython 3.9–3.13.
1. **Happy-path coverage.** Current tests cover the API surface and the failure
   path but not a successful load (no plugin is guaranteed present in CI). Bundle
   or build a minimal VST3 so a real `snoop()` result is asserted in CI.

## Medium-term

3. **Richer metadata.** Surface more of `juce::PluginDescription` — category,
   instrument flag, I/O channel counts, unique identifier — and per-parameter
   detail beyond name and default (current value, label, discrete steps).
1. **Batch introspection.** A `snoop_dir()` that scans a plugin directory and
   returns a list, so callers can inventory an entire plugin folder in one call.

## Longer-term

5. **Format breadth.** Optional LV2 on Linux and explicit AudioUnit v3 handling,
   each gated behind a build option so the default wheel stays lean.
1. **Stable ABI wheels** to cut the build matrix, if JUCE + pybind11 allow it.

## Non-goals

- Audio processing, offline rendering, or real-time hosting.
- A GUI. Introspection stays headless and scriptable.
