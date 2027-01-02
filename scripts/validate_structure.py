"""Validate the documentation tree against structure.yml before building."""
from collections import Counter
from pathlib import Path
import re
import sys

import yaml
from markdown import Markdown
from markdown.treeprocessors import Treeprocessor


class Loader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise ValueError(f"Duplicate YAML key near {node.start_mark}")
        return result


# Only navigation is needed. Leave MkDocs environment substitutions unresolved.
Loader.add_constructor("!ENV", lambda loader, node: None)


class Headings(Treeprocessor):
    def run(self, root):
        self.items = [
            "#" * int(el.tag[1]) + " " + (el.text or "").strip()
            for el in root.iter() if el.tag in ("h1", "h2")
        ]


def headings(text):
    md = Markdown(extensions=["meta", "pymdownx.superfences", "admonition", "pymdownx.details"])
    collector = Headings(md)
    # Read the source labels before inline formatting rewrites them.
    md.treeprocessors.register(collector, "structure", 25)
    md.convert(text)
    return getattr(collector, "items", [])


def pages(nav, section="nav"):
    if not isinstance(nav, list) or not nav:
        raise ValueError(f"{section} must be a nonempty list")
    for i, entry in enumerate(nav):
        label = f"{section}[{i}]"
        if isinstance(entry, dict) and len(entry) == 1:
            title, entry = next(iter(entry.items()))
            label = f"{section} / {title}"
        if isinstance(entry, str):
            yield entry
        elif isinstance(entry, list):
            children = list(pages(entry, label))
            if not children[0].endswith("/index.md"):
                raise ValueError(f"{label} must start with its index.md")
            yield from children
        else:
            raise ValueError(f"Invalid navigation entry at {label}")


def validate(root):
    def load(name):
        with (root / name).open(encoding="utf-8") as stream:
            data = yaml.load(stream, Loader=Loader)
        if not isinstance(data, dict):
            raise ValueError(f"{name} must contain a mapping")
        if name == "structure.yml" and "nav" not in data:
            raise ValueError(f"{name} must define nav")
        return data

    spec = load("structure.yml")
    expected = spec.get("headings")
    if not isinstance(expected, dict) or not all(isinstance(k, str) for k in expected):
        raise ValueError("structure.yml must map page paths to headings")
    errors = []
    if "nav" in load("mkdocs.yml"):
        errors.append("mkdocs.yml: remove top-level nav. Define navigation only in structure.yml.")

    counts = Counter(pages(spec["nav"]))
    docs = root / "docs"
    actual = {p.relative_to(docs).as_posix() for p in docs.rglob("*")
              if p.is_file() and p.suffix.lower() in {".md", ".markdown", ".mkd", ".mkdn", ".mdown"}}
    includes = spec.get("includes", [])
    if not isinstance(includes, list) or not all(isinstance(p, str) for p in includes):
        raise ValueError("structure.yml: includes must be a list of Markdown paths")
    for path in includes:
        if path not in actual:
            errors.append(f"docs/{path}: included file missing")
        if path in counts or path in expected:
            errors.append(f"{path}: included fragments cannot be standalone pages")
    for path in sorted((actual - set(includes)) | counts.keys() | expected.keys()):
        if counts[path] != 1:
            errors.append(f"{path}: expected one nav entry, found {counts[path]}")
        if path not in actual:
            errors.append(f"docs/{path}: file missing")
            continue
        found = headings((docs / path).read_text(encoding="utf-8"))
        if path not in expected:
            errors.append(f"{path}: missing headings definition")
        else:
            # Older definitions may still list subheadings.
            required = [h for h in expected[path] if not re.match(r"^#{3,6} ", h)]
            # A subsection may start at H2 when the structure explicitly says so.
            if not required or not required[0].startswith("## "):
                if sum(h.startswith("# ") for h in found) != 1:
                    errors.append(f"{path}: expected exactly one H1")
            if found != required:
                errors.append(f"{path}: expected {required!r}, found {found!r}")
    return errors


if __name__ == "__main__":
    try:
        errors = validate(Path(__file__).resolve().parents[1])
    except (OSError, ValueError, yaml.YAMLError) as exc:
        sys.exit(f"ERROR: {exc}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        sys.exit(1)
    print("Documentation structure matches structure.yml.")
