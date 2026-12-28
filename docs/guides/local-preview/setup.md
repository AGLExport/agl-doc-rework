# Set up Python

Install Python 3.12 with virtual environment support. In a Bash shell, check
that `python3` points to the expected version.

```bash
python3 --version
```

Create a virtual environment and install the same packages used by the site build.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m mkdocs --version
```

The last command should report MkDocs 1.6.1.

Next, [run the preview server](serve.md).
