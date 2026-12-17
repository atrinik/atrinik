# Contributing to Atrinik

Thank you for helping. Atrinik is spread over several repositories. Each
one builds, tests and releases on its own, and has its own `CONTRIBUTING.md`
with the details. This page covers what they all share.

## Pull requests

- Open the pull request in the repository that owns the change. The
  [map in the README](README.md#where-things-live) lists them.
- Use a [Conventional Commits](https://www.conventionalcommits.org/) title,
  such as `fix(server): keep the party leader after a reconnect`. A check
  enforces it.
- Keep a pull request to one change, and say how you tested it.
- Changes are squash-merged by a maintainer once the required checks pass
  and every review thread is resolved.

## Changes to this repository

This repository holds only the getting-started guide and the provenance
registry. Keep the README short, and link to the owning repository rather
than copying build steps that would go stale. Don't move or rename
`docs/PROVENANCE.md`: other repositories link to it.
