import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock

from src import tool_manager as tm


class TestToolManager(unittest.TestCase):

    def setUp(self):
        self.configuration = {
            "Python": {
                "executables": ["python.exe", "python"],
                "version_args": ["--version"],
                "search_directories": [],
                "download_url": "https://www.python.org/"
            }
        }

    # 1. Detect a tool through PATH
    @patch("src.tool_manager.shutil.which")
    def test_find_tool_in_path(self, mock_which):
        mock_which.return_value = "python.exe"

        result = tm.find_tool(
            "Python",
            self.configuration["Python"],
            {}
        )

        self.assertEqual(result, "python.exe")

    # 2. Tool should be missing when it cannot be located
    @patch("src.tool_manager.shutil.which", return_value=None)
    def test_missing_tool(self, mock_which):
        result = tm.find_tool(
            "Python",
            self.configuration["Python"],
            {}
        )

        self.assertIsNone(result)

    # 3. Manual path should take priority
    @patch("src.tool_manager.shutil.which")
    def test_manual_path_priority(self, mock_which):
        with tempfile.NamedTemporaryFile() as temp_file:
            manual_path = temp_file.name

            result = tm.find_tool(
                "Python",
                self.configuration["Python"],
                {"Python": manual_path}
            )

            self.assertEqual(result, manual_path)
            mock_which.assert_not_called()

    # 4. Invalid manual path should fall back to PATH
    @patch("src.tool_manager.shutil.which")
    def test_invalid_manual_path_fallback(self, mock_which):
        mock_which.return_value = "python.exe"

        result = tm.find_tool(
            "Python",
            self.configuration["Python"],
            {"Python": "Z:\\invalid\\python.exe"}
        )

        self.assertEqual(result, "python.exe")

    # 5. Version retrieval
    @patch("src.tool_manager.subprocess.run")
    def test_version_check(self, mock_run):
        mock_run.return_value = MagicMock(
            stdout="Python 3.12.1",
            stderr="",
            returncode=0
        )

        result = tm.get_version("python", ["--version"])

        self.assertEqual(result, "Python 3.12.1")

    # 6. Version timeout handling
    @patch(
        "src.tool_manager.subprocess.run",
        side_effect=tm.subprocess.TimeoutExpired(
            cmd="python",
            timeout=10
        )
    )
    def test_version_timeout(self, mock_run):
        result = tm.get_version("python", ["--version"])

        self.assertEqual(result, "Version check timed out")

    # 7. Installed tool status
    @patch("src.tool_manager.get_version", return_value="Python 3.12.1")
    @patch("src.tool_manager.find_tool", return_value="python.exe")
    def test_check_installed_tool(self, mock_find, mock_version):
        result = tm.check_tool(
            "Python",
            self.configuration["Python"],
            {}
        )

        self.assertEqual(result["status"], "Installed")
        self.assertEqual(result["path"], "python.exe")
        self.assertEqual(result["version"], "Python 3.12.1")

    # 8. Missing tool status
    @patch("src.tool_manager.find_tool", return_value=None)
    def test_check_missing_tool(self, mock_find):
        result = tm.check_tool(
            "Python",
            self.configuration["Python"],
            {}
        )

        self.assertEqual(result["status"], "Missing")
        self.assertIsNone(result["path"])
        self.assertEqual(result["version"], "Not available")

    # 9. Configuration loading
    def test_load_configuration(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            config_file = Path(temp_dir) / "tools.json"

            config_file.write_text(
                json.dumps(self.configuration),
                encoding="utf-8"
            )

            with patch.object(tm, "CONFIG_FILE", config_file):
                result = tm.load_configuration()

            self.assertEqual(result, self.configuration)

    # 10. Manual path persistence
    def test_save_user_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            config_file = Path(temp_dir) / "user_paths.json"

            with patch.object(tm, "USER_CONFIG", config_file):
                result = tm.save_user_path(
                    "Python",
                    "C:\\Test\\python.exe"
                )

                self.assertTrue(result)

                saved_data = json.loads(
                    config_file.read_text(encoding="utf-8")
                )

                self.assertEqual(
                    saved_data["Python"],
                    "C:\\Test\\python.exe"
                )


if __name__ == "__main__":
    unittest.main()