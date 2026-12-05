# Architecture and repository ownership

The product serves agents that need to read, analyze, edit, and audit Office
files. CLI, MCP, HTTP, and client integrations share operation identities, object
addresses, result schemas, errors, and evidence semantics.

These are ownership boundaries, not a claim that every operation is implemented
for every format or exposed by every interface. Consult the selected runtime
release and [capability evidence](CAPABILITY-CLAIMS.md).

## Canonical repositories

| Repository | Visibility | Owns |
| --- | --- | --- |
| [`ooxml-platform`](https://github.com/ooxml-stack/ooxml-platform) | Private | Runtime packages, format libraries, test harness, operation engine, application service, native release operations, and shared engineering tooling |
| [`ooxml-native-corpus`](https://github.com/ooxml-stack/ooxml-native-corpus) | Private | Source-document corpus, provenance, and baseline identities |
| [`ooxml-client`](https://github.com/ooxml-stack/ooxml-client) | Public | MIT-licensed Python SDK, CLI, MCP launcher, bundled skill, and examples for a separately installed runtime |
| [`ooxml-stack`](https://github.com/ooxml-stack/ooxml-stack) | Public | Storefront, documentation, compatibility and release landing pages, workspace policy, and public hygiene gates |

The retired standalone repositories are historical sources, not current
workspace members. The private platform monorepo now owns their implementation
and internal release history. This storefront keeps published contracts and
historical evidence references; it does not duplicate private runtime code.

## Execution and application state

The Platform operation engine is the authority for document operations. Its
application service owns application state such as revision history and review
decisions. A candidate is bound to an explicit document revision, and client
code must not introduce a second implementation of Office object mutation.

Format libraries own format-specific semantics. Shared implementation belongs in
the platform's core package when consumers can use the same behavior. Schema
knowledge and generated XML classes support those libraries; class or tag counts
are not counts of agent-editable features.

Runtime validation consumes rules from the platform test framework. The
validation library and its harness are private implementation details; public
Stack documentation describes only their externally meaningful contracts and
measured evidence.

## Two public versus private execution surfaces

| Surface | Executes | Evidence |
| --- | --- | --- |
| Platform runtime and operation engine | A user's Office operations | Results, artifacts, validation, and change evidence |
| Platform test harness | Controlled engineering and compatibility checks | Commit, configuration, and stage results |
| Public `ooxml-client` | Client-side transport and result presentation | Client-side failures and external result identities |
| Public `ooxml-stack` gates | Documentation, retention, pinning, redaction, and workspace checks | Public CI status and reviewed repository content |

Product audit concerns a particular document and change. Compatibility testing
evaluates engineering behavior. Client transport testing proves only the client
contract. None is a substitute for the others, and model requests need an
authorized plan and budget.

## Distribution and publication

Runtime packages, client packages, and public documentation have separate
installation requirements and license scopes. An agent should consume a runtime
distribution or service; it should not need to reconstruct the private
development workspace.

This repository publishes documentation, release landing pages, and public
hygiene tooling. Its public status does not open another repository, provide
runtime installation rights, or select a commercial or open-source license for
the product.

The [client distribution plan](PUBLIC-CLIENT-BOUNDARY.md) separates the public
SDK/CLI from private execution and describes the release sequence. A hosted OOXML
service is not required by the selected local distribution model. Availability
and applicable component licenses must be established for each actual
distribution.
