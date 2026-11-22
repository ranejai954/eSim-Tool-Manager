# eSim Tool Manager
## Design Document

### 1. Introduction

The eSim Tool Manager is a Python-based command-line prototype developed to simplify the detection, version checking, configuration and readiness assessment of engineering tools required in an eSim-related software environment.

The prototype provides a central interface through which users can check the availability of supported tools, view version information, identify missing dependencies, configure executable paths manually and access installation guidance.

### 2. Problem Statement

Engineering software environments may depend on multiple external tools. Identifying whether these tools are installed, locating their executables, checking versions and configuring their paths can require manual effort.

The eSim Tool Manager addresses these challenges by providing a centralized command-line interface for tool detection, version checking, readiness reporting and manual executable path configuration.

### 3. Objectives

The primary objectives of the prototype are:

- Automatically detect supported tools through system PATH and configured directories.
- Retrieve version information from detected executables.
- Identify missing tools and provide official download references.
- Generate tool status and readiness reports.
- Allow users to configure executable paths manually.
- Persist manually configured paths for subsequent executions.
- Maintain application logs for monitoring and troubleshooting.
- Provide automated tests for core functionality.

### 4. Scope

The current prototype supports the detection and management assistance of the following tools:

- KiCad
- Ngspice
- Python
- Git

The application focuses on tool detection, version checking, configuration, readiness reporting and installation guidance.

Automated downloading and installation of external tools are outside the current implementation scope.

### 5. Features Implemented

#### 5.1 System and Tool Status

The application identifies whether configured tools are available and displays their executable paths, versions and installation status.

#### 5.2 Version Checking

The application executes configured version-check commands and captures the resulting output for detected tools.

#### 5.3 Dependency and Readiness Report

The application provides a readiness report indicating which configured tools are detected and which are missing.

#### 5.4 Installation Guidance

For missing tools, the application displays official download references and basic installation instructions.

#### 5.5 Manual Path Configuration

Users can manually specify the executable path of a supported tool. The application validates that the supplied path points to an existing file before saving it.

#### 5.6 Persistent Configuration

Manually configured executable paths are stored in a JSON configuration file and reused during subsequent detection operations.

#### 5.7 Logging

The application records important events, including application startup, tool detection, configuration operations, reports and errors, using Python's logging module.

#### 5.8 Automated Testing

The prototype includes automated unit tests implemented using Python's unittest framework. Tests cover tool detection, missing tools, manual path handling, version checking, timeout handling, configuration loading and path persistence.

### 6. System Architecture

The prototype follows a modular, configuration-driven architecture.

**Configuration Layer:** Stores supported tool definitions, executable names, version-check arguments, search directories and official download references.

**Detection Layer:** Searches for executables through manually configured paths, system PATH and configured directories.

**Version Checking Layer:** Executes version-check commands using subprocess and captures output with timeout handling.

**Reporting Layer:** Generates tool status, version, readiness and installation guidance reports.

**Configuration Management Layer:** Allows users to save manually configured executable paths to a JSON file.

**Logging Layer:** Records application events and relevant operational information.

**Testing Layer:** Validates core application functionality using automated unit tests and mocking where appropriate.

### 7. Technology Stack

- Programming Language: Python
- Interface: Command-Line Interface (CLI)
- Configuration Format: JSON
- Logging: Python logging module
- Process Execution: subprocess
- Tool Detection: shutil and pathlib
- Automated Testing: unittest
- Development Environment: Visual Studio Code

### 8. Application Workflow

1. The application loads the supported tool definitions from the configuration file.
2. Previously configured manual executable paths are loaded.
3. The user selects an operation from the CLI menu.
4. The application searches for supported executables.
5. Detected executables are used for version checking.
6. Tool status and readiness information are displayed.
7. Users can configure executable paths manually if necessary.
8. Configured paths are saved and reused in subsequent operations.
9. Application events are recorded in log files.

### 9. Testing

Automated testing was conducted using Python's unittest framework.

The test suite includes:

- Tool detection through PATH.
- Handling of missing tools.
- Priority of manually configured paths.
- Fallback when manually configured paths are invalid.
- Version output retrieval.
- Version-check timeout handling.
- Installed tool status reporting.
- Missing tool status reporting.
- Configuration file loading.
- Manual path persistence.

The test suite currently contains 10 test cases, all of which passed during execution.

Manual testing was also conducted through the CLI to verify menu operations, status reports, version reports, readiness reports, installation guidance, manual path configuration and log viewing.

### 10. Limitations

- The prototype does not automatically download or install external tools.
- Tool detection depends on executable names, configured search directories and manually supplied paths.
- Version-check output may differ depending on the tool and operating system.
- The prototype currently uses a command-line interface rather than a graphical interface.
- Tool detection does not independently validate the complete functionality of each detected engineering application.
- Readiness reporting indicates tool availability and does not constitute a complete validation of an eSim development environment.

### 11. Future Scope

Future improvements may include:

- Automated installation with user approval.
- Automatic updates and version comparison.
- Graphical user interface.
- Extended dependency validation.
- Support for additional engineering tools.
- Cross-platform configuration and detection improvements.
- Enhanced reporting and troubleshooting facilities.

### 12. Conclusion

The eSim Tool Manager demonstrates a configuration-driven approach to detecting engineering tools, checking their versions, assessing tool availability and managing executable paths.

The prototype implements a modular command-line interface, persistent manual path configuration, installation guidance, logging and automated testing.

The project provides a foundation for further development of an automated tool management solution for engineering software environments.