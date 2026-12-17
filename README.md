# Getting started with Atrinik

Atrinik is a free, open-source online role-playing game. Its world, client
and server have been developed in public for many years. This repository is
the place to start: it says where everything lives and where to go next.

## Play

Download the Classic client for Windows or Linux from
[atrinik.org/downloads](https://atrinik.org/downloads/).
[How to play](https://atrinik.org/play/) walks you through connecting to the
official server, creating an account and a character, and your first steps.

## Build Atrinik Classic

[atrinik/classic](https://github.com/atrinik/classic) holds the maintained
C17 client, server, editor, libraries and protocol. Its
[README](https://github.com/atrinik/classic#building) explains how to build
and test it in the pinned build container and how to run a local server and
client together with `tools/dev/run-local`. Each repository builds on its
own; there is no workspace tool to install first.

## Contribute

- Read [CONTRIBUTING.md](CONTRIBUTING.md), then the `CONTRIBUTING.md` of the
  repository you want to change.
- Report a bug or suggest a feature in the repository that owns it (see the
  map below). If you are not sure which one, open it in
  [atrinik/classic](https://github.com/atrinik/classic/issues).
- Report a security problem privately, through the affected repository's
  **Security** tab. Never use a public issue for it.

## Where things live

| Repository | What it holds |
| --- | --- |
| [classic](https://github.com/atrinik/classic) | The playable C17 client, server, editor, libraries and protocol |
| [content](https://github.com/atrinik/content) | Maps, quests, archetypes and other world data |
| [resources](https://github.com/atrinik/resources) and [sound](https://github.com/atrinik/sound) | Server runtime resources, and the client's music and sounds |
| [tools](https://github.com/atrinik/tools) | Standalone authoring, inspection and diagnostic tools |
| [website](https://github.com/atrinik/website) | The source of atrinik.org |
| [metaserver-worker](https://github.com/atrinik/metaserver-worker) | Server discovery and QUIC rendezvous |
| [server](https://github.com/atrinik/server), [client](https://github.com/atrinik/client), [protocol](https://github.com/atrinik/protocol) and [content-toolkit](https://github.com/atrinik/content-toolkit) | The next-generation MIT stack: a Go server, a Rust client, the Protobuf protocol and the content compiler |
| [mcp](https://github.com/atrinik/mcp) | A read-only source-context MCP server for agents, and the component manifest |

All the repositories are listed on the
[organization page](https://github.com/atrinik).

## Roadmap

The plan to replace Classic with a fresh MIT-licensed Go and Rust stack is
tracked in [atrinik/classic#684](https://github.com/atrinik/classic/issues/684).
Classic stays the playable game until that stack can take over.

## Provenance

[docs/PROVENANCE.md](docs/PROVENANCE.md) is the historical MIT provenance
registry. Other repositories link to it, so it stays here.

## History

Until December 2026 this repository was `atrinik/atrinik`, the `./atrinik`
multi-repository workspace tool. That tool is retired. Its code, tests and
documentation are still in the Git history; the last commit with them is
[`c766e0a`](https://github.com/atrinik/getting-started/tree/c766e0a4f4f3dc03de8c45ad831ea9d381622bdb).
Its MCP server moved to [atrinik/mcp](https://github.com/atrinik/mcp), and
its open issues moved to the repositories that own the work.

## License

The files in this repository are under the [MIT License](LICENSE). Each
other repository states its own license; game content and media keep the
terms recorded in their source repositories.
