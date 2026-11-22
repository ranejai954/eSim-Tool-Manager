
"""
eSim Tool Manager
Automated tool detection, version checking, configuration and reporting.
"""

import json
import logging
import shutil
import subprocess
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "tools.json"
USER_CONFIG = PROJECT_ROOT / "config" / "user_paths.json"
LOG_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIR / "tool_manager.log"

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def load_configuration():
    """Load tool definitions."""

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError) as error:
        logging.error("Configuration error: %s", error)
        print(f"Configuration error: {error}")
        return {}


def load_user_paths():
    """Load manually configured executable paths."""

    try:
        with open(USER_CONFIG, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        logging.error("User path configuration is invalid.")
        return {}


def save_user_path(name, path):
    """Save a manually configured executable path."""

    paths = load_user_paths()
    paths[name] = path

    try:
        with open(USER_CONFIG, "w", encoding="utf-8") as file:
            json.dump(paths, file, indent=4)

        logging.info("Manual path configured for %s", name)
        return True

    except OSError as error:
        logging.error("Could not save path: %s", error)
        print(f"Unable to save configuration: {error}")
        return False


def find_tool(name, configuration, user_paths):
    """Locate an executable through manual paths, PATH or directories."""

    # Manual configuration takes priority
    manual_path = user_paths.get(name)

    if manual_path:
        manual_path = Path(manual_path)

        if manual_path.is_file():
            return str(manual_path)

        logging.warning("Configured path for %s is invalid.", name)

    executables = configuration["executables"]

    # Search PATH
    for executable in executables:
        found = shutil.which(executable)

        if found:
            return found

    # Search configured installation directories
    for directory in configuration.get("search_directories", []):
        base_path = Path(directory)

        if not base_path.exists():
            continue

        try:
            for candidate in base_path.rglob("*"):
                if (
                    candidate.is_file()
                    and candidate.name.lower()
                    in [item.lower() for item in executables]
                ):
                    return str(candidate)

        except (PermissionError, OSError) as error:
            logging.warning("Directory search error: %s", error)

    return None


def get_version(executable, arguments):
    """Retrieve version information."""

    try:
        result = subprocess.run(
            [executable, *arguments],
            capture_output=True,
            text=True,
            timeout=10,
        )

        output = (result.stdout + "\n" + result.stderr).strip()

        if output:
            return output

        return f"No version output (exit code {result.returncode})"

    except subprocess.TimeoutExpired:
        return "Version check timed out"

    except Exception as error:
        logging.error("Version check failed: %s", error)
        return f"Version check failed: {error}"


def check_tool(name, configuration, user_paths):
    """Detect a tool and retrieve its status."""

    executable = find_tool(name, configuration, user_paths)

    if not executable:
        logging.warning("%s was not detected.", name)

        return {
            "name": name,
            "status": "Missing",
            "path": None,
            "version": "Not available",
            "download_url": configuration.get("download_url", ""),
        }

    version = get_version(executable, configuration["version_args"])

    logging.info("%s detected at %s", name, executable)

    return {
        "name": name,
        "status": "Installed",
        "path": executable,
        "version": version,
        "download_url": configuration.get("download_url", ""),
    }


def check_all_tools(configuration, user_paths):
    """Check every configured tool."""

    return [
        check_tool(name, details, user_paths)
        for name, details in configuration.items()
    ]


def display_status(results):
    """Display a complete status report."""

    print("\n" + "=" * 65)
    print("                 eSim TOOL MANAGER - STATUS REPORT")
    print("=" * 65)

    for tool in results:
        print(f"\nTool        : {tool['name']}")
        print(f"Status      : {tool['status']}")
        print(f"Executable  : {tool['path'] or 'Not found'}")
        print(f"Version     : {tool['version']}")
        print("-" * 65)

    installed = sum(tool["status"] == "Installed" for tool in results)
    missing = len(results) - installed

    print("\nSUMMARY")
    print(f"Detected tools : {installed}")
    print(f"Missing tools  : {missing}")

    print("=" * 65)

    logging.info("Status report generated.")


def version_report(results):
    """Display version information for detected tools."""

    print("\n========== VERSION REPORT ==========")

    for tool in results:
        print(f"\n{tool['name']}")

        if tool["status"] == "Installed":
            print(f"Version : {tool['version']}")
            print(f"Path    : {tool['path']}")
        else:
            print("Version : Not available (tool not detected)")

    print("\n===================================")
    logging.info("Version report generated.")


def readiness_report(results):
    """Display environment readiness information."""

    print("\n========== READINESS REPORT ==========")

    for tool in results:
        if tool["status"] == "Installed":
            print(f"[READY]   {tool['name']} detected")
        else:
            print(f"[MISSING] {tool['name']} not detected")

    installed = sum(tool["status"] == "Installed" for tool in results)

    print(f"\nDetected {installed} of {len(results)} configured tools.")

    if installed == len(results):
        print("All configured tools were detected.")
    else:
        print("Environment has missing tools.")

    print("======================================")

    logging.info("Readiness report generated.")


def installation_guide(results):
    """Display guidance for missing tools."""

    missing = [tool for tool in results if tool["status"] == "Missing"]

    print("\n========== INSTALLATION GUIDE ==========")

    if not missing:
        print("No missing tools detected.")
        return

    for tool in missing:
        print(f"\nTool: {tool['name']}")
        print("Status: Not detected")
        print(f"Official download: {tool['download_url']}")

        print("Suggested steps:")
        print("  1. Open the official download page.")
        print("  2. Download the installer for your operating system.")
        print("  3. Install the software.")
        print("  4. Restart this application and run the status check.")

    print("\n=======================================")

    logging.info("Installation guidance displayed.")


def configure_paths(configuration):
    """Allow the user to manually configure executable paths."""

    print("\n========== CONFIGURE TOOL PATHS ==========")

    names = list(configuration.keys())

    for index, name in enumerate(names, start=1):
        print(f"{index}. {name}")

    print("0. Cancel")

    choice = input("Select a tool: ").strip()

    if choice == "0":
        return

    if not choice.isdigit() or not (1 <= int(choice) <= len(names)):
        print("Invalid selection.")
        return

    name = names[int(choice) - 1]

    path = input(
        f"Enter the full executable path for {name}: "
    ).strip().strip('"')

    if not path:
        print("No path entered.")
        return

    executable = Path(path)

    if not executable.is_file():
        print("File not found. Path was not saved.")
        logging.warning("Invalid path supplied for %s", name)
        return

    if save_user_path(name, str(executable)):
        print(f"Path saved successfully for {name}.")

    print("=========================================")


def view_logs():
    """Display the recent application log."""

    print("\n========== APPLICATION LOG ==========")

    if not LOG_FILE.exists():
        print("No log file exists yet.")
        return

    try:
        lines = LOG_FILE.read_text(encoding="utf-8").splitlines()

        if not lines:
            print("Log file is empty.")
        else:
            for line in lines[-30:]:
                print(line)

    except OSError as error:
        print(f"Unable to read log: {error}")

    print("====================================")


def main():
    """Application entry point."""

    logging.info("Application started.")

    configuration = load_configuration()

    if not configuration:
        print("Unable to load tool configuration.")
        return

    user_paths = load_user_paths()

    while True:
        print("\n========== eSim TOOL MANAGER ==========")
        print("1. System & Tool Status")
        print("2. Check Tool Versions")
        print("3. Dependency & Readiness Report")
        print("4. Installation Guide")
        print("5. Configure Tool Paths")
        print("6. View Logs")
        print("7. Exit")
        print("=======================================")

        choice = input("Enter your choice: ").strip()

        if choice in {"1", "2", "3", "4"}:
            results = check_all_tools(configuration, user_paths)

            if choice == "1":
                display_status(results)

            elif choice == "2":
                version_report(results)

            elif choice == "3":
                readiness_report(results)

            elif choice == "4":
                installation_guide(results)

        elif choice == "5":
            configure_paths(configuration)
            user_paths = load_user_paths()

        elif choice == "6":
            view_logs()

        elif choice == "7":
            logging.info("Application closed.")
            print("Exiting eSim Tool Manager.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
