"""Keep pages that are absent from the menu out of the site search."""

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.plugins import event_priority
from mkdocs.structure.nav import Navigation
from mkdocs.structure.pages import Page
from mkdocs.utils.templates import TemplateContext

# The search plugin indexes a page during the same event, so run before it.
_BEFORE_SEARCH = 100


@event_priority(_BEFORE_SEARCH)
def on_page_context(
    context: TemplateContext,
    page: Page,
    config: MkDocsConfig,
    nav: Navigation,
) -> TemplateContext:
    """Exclude the page from search unless the menu lists it."""
    if page not in nav.pages:
        page.meta["search"] = {"exclude": True}
    return context
