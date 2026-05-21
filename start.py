#!/usr/bin/env python
"""
Simple launcher for AI-NIDS.

Usage:
    python start.py                 # Auto mode (Docker if available, else local)
    python start.py --mode docker   # Force Docker
    python start.py --mode local    # Force local Python run
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
WINDOWS = os.name == "nt"


def run_command(command: list[str], check: bool = True) -> int:
    """Run a command in the project root."""
    print(f"\n> {' '.join(command)}")
    result = subprocess.run(command, cwd=PROJECT_ROOT)
    if check and result.returncode != 0:
        raise RuntimeError(f"Command failed with exit code {result.returncode}: {' '.join(command)}")
    return result.returncode


def docker_ready() -> bool:
    """Return True when Docker CLI and daemon are available."""
    if shutil.which("docker") is None:
        return False

    info = subprocess.run(
        ["docker", "info"],
        cwd=PROJECT_ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return info.returncode == 0


def run_docker(build: bool) -> int:
    """Start application with Docker Compose."""
    command = ["docker", "compose", "-f", "docker-compose.dev.yml", "up", "-d"]
    if build:
        command.append("--build")
    return run_command(command, check=False)


def pick_venv_dir() -> Path:
    """Prefer an existing virtual environment, otherwise use .venv."""
    candidates = [".venv", ".venv-1", ".venv312"]
    for name in candidates:
        candidate = PROJECT_ROOT / name
        if candidate.exists():
            return candidate
    return PROJECT_ROOT / ".venv"


def venv_python(venv_dir: Path) -> Path:
    """Get Python executable path for a venv."""
    if WINDOWS:
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def ensure_local_environment() -> Path:
    """Create venv if needed and install deps when Flask is missing."""
    venv_dir = pick_venv_dir()
    python_in_venv = venv_python(venv_dir)

    if not python_in_venv.exists():
        print(f"Creating virtual environment at {venv_dir}...")
        run_command([sys.executable, "-m", "venv", str(venv_dir)])

    has_flask = subprocess.run(
        [str(python_in_venv), "-c", "import flask"],
        cwd=PROJECT_ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    ).returncode == 0

    if not has_flask:
        print("Installing dependencies (first run may take a while)...")
        run_command([str(python_in_venv), "-m", "pip", "install", "--upgrade", "pip"], check=False)
        run_command([str(python_in_venv), "-m", "pip", "install", "-r", "requirements.txt"])

    return python_in_venv


def run_local() -> int:
    """Start application with local Python."""
    python_in_venv = ensure_local_environment()
    return run_command([str(python_in_venv), "run.py", "--host", "0.0.0.0"], check=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Easy launcher for AI-NIDS")
    parser.add_argument(
        "--mode",
        choices=["auto", "docker", "local"],
        default="auto",
        help="Run mode (default: auto)",
    )
    parser.add_argument(
        "--no-build",
        action="store_true",
        help="Docker mode: skip image rebuild",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.mode == "docker":
        return run_docker(build=not args.no_build)

    if args.mode == "local":
        return run_local()

    # Auto mode: prefer Docker when daemon is reachable.
    if docker_ready():
        print("Docker detected. Starting with Docker Compose...")
        return run_docker(build=not args.no_build)

    print("Docker is not available. Falling back to local Python run...")
    return run_local()


if __name__ == "__main__":
    raise SystemExit(main())
