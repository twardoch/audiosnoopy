// this_file: src/AudioSnoopy.cpp

#include "AudioSnoopy.h"
#include "json/json.hpp"

using json = nlohmann::json;

// Sample rate and block size used only to instantiate the plugin for
// introspection; audio is never processed, so the exact values are irrelevant.
namespace {
constexpr double kSampleRate = 44100.0;
constexpr int kBlockSize = 512;
} // namespace

AudioSnoopy::AudioSnoopy(const std::string& pluginPath) {
    juce::AudioPluginFormatManager formatManager;
    // JUCE 8 deleted AudioPluginFormatManager::addDefaultFormats(); the
    // free-function helper registers every format the module was built with
    // (VST3, and AudioUnit on macOS).
    juce::addDefaultFormatsToManager(formatManager);

    juce::PluginDescription desc;
    desc.fileOrIdentifier = juce::String(pluginPath);

    juce::String error;
    plugin = formatManager.createPluginInstance(desc, kSampleRate, kBlockSize, error);

    if (plugin) {
        json pluginJson;
        pluginJson["name"] = plugin->getName().toStdString();
        pluginJson["format"] = plugin->getPluginDescription().pluginFormatName.toStdString();
        pluginJson["manufacturer"] = plugin->getPluginDescription().manufacturerName.toStdString();
        pluginJson["version"] = plugin->getPluginDescription().version.toStdString();

        json parametersJson = json::array();
        auto params = plugin->getParameters();
        for (auto param : params) {
            json paramJson;
            paramJson["name"] = param->getName(512).toStdString();
            paramJson["default"] = param->getDefaultValue();
            parametersJson.push_back(paramJson);
        }
        pluginJson["parameters"] = parametersJson;

        pluginInfo = pluginJson.dump();
    }
    else {
        throw std::runtime_error("Failed to create plugin instance: " + error.toStdString());
    }
}

std::string AudioSnoopy::getPluginInfo() const {
    return pluginInfo;
}