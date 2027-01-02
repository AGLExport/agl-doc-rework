# Repository Guidelines

## Writing Principles

For every documentation task, read the [Writing principles](README.md#writing-principles)
before drafting, editing, or reviewing content. Apply all six principles and
check the result against the reader's goal before finishing.

## Documentation Language

All documentation must be written in English. This requirement applies to the README, published pages, page titles, navigation links, image captions, alternative text, diagram labels, and examples. Keep the site language set to `en` in `mkdocs.yml`.

## Project Structure

GitHub Actions builds all documentation branches with Material for MkDocs. The site root serves `main`. Reserve `branches/` for the generated directory and public branch previews. Store each page as a Markdown file under `docs/`. Use lowercase filenames with hyphens, such as `host-setup.md`. Store SVG, JPEG, and PNG images in `docs/images/`.

## Required Documentation Structure

Read [structure.yml](structure.yml) before editing documentation. It defines the allowed pages, navigation labels, section hierarchy, and H1 and H2 heading order under `docs/`.

- For content edits, preserve all paths, navigation entries, and H1 and H2 headings. You may add, edit, reorder, or remove H3 through H6 headings.
- Only change the structure when the user explicitly requests a structural change. If the requested content has no suitable location, propose a location and ask before creating it.
- For an authorized change, update `structure.yml` first. Keep `nav` exclusively in `structure.yml`. Update the affected files and links, and synchronize the table of contents in `docs/index.md`. Put each section's `index.md` first. Use one H1 per page unless `structure.yml` defines an H2 as the first heading of a subsection.
- Use numbered lists for procedures and fenced code blocks for commands.
- Register shared pages in `nav` and `headings`. For Markdown fragments used only inside other pages, register their paths under `includes` in `structure.yml` and use the macros plugin's `include` directive.

## Validation

Run `python scripts/validate_structure.py` before building. The MkDocs hook loads navigation from `structure.yml`. Check that each page under `docs/` appears exactly once in navigation and has a matching `headings` entry. Compare the levels, text, and order of H1 and H2 headings, ignoring fenced examples. Report any unresolved mismatch.

Run `python -m mkdocs build --strict` and `python scripts/validate_site.py site`. Preview changes with `python -m mkdocs serve`. Follow links from the table of contents and check that images load. Verify that the page title, body, and all visible labels are in English. Run `git diff --cached --check` after staging changes to catch whitespace errors.

## Commits and Pull Requests

Use a short imperative commit subject, such as `Add host setup instructions`. In the pull request, describe the change, link related issues, and list the checks you performed. Include screenshots when they help reviewers assess layout changes.
