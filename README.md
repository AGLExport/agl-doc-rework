# AGL Documentation

See the [home page](docs/index.md) and [contributor guide](contributing.md).

The site uses Material for MkDocs. Define navigation and H1 and H2 headings in `structure.yml` only.
MkDocs loads navigation through `hooks/site.py`. Configure
styles in `docs/assets/stylesheets/extra.css`, and the banner in `overrides/main.html`.

## Writing principles

Help readers understand what AGL does, how it works, and how to apply it
in their own development or contributions. Use these principles whenever
you write, edit, or review documentation.

1. **Start with the reader's goal.** Explain what the reader can accomplish
   and why it matters. In a procedure, show what to do next and how to
   verify the result.
2. **Explain roles and relationships.** Describe what each component does
   and how it interacts with others. Clarify terms that have different
   meanings in vehicle architecture and software implementation.
3. **Make the scope clear.** Distinguish general design principles, AGL
   implementations, and product examples. Label partial lists as examples.
   State whether a capability is available today, a project goal, or a plan.
4. **Check claims against evidence.** Verify technical details and procedures
   against authoritative sources and actual practice. Distinguish requirements
   from recommendations and options. Qualify claims you cannot verify.
5. **Use clear, concise English.** Choose precise terms for the context.
   Illustrate abstract ideas with concrete examples. Keep diagrams and tables
   consistent with the relationships described in the text.
6. **Keep information easy to find and maintain.** Explain each rule or
   procedure in one place and link to it where needed. Repeat information
   when it helps readers act on the spot, as in a checklist. Keep copies in sync.

Before finishing, ask whether readers can tell what applies to their situation
and decide what to do next.

## Preview locally

From the repository root, use Python 3.12 to create a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m mkdocs serve
```

Open <http://127.0.0.1:8000/>. The preview reloads when you edit files in
`docs/` or change `structure.yml`. To run the same build and link checks as CI, use:

```bash
python scripts/validate_structure.py
python -m mkdocs build --strict
python scripts/validate_site.py site --site-url http://127.0.0.1:8000/
```

## Publish all documentation branches

Set `main` as the default branch. In **Settings → Pages**, set **Source** to
**GitHub Actions**. In **Settings → Environments → github-pages**, allow
`main` to deploy. Install both workflows on `main` and include them in each
documentation branch.

Pushes to `main` run the [Pages workflow](.github/workflows/pages.yml) directly.
Other branches run the [update workflow](.github/workflows/branch-update.yml),
which triggers the Pages workflow on `main` after a successful push run.
The Pages workflow builds all remote branches with a root `mkdocs.yml` from
their current commits. Each branch must include its build dependencies and
`scripts/validate_structure.py` and `scripts/validate_site.py`.
Pull requests only run checks. Select `main` for manual deployments.

- [Production](https://aglexport.github.io/agl-doc-rework/) serves `main`. Choose a branch under **Documentation branches** on the home page.
- [Branch directory](https://aglexport.github.io/agl-doc-rework/branches/) lists all published branches.
- [Premain](https://aglexport.github.io/agl-doc-rework/branches/premain/) serves `premain`.

The root shows the directory until `main` is available. Reserve `branches/`
at the site root for previews. Simple lowercase names appear directly in
URLs. Other names, including names with slashes, use a stable hashed path.

All published branches are visible to site visitors. Keep private drafts out
of these branches. If any build fails, the previous deployment stays live.
Run the workflow manually to refresh the directory after deleting a branch.
