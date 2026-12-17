# Provenance identity registry

`registry.json` is the only public Atrinik provenance identity registry,
`schema-v1.json` is its canonical schema, and `reviewers.json` is the versioned
authorized signing-key roster. The operating, privacy, custody,
attestation, reference, and migration rules are in
[`docs/PROVENANCE_IDENTITIES.md`](../../docs/PROVENANCE_IDENTITIES.md).

Validate the registry and any component references without network access:

```sh
./atrinik provenance validate --reference PATH
```

The `./atrinik` tool is retired; run it from commit
`c766e0a4f4f3dc03de8c45ad831ea9d381622bdb` of a clone made through
`https://github.com/atrinik/atrinik.git`, as
[`docs/PROVENANCE.md`](../../docs/PROVENANCE.md) explains.

Never place real restricted identity evidence, aliases lacking explicit
publication authorization, encryption/HMAC keys, or private review notes here.
