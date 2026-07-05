# TODO

- [ ] Publish the first wheels to PyPI (Trusted Publishing is wired; needs the
      PyPI project + a GitHub release to fire the `wheels.yml` workflow).
- [ ] Add a smoke test that loads a tiny real VST3 in CI (bundle a permissively
      licensed test plugin, or build a trivial one) to cover the happy path.
- [ ] Expose more of the JUCE `PluginDescription` surface: category, `isInstrument`,
      unique id, number of inputs/outputs, and per-parameter current value / range.
- [ ] Add a directory-scanning helper (`snoop_dir`) that walks a plugin folder
      and returns metadata for every plugin found.
- [ ] Optional LV2 support on Linux (JUCE ships the SDK); gate behind a build flag.
- [ ] Enable AudioUnit v3 / sandboxed hosting notes in the docs.
