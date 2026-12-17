# atrinik/getting-started

The entry point to the Atrinik project: the getting-started README and the
historical MIT provenance registry. There is no code to build.

- `README.md`: how to play, build and contribute, plus a map of the
  repositories. Link to the owning repository's docs instead of copying its
  build steps.
- `docs/PROVENANCE.md`, `docs/PROVENANCE_IDENTITIES.md` and `governance/`:
  the provenance registry. Other repositories link to
  `docs/PROVENANCE.md` on `main`, so keep that path. The validator these
  documents name, `./atrinik provenance validate`, ran from the retired
  workspace tool; use it at commit
  `c766e0a4f4f3dc03de8c45ad831ea9d381622bdb`.
- The retired `./atrinik` workspace tool is gone. Don't restore it; each
  repository builds on its own.
- CI checks the Markdown links and the JSON files (`Docs validation`) and the
  pull request title (`Conventional PR title`).
