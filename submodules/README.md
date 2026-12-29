# Submodules

Other repositories that this one reads, as Git submodules. A fresh clone needs them before the documentation site can build:

```sh
git submodule update --init
```

Dependabot proposes a pull request when a submodule has new commits.

## `tractatus/`

The [*Tractatus* knowledge graph](https://github.com/iolanta-tech/tractatus). The pages under `docs/tractatus-and-rdf/` quote its Pears & McGuinness edition through the macros in `docs_macros/tractatus.py`. `sparqld.toml` selects that edition and its context, and nothing else.
