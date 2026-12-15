#!/usr/bin/env python3
"""
CyberGuardian Pro - Smart Launcher
Prüft Abhängigkeiten und wählt die beste GUI-Version.

Für das dependency-freie Browser-Cockpit:
    python3 launcher.py --browser
"""

import argparse
import subprocess
import sys
import os
import platform
import time
from pathlib import Path


class Colors:
    CYAN = "\033[96m"
    MAGENTA = "\033[95m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    END = "\033[0m"
    BOLD = "\033[1m"


def launch_browser():
    """Start the dependency-free browser cockpit without desktop installs."""
    print(f"{Colors.CYAN}{Colors.BOLD}Starte CONTROL PLANE BROWSER COCKPIT...{Colors.END}")
    server_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server.py")
    forwarded_args = [arg for arg in sys.argv[1:] if arg != "--browser"]
    os.execv(sys.executable, [sys.executable, server_path] + forwarded_args)


def print_header():
    print(f"""
{Colors.CYAN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════╗
║     サイバーガーディアン PRO - CyberGuardian Pro v2.0     ║
║              SMART LAUNCHER & DEPENDENCY CHECK           ║
╚══════════════════════════════════════════════════════════╝{Colors.END}
""")


def check_command(cmd, name):
    """Check a local executable without attempting to install it."""
    try:
        subprocess.run([cmd, "--version"], capture_output=True, check=True)
        print(f"{Colors.GREEN}✓{Colors.END} {name} gefunden")
        return True
    except (OSError, subprocess.CalledProcessError):
        print(f"{Colors.RED}✗{Colors.END} {name} nicht gefunden oder nicht ausführbar")
        return False


def install_system_deps():
    """Report optional system tools; never invoke sudo or a package manager."""
    print(f"\n{Colors.YELLOW}[OPTIONALE SYSTEM-TOOLS]{Colors.END}")
    missing = [tool for tool in ("nmap", "tor", "macchanger") if not check_command(tool, tool)]
    if missing:
        print(f"{Colors.YELLOW}Optional und nicht installiert: {', '.join(missing)}. Installiere sie nur bei Bedarf über den Paketmanager deiner Distribution.{Colors.END}")
    return not missing


def install_python_deps():
    """Install requirements only after explicit opt-in, and only in a venv."""
    if sys.prefix == sys.base_prefix:
        raise RuntimeError("Bitte zuerst eine virtuelle Umgebung aktivieren; globale Python-Installationen werden nicht verändert.")
    requirements = Path(__file__).resolve().with_name("requirements.txt")
    print(f"{Colors.CYAN}Installiere die Projekt-Abhängigkeiten aus {requirements} in der aktiven virtuellen Umgebung...{Colors.END}")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", str(requirements)],
        check=True,
    )


def test_dearpygui():
    """Test if Dear PyGui works"""
    print(f"\n{Colors.YELLOW}[DEAR PYGUI KOMPATIBILITÄTSTEST]{Colors.END}")

    try:
        # Try to import and create a minimal context
        import dearpygui.dearpygui as dpg

        # Test OpenGL context
        dpg.create_context()

        # If we get here, it works
        print(f"{Colors.GREEN}✓ Dear PyGui funktioniert!{Colors.END}")
        dpg.destroy_context()
        return True

    except Exception as e:
        print(f"{Colors.RED}✗ Dear PyGui Fehler: {e}{Colors.END}")
        print(f"{Colors.YELLOW}→ Fallback auf CustomTkinter{Colors.END}")
        return False


def test_customtkinter():
    """Test if CustomTkinter works"""
    print(f"\n{Colors.YELLOW}[CUSTOMTKINTER TEST]{Colors.END}")

    try:
        import customtkinter

        print(f"{Colors.GREEN}✓ CustomTkinter funktioniert!{Colors.END}")
        return True
    except Exception as e:
        print(f"{Colors.RED}✗ CustomTkinter Fehler: {e}{Colors.END}")
        return False


