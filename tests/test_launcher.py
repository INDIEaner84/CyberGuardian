import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import launcher


class LauncherTests(unittest.TestCase):
    def test_default_start_never_installs_dependencies(self):
        with patch.object(sys, "argv", ["launcher.py"]), \
             patch.object(launcher, "install_system_deps"), \
             patch.object(launcher, "install_python_deps") as install_python, \
             patch.object(launcher, "test_dearpygui", return_value=False), \
             patch.object(launcher, "test_customtkinter", return_value=False):
            launcher.main()
        install_python.assert_not_called()

    def test_dependency_install_requires_virtual_environment(self):
        with patch.object(launcher.sys, "prefix", "/usr"), \
             patch.object(launcher.sys, "base_prefix", "/usr"), \
             patch.object(launcher.subprocess, "run") as run:
            with self.assertRaisesRegex(RuntimeError, "virtuelle Umgebung"):
                launcher.install_python_deps()
        run.assert_not_called()

    def test_opt_in_installer_uses_requirements_without_upgrading_pip(self):
        with patch.object(launcher.sys, "prefix", "/tmp/venv"), \
             patch.object(launcher.sys, "base_prefix", "/usr"), \
             patch.object(launcher.subprocess, "run") as run:
            launcher.install_python_deps()
        args, kwargs = run.call_args
        self.assertEqual(args[0][:4], [sys.executable, "-m", "pip", "install"])
        self.assertIn("-r", args[0])
        self.assertEqual(Path(args[0][-1]).name, "requirements.txt")
        self.assertTrue(kwargs["check"])
        self.assertNotIn("--upgrade", args[0])


if __name__ == "__main__":
    unittest.main()
