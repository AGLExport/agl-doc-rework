# How to add a documentation page

Write all documentation in English, including titles, image descriptions, and diagram labels.

1. For an approved addition, register the page in `structure.yml` under `nav` and list its H1 and H2 headings in order under `headings`. You can use H3 through H6 freely. Create a Markdown file in `docs/`. Use lowercase letters and hyphens in the filename, for example `setup.md`.
2. Start the page with a single top-level heading, such as `# Set up your development environment`.
3. Save images in `docs/images/` as SVG, JPEG, or PNG files. Use relative paths and descriptive alternative text, for example `![System architecture](images/overview.svg)`.
4. Add a link to the table of contents in `docs/index.md`, for example `- [Set up your development environment](setup.md)`.
5. Run `python scripts/validate_structure.py` and `python -m mkdocs build --strict` from the repository root. Use `python -m mkdocs serve` to check the navigation, links, and images in your browser.

## Organize pages in subdirectories

See [Local preview](guides/local-preview/index.md) for a working example.
Use `index.md` for each section overview. List it first under the section in
`structure.yml` so the section title opens that page. MkDocs reads this list
automatically during builds and local previews.

```yaml
nav:
  - Guides:
      - guides/index.md
      - Local preview:
          - guides/local-preview/index.md
          - Set up Python: guides/local-preview/setup.md
          - Run the preview server: guides/local-preview/serve.md
```

Add sections to the existing `nav` list. Use paths relative to `docs/` in
the configuration and relative to the current file in Markdown. For example,
from `guides/local-preview/serve.md`, use `[Setup](setup.md)` for a sibling,
`[Guides](../index.md)` for the parent section, and `../../common/image/agl.png`
for a shared image.

[Back to the table of contents](index.md)
