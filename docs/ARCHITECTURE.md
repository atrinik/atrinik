# Workspace architecture

## Source and resource delivery

[Source delivery](SOURCE_DELIVERY.md) uses ordinary owned Git worktrees for new
code, tests and guidance. `scripts/source_delivery.py` provides local start/resume
checks and a small creation receipt; it does not grant runtime authority, adopt
existing deliveries or replace their ledgers. Known same-owner interrupted source
edits may resume after explicit diff/ownership verification. Candidate tooling can
be tested with isolated fixtures without authorizing live resources.

`scripts/wait_pr_checks.py` watches a selected PR at a fixed head and base, with
explicit expected checks and a bounded deadline. Its observations do not merge,
dispatch or waive acceptance. Source validation, artifact review and external
runtime acceptance are distinct results.

## Stateful project delivery coordination

`project_coordinator.py` owns the bounded dependency/resource scheduler;
`project_coordinator_store.py` provides no-follow, stable-lock, generation/digest/
path CAS over ignored project state. `project_delivery.py` derives its
root from the live canonical Linux coordinator and exposes operator transitions.
The GitHub adapter journals an exact planned request before its single remote
attempt and binds the observed result. Lost responses permit observation-only
reconciliation, never automatic replay. Projects-v2 Status proof verifies the
existing organization/project/item/issue/field/option relationship.

Project authority and state are separate from schema-v1 leaf delivery ledgers.
They cannot create, adopt, repair, migrate or bind a leaf worktree. The agent
runtime supplies actual worker identities/capacity; the coordinator verifies
leaf evidence before recording ready results or acceptance. Scheduling reserves
dependency-ready, disjoint file/resource lanes, with a separate heavy-job limit.
Foreign deliveries remain external. Replanning cannot drop known work or expand
repository/permission authority; live merge/head changes invalidate dependent
integration evidence. A declared acceptance criterion binds exact observed owner
and transitive requirement evidence, not a child count. Live branch-protection
and inherited rules determine required check contexts and app identities;
missing or unprovable requirements block terminal decisions. No operation merges
or deploys.

