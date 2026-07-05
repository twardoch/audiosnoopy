// this_file: src/AudioSnoopy.h

#pragma once

#include <juce_audio_processors/juce_audio_processors.h>
#include <string>

/// Loads an audio plugin and exposes its declared metadata as JSON.
///
/// Introspection happens once, in the constructor; the instance then just holds
/// the resulting JSON string. No audio is ever processed.
class AudioSnoopy {
public:
    /// Load the plugin at @p pluginPath and introspect it immediately.
    /// @param pluginPath Absolute path to the plugin bundle (e.g. a .vst3).
    /// @throws std::runtime_error if the plugin cannot be instantiated.
    AudioSnoopy(const std::string& pluginPath);

    /// @returns The plugin metadata as a JSON-encoded string.
    std::string getPluginInfo() const;

private:
    std::unique_ptr<juce::AudioPluginInstance> plugin;
    std::string pluginInfo;
};