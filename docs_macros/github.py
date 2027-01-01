"""Link GitHub repositories with their saved star counts & commit dates."""

import json
import logging
from pathlib import Path

CAPTURES = Path(__file__).parent / "github-repositories.json"
logger = logging.getLogger("mkdocs.macros.github")


def github_repository(name: str) -> str:
    """Link to a repository, above its stars & the date of its last commit."""
    link = f"[:fontawesome-brands-github: `{name}`](https://github.com/{name})"
    captures = json.loads(CAPTURES.read_text())
    repository = captures["repositories"].get(name)
    if repository is None:
        logger.warning(
            "No data about %s; run `j capture-github-repositories`",
            name,
        )
        return link

    observed = captures["observed"]
    stars = f"{repository['stars']:,}"
    last_commit = repository["last_commit"]
    return (
        f"{link}<br>"
        f'<small>:material-star:{{ title="Stars on {observed}" }}&nbsp;{stars} '
        f':material-calendar:{{ title="Last commit, as of {observed}" }}&nbsp;'
        f'<span style="white-space: nowrap">{last_commit}</span></small>'
    )
