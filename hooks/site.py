"""Load the documentation navigation and mark the site for GitHub Pages."""
from pathlib import Path

import yaml
from mkdocs.config.config_options import Nav
from mkdocs.config.base import ValidationError
from mkdocs.exceptions import ConfigurationError


def on_config(config):
    path = Path(config.config_file_path).with_name("structure.yml")
    try:
        spec = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(spec, dict) or not spec.get("nav"):
            raise ConfigurationError(f"{path}: expected a nonempty nav list")
        config.nav = Nav().run_validation(spec["nav"])
    except (OSError, yaml.YAMLError, ValidationError) as exc:
        raise ConfigurationError(f"{path}: {exc}") from exc
    return config


def on_post_build(config, **kwargs):
    (Path(config["site_dir"]) / ".nojekyll").write_text("", encoding="utf-8")
