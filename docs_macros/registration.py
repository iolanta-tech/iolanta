"""Register macros in the MkDocs environment."""

import json
from pathlib import Path

import yaml_ld
from mkdocs_macros.plugin import MacrosPlugin

from docs_macros.colored_bytes import colored_bytes
from docs_macros.github import github_repository
from docs_macros.tractatus import TractatusMacros
from docs_macros.vocabulary import VocabularyMacros

PROJECT_DIRECTORY = Path(__file__).parent.parent


def define_env(env: MacrosPlugin) -> None:
    """Register macros and variables. `env.sparqld` comes from the pluglet."""
    vocabulary = VocabularyMacros(env.sparqld)
    env.macro(vocabulary.datatype)
    env.macro(vocabulary.ontology)
    env.macro(colored_bytes)
    env.macro(github_repository)
    quotations = TractatusMacros(env.sparqld)
    env.macro(quotations.tractatus)
    env.macro(quotations.tractatus_text)
    env.macro(quotations.tractatus_link)
    env.variables["docs"] = PROJECT_DIRECTORY / "docs"


def on_post_page_macros(env: MacrosPlugin) -> None:
    """Embed the Linked Data of the page front matter as JSON-LD."""
    ld = yaml_ld.expand(env.page.file.abs_src_path)
    serialized_ld = json.dumps(ld, indent=2, default=str)
    snippet = f'<script type="application/ld+json">\n{serialized_ld}\n</script>'

    env.markdown = f"{env.markdown}\n{snippet}"
