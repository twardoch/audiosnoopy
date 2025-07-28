# Refactoring Plan for AudioSnoopy Source File Splitting

## Overview

This document provides a detailed plan for splitting large source files in the AudioSnoopy project into smaller, more manageable modules while maintaining complete functionality.

## File Analysis

The project contains the following source files larger than 1 KB:

1. **./src/json/json.hpp** - 898 KB (24,765 lines)
   - This is the nlohmann/json single-header library (version 3.11.3)
   - A comprehensive JSON parsing library bundled as a single header file

2. **./src/AudioSnoopy.cpp** - 1.4 KB (43 lines)
   - Main implementation file for the AudioSnoopy class

3. **./src/AudioSnoopy.h** - 330 bytes (15 lines)
   - Header file for the AudioSnoopy class

4. **./src/_audiosnoopy.cpp** - 306 bytes (12 lines)
   - Python binding file using pybind11

## Detailed Refactoring Plan

### 1. Refactoring json.hpp (Priority: HIGH)

The json.hpp file is a single-header JSON library that's extremely large (898 KB). While it's designed as a single-header library for ease of use, it can be split for better maintainability in this project.

#### Step-by-step Instructions:

1. **Create a new directory structure:**
   ```
   src/json/
   ├── CMakeLists.txt
   ├── include/
   │   └── json/
   │       ├── json.hpp (main header that includes all others)
   │       ├── forward.hpp
   │       ├── value_type.hpp
   │       ├── exceptions.hpp
   │       ├── serialization.hpp
   │       ├── parsing.hpp
   │       ├── input_adapters.hpp
   │       ├── output_adapters.hpp
   │       ├── iterators.hpp
   │       ├── json_pointer.hpp
   │       ├── patch.hpp
   │       ├── detail/
   │       │   ├── conversions.hpp
   │       │   ├── input.hpp
   │       │   ├── output.hpp
   │       │   ├── meta.hpp
   │       │   ├── exceptions_impl.hpp
   │       │   └── macro_scope.hpp
   │       └── thirdparty/
   │           └── hedley.hpp
   └── src/
       └── json.cpp (if needed for explicit instantiations)
   ```

2. **Extract core components into separate headers:**

   a. **forward.hpp** (lines ~1-500):
      - Move all forward declarations
      - Move namespace definitions
      - Move version macros
      - Move ABI macros

   b. **value_type.hpp** (lines ~190-210):
      - Extract the value_t enumeration
      - Include necessary dependencies

   c. **exceptions.hpp** (lines ~4370-4600):
      - Extract all exception classes:
        - `class exception`
        - `class parse_error`
        - `class invalid_iterator`
        - `class type_error`
        - `class out_of_range`
        - `class other_error`

   d. **detail/meta.hpp** (lines ~220-3700):
      - Extract all template metaprogramming utilities
      - Move type traits
      - Move detection idiom implementations
      - Move void_t, conjunction, negation utilities

   e. **detail/conversions.hpp** (lines ~4600-6100):
      - Extract from_json functions
      - Extract to_json functions
      - Extract adl_serializer

   f. **input_adapters.hpp** (lines ~6100-6800):
      - Extract all input adapter classes:
        - `file_input_adapter`
        - `input_stream_adapter`
        - `iterator_input_adapter`
        - `wide_string_input_adapter`
        - `span_input_adapter`

   g. **parsing.hpp** (lines ~6800-12700):
      - Extract SAX interfaces and implementations:
        - `json_sax_dom_parser`
        - `json_sax_dom_callback_parser`
        - `json_sax_acceptor`
      - Extract lexer classes:
        - `lexer_base`
        - `lexer`
      - Extract binary_reader
      - Extract parser class

   h. **iterators.hpp** (lines ~12700-13800):
      - Extract all iterator classes:
        - `primitive_iterator_t`
        - `iter_impl`
        - `json_reverse_iterator`
        - `iteration_proxy`
        - `iteration_proxy_value`

   i. **json_pointer.hpp** (lines ~13800-14800):
      - Extract the json_pointer class
      - Include necessary string utilities

   j. **output_adapters.hpp** (lines ~14900-15100):
      - Extract output adapter classes:
        - `output_vector_adapter`
        - `output_stream_adapter`
        - `output_string_adapter`

   k. **serialization.hpp** (lines ~15100-17000):
      - Extract serializer class
      - Extract binary writers
      - Extract pretty printing logic

   l. **thirdparty/hedley.hpp** (lines ~320-2800):
      - Extract the entire Hedley library section

