# eSim Tool Manager

A Python-based CLI prototype for automated engineering tool detection, version checking, readiness reporting and manual executable path configuration.

## Overview

The eSim Tool Manager provides a centralized command-line interface for identifying supported engineering tools, retrieving their version information, assessing tool availability and configuring executable paths.

The prototype uses a JSON-driven configuration system to define supported tools, executable names, version-check arguments, search directories and official download references.

## Features

- **Tool Detection:** Detects supported tools through manually configured paths, system PATH and configured directories.
- **Version Checking:** Retrieves version information from detected executables.
- **Readiness Reports:** Identifies available and missing tools.
- **Installation Guidance:** Provides official download references and basic installation instructions.
- **Manual Path Configuration:** Allows users to specify executable paths manually.
- **Persistent Configuration:** Saves manually configured paths for subsequent executions.
- **Logging:** Records application events and operational information.
- **Automated Testing:** Includes unit tests for core application functionality.

## Supported Tools

| Tool | Detection | Version Checking |
|---|---|---|
| KiCad | Supported | Supported |
| Ngspice | Supported | Supported |
| Python | Supported | Supported |
| Git | Supported | Supported |

Tool availability depends on the software being installed and accessible through the supported detection mechanisms.

## Project Structure

```text
eSim-Tool-Manager/
├── config/
│   ├── tools.json
│   └── user_paths.json
├── docs/
│   └── design_document.md
├── logs/
├── screenshots/
├── src/
│   └── tool_manager.py
├── tests/
│   └── test_tool_manager.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- Git (optional for running the application, required for repository operations)
- Windows (primary target), with Linux/macOS supported via configuration adjustments

The prototype uses Python standard-library modules for its core functionality.

## Setup

Clone the repository:

```bash
git clone https://github.com/ranejai954/eSim-Tool-Manager.git
cd eSim-Tool-Manager
```

Create and activate a virtual environment:

- **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```

- **Linux / macOS:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

*(Note: This project relies strictly on Python's built-in standard library, so no external third-party packages need to be installed from `requirements.txt`.)*

## Running the Application

Execute the following command from the project root:

```bash
python src/tool_manager.py
```

## CLI Menu

The application provides the following operations:

| Option | Function |
|---|---|
| 1 | System & Tool Status |
| 2 | Check Tool Versions |
| 3 | Dependency & Readiness Report |
| 4 | Installation Guide |
| 5 | Configure Tool Paths |
| 6 | View Logs |
| 7 | Exit |

## Configuration

Supported tool definitions are maintained in:

```text
config/tools.json
```

The configuration contains executable names, version-check arguments, search directories and official download references.

Manually configured executable paths are stored in:

```text
config/user_paths.json
```

Users can configure executable paths through option 5 in the CLI menu.

## Testing

The project uses Python's built-in `unittest` framework.

Run the automated tests from the project root:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Tool detection through PATH
- Missing tool handling
- Manual path priority
- Invalid manual path fallback
- Version retrieval
- Version timeout handling
- Installed tool status reporting
- Missing tool status reporting
- Configuration loading
- Manual path persistence

**Latest test result:** 10 tests passed.

## Logging

Application logs are maintained in:

```text
logs/tool_manager.log
```

The CLI provides an option to view recent application logs.

## Limitations

- Automatic downloading and installation of tools are not implemented.
- Detection depends on executable names, configured directories and manually supplied paths.
- Version-check output may vary across software versions and operating systems.
- Readiness reports indicate tool availability rather than validating the complete functionality of each tool.
- The current implementation primarily targets a Windows environment.

## Future Scope

- Automated installation with user approval
- Version comparison and update notifications
- Graphical user interface
- Extended dependency validation
- Additional engineering tool support
- Cross-platform support
- Enhanced troubleshooting and reporting

## Documentation

See [Design Document](docs/design_document.md) for the architecture, objectives, implementation scope, testing and future improvements.

## 📸 Project Screenshots

### 1. System & Tool Status
![System and Tool Status](screenshots/01_system_tool_status.png)

### 2. Tool Version Report
![Tool Version Report](screenshots/02_version_report.png)

### 3. Dependency & Readiness Report
![Dependency and Readiness Report](screenshots/03_readiness_report.png)

### 4. Installation Guide
![Installation Guide](screenshots/04_installation_guide.png)

### 5. Manual Tool Path Configuration
![Manual Path Configuration](screenshots/05_manual_path_configuration.png)

### 6. Application Logs
![Application Logs](screenshots/06_application_logs.png)

### 7. Automated Tests
![Automated Tests](screenshots/07_automated_tests.png)

## Project Purpose

This project was developed as a prototype for the FOSSEE eSim Internship Task 5 – Tool Manager, focusing on automation, configuration management, tool detection and dependency readiness assessment.
