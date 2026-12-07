# pstack-auto

A Claude plugin marketplace that carries poteto's [pstack](https://github.com/cursor/plugins/tree/main/pstack) with one change: `disable-model-invocation: true` is removed from every skill, so Claude can call them on its own.

`.github/workflows/sync.yml` runs daily (and on demand from the Actions tab). It copies `harness/pstack/claude-code` from `cursor/plugins` into `pstack/`, runs `scripts/sync.py`, and commits only when upstream changed.

Install: add this repo as a plugin marketplace (`owner/pstack-auto`), install `pstack`, and turn on auto-update for the marketplace.

pstack is MIT licensed by Lauren Tan; see `pstack/LICENSE`.
