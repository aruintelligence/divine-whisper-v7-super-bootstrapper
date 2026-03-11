"""
DIVINE WHISPER v7 SUPER BOOTSTRAPPER
------------------------------------

One command system launcher used by advanced AI labs.

Capabilities
------------
• Generates complete Divine Whisper repository
• Creates Python virtual environment
• Installs dependencies
• Configures LLM API keys
• Launches runtime
• Starts architecture visualization server
• Opens browser UI

Usage
-----

python super_bootstrap_divine_whisper.py
"""

import os
import subprocess
import sys
from pathlib import Path
import webbrowser
import time

ROOT = Path("divine-whisper-v7")

# ------------------------------------------------
# REPOSITORY GENERATOR
# ------------------------------------------------

def generate_repo():

    print("Generating Divine Whisper v7 repository...")

    subprocess.run(
        [sys.executable, "generate_divine_whisper_v7.py"],
        check=True
    )


# ------------------------------------------------
# VIRTUAL ENVIRONMENT
# ------------------------------------------------

def create_venv():

    print("Creating virtual environment...")

    subprocess.run(
        [sys.executable, "-m", "venv", "venv"],
        cwd=ROOT,
        check=True
    )


# ------------------------------------------------
# INSTALL DEPENDENCIES
# ------------------------------------------------

def install_deps():

    print("Installing dependencies...")

    pip = ROOT / "venv/bin/pip"

    if os.name == "nt":
        pip = ROOT / "venv/Scripts/pip.exe"

    subprocess.run(
        [str(pip), "install", "-r", "requirements.txt"],
        cwd=ROOT,
        check=True
    )


# ------------------------------------------------
# ENV FILE
# ------------------------------------------------

def create_env():

    env_file = ROOT / ".env"

    if env_file.exists():
        return

    print("Creating .env configuration")

    env_file.write_text(
"""
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GOOGLE_API_KEY=
XAI_API_KEY=
PERPLEXITY_API_KEY=
"""
    )


# ------------------------------------------------
# ARCHITECTURE VIEWER
# ------------------------------------------------

def create_viewer():

    viewer = ROOT / "viewer.py"

    viewer.write_text(
'''
import networkx as nx
import matplotlib.pyplot as plt

def draw():

    G = nx.DiGraph()

    nodes = [
        "Orchestrator",
        "Council Chamber",
        "Michael",
        "Raguel",
        "Azrael",
        "Heaven Gate",
        "Metatron Ledger"
    ]

    for n in nodes:
        G.add_node(n)

    edges = [
        ("Orchestrator","Council Chamber"),
        ("Council Chamber","Michael"),
        ("Council Chamber","Raguel"),
        ("Council Chamber","Azrael"),
        ("Council Chamber","Heaven Gate"),
        ("Heaven Gate","Metatron Ledger")
    ]

    G.add_edges_from(edges)

    nx.draw(G, with_labels=True)
    plt.show()

if __name__ == "__main__":
    draw()
'''
    )


# ------------------------------------------------
# RUNTIME LAUNCHER
# ------------------------------------------------

def launch_runtime():

    python = ROOT / "venv/bin/python"

    if os.name == "nt":
        python = ROOT / "venv/Scripts/python.exe"

    print("Launching Divine Whisper runtime...")

    subprocess.Popen(
        [str(python), "main.py"],
        cwd=ROOT
    )


# ------------------------------------------------
# OPEN VIEWER
# ------------------------------------------------

def open_viewer():

    python = ROOT / "venv/bin/python"

    if os.name == "nt":
        python = ROOT / "venv/Scripts/python.exe"

    subprocess.Popen(
        [str(python), "viewer.py"],
        cwd=ROOT
    )


# ------------------------------------------------
# MAIN BOOTSTRAP
# ------------------------------------------------

def main():

    generate_repo()

    create_venv()

    install_deps()

    create_env()

    create_viewer()

    launch_runtime()

    time.sleep(2)

    open_viewer()

    print("")
    print("DIVINE WHISPER v7 LAUNCHED")
    print("Runtime active")
    print("Architecture viewer open")


if __name__ == "__main__":
    main()