def launch_dearpygui():
    """Launch Dear PyGui version"""
    print(
        f"\n{Colors.CYAN}{Colors.BOLD}Starte ANIME COCKPIT EDITION (GPU-Accelerated)...{Colors.END}"
    )
    time.sleep(1)

    try:
        import main_anime

        app = main_anime.CyberGuardianAnime()
        app.run()
    except Exception as e:
        print(f"{Colors.RED}Fehler beim Start: {e}{Colors.END}")
        print(f"{Colors.YELLOW}Versuche Fallback...{Colors.END}")
        launch_customtkinter()


def launch_customtkinter():
    """Launch CustomTkinter version"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}Starte CLASSIC EDITION...{Colors.END}")
    time.sleep(1)

    try:
        import main

        # main.py uses ctk.CTk, so we need to handle that differently
        # For now, just show a message
        print(f"{Colors.GREEN}✓ Classic Edition startet...{Colors.END}")
        os.system(f"{sys.executable} main.py")
    except Exception as e:
        print(f"{Colors.RED}Fehler: {e}{Colors.END}")


def main():
    parser = argparse.ArgumentParser(description="CyberGuardian desktop launcher")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--browser", action="store_true", help="Start the dependency-free browser cockpit")
    modes.add_argument("--install-deps", action="store_true", help="Explicitly install requirements into the active virtual environment")
    args = parser.parse_args()

    if sys.version_info < (3, 10):
        print(f"{Colors.RED}✗ Python 3.10+ benötigt!{Colors.END}")
        sys.exit(1)

    # The web cockpit needs only the Python standard library.
    if args.browser:
        launch_browser()
        return

    if args.install_deps:
        install_python_deps()

    print_header()

    print(f"{Colors.CYAN}Python Version: {platform.python_version()}{Colors.END}")
    print(
        f"{Colors.CYAN}Betriebssystem: {platform.system()} {platform.release()}{Colors.END}"
    )

    # Report optional local tooling; installations are always explicit.
    install_system_deps()

    # Test GUIs
    dearpygui_works = test_dearpygui()
    customtkinter_works = test_customtkinter()

    # Choose best version
    print(f"\n{Colors.MAGENTA}{Colors.BOLD}" + "=" * 60 + f"{Colors.END}")

    if dearpygui_works:
        print(
            f"{Colors.GREEN}{Colors.BOLD}✓ ANIME COCKPIT EDITION verfügbar{Colors.END}"
        )
        print(
            f"{Colors.CYAN}Features: GPU-Accelerated, 60 FPS, Neon Glow Effects{Colors.END}"
        )

        choice = input(
            f"\n{Colors.YELLOW}Möchtest du die ANIME COCKPIT EDITION starten? (j/N): {Colors.END}"
        ).lower()

        if choice in ["j", "ja", "y", "yes"]:
            launch_dearpygui()
        else:
            if customtkinter_works:
                launch_customtkinter()
            else:
                print(f"{Colors.RED}✗ Keine GUI verfügbar{Colors.END}")

    elif customtkinter_works:
        print(
            f"{Colors.YELLOW}ANIME COCKPIT nicht verfügbar (OpenGL Fehler){Colors.END}"
        )
        print(f"{Colors.GREEN}Starte CLASSIC EDITION...{Colors.END}")
        launch_customtkinter()

    else:
        print(f"{Colors.RED}✗ Keine GUI-Bibliothek verfügbar.{Colors.END}")
        print(f"{Colors.YELLOW}Nutze `python3 launcher.py --browser` für das dependency-freie Cockpit oder installiere Desktop-Abhängigkeiten explizit in einer virtuellen Umgebung mit `python3 launcher.py --install-deps`.{Colors.END}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Abgebrochen{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Kritischer Fehler: {e}{Colors.END}")
        sys.exit(1)