See the [operator protocol](SKILL_PROVIDER.md#atrinik-project-delivery)
for resume rules, bounds and deliberately unsupported ambiguous-write recovery.
The existing issue and legacy program engines are retained without migration.
New source-only projects may use the lightweight skill and milestone handoff;
the stateful scheduler and its bound leaves retain the protocol above.

## Ownership boundary

This repository owns only orchestration code and the checkout/component
manifest. Implementation, release packaging, and component-specific tests
belong to the physical repositories listed in `components.json`. The workspace
coordinator does not vendor, pin, or commit component source. A physical
checkout may provide one logical component at its root or several components
from declared source directories.

The wrapper also owns the VS Code launch configurations that compose this
multi-repository workspace. The default configuration delegates repository
setup to replacement-only `./atrinik init`, preserving existing checkouts
while cloning missing default-cohort repositories. It never opts into classic
repositories. The specialized Windows cross-build configuration validates the
same manifest after initialization. The standalone `devcontainer` repository
owns the versioned toolchain images, not the wrapper-specific launch
configuration.

`components.json` schema 3 separates physical `checkouts` from logical
`components`. A checkout owns its repository, branch, local destination,
generation, license, and initialization-cohort membership. A component names
its checkout and a safe relative `source`, optional safe non-overlapping file
or directory `source_includes`, plus provider roles, requirements, license,
generation, and local build contract. Includes may be shared by components and
may name a strict descendant of a
peer component source in the same physical checkout. An include cannot equal
or contain a component source, overlap its own source, or overlap another
include in its closure. Source roots themselves remain disjoint. Both files
and directories use the existing commit-bound, sealed closure validation;
peer inputs are read-only dependencies, not additional component ownership.
Build adapters must stage peer inputs in private layouts so reconciliation
cannot modify a peer component's build view; the shared include-view helper
rejects peer staging without such a namespace. The immutable client supplies
this layout. Live client tools resolve inputs in their physical checkout and
retain its source lease, without staging peer inputs into a build view. The
replacement/default and opt-in
classic cohorts contain physical checkout identities. The built-in `default`
and `classic` profiles are coherent stacks of logical components rather than
aliases for every manifest entry.

## Platform capability matrix

The wrapper has a native Windows path for the repository-management surface.
From a clean Windows checkout, `python .\atrinik manifest validate`,
`python .\atrinik init --with classic`, `python .\atrinik status --json`, and
`python .\atrinik profile show classic --json` use native Windows paths and do
not require WSL or a devcontainer. `sync`, profile create/set, path resolution,
provenance and supply-chain validation, and worktree inventory use the same
surface. Git child processes inherit active Windows lock handles, so a clone
or status operation cannot silently escape its wrapper lease.

| Capability | Linux | Native Windows |
| --- | --- | --- |
| CLI import/help, manifest, provenance, and supply-chain validation | supported | supported |
| Initialize/synchronize checkouts, status, profile inspection/publication, path resolution, and worktree inventory | supported | supported with `LockFileEx` and native paths |
| Build publication, cleanup, repository/content migration, scope/state/scenario mutation | supported | deliberate capability result; requires descriptor-relative filesystem proof |
| Supervised topology build/start/status/log/stop and direct client/server run | supported when host capabilities pass | deliberate capability result; requires Linux process identity, pidfd, signals, or `/proc` |
| Issue/PR delivery ledger coordination, locking, CAS, and recovery | supported from a live-proven native Linux context; existing historical bound canonical containers retain [compatibility gates](LINUX_EXECUTION.md#existing-bound-container-compatibility) | host editing, native Git/GitHub UI, and D3D12 validation only; not an authoritative ledger coordinator |
| Windows review ZIP | supported through the pinned Windows cross-build workflow | use the package workflow from Linux, WSL2, or the `windows-cross` devcontainer |
| Native Windows Classic GPU preflight | package and test-build handoff only; do not run the graphical client in Linux | native Windows package smoke and existing D3D12 qualification; see [`docs/WINDOWS_GPU_PREFLIGHT.md`](WINDOWS_GPU_PREFLIGHT.md) |

For the end-to-end, copy-pasteable Windows workflow, see
[`README.md`](../README.md#windows-host-and-pinned-container-workflow).
Keep that workflow synchronized with this matrix: the native Windows host owns
Git/GitHub authentication, optional SSH signing, commits, pushes, and final
native execution; the owned native Linux worktree owns coordinator probe,
source edits and review, plus delivery ledger/worktree/CAS for bound operations; short-lived pinned CPU
workers own compilation/toolchain tests; and `windows-cross` owns only the Classic Windows
cross-build/package toolchain. A Windows-only package does not configure a
Linux client unless that client is explicitly selected for a separate test,
and a Linux graphical run never substitutes for native Windows evidence.

The native Windows adapter rejects symlink and junction path components, uses
kernel shared/exclusive byte-range locks, passes active lock handles to child
Git processes, and flushes atomically published JSON files with
`FlushFileBuffers`. Windows ACLs are the host ownership boundary; POSIX uid,
mode, descriptor-relative directory durability, and `/proc` identity are not
invented or treated as equivalent. Commands that need those proofs fail before
mutation with a stable diagnostic. This keeps profile/worktree/state lease
isolation and fail-closed behavior explicit while preserving the stronger
descriptor-relative implementation on Linux.

The wrapper-owned `scripts/atrinik_coordinator_context.py` probe is the
bound-delivery entry boundary. It returns `canonical-linux` only when the pinned
ordinary devcontainer declaration, live Linux/POSIX runtime/user/Codex facts,
repository/workspace layout, no-follow ownership and modes, and source,
ledger, build, and Codex configured mount paths agree. `native-windows` is a stable
host-boundary result, `windows-cross` identifies the subordinate LLVM/package
role, and `unknown-or-unsafe` covers arbitrary, mismatched, incomplete, or
unsafe contexts. Runtime markers are corroborating signals rather than
authorization. The probe never imports the ledger, acquires a lock, mounts or
remounts a path, creates generated state, or changes the existing devcontainer
definitions.

A supported native Linux host instead returns `native-linux` after the
[direct-host contract](LINUX_EXECUTION.md) passes. It uses real passwd identity,
private Codex state, trusted descriptor-relative filesystem traversal, supported
distribution/systemd facts, initial UID/GID maps and the caller's procfs/mount
identity. Environment flags never establish authority. Host administrators,
the kernel and executing user/code are trusted; this is not PID1 executable
attestation or guaranteed exclusion of administrator-created containers/chroots.
An ordinary virtual machine can qualify.

Supported native Linux keeps editing, Git/GitHub, review, coordination and
lightweight validation in an owned local worktree. Short-lived pinned CPU workers
run application builds and toolchain-dependent checks with isolated reusable
caches. Schema-2 `entry_mode` remains diagnostic only. Native Windows retains
repository commands and runtime qualification, with no Linux ledger authority.
An unaccepted authority change never authorizes live resource operations;
isolated implementation and fixture tests follow the source-repair path.

### Owned-worktree continuity

Native delivery ownership survives build-worker exit. Bound-delivery reconnect and crash
recovery re-prove live context, authenticated actor, complete inventory, exact
clean worktree, ledger CAS and leases. A saved record is corroboration only;
stale metadata grants no reuse. Keep credentials, private keys and mutable server
data outside reports and build inputs.

Parallel deliveries require distinct worktrees, delivery coordinates,
profiles/build roots, caches, ports and topology/state. Host authentication uses
[the private standard store](COORDINATOR_AUTH.md); only the host owner changes
login/scopes/accounts. Build workers receive no credentials or signing agents.

Already-bound historical containers retain exact owner/image/mount/worktree/ledger
identities and the [existing compatibility contract](LINUX_EXECUTION.md#existing-bound-container-compatibility).
Preserve their resources; no replacement, remount or implicit native transfer.
An authentication mount grants no issue/Project/release authority. Read-only
prevents file changes, not API writes; refresh requires fresh actor/capability
proof. Codex never launches or controls VS Code, its executable/URI or GUI
automation, and never nests a coordinator.

Shared renderer, world-format and editor ownership belongs to Seraphina Studios'
Tilewright projects; Atrinik owns its game-specific adapters and runtime.
[The reconciliation contract](TILEWRIGHT_RECONCILIATION.md) records the repository
transfers, crate transition and continued Classic development policy. Shared
tooling adoption does not imply runtime, protocol or persistent-state cutover.

The `atrinik/classic@main` checkout at `./classic` provides five logical
components: `classic-client` from `client/`, `classic-server` from `server/`,
`classic-editor` from `editor/`, `classic-libatrinik` from `libatrinik/`, and
`classic-protocol` from `protocol/`. One shared `content` component remains
`atrinik/content@main` at `./content` for both stacks. Its global build is
`none`; the narrowly validated `build_by_stack.classic` override selects the
`classic-content` publisher only for Classic.
The classic-only `playtester` component occupies `atrinik/playtester@main` at
`./playtester`, provides the `playtester` role, and requires the classic stack's
`content`, `libatrinik`, and `protocol` providers. Its `build: none` contract
keeps repository-owned installation and validation outside wrapper adapters.
The default-only `observatory` component occupies
`atrinik/observatory@main` at `./observatory` and provides a source-only
`observatory` role. It has no wrapper build adapter or runtime dependency;
Classic never selects it.
The default-only shared `deploy-control` component occupies
`atrinik/deploy-control@main` at `./deploy-control` and provides a source-only
`deploy-control` role. Its root owns the Worker, Durable Object, protocol, and
registered host-agent contracts; the wrapper provides no build or runtime
adapter, and Classic never selects it. Package locks, npm caches, Wrangler
dry-run/deployment output, release artifacts, and generated `dist` output stay
with the deploy-control repository or its workflows. Cloudflare bindings,
application and agent keys, host/player state, and mutable runtime state stay
outside this coordinator.

The default-only shared `web-platform` component occupies
`atrinik/web-platform@main` at `./web-platform` and provides the shared
presentation-package source. It has no wrapper build adapter or runtime
dependency while its package and consumer contracts are being established;
Classic never selects it.

The shared `pathfinder` component occupies `atrinik/pathfinder@main` at
`./pathfinder` and provides the MIT pathfinding and waypoint-planning service
(Go, gRPC) over the shared content. Both stacks select the same provider,
which requires `content`, so Classic tooling such as the playtester and the
replacement server can consult one implementation. It has no wrapper build
adapter or runtime yet; its build, tests and releases stay with
`atrinik/pathfinder`.

Manifest validation rejects duplicate checkout or component names, duplicate
local destinations, unsafe or overlapping source roots within one checkout,
unknown cohorts, checkouts, or roles, generation mismatches, dependency
cycles, multiple providers for one required role, and incompatible roles on
one implementation. Two checkouts may name one GitHub repository only when
their names, branches, destinations, cohorts, and roles distinguish them
completely. Profile and state schemas are likewise strict: duplicate keys,
missing fields, unknown fields, invalid names, and repository mismatches fail
before an operation changes data.

Supply-chain reporting is an optional wrapper-level diagnostic facility.
Its catalog is a historical reference, not a build or delivery contract.
Inventory updates are never required, and findings never gate implementation,
CI, PR readiness, or delivery. Explicit diagnostic commands print discrepancies
without a failure exit status; operational I/O errors can still prevent a report.
`supply-chain/inventory.json` names every active or archived organization
repository and records each supported dependency's owner, consumers, version
source, license, acquisition path, update cadence, EOL response, validation,
and retain/isolate/replace/remove disposition. Component lockfiles remain the
integrity boundary for independently released source and runtime archives; the
aggregate catalog describes and audits those boundaries instead of copying
their fetching implementations into the wrapper. Inventory records preserve an
explicit nullable commit-resolution field rather than hard-coding moving
branch heads. Profile-aware generated SBOM records preserve physical checkout,
logical component and source root, repository, branch, resolved full commit,
cohort, stack, role, and license, and mark uninitialized or non-selected commits
unavailable so repeated coordinates such as `atrinik/content` or shared
checkouts such as `atrinik/classic` cannot be collapsed into one ambiguous
input.
The shared `deploy-control` repository remains the authority for its Worker and
agent dependency graph, action pins, runner contract, and release/deployment
inputs. The wrapper inventory records those owned inputs and validation
boundaries; it does not vendor or reimplement them.

Source provenance is also a cross-repository contract.
[`PROVENANCE.md`](PROVENANCE.md) is the single exhaustive historical MIT
grantor registry and rights procedure. The coordinator also owns the only
versioned public identity registry and schema under
`governance/provenance-identities/`; components hold exact material scope and a
full-commit reference rather than copied identities. Restricted mappings stay
outside public Git while opaque, digest-bound attestations join an approved
identity review to a destination record. The bounded validator resolves only
size-limited blobs from the pinned local Git revision and fails closed on
unsafe fields, stale/revoked records, version drift, or broken integrity.
Exact independently separable Classic
material proven to fall within an applicable approved historical grant,
including its temporal and sole-original-authorship scope, may be inspected as
source reference, copied, migrated or ported, translated or adapted, and
MIT-relicensed; this provenance-approved reuse does not require clean-room
isolation. Complete, rename-aware history must prove authorship and identity,
separate eligible material, exclude conflicting embedded work, and record the
exact source, destination, transformation, review, and registry revision. The
Classic source remains GPL as distributed; later or uncovered contributions,
dependencies, assets, and surrounding work receive no permission by association.
Registering `atrinik/deploy-control` asserts only its separately authored MIT
repository and ownership boundary. It does not copy Classic material, grant a
new historical provenance permission, or relicense any Classic source; future
deploy-control provenance remains recorded in that repository's own source and
release history.

The `supply-chain` command resolves component inputs through the same profile
selectors as builds, then reads Git-indexed files without mutating a checkout.
Before selecting audit-ready roots, it requires every physical checkout and
logical component in the profile to resolve. Review-worktree overrides replace
specific roots but never relax that completeness invariant. An unavailable
member is reported as an incomplete diagnostic; it does not block delivery
or produce a misleading complete audit.
The audit requires immutable remote Actions and container images, updater
hints, an owned catalog entry for every dependency input, a Dependabot GitHub
Actions update configuration, and no submodules. It discovers npm, Cargo, Go, Buf,
Rust-toolchain, and repository dependency-policy manifests. Workflow runner
expressions are admitted only when a literal static matrix enumerates every
value, and an `npx` invocation is owned only when the same workflow first pins
an immutable `setup-node` action. For a shared monorepo checkout, only the root
repository workflows and Dependabot file are active GitHub metadata; logical
source audits exclude imported nested copies while continuing to audit their
dependency inputs. A named profile audit refuses to run unless every
audit-ready component in the stack is initialized or explicitly overridden;
absence cannot degrade a complete audit into a partial report. Explicit
worktree overrides are absolute and must match the expected repository and
branch identity. A review branch must share the expected checkout primary's
common Git directory, preventing historical or unrelated content from
impersonating `content@main`. Deterministic
license, CycloneDX, SPDX, and local version reports are generated only below
the ignored build directory; report generation resolves full commit IDs through
`--profile PROFILE`. The scheduled audit delegates checkout composition to
`./atrinik init --with classic`, audits both complete stacks against the one
active content source, and publishes stack-separated reports; regression tests
bind that initialization ordering and fail-closed profile contract.

Read-only inspection commands keep structured data on stdout and suppress Git
traces so callers can safely consume `status --json`, `worktree list --json`,
`profile show --json`, `state list --json`, and `path`. Status never fetches;
its ahead/behind fields describe the cached canonical remote ref and are null
when that ref is unavailable. Its physical-checkout records also expose
default/classic membership, logical modules, and optional initialization state,
so an absent opt-in checkout is not mistaken for a broken default workspace.

## Managed layout

~~~text
<wrapper>/
  <checkout-destination>/           primary independent Git checkouts
workspace/
  worktrees/<checkout>/<label>/      physical-checkout Git worktrees
  scopes/<name>/                     durable development-scope records/journals
  profiles/<name>.json               logical component -> checkout selectors
  build/                             profile/cache root; named Docker volume in
                                      the pinned devcontainers, native otherwise
    profiles/<name>-<key>/           isolated sources, builds, and runtime
    source-generations/<checkout>/<key> immutable primary exports
    npm-cache/                       shared package download cache
    worker-dependencies/<key>/       shared validated Worker installations
    compiler-cache/                  bounded shared native compiler cache
    retention.json                   optional strict build pin/rollback record
  topologies/<name>/                 supervised process state and rotated logs
    temporary-states/<generation>/   disposable or retained exact state
  state/server/<name>/               persistent mutable server data
  states.json                        named external-state registry
  cleanup-journals/                  cleanup recovery/delivery receipts
~~~

## Container storage topology

Short-lived native build workers retain source, common-Git and lease paths at
their unchanged absolute coordinates. Operational `build/reviews` directories
remain visible read-only at their actual path and inode, including reservations
and directory locks; they are never copied or hidden. Compatible isolated caches
persist in the bound worktree's `workspace/build`, independently of worker life.
The [CPU worker composition](LINUX_EXECUTION.md#native-development-with-pinned-cpu-build-workers)
requires fresh image/mount/inventory and shared-lock proof at execution.

For existing historical ordinary containers, the configured per-container
`atrinik-${devcontainerId}-build-cache` volume remains at `workspace/build`;
source/worktrees/state/reviews remain on the original trusted bind. Preserve
those exact mounts and their existing ownership/lease/cleanup contract.

The Windows Docker package fallback has a separate boundary. Its private
immutable staging tree is a source bind, and its `packages` result is a host
export bind. Four exact, namespaced named volumes hold client and server build
trees, ccache, and dependency-download state. The wrapper pre-creates each
nested target, rejects symlinks or non-directories, initializes root-owned
volumes before the non-root build, and records the volume names with the
package's build metadata. The staging bind is package/provenance input only;
it is not a replacement for the live source/worktree edit loop.

A volume root is a storage backend for an existing wrapper path, not a second
workspace ownership model. Cleanup inventories and removes only marker-owned
entries below the path after its normal leases and mount-boundary checks. It
does not scan or delete arbitrary Docker volumes. Operators remove an exact
named volume only after all containers using it are stopped. The bounded
`scripts/benchmark_devcontainer_storage.py` helper measures bind versus
volume cold/warm I/O and records interruption, cache reuse, volume removal, and host
export evidence without mutating source or server state. Synthetic storage
benchmarks do not prove delivery authority or runtime acceptance.

## Path-based filesystem coordinates

The wrapper identifies managed filesystem resources by normalized canonical
paths. Workspace JSON, topology and state records, lease anchors, scope
journals, delivery sidecars, and live operations do not bind authority to
filesystem device, inode, or ctime values. New writers omit those fields.
Readers accept fields left by older versions as inert compatibility metadata
and ignore them when admitting, rejecting, or retrying an operation.

Storage replacement, a devcontainer rebuild, or moving the workspace to
another SSD therefore needs no record conversion. The former `migrate
filesystem` command and remount journal are removed. The path contract does not
weaken the independent checks attached to each workflow: no-follow opens,
symlink and object-type rejection, owner and mode validation, ordinary file
locks, canonical generation tokens, byte digests, Git coordinates, process
ownership, leases, and lifecycle state remain authoritative. Hard-link and
link-count checks remain transaction checks rather than resource identity.
The operator-facing compatibility details are in
[`docs/FILESYSTEM-IDENTITY.md`](FILESYSTEM-IDENTITY.md).

## Incremental Classic development contract

The playable development workflow has one build-coordinate rule and one
runtime-coordinate rule. `dev build` and `dev up` resolve the full
client/server dependency closure, including shared protocol, library, content,
resource, and sound inputs, and derive one topology build key from that
closure. This makes a `dev build --services server` or `--services client`
operation a valid warm-up for the paired topology without aliasing the
standalone `build client` or `build server` CMake trees. The full source
closure remains under shared profile/source leases even when only one service
target is compiled.

The public `build topology` target selects the same direct client/server roles
and dependency closure as an ordinary paired `up`, without the selective CMake
target behavior of `dev build` or the metaserver worker included by `build all`.
It retains the same live selected-source coordinates and leases as `up`, rather
than predicting or publishing clean-primary source generations. Its ordinary
build-plan observation and `--expected-plan` admission fence therefore name the
same root reported by `topology show`. The fence binds the prebuild itself; a
later `up` still re-resolves current sources before warming and launching it.

The selected service set controls both the supervised service manifest and the
CMake target list. Shared inputs are reconciled and their cache decisions are
reported; only the selected Classic executable (and the server's required
plugins) is built when one service is selected. `--test` is explicit and
materializes the configured CMake graph before running its unfiltered CTest
suite, while the metaserver worker remains outside this playable scope. The ordinary
`build all --profile classic --test` command remains the opt-in full
validation path.

`dev restart NAME --service SERVICE` first verifies the current control
generation, takes the topology and full paired source coordinates, and performs
a confirmed controlled stop. It then rebuilds the selected CMake target,
copies a stopped disposable state into the new generation when necessary, and
publishes a complete immutable runtime snapshot. The new snapshot retains the
same loopback port and persistent state coordinate; the old temporary state is
removed only after the replacement supervisor is ready. A complete snapshot
keeps the existing generation/status/runtime validation contract intact while
allowing the compile operation to remain service-scoped.

Paired local launch explicitly disables metaserver, STUN, and port mapping and
uses the reserved `127.0.0.1` endpoint. Runtime staging is therefore deferred
until `dev up` or `dev restart`; a development build reports cache/source-view
decisions but does not publish a topology generation.

Selected sound repositories may also contain producer-owned
`build/atrinik-workspace/<20-hex-key>/` playtest trees. They remain outside the
wrapper build root but are inventoried only by the explicit preview-first
`cleanup --scope sound-cache` path, which proves the Git worktree, exact
nonpublishing marker, age, containment, and idle producer lock again on apply.
Their public build and verify operations share a lease in the exact Git
worktree admin directory with wrapper cleanup. Any remaining cache protects
the containing worktree; final worktree removal holds the exclusive lease so
new generation cannot enter after revalidation. The exact versioned lease
marker proves that the producer participates; older or malformed producers
keep the worktree protected.

`ATRINIK_WORKSPACE_DIR` relocates the `workspace/` layout but never the primary
physical repositories beside the wrapper. Manifest checkout destinations and
clone-staging directories are ignored by the wrapper repository. Existing
paths are validated against the expected repository, branch, and checkout
identity and are never overwritten. The top-level workspace, replaceable build
directories, and generated views carry schema-versioned ownership markers.
Replacement helpers require the exact expected marker and verify that the
target remains below the build root.

Component initialization derives its GitHub clone transport from the wrapper's
first recognized `origin` or `upstream` URL. SSH and HTTPS wrapper clones
therefore produce component clones with the same authentication transport;
public HTTPS is the fallback when the wrapper has no recognized GitHub remote.

With no explicit arguments, initialization resolves only the
replacement/default cohort. `init --with classic` resolves the union of the
default and classic cohorts; the option is additive and has no classic-only
alias. The `classic` monorepo, MIT-by-default `tools` with its
GPL-2.0-or-later `map-checker-qt/` exception, and MIT `playtester` are absent from
ordinary initialization. The shared content checkout is cloned once. Explicit checkout or
logical-component initialization remains available for partial workspaces.
Aliases that own one physical checkout are deduplicated. Initialization is
idempotent, stages clones away from their destination, and does not update or
repurpose an existing checkout.

Synchronization is intentionally narrower than initialization. With no names
it visits only already-initialized default-cohort primaries; `--with classic`
adds already-initialized classic-cohort members, and explicit names select
exact physical checkouts through either checkout or logical-component
identities. One checkout is synchronized only once. A missing optional
repository is reported and skipped rather than cloned as a synchronization
side effect.

Agent development scopes compose existing physical repository, profile,
topology, state, and lease contracts without introducing a second path model.
The scope name is the source of truth for the immutable `scope-<name>` profile
and topology namespace; an optional topology override must equal that canonical
name and is rejected before publication otherwise. The transaction preflights
its stable or collision-resistant generated name, base profile, deduplicated
physical checkouts, labels, branches and exact start commits, destination paths,
immutable profile, topology namespace, and state policy before reserving the
name. It takes the name reservation first, then
acquires profile, Git-admin, source, topology, and state coordinates in the
global lease order. Distinct names may overlap except for bounded Git-admin
publication on one physical checkout; identical names or explicit branch/path
coordinates have one creator.

`reservation.json` and `creation-journal.json` are durable before the first
resource publication. The creation journal retains the canonical request,
reservation generation, workspace/scope/repository identities, and each exact
worktree row. Each full worktree, profile-reference, immutable profile, and
completed-record publication is journaled in order. The schema-validated
`scope.json` is last, so readers cannot observe a completed scope backed by a
partial profile. Exact completed retries return that record. Conflicting or
incomplete reservations never overwrite their existing evidence. Rollback
requires the recorded path, common-Git directory, branch, commit, cleanliness,
and reference set to remain exact; any uncertainty converts the journal to
recovery-required. A `rolled-back` reservation is also an exact retry boundary:
the original create request may be rerun under the same leases, after the
wrapper re-proves the retained digest/generation, live repository/root
identities, base commit, and branch-only side effects. Adoption uses the
existing branch only when no worktree, profile, topology, lease, or foreign
reference conflicts; changed, dirty, checked-out, ambiguous, or uncertain
evidence remains fail-closed. Complete and recoverable scope journals
contribute exact cleanup references until release journals prove each worktree
removed.

The admitted delivery workspace additionally pins a bounded descriptor-relative
scope inventory until its authority context exits. Only validated complete or
recoverable records with a consistent, absent foreign wrapper/workspace namespace
and no candidate overlap may remain external to that delivery's reference set.
The creation request digest, reservation, journal, original manifest coordinates,
profile and Git paths must agree. Changed or uncertain rows, present/aliased
foreign namespaces and release journals refuse this classification. Directory
membership, file identities/bytes and absent namespace prefixes are rechecked
before each reference observation and on context exit. Current scopes retain
their existing live Git, reference and lease checks. Ordinary inspection, recovery
and cleanup never use the external classification or change historical bytes.

Scope command maps are persisted creation-time snapshots. Validation keeps
those snapshots stable when the manifest later gains components: newly added
coordinates are optional for an existing scope, but every retained command
must still be recognized by the current stack and match its exact coordinate
form. Removed, renamed, or edited retained coordinates remain fail-closed.

Release computes a canonical SHA-256 plan over the completed scope generation
and every observed topology, state, build, profile, worktree, and reference
disposition. Apply requires that preview digest and recomputes it under the
same exact leases. Dependency-ordered removal journals completed actions and
resumes exact pending profile-reference or branch cleanup after interruption.
It first persists one exact in-flight action; retries use that intent to accept
only the expected absent post-state (including worktree-absent/branch-present)
and finish the interrupted action.
Persistent named/default state and stopped topology history are retained. Only
current matching regular spec/status records with a control-requested clean
shutdown and released generation/state/port leases waive that reference. Live,
unreachable, stale, historical, mismatched, retained, busy, dirty/detached,
replaced, unexpected, or uncertain inputs fail closed. The completed scope and
release journal remain durable evidence after release.

Delivery target refresh has one narrower, explicit exception for source
references: its live proof opts into the wrapper's shared
`topology_reference_classification` after acquiring shared topology leases and
rechecking every direct topology directory's name/path inventory. Only
`inactive_topology` history may be omitted from the reference set. That
classification requires a published stop, no active operation, unreachable or
legacy control, released process/runtime/port/layout leases, removed temporary
state, and complete mutable-output cleanup. Active, reachable, retained,
malformed, or uncertain records remain references. The final inventory check
and target-refresh CAS therefore reject a concurrent restart, replacement, or
identity change; age alone is never inactivity evidence.

The complete concurrency acceptance matrix composes the focused contracts
rather than duplicating them:

| Contract row | Deterministic evidence |
| --- | --- |
| Exact same/different resource conflicts, queued-writer fairness, and disjoint progress | `test_exact_resource_matrix_scopes_conflicts_to_coordinates` and `test_incremental_harness_isolates_live_topology_conflicts` |
| Two scope-owned worktrees from one physical checkout, two builds, two server readiness rendezvous, independent inspection/stop/release, and A live through B | `test_complete_dual_scope_server_lifecycle_is_independent` |
| Same name/label/branch/profile races and complete winner ownership | `test_same_scope_race_has_one_winner_and_no_unowned_partial` and `test_same_explicit_label_and_branch_race_has_one_complete_winner` |
| Every creation and release publication/destructive substep, rollback, preservation, and exact reference/branch resume | `test_failure_after_each_publication_boundary_is_journaled`, the uncertainty tests, and `test_every_release_publication_boundary_recovers_from_interruption` |
| Temporary, named, default, retained, promoted, managed-external, and scenario state | `test_temporary_topology_state_clean_retain_and_promote_lifecycle`, `test_persistent_scope_state_is_deliberate_and_never_released`, and `test_scenario_lifecycle_owns_isolated_state_and_credentials` |
| Explicit/automatic ports, same-port conflict, external bind, and supervisor loss | port-reservation tests plus `test_concurrent_server_topologies_overlap_through_readiness` and `test_supervisor_loss_before_server_bind_releases_reservation` |
| Immutable runtime through source/build mutation and exact guardian ownership | `test_incremental_harness_isolates_live_topology_conflicts`, supervisor lease tests, and runtime-publication interruption tests |
| Cleanup versus profile/topology/scope/runtime/state references | profile-publication, topology-cleanup, source-generation-cleanup, temporary-state, and scope-release race tests |
| Current versus historical profile/topology/state/scenario/scope records | schema namespace, inert topology/scenario, detached-state, and scope-schema tests |
| Bounded randomized concurrent per-agent progress with no partial records, cross-scope mutation, marker damage, secret exposure, starvation, or leaked leases | six seeded repetitions with step rendezvous, fixed retry budgets, and hard daemon-worker joins in `test_randomized_scope_lifecycle_stress_leaves_no_cross_scope_debris` |

Coordination metrics are rendezvous arrivals, admitted/completed operations,
published ownership transitions, and bounded conflict outcomes. Compiler wall
clock and short sleeps are never acceptance thresholds.

## Cleanup inventory and retention

`cleanup` is an explicit garbage-collection boundary, never an implicit step
of initialization, synchronization, build, or startup. Default and explicit
`--dry-run` modes are read-only. `--apply` inventories once, then takes only the
exact candidate leases and freshly revalidates that target immediately before
removal. Busy or newly ambiguous candidates are preserved; completed removals
are journaled before the ordered sequence continues.

The optional `--build-root NAME` requires exactly `--scope builds` without
positional filters. It selects one discovered direct child of the managed
profile-build container by exact name, rejects ambiguous case aliases, and
passes the selected item through the same marker, age, reference and lease
checks. It excludes source generations and dependency caches. The typed selector
participates in the report, request hash, recovery journal and acknowledgement;
legacy requests keep their original identity. Recovery rejects items outside
the exact selected root and does not require a removed root to exist again.

Issue/PR delivery ledgers use a separate three-stage terminal state machine.
An active schema-1 ledger owns its issue, PR, repository/head, worktree, and
resource coordinates even after a ready handoff. Only a new explicit
post-merge authority issued strictly after every merge can produce a hash-bound
release plan. Preview and apply use pinned `gh` against `github.com`; apply holds
wrapper/Git authority, requires the worktree clean, quiescent, inactive, and
unreferenced, and verifies either recorded-head ancestry or exact
squash-change equivalence with the observed merge result, matches every
selected PR and expected issue state, rejects remote intent or active resource
mutation state, repeats proof after staging, then installs and fsyncs a complete release marker. A completed
active scope may remain solely for the following wrapper release; running and
mutable active resources still block. Inventory excludes
coordinates only after that marker is durable; a candidate stage remains
active and blocking.

Issue-mode genesis and initial PR binding are actor-gated. Before generation-1
publication, the helper obtains viewer login/node and each target repository's
ID and push permission in one live authenticated GitHub response, compares the
complete tuple, and fails before local staging or remote delivery mutation on
any mismatch. `pr-bind-cas` repeats the full tuple proof immediately before
its CAS. A changed actor before PR binding is recoverable only through the
explicit `recover-prebind-identity` transaction, which preserves the exact
predecessor digest/history and target/artifact coordinates while requiring a
new explicit-recovery authority, a safe bound worktree, live reproof, and no
candidate PR.

Generic ledger CAS cannot author target coordinates. A target-only refresh is a
separate live transaction that pins its bound primitive/scope worktree, proves
base/head commits and descendant lineages, computes the exact merge base, and
repeats the proof before replacement. The versioned explicit-recovery path can
supersede one exact historical nonexistent-head generation whose predecessor
also recorded a stale merge base; permanent predecessor/erroneous snapshots and
an objective-bound receipt preserve both old coordinate values.
Scope observation and binding similarly accept one exact physical checkout
selector or one logical component selector, then require the observed row,
repository, profile, and all checkout-owned logical components to agree. A
released selector mismatch is recoverable only through the helper's
`recover-released-scope` CAS: it binds the exact predecessor ledger, retained
scope-show bytes, completed release journal, branch/start/root coordinates,
collision proofs, and explicit-recovery authority, then replans one corrected
Classic selector under a fresh scope name. Generic CAS and hand-editing or
deleting released evidence remain prohibited.
An older pre-bind topology mismatch has a separate `recover-prebind-scope` CAS:
it accepts only an explicit authority bound to retained scope-show,
worktree-list, safety, and predecessor evidence, updates only the canonical
topology request, preserves the predecessor digest in history, and is
crash-retryable. Released, changed, ambiguous, or unsafe live scope evidence
fails closed.
Terminal archive validates, bundles, and crash-resumably removes that complete
correction evidence set with the ledger rather than leaving orphan sidecars.

The release marker grants no removal authority. Wrapper cleanup remains a
separate preview/apply operation and never receives implicit invocation from
delivery. A later archive request retains the exact cleanup preview/apply JSON;
the helper validates both reports and derives one identical eligible/removed
target selection, safe removed worktrees, and terminal resources. Archive
accepts an active-to-released scope transition only with its live exact
completed scope-release journal, canonical release plan, exact completed action
set, and live coordinate absence. The scope journal owns its produced-worktree
removal; generic cleanup evidence covers only the remaining ledger targets and
cannot synthesize that action. Archive rejects cleanup targets outside the ledger.
The wrapper's canonical terminal schema-2 cleanup journal must bind the same
preview/apply command coordinates and exactly produce the retained apply report
and its digest after a strictly ordered preview, apply, and observation.
`complete-pending-output` is replayable until its exact report is consumed and
acknowledged as `complete-delivered`; the CLI flushes stdout before that narrow
acknowledgement, while direct API callers acknowledge explicitly. Cleanup
persists the exact request and original selection plus an
in-flight `prepared` action, then publishes `removing` only after exact locked
revalidation and immediately before mutation. Only `removing` authorizes
absence or partial-removal recovery. An identical retry resumes that journal
through post-removal or pre-terminal interruption instead of replanning away an
already removed target. Current/legacy maintenance discovery uses a durable,
request-bound bounded-page cursor before any new transaction. One global
registry lease and fixed cursor serialize requests, bounding paging state to
one record; the cursor retains the canonical request and validates its digest,
so recovery does not depend on the initiating process. Registry,
Git-admin, source, profile, topology, and
scope-build coordinates stay leased through a final absence recheck and archive installation.
Archive also holds the exact cleanup receipt shared; explicit receipt retirement
requires its exclusive lease and cannot cross installation or retry.
It installs a bounded canonical bundle
before unlinking the exact ledger, release, persistent lock, report, migration
marker/snapshot/source, and embedded intent material. During a crash, the
installed bundle is the recovery authority; replacement, link, byte, mode,
path replacement fails closed. The archive itself is inert audit history
and cannot reserve active coordinates.

Every archive has an explicit UTC retention horizon. Reclaim preview uses the
helper clock and binds its name, byte digest, canonical path, and observation
instant after that horizon; apply rechecks time and removes only that exact
archive. Exact path removal first enters a crash-recoverable quarantine, and a
hard-crash recovery restores the helper-owned transaction traversal mode before
reopening and validating its canonical path and metadata. A fixed completion checkpoint makes an
exact retry converge after unlink until the next reclaim replaces it, without
accumulating one receipt per delivery.
Neither archive nor reclaim traverses or mutates
worktrees, Git branches/objects, profiles, topology/state, or runtime resources.
This reduces each completed delivery to one bounded record and permits explicit
eventual reclamation before the review-root entry/byte limits are exhausted.

Integrated Classic immutable-source inputs live in the profile
`producers/classic-dependency-cache`, under its build-root lease. Resetting an
incomplete CMake binary tree preserves this independently owned cache; managed
path checks reject symlinks and unmarked directories before configuration.

Ordinary operations use fair exact-coordinate leases. Workspace-local
coordinates live below `workspace/leases/`; physical Git-administration,
source, port, and persistent-reference coordination lives below the wrapper's
common-Git `atrinik-resource-leases/`, so linked wrapper worktrees and relocated
state roots cannot split exclusion. Non-Git wrapper roots anchor their namespace
to the wrapper itself, without discovering an ancestor checkout. Profile, Git-admin, source, topology,
scenario, state, build-root, and cache requests are deduplicated and sorted.
Multi-source writers retry all-or-none, releasing earlier coordinates before
waiting on a busy later source. A queued writer precedes later readers only for
that coordinate, and waits longer than 10 seconds report its owner operation
and supported recovery action. Owner records are fully written and locked in a
private staging directory before an atomic hard-link makes them diagnostically
visible. Stale-record scans reap current-schema records only after the owner
lock is released; legacy records remain untouched because their publication
protocol did not guarantee that every visible record was already locked.

Profile consumers lock the profile, derive the requested operation's transitive
provider closure, acquire only those exact sources, revalidate, and capture
immutable profile bytes, provider selections, Git identities, paths, HEADs,
dirtiness, and canonical filesystem path. A target build exports each clean primary
component subpath from the captured Git commit into an atomic, read-only source
generation keyed by repository, branch, checkout, commit, tree, subpath, and
generation schema. Reuse authenticates the marker, closed metadata, and full
tree digest, then revalidates captured checkout, source, and common-Git
canonical filesystem paths. Published generations contain no links or hard links to
mutable primary files. Every generation is revalidated after acquiring its
shared pin and before source-lease handoff; build preparation then releases
those primary source leases before configure/compile/test, while dirty
sources, worktrees, and the Classic
content publisher retain their exact live-source leases. `build all` uses the
union of all target closures. Build metadata preserves both original source
identity and immutable generation identity and never rereads a mutable profile
generation. Publication and removal share every retained live source
coordinate.
Physical profile/scenario reference records make completed publications visible
to cleanup and explicit removal from every relocated state root.
Initial registry backfill publishes absent source paths as conservative
historical references while holding the authored-record and exact source
leases. It then marks that state root classified without rewriting or removing
the profile or scenario. A later source at the same path remains protected
across relocated roots. Exact lease contention propagates its coordinate,
operation, owner metadata and recovery action; a record that changes between
read and confirmation fails separately and leaves the backfill marker absent.
Delivery live proof supplements those records with a 4096-entry/32-MiB,
descriptor-relative
read of saved profiles beneath a pinned no-follow profiles root retained through
precommit. It rechecks the exact sorted entry namespace, every entry's no-follow
identity, and every regular JSON profile's canonical bytes digest at the final
boundary; selector discovery parses those retained bytes rather than reopening
mutable names. It tolerates only a selector map that is a strict subset of the current
stack, validating every retained selector normally and treating any
candidate-resolving selector as an exact reference. Extra components, malformed
selectors, and all other ambiguity fail closed, and the authored profile bytes
remain untouched.
The requester publishes and locks `waiting` metadata before main-lock admission,
then transitions it to `admitted` through a per-coordinate transition gate under
owner-directory serialization. It acquires the main lock before the short gate;
blocked requests therefore cannot convoy compatible peers or prevent holder
release. Summaries prioritize admitted holders before queued waiters, even at
the bounded record cap, and rendezvous with every in-progress admission before
returning a stable snapshot. The same serialization prevents a scan from
reaping partial publication. A publication failure unlinks its exact token;
simultaneous cleanup refusal is reported as fail-closed uncertainty naming the
retained evidence. Teardown unconditionally releases the main lease even when
owner-metadata finalization fails, retaining and reporting metadata uncertainty
for later diagnostic reaping. If main-lease release itself cannot be confirmed,
the owner record becomes durable `release-uncertain` recovery evidence and is
not reaped as an ordinary stale owner.
Because an inert scenario can retain a pre-migration checkout name, a common-Git
physical-reference registry lease spans the complete one-time classification;
worktree removal and cleanup take it exclusively, so they cannot reach an
unprocessed path under any current owner between publications. Backfill
publishes each scenario's complete conservative path set once, keeping
descriptor use and durable I/O bounded. An exclusive per-state-root registry
lease serializes first-use backfills, and every waiter rechecks the completion
marker before publishing, so a lagging constructor cannot regress a completed
record.

The common-Git `repository-layout.lock` is only the maintenance barrier for
schema/layout migration apply or restore. Ordinary operations share it while
active; an exclusive migration waits for them to drain. Migration publication
keeps old and new profile sources conservatively referenced until the durable
transition commits or rolls back.

A supervised topology stages its complete executable closure below a random
topology-owned generation directory before publishing schema-2 spec/status.
The sealed generation contains copied executables, plugins, client data,
sound, server configuration and tools, content, resources, and generated maps;
descriptor-relative no-follow copying rejects links, special files, and source
identity changes. Its manifest binds topology/profile/provider identity,
source commits and trees, build metadata, per-file digests, external state, and
generation. The server state link is the only mutable external runtime input.
The server's generated asset listing and compressed transport cache occupy a
generation-named directory below that same exclusively leased state; a sealed
client-map subtree is copied beside its writable `data` sibling and bound into
the manifest, while all other asset inputs remain copied into the immutable
runtime generation. The server receives that exact state-owned asset root.
After publication, services retain no repository-layout or mutable build-root
lease. The supervisor and guardian retain exact state, runtime-generation,
process-tree, and generation-specific port-reservation leases; shutdown uses
those identities without trusting recycled process or process-group numbers.
Services inherit only the process-tree identity needed for exact descendant
recovery. Foreground runs use an equivalent temporary sealed generation and
retain only its lease plus server state when applicable.
The common command runner still inherits active advisory-lock descriptors into
build and scenario subprocesses so an interrupted wrapper cannot strand an
unprotected mutation.

Lease order is maintenance (migration only), registry, profile, Git admin,
source, topology, scenario, state, build root, then cache. Runtime publication
releases profile/source/build preparation leases after sealing the generation.
Topology startup transfers only exact state, runtime-generation, process-tree,
and generation-specific port leases into the supervisor/guardian; foreground
processes retain only their runtime generation and server state when applicable.
Independent CMake roots briefly serialize first-use compiler-cache marker and
metadata publication, then release that cache lock before compilation.
Scenario create/reset use a per-scenario operation coordinate rather than one
global scenario lock. Foreground server launch takes state before build-root.
Operations use only the applicable ordered suffix and never acquire a broader
resource from inside a finer one.

Inventory records are stable-sorted and carry a kind, physical owner and
repository, exact path, no-follow allocated size, age and age basis,
disposition, stable reason codes, and applicable profile/scenario/topology/
migration/retention or merged-PR evidence. JSON retains exact integer byte
fields; text renders compact base-1024 IEC sizes. Size accounting uses
canonical paths and excludes registered nested worktree roots from mixed
container records, preventing overlapping roots from inflating global byte
totals. Hard-linked entries are counted once per retained path. Filesystem traversal or metadata ambiguity protects the
affected scope.

Current-checkout worktrees are owned only as direct children of
`workspace/worktrees/<checkout>/`. Current wrapper-self worktrees are owned
only when Git registers them directly under `workspace/worktrees/atrinik/`;
historical wrapper worktrees are recognized only as direct children of the
top-level `build/worktrees/` namespace. Common-Git-directory and canonical
repository identity, named/unlocked state, absence of in-progress Git
operations, and ordinary tracked/untracked cleanliness are mandatory. The
`worktree list --wrapper-self --json` acquires the wrapper common-Git-directory
lease and parses NUL-delimited porcelain into the same bounded row schema used
by manifest worktree inventories. It rejects incomplete, duplicate, case-alias,
noncanonical, non-UTF-8, and control-bearing records before emitting retained
evidence; the ordinary component-list path is unchanged. Saved
profile selectors of kind `worktree`, absolute `path`, or migration-only
`migrated-worktree`; retained scenario coordinates; live topology coordinates;
and every original/destination/composite migration path protect exact
worktrees. Ignored output is sized and disclosed but does not defeat
eligibility. GitHub's authenticated commit-associated-pulls API normally must
prove an exact merged head against the checkout's manifest branch, no open
association, and the requested grace age.

Only a historical wrapper worktree directly below `build/worktrees/` may use
the historical PR-base proof. Its expected coordinate remains
`atrinik/atrinik@main`, while the PR base must be `master`. Authenticated API
evidence supplies the exact `head.sha`, `base.sha`, and `merge_commit_sha`; the
local merge commit's first parent must equal the API base SHA and that merge
commit must be an ancestor of the frozen final-`master` boundary
`ee5ba2096c94bce0161629423d4962a966bc61d8`. Graph inspection ignores replace
refs and fails closed when `info/grafts` exists, so neither replacement nor
graft metadata can rewrite the ancestry proof. Missing, mismatched,
unavailable, or ambiguous evidence protects the target. Apply reruns this API
and local Git proof immediately before removal.

Active issue-delivery evidence is a wrapper-level ownership boundary in
addition to the helper's terminal lifecycle. When the canonical
`build/reviews` root exists, cleanup invokes the trusted bounded helper
inventory and projects every active ledger's review root, JSON sidecar,
canonical report, persistent lock, and current worktree into its reference
graph. A missing report or lock, unsupported helper result, malformed ledger,
or any other inventory uncertainty makes the complete cleanup plan fail closed;
the wrapper does not recreate or timestamp missing bytes, and the affected
review root reports `delivery_inventory_error` for diagnosis. Unmanaged build
discovery therefore cannot reclaim `build/reviews`, and a prunable Git
worktree registration remains protected by the ledger's exact path reference.
Repository migration uses the same barrier and refuses both preview and apply
while active ledgers exist, so workspace-layout changes cannot move or lose
their evidence. Recovery is authenticated and exact: only a separately
issued `explicit-recovery` authority may continue a preserved ledger or use a
provenance-preserving migration. If the canonical report or another required
member is gone, the delivery remains stopped; no reconstructed branch,
worktree, timestamp, issue state, Project state, or push authority can stand
in for missing evidence.

Worktree status is inspected with `--ignore-submodules=none`. A populated
submodule protects the worktree even when its visible files are clean because
per-worktree Git directories can retain private refs, reflogs, and objects. A
missing worktree whose administrative record retains such a `modules`
directory protects its repository-wide prune scope. Removal remains entirely
non-force and preserves local and remote branch refs and Git objects. Prunable
administrative records use the same PR and ownership proof and are pruned only
when no protected prunable sibling shares that Git prune operation.

Profile build ownership is a direct-child path plus an exact regular
`.atrinik-workspace-managed.json` purpose marker. Each use under the per-build
lock atomically refreshes `.atrinik-build.json` with the profile/key, purpose,
exact role-to-repository/branch/checkout/source paths and commits, and
`last_used_at`. Older marker-owned roots fall back to the maximum mtime from
the same no-follow size walk. Live topology `build_root` values, busy build
locks, registered Git worktrees, and exact absolute roots in strict schema-1
`workspace/build/retention.json` protect a build. A shared `managed_remove()`
helper repeats containment, symlink, marker, schema, and purpose validation
immediately before deletion.

Commit-keyed source generations have closed repository/branch/checkout/tree/
subpath metadata and authenticated closure digests. Generation schema 3 records
the Git object for each declared sibling file or directory input, the logical
source digest, and a framed digest of the complete source-plus-includes closure.
Reuse additionally enumerates recorded Git trees without replacement-object
indirection and proves generated paths, entry types, executable modes, symlink
targets, and blob object IDs through pinned, no-follow descriptor traversal.
The exporter completes any paths suppressed by `export-ignore` before that
proof. Its temporary archive descriptor remains pinned through completion and
extraction, whose entry creation and mode changes stay relative to pinned,
no-follow generation directories. Mutation-based CMake tests operate on
writable profile-local views rather than weakening the shared generation.
Schema-1 generations remain recognizable to preview-first cleanup but cannot be
reused as current build inputs. New staging trees are complete and sealed before
descriptor-relative flushing of every file and directory. A pinned whole-tree
identity, content, and mount-boundary inventory must still match immediately
before a no-replace rename exposes the canonical key, and the container is
flushed before success. A mismatch under descriptor-verified exact marker
ownership atomically moves the complete generation identity to a retained
recovery transaction only after recursively excluding nested mounts, then
rebuilds the canonical key through the ordinary staging and no-replace
publication path. Uncertain ownership fails closed without moving data. Once
path, marker, key, and closed metadata ownership are exact, cleanup classifies a
content-digest mismatch as removable corruption. Builds hold a per-key shared
lock while authenticating an existing generation; only an absent or
conclusively corrupt generation enters exclusive creation with a recheck.
Cleanup apply
revalidates ownership, closure content, identity, and age under its exclusive
side before bounded removal. First-use container publication is
checkout-serialized. Recovery and interrupted staging remain recognized
children of the marker-owned container, are protected while their generation
lock is busy, and become independently reclaimable through preview-first
`builds` cleanup after the normal grace period.

The npm and compiler caches have exact purpose markers and atomically refreshed
`.atrinik-cache.json` timestamps. The compiler cache metadata also fixes its
5 GiB bound. Both scopes are opt-in. One pre-marker npm cache at its fixed path
can be treated as a legacy known cache only after the workspace marker, fixed
containment, no-symlink shape, age, and inactive-build checks pass; apply
adopts the marker before calling the common removal helper. No other unmarked
path receives that exception. Unmarked profile roots, unknown
`workspace/build` children, and the mixed top-level `build/` tree remain
visible report-only `unmanaged-build` records. Cleanup never targets profiles,
scenarios, state, migration archives/evidence, branches, Git objects, or
arbitrary unmarked paths. Topology records and logs belong only to the separate
opt-in `topologies` scope, which is excluded from the default and `all`
expansion.

Topology cleanup inventories only direct marker-owned children of
`workspace/topologies/` and uses the runtime status validator as the authority
for control generation, liveness, process-tree/runtime/port leases, and legacy
identity. It reports a no-follow metadata identity and the complete set of
paths in the topology directory. Orderly records use `stopped_at`; legacy stale
records without it use the newest tree mtime. Only old `exited` or `stale`
records with unreachable controls and every applicable lease released are
eligible. Apply takes the exact topology coordinate lease and then the topology
operation lock, and repeats ownership, generation, lease, timestamp, and
tree-identity validation before descriptor-bounded removal. This makes a
concurrent `up`, `down`, `ps`, replacement, link, or file change fail closed.
The removal boundary is exactly the topology directory, including its transient
runtime snapshots. External persistent state, profiles, scenarios, source, and
build roots are not cleanup targets.

Worker dependency entries are direct key children of the marker-owned
`worker-dependencies` container; its reserved `.transactions` child owns
recoverable staging and backup artifacts. Each key covers exact `package.json`,
`package-lock.json`, and optional project `.npmrc` bytes; Node and npm versions;
Node runtime platform, architecture, and ABI identity; host OS and architecture;
the effective npm configuration; and a digest of the
complete lifecycle-script environment. Only digests, never configuration or
environment values, enter metadata. External file-backed npm configuration,
custom script shells, and external Node preload options fail closed rather than
remaining live during install;
project `.npmrc` uses an authenticated temporary copy. Each entry has its own
lock, ownership marker, installed-lockfile digest, canonical complete-tree
digest, required top-level dependency checks, and atomically refreshed
`last_used_at`. Invalid
ownership fails closed; corruption of an exactly owned entry is replaced only
after a clean staged `npm ci` succeeds. Because enabled dependency lifecycle
scripts can observe root files, the complete non-generated source digest always
enters the key, the source is staged, and source symlinks fail closed. Installed
relative links must resolve within `node_modules`; absolute, escaping, dangling,
or unsupported entries invalidate the installation.
The per-key staging path is stable within the workspace and its parent identity
is hashed. Copied modification times, filesystem flags, and extended metadata
are keyed; staging access times are normalized; and the
staged source snapshot is authenticated before installation. A project `.npmrc`
is a restrictive no-follow temporary copy that is removed before publication;
after source authentication, dependency-install and source-view transaction
roots restore full effective-owner access while removing group and other write access so
immutable source-generation modes cannot prevent `node_modules` staging; the
source root mode is reapplied before view publication;
the transaction marker is hidden during lifecycle execution and restored before
publication. Worker checks similarly receive temporary full owner root access
with group and other write access disabled
for profile-local generated outputs, with the published source mode restored in
their failure-safe control-repair path. Installed output containing the staging path is rejected as
non-relocatable.
A missing canonical entry recovers the newest structurally valid matching
backup under the per-key lock before falling back to a new `npm ci`.
Cleanup ages transaction artifacts from the newer of their no-follow tree mtime
and root ctime, then repeats marker, age, and canonical path checks
while holding the per-key lock through deletion.

## Classic monorepo migration

`migrate repositories` is a checked transaction for workspaces that still
contain the five former standalone classic repositories. After the destination
`./classic` checkout is initialized with exact `./atrinik init classic`,
`--dry-run` computes and reports the full plan, `--apply` executes that plan,
and `--audit` verifies the resulting
invariants; each mode supports `--json` for machine-readable output.
Additive `init --with classic` is deferred until after migration because its
default-cohort preflight refuses former classic repositories that still occupy
replacement checkout destinations.

Planning inventories repository identities and histories, branches, tracked
and untracked changes, remotes, common Git directories, attached worktrees,
locks, destination conflicts, saved profiles, topology liveness, and relevant
generated paths. Historical inputs may be at the original canonical paths or
at `legacy-server`, `legacy-client`, `legacy-editor`,
`legacy-libatrinik`, and `legacy-protocol`. Their matching destinations are
`classic/server`, `classic/client`, `classic/editor`,
`classic/libatrinik`, and `classic/protocol`.

Apply is preflighted as one recoverable operation: it preserves attributable
source history, recoverable original repositories, and linked-worktree
directories; repairs only the Git administrative relationships required by
the new monorepo layout; and rewrites proven classic profiles atomically to the
checkout-root/source-root schema. It refuses uncertain repository identity,
ambiguous or conflicting occupants, unsafe Git states, running affected
topologies, or selectors that cannot be proven. The operator resolves a
reported condition and reruns the complete dry run rather than moving paths by
hand. Interruption and rollback handling never deletes a user path.

Commit-map targets already integrated into classic history are reused as
bridge parents. A branch-only map target that disappeared with the retired
`history/*` namespace is not an error: apply imports the exact commit from the
verified local source checkout and records it as the bridge parent.

Repository migration does not move or reinterpret `content`, `content-1x`,
state directories, build trees, collected runtimes, scenario data, topology
records, or logs. Typed state ownership is a separate migration boundary.
Scenario metadata records its stack and exact checkout/component/source
providers. An old scenario without that immutable identity is kept as an inert
record and cannot inherit the current meaning of a reused profile name. Global
scenario inventory isolates resolution and validation failures per record and
emits only a stable inert-reason code; it never rewrites the scenario, profile,
state, worktree, or mutable data while listing. Shared workspace registries are
validated once and still fail the complete inventory closed. Exact scenario
operations validate the complete record and fail closed.

Content selector retirement has its own preview/apply/audit transaction. Its
certified anchors bind the merged consolidation commits on `main` and the final
immutable `1.x` release. Preflight inventories legacy profile selectors,
managed and external worktrees, builds, scenarios, topology records, locks,
and live processes. Apply holds the repository-layout lock, journals exact
original profile bytes, uses atomic replacements, and rolls back exact changes
on failure. Restore holds the same lock and is available only while journaled
replacement bytes and worktree identities remain unchanged. Historical
coordinates are preserved as inert facts, and neither migration nor cleanup
deletes the old checkout or records.

## Profile resolution and build flow

A profile records a stack and maps each logical component in that stack to its
primary checkout root, a managed physical-checkout worktree label, or an
absolute external checkout root. The built-in `default` profile chooses
replacement providers; the built-in `classic` profile chooses the five
`classic-*` providers from `atrinik/classic` plus shared `content@main`. Cloning a
built-in or saved profile with `profile create --from` retains that stack
identity. Resolution verifies that every selected root is a Git worktree whose
`origin` or `upstream` and checkout identity match the manifest. Primary
checkouts additionally require the manifest branch; feature-worktree and
explicit-path selectors may use review branches. Only after validation does
resolution append the logical component's declared source path.

A scope-owned saved profile uses the same schema and resolution path but is
immutable for the scope lifetime. Its exact bytes are hashed into the scope
record, and primitive profile mutation refuses the owner. This keeps the JSON
handoff's path/build/topology commands stable while preserving ordinary mutable
saved profiles for manual workflows.

Worktrees are always full physical repositories and are keyed by checkout, so
every classic worktree lives below `workspace/worktrees/classic/<label>` and
contains all five source directories. A `profile set` selector naming physical
checkout `classic`, logical component `classic-server`, or role `server`
updates all five in-stack components to the same root. Profile schema 3
requires identical selectors for every logical component sharing a physical
checkout and rejects attempts to combine two classic worktrees in one profile.
Separate module branches must first be combined into one monorepo branch and
worktree. Resolution then appends each logical component's own source without
treating a subdirectory as an independent Git worktree.

Legacy profile schemas are read by the dedicated content migration before the
current manifest component set is required. An internal
`migrated-worktree` selector is accepted only as recovery input. The migration
normalizes a worktree into the shared namespace only after proving repository
identity, common Git directory, commit/tree ancestry, destination, and
cleanliness; old `1.x` or arbitrary external paths remain inert.

The role graph is resolved before component source paths or commands. Each required role
has exactly one provider in the selected stack, and the transitive service
closure cannot contain both replacement and classic client, server, protocol,
`libatrinik`, or content providers. Shared read-only inputs may appear in both
graphs only when the manifest declares compatibility. Mutable and generated
inputs are isolated by profile, build key, topology, and state.

The profile schema, stack generation, exact repository/branch/checkout/source
and role-provider identities, and normalized absolute roots are hashed into the
profile build key. Topology and scenario records persist the same repository
and branch coordinates; records from before that identity existed remain inert
instead of being reinterpreted through a changed manifest. A fully initialized
classic workspace derives one common buildable role set from the selected
stack's providers and dependency graph, so `build all --profile classic`, the
fenced `build topology` paired-launch target, component builds, scenarios, and
classic launches share incremental output.
Resolution validates each selected physical checkout once before deriving its
logical role paths and coordinate records. A partial workspace uses only the
requested target's dependency closure; a preferred checkout that is present
but malformed fails validation rather than silently shrinking that closure.
This separates combinations across distinct physical checkouts while
preserving compiler output when the same worktrees advance, and makes pre-split
build trees inert rather than reinterpreting them under replacement identities.
The coordinator reconciles marker-owned source views in place rather than
writing dependency links or output into source checkouts. It retains unchanged
safe links and copies, replaces changed or retargeted entries, removes stale
entries, and rejects source symlinks that escape their selected source root.
Linked-tree structure and symlink targets participate in view identity; dirty
Git sources conservatively force configure so untracked or otherwise unmodeled
CMake inputs cannot remain hidden behind a warm graph.

The currently playable classic build flow is:

~~~text
selected content@main -> build_runtime.py --target classic -> isolated content/lib + content/maps
selected tracked resource allowlist -> isolated resource view
full Classic closure -> integrated source view -> one protocol/libatrinik graph
                                             +-> client targets -> CMake/Ninja
                                             +-> server targets -> CMake/Ninja
component-only client/server request -> standalone source view -> CMake/Ninja
selected Classic + content + resources ---> offline worldmaker -> region-map cache
clean selected sound + local-playtest mode -> sound-owned builder/verifier
                                             -> nonpublishing compatibility tree
                                             -> client source view + topology
immutable sound release + released mode -> bounded download/safe extraction
                                          -> wrapper verification/cache
                                          -> client source view + topology
selected Worker -> keyed npm ci cache -> isolated reconciled view -> npm run check
~~~

The integrated graph is selected only when client, server, protocol, and
libatrinik resolve to sibling directories in one physical Classic checkout.
Its binaries remain below a distinct `build/integrated` tree, and per-role
marker records select those artifacts for later runtime staging. A successful
standalone component build updates only that role's marker. This prevents an
older graph from being selected merely because its output directory exists,
while keeping partial Classic checkouts and component-specific FetchContent
validation supported.

The replacement MIT `server`, `client`, `editor`, `protocol`, `renderer`,
`content-toolkit`, and `website` repositories have validated standalone M1
build, package, provenance, and dependency contracts. Their manifest entries
and default role graph are valid, but wrapper build/runtime adapters and the
integrated service closure have not landed, so game build/runtime commands
still reject them clearly. They are never routed through the classic C/CMake
implementation merely to make `default` appear runnable.

The server source view uses a copied `install_data` directory because its CTest
preparation uses CMake directory-copy semantics. Other authored inputs remain
links to their selected worktrees. The Worker view is copied because Node's
module resolver follows configuration-file links and would otherwise search the
Worker checkout instead of the isolated dependency directory. The coordinator
fingerprints all non-generated source entries, so an unchanged profile view is
reused without another source copy. Any clean or dirty source edit invalidates
both the view and dependency key because dependency lifecycle scripts remain
enabled; package or project npm configuration edits do the same. The profile
receives a real, revalidated copy of cached `node_modules`, never a link or
shared linked installation, so its checks cannot mutate the shared installation.
View reuse excludes only Vite's profile-local `.vite` and `.vite-temp` outputs
from the immutable dependency digest.
Collected
content and resource dependency metadata identify the selected path and commit.
The resources repository's `runtime-paths.txt` is the distribution boundary:
only tracked regular files below those paths enter the runtime view. This keeps
repository metadata, local untracked files, and symlinks out of the asset
protocol.

Sound composition has three explicit profile states. `source` preserves the
historical raw-checkout link. `local-playtest` is accepted only on a saved
Classic-derived profile and never changes the built-in profile or a replacement
stack. It invokes the public builder and full-decoder verifier in the clean,
profile-selected sound checkout. The builder alone owns media transformation
policy and atomically installs the generated tree below ignored sound `build/`
state. Its cache key binds the clean commit/tree plus builder, source-manifest,
toolchain, and schema hashes; a changed or racing input cannot replace an
existing key.

Before exposure, the wrapper independently checks canonical schema-1 JSON,
`playtest_only: true`, `publishable: false`, source/toolchain/schema/marker and
blocker-report hashes, exact safe/unique logical paths, regular-file closure,
all per-payload hashes and codec signatures, the fixed 339-path and
source-manifest-derived mapping counts, and the producer's complete
logical-tree digest. Raw MIDI or tracker
bytes cannot pass even at legacy `.mid`, `.mod`, `.s3m`, or `.xm` paths. Build
and topology metadata carry this evidence, and the same verified directory is
linked into both the client source view and supervised client working tree.
There is no archive, upload, installer, container-layer, release, or raw-source
fallback path for this mode.

`released` is likewise limited to a saved Classic-derived profile but is
independent of the selected sound checkout's working tree. Profile schema 5
binds repository, tag, product/version, source commit/tree, exact versioned
GitHub asset URL, outer archive checksum, manifest/source-manifest/schema/
toolchain hashes, and logical-tree digest. These values participate directly in
the profile build key. The coordinate-keyed profile build owns the bounded
download and extracted cache, so ordinary build retention and preview-first
cleanup cover both without introducing another mutable global cache.

Extraction accepts regular files beneath one exact product/version prefix and
rejects traversal, absolute, duplicate, case-colliding, linked, special,
oversized, multi-prefix, source, and playtest archives. Independent verification
then requires the canonical publishable manifest and marker, internal checksum
closure, packaged schema, hashed notice set, 339 safe unique legacy paths, 189
byte-preserved Vorbis payloads, 150 Opus payloads, content-based codec
signatures, and the complete tree digest. The same verified root enters the
Classic client source view and supervised client topology. Build and topology
records persist the coordinates and verifier evidence; old or mismatched
records remain inert and no released-mode failure can select either other mode.

Each CMake binary tree stores an atomic configure fingerprint covering the
source-view identity, Ninja generator, CMake and compiler identities, toolchain
and cache arguments, `BUILD_TESTING`, and relevant compiler/platform
environment. The wrapper skips only its explicit configure command when both
that fingerprint and the reconciled view are unchanged and the CMake cache and
Ninja graph still identify the expected source/generator; `cmake --build`
remains able to invoke CMake/Ninja dependency regeneration. Compiler,
toolchain-file, and initialization-environment changes reinitialize only the
marker-owned CMake binary tree. A forced configure is available through
`--force-reconfigure` without resetting an otherwise matching tree.

When `ccache` is discoverable, the wrapper sets supported C and C++ CMake
compiler launchers and a marker-owned shared cache with a fixed 5 GiB maximum.
The per-build cache base and compiler prefix-map arguments normalize equivalent
profile roots to stable `/atrinik/source` and `/atrinik/build` diagnostics
without sharing mutable CMake binary trees. Prefix-map flags are added only
after the selected environment compiler proves support; opaque toolchain
compilers retain their own flag syntax and directory-sensitive cache keys.
Compiler, toolchain, test-mode, or relevant environment changes invalidate
configure state; source dependency changes continue through Ninja.
`--no-ccache` explicitly opts out and clears any cached launcher setting.

After a Classic server build, the coordinator runs the built server's offline
worldmaker in a temporary runtime assembled from the selected server,
collected content, and staged resources. Content and resources are themselves
marker-owned caches within the profile build. Their schema-versioned metadata
binds the exact provider, repository, branch, checkout, source, resolved paths,
and clean commit. Reuse also validates the content manifest/compatibility files,
`lib` and `maps` directories, or the resource allowlist's exact regular-file
set. Dirty inputs always regenerate without cache metadata. Each generator
rechecks cleanliness and `HEAD` before atomic installation, preserving the
previous cache if a clean input changes during generation. The generator writes into a sibling
temporary directory. The coordinator accepts it only when every output is a
nonempty regular `.png` or UTF-8 `.def`, the basename sets form complete pairs,
and the expected `incuna_-1` pair exists. It then installs the marker-owned
cache atomically, preserving the previous valid cache on failure. Cache
metadata records provider, repository, branch, checkout, source, path, and
commit coordinates for the server dependency closure consumed by the
worldmaker. Roles outside that target closure do not invalidate that cache. It
is reusable only for clean input checkouts with an exact metadata
match; dirty inputs deliberately regenerate.

## Portable Linux producer

Portable Linux configure and build use the producer's fixed LLVM and system
`PATH`, absolute CMake/Ninja/pkg-config paths, and sanitized discovery and startup
environment. Schema 2 compiler evidence requires every selected LLVM utility,
including the archiver and ranlib, with canonical paths, versions and hashes.
Consumers reject incomplete evidence and rehash the selected tools before
configure, build and publication against the externally pinned producer metadata.

## Portable Windows profile packages

`package windows` is a private review handoff, not a release publisher. It
resolves and leases one exact Classic client/server dependency closure,
materializes clean primary generations, and reuses the normal wrapper build to
collect Classic-target content, resources, sound, and generated region maps.
It then copies only those selected inputs into private temporary staging and
runs the existing Classic client and server portable-package builders. The
installed `windows-cross` toolchain is preferred; otherwise the command reads
the digest-pinned image identity from the devcontainer composition and invokes
that image through Docker. The Docker fallback keeps the private staging
root and package export on bind mounts while attaching exact namespaced volumes
for the client/server build trees, ccache, and dependency downloads. The
wrapper pre-creates and validates each nested target and initializes fresh
volume ownership before the non-root package scripts run. The two paths use
the same `0.0.0` non-release version, so this command cannot mint a release version
or asset. Explicit, path-bounded package-script inputs preserve the profile's
staged sound, content, and resources instead of resolving component release
locks. Before publication, tree digests prove the packaged maps, content
library, and resources still match those staged profile inputs.

The selected persistent state is admitted through the ordinary path and
canonical-path leases plus a nonblocking directory lock. A live topology,
uncertain owner, incompatible implementation marker, link, special entry, or
missing server certificate fails closed. The
descriptor-pinned copy completes before releasing the state, so later server
activity cannot alter the snapshot. State is acquired before the profile-build
reader, preserving the global lease order.

Generated client/server ZIPs are parsed without general-purpose extraction.
Entry counts and expanded bytes are bounded; absolute, traversal, encrypted,
duplicate-case, linked, special, and missing/duplicate executable layouts are
rejected. Only the executable's runtime subtree is extracted, so unrelated
CPack build metadata is ignored. Assembly emits only `client/`, `server/`, copied
`server/data/`, a coordinate manifest, instructions, and a loopback launcher
whose client argument pins the copied server fingerprint. Final archive input
must be a regular single-link tree. ZIP metadata is normalized, output is
streamed to a same-directory temporary file, mode 0600, and published with a
no-replace rename. The returned SHA-256 covers the completed archive.

Because the state contains player credentials and the QUIC private identity,
the resulting archive is always classified as sensitive. It is intentionally
outside release, CI artifact, cleanup, and public-upload contracts; operators
choose its destination and remove it explicitly after the review.

## Runtime and state

For the currently runnable classic profile, server launch preparation assembles
a disposable working directory with links to the selected build, plugins,
collected Classic-target `content@main`, resources, configuration, tools, and
one explicit state policy. Tools are MIT by default with a GPL-2.0-or-later
`map-checker-qt/` exception and are not part of the replacement/default role
graph. `temporary` allocates a fresh topology-
generation-owned state, `named` selects an existing registered persistent
state, and `default` explicitly identifies the legacy managed persistent
default. Scenario state remains registered and scenario-owned rather than
becoming a fourth generic topology policy. Omitting a selector retains the
legacy `default` behavior for human compatibility; automation can select
`temporary` without creating a registry entry.

Temporary initialization copies the exact selected server generation's
validated `install_data` into a unique sibling below the marker-owned topology,
writes topology/generation, stack/provider, server-coordinate, creation-time,
its canonical path, validates the complete state shape, and uses
an atomic no-replace rename to publish it. Named/default first use follows the
same stage/validate/no-replace rule. Existing paths are never overlaid, state
inside a server source worktree is rejected, existing symlinked paths fail
closed, and an implementation marker rejects a known incompatible server
format. First supervised use atomically binds an unmarked historical directory
to the selected implementation under the exact state lock, so a later provider
cannot silently reuse an untyped directory. Replacement runtime preparation
remains unavailable until its native component contracts land.

The server's configured `assetspath` is a disposable transport-neutral runtime
view. Its real `data` directory receives generated core data, while its
`client-maps` directory copies the validated generated cache. Neither belongs to
the named persistent state. A supervised topology copies the cache into its
owned runtime before launch, so a later build cannot change the server's
immutable startup asset snapshot. QUIC serves the snapshot by default;
`http_url` separately advertises an optional operator-managed HTTP(S) origin.
The cache follows marker-owned profile-build cleanup; topology copies follow
topology retention and are replaced on the next launch of that topology name.

The coordinator takes an advisory exclusive lock next to the state directory
before build/runtime preparation and holds it for the lifetime of a launched
server. Profile builds have their own blocking lock, and server launch views are
keyed by the canonical state path so equivalent path spellings cannot obtain
distinct leases. Each state uses the adjacent `<state>.lock`, so replacing a
dynamically created child directory cannot fork the path coordinate. Processes started outside the coordinator do not
participate in the state lock, so operators must not point those processes at
the same state concurrently. Startup also opens the selected state directory
without following links, verifies its recorded canonical path, and hands
that descriptor and its canonical-path lease to the supervisor and guardian.
The server consumes the pinned directory, including pre-option configuration
reads and disposable runtime output, through its inherited descriptor even if
an external path component is replaced after admission. Rollback removes that
output relative to the same pinned descriptor and never follows the replaced
lexical path. Before creating a topology-owned mutable output, startup durably
records its generation and state identity; after creation it adds the output
path. A restart either adopts that evidence from a published status record or
completes the exact tombstone transaction before creating another generation,
so a hard interruption cannot silently orphan the output.

The current topology record and human/JSON status surfaces retain the state
policy, owner, exact canonical path, implementation, and lifecycle. A same-state
conflict names the owning topology and generation when that identity is
observable. Different named states and generation-owned temporary states use
different exact locks and can overlap.

Profiles are stack-aware source-topology definitions for supervised runtime as
well as builds. `up` resolves the requested services' combined transitive
provider closure once and builds only those service targets; unrelated complete
profile roles do not enter the build key. It records the exact paths, commits,
and target-specific build root, prepares the same
isolated views used by foreground launches, and hands the state-lock file
descriptor through a short forking bootstrap to a detached native supervisor
and its server child. The lock remains held for the server lifetime without a
long-lived invoking CLI process.

The supervisor owns child lifetimes and size-bounded rotating logs. Each
current status record binds the namespace-local supervisor and service
PID/start-tick coordinates to one random topology generation and mode-0600
filesystem Unix control endpoint. `ps` probes that name/generation endpoint,
so another supported sandbox sharing the workspace can distinguish `live`,
`exited`, `stale`, and fail-closed `unreachable` processes without resolving
their PID namespace. The endpoint uses a short generation-derived name in the
shared workspace, avoiding topology-name and ordinary managed-worktree path
growth. The independently observable process-tree lease
is bound to the status generation and exact file identity. Missing, replaced,
or malformed current leases fail closed instead of allowing topology-name
reuse while holders of an unlinked lease remain alive.

`down` requests shutdown only through an exact matching current-generation
endpoint; it never signals a namespace-local, recycled, or unrelated PID.
Legacy records retain the PID/start-tick fallback. A same-namespace guardian
holds the process-tree generation until every inherited descendant is gone. If
the supervisor dies, pipe closure makes the guardian terminate exact lease
holders and retain the generation until their absence is proven.
Runtime-generation and state leases remain held by the supervisor and guardian
rather than service-inherited, so a descendant that closes its process-tree
identity cannot retain those resources. The guardian releases them only after exact
process-tree recovery completes. Another namespace waits or fails closed with
the owning topology and recovery action. Normal shutdown asks the supervisor to
gracefully stop children before releasing state. After a confirmed clean
`down`, the caller reacquires and revalidates the exact temporary-state identity
after every process/state lease is released, records a removal-pending
lifecycle, then removes only a disposable state and finalizes it as removed.
An interrupted removal is safe to retry without requiring another live
generation. Clean proof includes expected service exit status, absence of forced
termination, and exact lease release; the durable proof permits a later
`down` invocation to finish an interrupted removal transaction.
`down --retain-state` instead records a retained lifecycle. `state
promote` requires that stopped retained identity, serializes
topology/state/registry mutation, pins and revalidates the retained directory,
publishes descriptor-relative provenance plus a promotion-pending record, and
atomically adds the exact path under a previously unused persistent name before
finalizing it as promoted. A raced path replacement rolls registry publication
back before returning an error. Creation metadata remains immutable and status owns
the mutable lifecycle, so interruption after either durable promotion write is
recoverable by retry. Independent immutable promotion provenance binds the
registered name and path to the source topology generation, including while the
origin status is temporarily unavailable or promotion is pending. Its
persistent policy therefore never collapses to generic external ownership. It
never overwrites a name or directory. A crash,
unreachable control endpoint, failed post-spawn startup, malformed identity,
linked path, uncertain lock, or incomplete promotion remains on disk for
diagnosis. Foreground and scenario state keep their separate lifecycles. For a
paired topology it starts the server
first, waits for its fingerprint and final ready signal, and then pins the
client to that authenticated loopback endpoint. Omitted ports and explicit port
zero use automatic allocation. A short workspace allocator transaction probes a
candidate and publishes its unique immutable generation lease, then releases the
allocator before state, build, runtime-copy, supervisor-launch, or readiness
work. Explicit nonzero ports bypass the allocator and contend only on their own
short per-port transaction. Each mode-0600 generation record binds port,
topology, generation, path, verified directory path, and lease identity;
descriptor-relative no-follow opens, single-link validation, and a final
supervisor identity check reject symlink, hard-link, record-replacement, and
generation substitution. The supervisor revalidates kernel availability before
server launch and reports an external bind winner as a bounded startup failure.
The short per-port transaction descriptor is released before preparation. An
immutable generation-specific descriptor is retained by the supervisor and
guardian, never the service, until orderly shutdown or exact process-tree
recovery. Shared status probes of released generations neither conflict with
one another nor resemble an owner. Same-port contenders fail with the exact
owning topology/generation and a truthful retry action;
status reports the reservation identity and retained/released disposition.
Immutable generation records are never overwritten or reclaimed from PID
observations. Lock order is repository layout, topology operation/process-tree
identity, automatic allocator when applicable, per-port transaction,
generation lease, state, then build root; independent exact ports therefore
overlap through readiness. Each runtime name owns an isolated persistent client
configuration base.
A supervised client also receives a bounded, process-only launch label naming
its topology and profile; a foreground client receives its profile and direct
run mode. The client uses this label only for its native window title. It is
not part of persisted settings, package or protocol identity, or network
metadata, and unmanaged launches receive no label.
Classic Linux server generations copy and digest the complete binary directory,
including any `atrinik-server-capabilities.json`. Its exact schema is
`{"schema_version":1,"datapath_fd":true,"server_sha256":"<lowercase SHA-256>"}`.
Only an artifact bound to the copied executable selects the inherited-state
command pair `--datapath_fd=N --datapath=./data`. Artifact and binary reads are
bounded/streamed, descriptor-relative, no-follow, owner/mode checked and rechecked
for identity changes under the retained immutable-generation lease. Unknown
fields, duplicate keys, wrong types, links or digest mismatches fail closed;
absence alone retains the legacy command.

The Classic `install_data` creators for named/default and temporary state restore
mode 0700 on their newly owned staging root through a pinned descriptor, checking
its inode, type, owner and visible path before and after the mode change. Source
freshness retains the original template mode; copied-state digests account for
the deliberate private root mode while preserving all child modes and content.
Existing state directories are never chmod'ed by creation or launch.

The supervised and foreground producers validate this contract and repeat it at
spawn. The inherited descriptor must name an owned mode-0700 directory with its
exclusive flock still attached to the same open-file description. The literal
`data` symlink must target exactly `/proc/self/fd/N`; the visible state path and
open descriptor must still identify the same directory. Validation opens no new
state borrower and never acquires or unlocks a state lease. The server duplicates
the inherited description and closes only its own duplicate. Syntax validation
of retained topology commands accepts only this exact additional pair; it grants
no capability. Offline provisioning remains on the ordinary no-follow path
contract. Replacement providers gain no adapter from this Classic contract.

Each successful startup atomically renames a new sealed directory into
`generations/<generation>` and publishes status only afterward. Failure removes
only its exact staging directory and leaves every previously complete stopped
generation and status intact. Distinct topology names and generations remain
independent while a target-specific build root is rebuilt or selected worktrees
advance. Generation directories stay with the marker-owned topology record so
the preview-first topology reclamation contract in #397 can remove only an
inactive, released, fully validated record; malformed, linked, unreachable, or
retained generations fail closed.
The optional canonical `server_listener` field binds each new Classic server
plan/spec/status to `loopback` or `all-ipv4`. Loopback emits the historical
seven-element server argv; all-ipv4 appends exactly
`--network_stack=ipv4=0.0.0.0`. Listener-aware records require exact agreement
between the immutable spec, status, runtime generation and launch grammar.
Legacy absence remains readable without rewriting historical bytes. Advertised
client endpoints remain loopback, and port leases remain namespace-wide.
Development restart carries the listener into the replacement generation; a
pre-handoff launch failure restores the persisted stopped spec/status and
process-tree generation while the preparation descriptor is still held.
After supervisor handoff, failure preserves the new generation for diagnosis.

Topology cleanup exposes the same lifecycle classification in its JSON item
and accepts exact topology names only when `--scope topologies` is selected.
Preview and apply use the topology lease, revalidate the classification and
directory path and metadata, and preserve active, retained, malformed, linked, or
uncertain history. This is the recovery path for one abandoned agent run;
parallel agents must use distinct topology/profile/state/port identities and
must inspect or reclaim by exact topology name rather than broadening cleanup.
Generation-owned state has its own `temporary-states` cleanup scope. Dry-run
inventory reports exact topology/generation ownership and only classifies an
old disposable state as eligible after proving its markers, metadata, path
identity, registry absence, stopped matching topology generation, and released
process-tree, runtime-bundle, port-reservation, and exact state leases.
Apply repeats those checks while holding the topology operation and state
locks. The topology root, `temporary-states` container, state, and lease are
opened as one no-follow descriptor chain; apply retains that chain
through descriptor-relative rename and deletion. Registry exclusion compares
the canonical directory path. Owned deletion
first moves each verified entry to a private
no-replace tombstone and rechecks its canonical path and transaction metadata before unlinking. Live, unreachable,
busy, linked, malformed, registered, retained,
promoted, or uncertain state is protected; missing or replaced lease evidence
fails closed and cleanup never performs an implicit `down`.
Persistent-state runtime outputs have a separate durable pending/complete
cleanup record. It binds every output path to its creation record before
deletion, renames the exact path to a deterministic tombstone before removing
its contents, and lets a retry distinguish a completed removal from unresolved
ownership evidence. A missing or arbitrarily renamed output remains pending;
the wrapper never reacquires deletion ownership from a mutable pathname.
Topology-record cleanup also protects a generation-derived removal tombstone.
A topology may select one service, and distinct runtime names permit concurrent
combinations as long as their server ports and mutable state directories do not
conflict. When replacement runtime support lands, a concurrent `classic` and
`default` comparison must use separate profiles, topology names, server states,
ports, client configuration roots, and generated views. The stack boundary is
never relaxed for a comparison.

Test scenarios are owned directories below `workspace/scenarios/`, each with a
strict metadata record, ownership marker, mode-0600 password file, and dedicated
registered server state. Creation resolves and builds the scenario profile,
initializes state from the selected server's `install_data`, and invokes that
server in offline provisioning mode. The server uses its normal validation,
Argon2id password, atomic account-save, and exclusive player-reservation paths;
the empty player record causes first login to follow normal character creation.
No scenario secret is stored in metadata. A supervised topology selecting the
scenario-owned state opens the validated password file without following
links, passes its descriptor only to the supervisor, and records only
non-secret scenario identity in the topology spec. Once the matching server is
ready, the supervisor reads and closes the descriptor and constructs the full
local client login argument. The client and server never inherit the password
descriptor. Missing, malformed, renamed, or ownership-mismatched scenario
metadata and credentials fail closed; non-scenario launches retain host-only
connection behavior.
The metadata records physical checkout, logical source, path, commit, and dirty
status for the selected server, content, resources, protocol, and library
inputs so an audit does not imply that a scenario provisioned from local edits
came from a clean commit.

Creation and reset serialize on a scenario-operation lock. State registry
writes also serialize independently, preventing concurrent state additions
from losing entries. Reset validates that the scenario marker, metadata,
credentials, registered path, and server-state shape still match, then takes
the same nonblocking state lock used by server launches. It provisions a fresh
staging state before atomically replacing only the scenario-owned state, so a
running topology, external state, symlink, malformed directory, or failed
provision cannot be overwritten.

Verification handoffs are wrapper-native operating procedures. They identify
the exact profile, topology, and state selected for a change; use `build
--test` for automated validation; use `topology show`, `up`, `ps`, and `logs`
for runtime inspection; describe the feature-specific actions and expected
results; and finish with `down`. When a ready player is useful, the handoff
uses automatic scenario login without copying its password. The disposable
password may be visible in local client argv/output or Codex execution logs,
but never belongs in commits, GitHub, public logs, or durable handoffs. This
keeps manual review on the same resolved source topology, isolated client
configuration, supervised processes, logs, and state locks as automated
workspace validation.

The two-terminal foreground launch path uses the same named state and explicit
UDP port for both commands. Its client reads only the certificate block from
the state's persistent QUIC identity and hashes the DER certificate to produce
the pinned loopback endpoint. The identity must already have been generated by
the matching server. Foreground and supervised local launches disable client
metaserver/STUN discovery and server STUN/automatic port mapping; caller
arguments are appended so an intentional executable-level override remains
possible.

## Trust and command execution

Selected checkout worktrees and component source roots are executable source:
CMake, Python collection, sound-tree generation, npm, and runtime commands
execute code from the
selected profile. Review a pull request before selecting its worktree.
Profiles do not provide a security sandbox.

MCP information access has a separate versioned contract under
`mcp/contract/v1`; no production server is enabled by that contract alone.
Local context/search adapters receive an explicit configured root and resolve only
manifest or wrapper-registry identities. MCP Roots, implicit CWD, caller paths,
tool annotations, prompts, and confirmation UI are not authorization. Every
result is revision/worktree/dirty/authorization-qualified, schema-validated,
deterministically paginated, and hard-capped. Reads use descriptor-relative
no-follow regular-file inspection, and initial caches are bounded memory whose
keys include every effective parameter and identity. Source, guidance, authored
content, issues, comments, logs, and tool metadata remain untrusted data.

The context stdio adapter uses the pure inspection API in `mcp_context`,
without constructing the lease-producing operational workspace. Source search
uses selected immutable snapshots, fixed read-only Git/`rg` operations and
descriptor-bound files; resources retain source fences and bounded transport
frames. Runtime publication observation is a separate approval-configured
server. It reports recorded source/build/service facts, not live process health;
it cannot control services or read logs. See [context](MCP_CONTEXT.md),
[search](MCP_SEARCH.md), [runtime](MCP_RUNTIME.md), and [pilot](MCP_PILOT.md).

The contract admits read-only compare, inspect, list, read, search, and validate
operations. It excludes arbitrary paths, credentials, mutable state, ignored or
generated state, command execution, Git/workspace/runtime/GitHub mutation,
source upload, and persistent cross-worktree indexes. It checks distinct tool
catalog, schema, instruction, routine-result, and hard output ceilings while
continuing to enforce the separate guidance-inventory budget. Direct CLI, `rg`,
Git, `gh`, and browser paths are the offline fallback and source of truth.

Shell completion is a separate read-only path ahead of `Workspace`
construction and normal command dispatch. One bounded line-oriented protocol
walks the same `argparse` metadata as execution and supplies all three generated
shell adapters. It loads `components.json` directly and uses shallow,
no-follow reads of existing profile, worktree-label, state, scenario, and
topology names under the path selected by `ATRINIK_WORKSPACE_DIR`. Directory
scans and metadata sizes are capped; malformed, stale, unreadable, symlinked,
or unsafe/control-character records fail quietly without removing static
parser candidates. Filesystem arguments are delegated to native shell path
completion, and the protocol never reads scenario passwords or external state.

The completion path does not create the workspace or its ownership marker,
directories, locks, profiles, or registries. It does not inspect Git, call a
subprocess, use the network, validate repositories, probe topology liveness,
or enter initialization, synchronization, build, migration, cleanup, runtime,
or credential dispatch. Each keypress starts a fresh bounded query, so local
additions and removals are visible without a persistent cache. Generated
adapters pass the invocation and words as argument arrays and never evaluate a
candidate as shell code; wrapper completion stops at `--` and the `run`
remainder boundary.

Subprocesses use argument arrays rather than a shell. User-provided executable
arguments are not evaluated as shell syntax, and recognized join-password
forms are redacted from diagnostics. Git operations refuse dirty primary
checkouts and dirty managed worktrees where an automatic update or removal
could lose work. Repository migration may repair only the Git administrative
`.git` pointer of a dirty linked worktree after moving its clean primary/common
Git directory; it leaves that linked worktree's path, index, tracked files, and
untracked files untouched.

## Release model

Pull-request titles and squash commits use Conventional Commits syntax without
an automatic breaking marker. A reviewer may request `!` (or an equivalent
breaking-change footer) when the change intentionally starts the next major
release. Pushes to `main` run semantic-release with a branch-aware
conventional-commits policy: every accepted release-driving commit advances the
next minor line, while a breaking change still takes the explicitly requested
major transition. Thus a patch-like commit after `vX.Y.0` produces `vX.(Y+1).0`,
never `vX.Y.1`.

The same release workflow also runs for numeric `X.Y.x` maintenance branches.
Create each maintenance branch from its existing `vX.Y.0` tag; semantic-release
then keeps it in that patch range, publishing `vX.Y.1`, `vX.Y.2`, and later
pointfixes without recreating the baseline tag. Feature or breaking rules that
would leave the branch range fail closed rather than silently publishing an
out-of-range version. Its distribution channel and tag uniqueness checks reject
conflicting versions. Every maintenance fix is forward-ported to `main`
through an explicit pull request; merge the maintenance line directly only
when its ancestry is clear, and use an equivalent main-targeted change when it
is not. Do not merge `main` into a maintenance line.

The mainline catch-all minor rule and maintenance catch-all patch rule ensure
every accepted squash commit produces a release on the correct line. The
already-published `v8.0.1` from `898f547` after `v8.0.0` at `d96127b` remains
historical evidence of the old policy; this change does not rewrite that tag,
release, or commit. Any recovery decision for it requires a separately reviewed
operation. Releases attach the exact component manifest and its SHA-256 checksum;
component artifacts remain owned by their respective repositories. The workflow
has a no-input manual dispatch trigger for recovering a missed or interrupted
Actions run; semantic-release remains responsible for selecting the unreleased
commit range and next version. Release ownership follows physical repositories:
the five classic logical components share the `atrinik/classic` repository's
commit and release history rather than publishing as independent checkouts.

## Unbound resource recovery and build planning

`recover-unbound-resources-cas` derives an exact successor for selected planned,
null-current build/state/topology slots. Terminal `recovered` slots keep their
immutable identity and null current value, plus bounded canonical predecessor
bytes, the exact generation/digest/path, selection, retained public output, and
helper-derived observations/reservations. Generic CAS cannot introduce or alter
that disposition. Later batches preserve earlier proofs; predecessor nesting is
limited to four levels and every retained payload remains bounded to 512 KiB.

An optional tagged `resource_context` selects one already-bound wrapper worktree
by slot. Its resource wrapper is that exact worktree and its only supported
resource workspace is the canonical managed `W/workspace`; the immutable
primitive request still proves the distinct storage workspace. Accepted primary
code consumes the freshly pinned worktree manifest without executing candidate
worktree code. Recovery durably retains the derived canonical paths and selector;
retries and ordinary reconnect reprove both contexts. Untagged historical proofs
retain their original interpretation and bytes. Names are projected in the
resource namespace while path and dependency reservations remain protected.

The helper prepares all bound targets and resource dependencies before acquiring
one deduplicated ordered lease union. It also nonblockingly holds the legacy
profile-build, source-generation, state registry/state path, and applicable
topology operation locks. Transient directory descriptors protect publication;
historical inode/device identities are not persisted. Observations and actor
proof repeat immediately before the tagged CAS. Installed retries require the
original generation/digest/path, exact predecessor and request, and fresh proofs.
Ordinary reconnect still refuses unselected unbound resources and freshly checks
all recovered residuals, without declaring them reusable. Independent sibling
state registrations do not change the retained registration proof.

Recovery recognizes registered state even when its data directory does not yet
exist. A bounded retained combined build log may corroborate its final public
path line; the wrapper independently validates managed build metadata, profile
resolution, provider/source coordinates, and immutable source generations. The
observation does not claim compilation succeeded. Existing topology directories,
implicit-default state aliases, ambiguous ownership, active locks, and unsafe
paths refuse recovery. Original/residual reservations protect cleanup and
cross-ledger or same-ledger resource ownership, including containing paths.
Release refuses these terminal reservations rather than making them inert.

Build planning and materialization share the same clean-primary generation
identity calculation; content and dirty/worktree selectors retain live paths.
The public plan hashes the complete effective manifest/profile, role closure,
options, source bytes and includes, Git/configuration/attribute identities, and
predicted execution paths. Execution re-observes them under source/profile
admission before any generation/build publication. Planning requires an already
managed workspace and skips profile-resolution initialization/backfill. It uses
filter-free Git status with exact LFS pointer/payload verification; unsupported
custom clean filters refuse instead of executing external filter commands.

Existing state data is recoverable only with its exact prior named registration;
UID and directory layout alone establish no logical ownership. Source-generation
quarantine and republication recheck retained reservations under the generation
mutation lock. Healthy immutable generation reads remain available.


Retained corrected Classic deliveries use an additive, append-only dependency
producer envelope. The public helper derives accepted portable inputs from
trusted wrapper-base bytes, separately proves complete server build plans, and
retains historical correction/source/build records. Runtime production requires
the namespace-bound completed plan digest; its existing build-key variant is
`retained-runtime:PLAN_SHA256`. All build entry points reject historical roots,
and a selected pending ledger transaction blocks the producer. This input proof
does not attest a Docker executor or confer cleanup authority. See the
[recovery protocol](SKILL_PROVIDER.md#atrinik-issue-delivery).


Retained correction dependency advancement can bind one immutable
`atrinik/content@main` input at declaration, the first plan, or a new `content-plan`/`content-built`
successor after an already completed build. Live merged-PR provenance and clean
read-only content source observations are required; historical
content/build/runtime/state evidence and undeclared dependency inputs remain
unchanged. See the [retained resource correction protocol](SKILL_PROVIDER.md#atrinik-issue-delivery).

## Public retained-runtime handoff

The [runtime handoff](RUNTIME_HANDOFF.md) is a bounded projection of authenticated
retained producer evidence, not a second ledger. The immutable public envelope
contains only issue/attempt/actor/CAS identity, source and artifact digests,
profile/topology/state coordinates, plan digest/options, a bounded lifetime,
public Ed25519 key and generated wrapper argv. The trusted publisher output also
pins the socket and public namespace directory incarnations; signed responses
bind that endpoint to prevent forwarding through a replacement proxy. Consumers
require an independently
selected fingerprint from trusted coordinator stdout and verify fresh signed
nonce challenges; neither a self-declared public key nor the peer UID grants
authority. A publisher-owned Unix socket in the existing shared
build namespace performs live verification without passing private descriptors.

The publisher proves complete retained resources before publication. A consumer
then holds an operation-scoped private ledger guard through startup while its
normal resource locks protect source and runtime mutation. Rechecks under that
guard use only inventory, actor, issue and exact CAS proof, avoiding reverse
acquisition of executor-held resource locks. Consumers independently recompute
public source/build/artifact evidence and recheck immediately before spawn.
Publisher loss, revocation, expiry, changed sources or coordinates, unsafe paths
and pending/ambiguous authority fail closed. Private review mounts, listener
policy, historical build roots and mutable-state ownership remain unchanged.
