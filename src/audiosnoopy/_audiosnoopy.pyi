# this_file: src/audiosnoopy/_audiosnoopy.pyi
"""Type stubs for the JUCE-backed ``_audiosnoopy`` C++ extension."""

class AudioSnoopy:
    """Loads an audio plugin and holds its introspected metadata."""

    def __init__(self, plugin_path: str) -> None:
        """Load the plugin at ``plugin_path``.

        Raises:
            RuntimeError: If the plugin instance cannot be created.
        """
        ...

    def get_plugin_info(self) -> str:
        """Return the plugin metadata as a JSON-encoded string."""
        ...
