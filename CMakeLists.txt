cmake_minimum_required(VERSION 3.15)

# JUCE compiles C sources everywhere and Objective-C++ on macOS, so those
# languages must be enabled at the top level alongside C++.
if(APPLE)
    project(audiosnoopy LANGUAGES C CXX OBJC OBJCXX)
else()
    project(audiosnoopy LANGUAGES C CXX)
endif()

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

# Guard against a missing JUCE submodule, which is the most common build
# failure for this project. Give the user an actionable message instead of a
# cryptic add_subdirectory error.
if(NOT EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/JUCE/CMakeLists.txt")
    message(FATAL_ERROR
        "JUCE sources not found at ./JUCE. Run: git submodule update --init --depth 1 JUCE")
endif()

# pybind11 is provided by the build environment (pip package listed in
# [build-system].requires), so find it on the CMake config path.
find_package(pybind11 CONFIG REQUIRED)

# JUCE audio host: only juce_audio_processors and its transitive deps are needed.
add_subdirectory(JUCE)

# The Python extension: pybind glue plus the AudioSnoopy implementation.
pybind11_add_module(_audiosnoopy src/_audiosnoopy.cpp src/AudioSnoopy.cpp)

target_include_directories(_audiosnoopy PRIVATE src) # AudioSnoopy.h and json/json.hpp

target_link_libraries(_audiosnoopy PRIVATE
    juce::juce_audio_processors
    juce::juce_recommended_config_flags
    juce::juce_recommended_warning_flags
)

# Install the compiled module into the Python package directory inside the wheel.
install(TARGETS _audiosnoopy LIBRARY DESTINATION audiosnoopy RUNTIME DESTINATION audiosnoopy)