3. **Create the main json.hpp header:**
   ```cpp
   #ifndef INCLUDE_NLOHMANN_JSON_HPP_
   #define INCLUDE_NLOHMANN_JSON_HPP_

   // Include all component headers in the correct order
   #include "json/forward.hpp"
   #include "json/thirdparty/hedley.hpp"
   #include "json/detail/macro_scope.hpp"
   #include "json/detail/meta.hpp"
   #include "json/value_type.hpp"
   #include "json/exceptions.hpp"
   #include "json/detail/conversions.hpp"
   #include "json/input_adapters.hpp"
   #include "json/parsing.hpp"
   #include "json/iterators.hpp"
   #include "json/json_pointer.hpp"
   #include "json/output_adapters.hpp"
   #include "json/serialization.hpp"

   // Include the main basic_json class definition
   // This would contain lines ~17000-24765

   #endif // INCLUDE_NLOHMANN_JSON_HPP_
   ```

4. **Update CMakeLists.txt:**
   - Add the new include directories
   - Ensure proper header installation
   - Update any build flags if needed

5. **Testing Strategy:**
   - Run all existing tests to ensure no functionality is broken
   - Compile with various warning levels to catch any issues
   - Test with different compilers (GCC, Clang, MSVC if applicable)
   - Verify that the split headers can be included independently without errors

### 2. Refactoring AudioSnoopy.cpp and AudioSnoopy.h (Priority: LOW)

These files are already quite small (1.4 KB and 330 bytes respectively), but if they grow, consider:

1. **Potential split structure:**
   ```
   src/
   ├── audio/
   │   ├── AudioSnoopy.h
   │   ├── AudioSnoopy.cpp
   │   ├── AudioProcessor.h
   │   ├── AudioProcessor.cpp
   │   ├── AudioBuffer.h
   │   └── AudioBuffer.cpp
   └── bindings/
       └── python_bindings.cpp (_audiosnoopy.cpp renamed)
   ```

2. **Only split if the files grow beyond 500 lines**

## Implementation Guidelines for Junior Developers

### General Rules:

1. **Always backup the original files before making changes**
2. **Work on one file split at a time**
3. **Compile and test after each extraction**
4. **Use version control (git) to track changes**
5. **Create meaningful commit messages for each extracted component**

### Step-by-Step Process:

1. **Start with extracting the simplest components first** (e.g., exceptions, value_type)
2. **Maintain include guards** in each new header file
3. **Preserve all copyright notices and licenses**
4. **Keep the original include order** to avoid compilation issues
5. **Add forward declarations** where necessary to break circular dependencies

### Common Pitfalls to Avoid:

1. **Don't break template definitions** - template implementations must stay in headers
2. **Watch for macro dependencies** - some macros might be used across multiple files
3. **Maintain namespace structure** - don't accidentally change namespace scoping
4. **Be careful with friend declarations** - they might need forward declarations
5. **Don't split tightly coupled code** - some classes are designed to work together

### Validation Checklist:

- [ ] All original tests pass
- [ ] No new compiler warnings
- [ ] Include dependencies are minimized
- [ ] Each header can be included independently
- [ ] Documentation/comments are preserved
- [ ] File sizes are reasonable (target: <200 KB per file)
- [ ] Build time is not significantly increased
- [ ] The public API remains unchanged

## Maintenance Notes

After splitting the json.hpp file:
1. Document which version of nlohmann/json was split (3.11.3)
2. Create a script to merge updates from upstream if needed
3. Consider using the library as a git submodule instead of splitting if updates are frequent

## Alternative Approach

Instead of splitting json.hpp, consider:
1. Using nlohmann/json as an external dependency via CMake FetchContent
2. Using a package manager like vcpkg or Conan
3. Keeping the single-header design but moving it to a third_party/ directory

This would avoid the maintenance burden of keeping a split version synchronized with upstream updates.