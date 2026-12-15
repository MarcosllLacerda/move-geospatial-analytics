"""Execute repository notebooks into an ignored output directory."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient

from move.config import root


def main():
    outputs = root() / "notebook-runs"
    outputs.mkdir(parents=True, exist_ok=True)
    for path in sorted(Path("notebooks").glob("*.ipynb")):
        notebook = nbformat.read(path, as_version=4)
        NotebookClient(notebook, kernel_name="python3", timeout=90,
                       resources={"metadata": {"path": str(Path.cwd())}}).execute()
        nbformat.write(notebook, outputs / path.name)
        print(path.name)


if __name__ == "__main__":
    main()
