# Run the preview server

If you have not created a virtual environment yet, [set up Python](setup.md) first.

```bash
source .venv/bin/activate
python -m mkdocs serve
```

Open <http://127.0.0.1:8000/> and select **Guides → Local preview → Run the preview server**.
Edit this page in `docs/guides/local-preview/serve.md` and save it.
The browser should reload and show your change.

Press `Ctrl+C` to stop the server. Check the site for build warnings before publishing.

```bash
python -m mkdocs build --strict
python scripts/validate_site.py site --site-url http://127.0.0.1:8000/
```

[Back to Local preview](index.md) · [All guides](../index.md) · [Home](../../index.md)
