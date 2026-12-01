# Independent review of 30 non-applicability decisions

Reviewed final source `/private/tmp/grafana-review-20261201/grafana-10.2.6`, local CNA/OSV records under `/private/tmp/grafana-revision/cve-audit/advisories`, and primary web advisories on 2026-12-01. No source/matrix edits or tests added/run. All 30 have a defensible source-scoped non-applicability basis; none was promoted to fixed. No pending unknown was required for the scoped source decision. This does not establish external service, Enterprise binary, or packaged frontend rebuild safety.

The original generic range-only reasons were strengthened using actual missing API/feature or rendering paths. Important corrections: 100352 requires missing OAS3.1 validator proof; 100351 earlier introduction is explicitly unknown upstream, so package absence—not range—is decisive; 100349 version0.120 is inside the stated range and package absence is decisive; etcd vulnerable code remains present but unused. 21724 retains a narrow advisory-range exclusion and does not claim that provisioning contact points are absent or universally authorized.

## GO-2026-5932

**not_applicable_verified** — Affected unmaintained x/crypto OpenPGP implementation is absent, independently of other maintained OpenPGP forks.

- vendor/golang.org/x/crypto/openpgp is absent; vendor/modules.txt:2030 selects x/crypto v0.59.0 and lists no openpgp package.
- Full production Go source/import search found only a documentation link in go-github/v73/git_commits.go, not an import. ProtonMail fork is a different implementation and is not declared safe by this decision.

Sources: [primary advisory/source](https://pkg.go.dev/vuln/GO-2026-5932)

## CVE-2026-97394

**not_applicable_verified** — OpenAPI 3.1 nil Items decoder panic is not applicable because the affected package is absent.

- Advisory concerns form/multipart/array decoders in openapi3filter and starts at0.136.0; selected0.120.0 predates that support.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

Sources: [primary advisory/source](https://github.com/getkin/kin-openapi/security/advisories/GHSA-p6wj-qrr4-pgh5), [primary advisory/source](https://github.com/getkin/kin-openapi/commit/30e292371a89ca6d1f91a9553e0aa518b49f838d), [primary advisory/source](https://github.com/getkin/kin-openapi/releases/tag/v0.143.0)

## CVE-2026-100353

**not_applicable_verified** — Three remaining nil Items decoder paths is not applicable because the affected package is absent.

- Advisory identifies urlValuesDecoder.parseArray/buildResObj in openapi3filter; none of those implementations is shipped.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

Sources: [primary advisory/source](https://github.com/getkin/kin-openapi/security/advisories/GHSA-vrcc-3ch7-hppw), [primary advisory/source](https://github.com/getkin/kin-openapi/commit/9814d1f2b212f3508bf52296aa9e248b2122a5a9), [primary advisory/source](https://github.com/getkin/kin-openapi/releases/tag/v0.149.0)

## CVE-2026-100352

**not_applicable_verified** — Corrected rationale: OAS3.1 JSON Schema2020 validation path and its jsonschema/v6 dependency are absent; absence of openapi3filter alone is insufficient to explain this advisory.

- vendor/modules.txt:711 selects kin-openapi v0.120.0.
- vendor/.../kin-openapi/openapi3/schema_jsonschema_validator.go and vendor/github.com/santhosh-tekuri/jsonschema/v6 are absent; production source search has no useJSONSchema2020.
- Primary GHSA-rj39-cv6w-8wv7 identifies Schema.VisitJSON -> useJSONSchema2020 -> jsonschema/v6 numeric validation on YAML NaN/Inf. Present older openapi3 package must not be confused with that absent path.

Sources: [primary advisory/source](https://github.com/getkin/kin-openapi/security/advisories/GHSA-rj39-cv6w-8wv7), [primary advisory/source](https://github.com/getkin/kin-openapi/commit/4487f198ab8be0c37d6ca72c54f5dca4dc25270e), [primary advisory/source](https://github.com/getkin/kin-openapi/releases/tag/v0.148.0)

## CVE-2026-100351

**not_applicable_verified** — ValidationHandler encoded-path security mismatch is not applicable because the affected package is absent.

- Do not rely only on the stated>=0.144 range: primary advisory says earlier introduction is unknown. The security-gating ValidationHandler.Middleware implementation itself is absent.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

Sources: [primary advisory/source](https://github.com/getkin/kin-openapi/security/advisories/GHSA-23vg-4cjm-66q5), [primary advisory/source](https://github.com/getkin/kin-openapi/commit/eda80e2676e9f577ceed2dd80e64f16083edb041), [primary advisory/source](https://github.com/getkin/kin-openapi/releases/tag/v0.147.0)

## CVE-2026-100350

**not_applicable_verified** — deepObject loop-invariant regexp compilation is not applicable because the affected package is absent.

- Advisory locates urlValuesDecoder.DecodeObject in openapi3filter/req_resp_decoder.go; that entire package is absent.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

Sources: [primary advisory/source](https://github.com/getkin/kin-openapi/security/advisories/GHSA-h4r5-mxv5-8mjc), [primary advisory/source](https://github.com/getkin/kin-openapi/commit/d090e36b2f1c42c898ba2a687a8f6e25f5ca727f), [primary advisory/source](https://github.com/getkin/kin-openapi/releases/tag/v0.146.0)

## CVE-2026-100349

**not_applicable_verified** — ValidateResponse nil content-header schema is not applicable because the affected package is absent.

- The broad<=0.145 range includes0.120.0, so version alone is NOT an exclusion. The affected ValidateResponse implementation in openapi3filter is not shipped.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

Sources: [primary advisory/source](https://github.com/getkin/kin-openapi/security/advisories/GHSA-74vm-87hj-r66f), [primary advisory/source](https://github.com/getkin/kin-openapi/commit/f5441d67f855ed34d975b3b85665764644ab1459), [primary advisory/source](https://github.com/getkin/kin-openapi/releases/tag/v0.146.0)

## CVE-2020-8911

**not_applicable_verified** — AWS S3 client-side encryption AES-CBC padding oracle implementation is not shipped.

- vendor/github.com/aws/aws-sdk-go/service/s3/s3crypto is absent and vendor/modules.txt has no package entry.
- Production source search finds only s3/doc_custom.go documentation references, no s3crypto import. Ordinary S3 service use does not instantiate this crypto client.

Sources: [primary advisory/source](https://github.com/google/security-research/security/advisories/GHSA-f5pg-7wfw-84q9)

## CVE-2020-8912

**not_applicable_verified** — AWS S3 client-side encryption in-band algorithm downgrade/key negotiation implementation is not shipped.

- vendor/github.com/aws/aws-sdk-go/service/s3/s3crypto is absent and vendor/modules.txt has no package entry.
- Production source search finds only s3/doc_custom.go documentation references, no s3crypto import. Ordinary S3 service use does not instantiate this crypto client.

Sources: [primary advisory/source](https://github.com/google/security-research/security/advisories/GHSA-7f33-f4f5-xwgw)

## GHSA-32gq-x56h-299c

**not_applicable_verified** — Affected age plugin/CLI process-launch path is absent; selected age version is also1.2.1.

- vendor/filippo.io/age/plugin and vendor/filippo.io/age/cmd are absent; no plugin imports.
- vendor/modules.txt:113–118 lists age v1.2.1 and only core encryption/internal support packages. Advisory scopes arbitrary execution to plugin identity/recipient names and CLI/plugin constructors.

Sources: [primary advisory/source](https://github.com/FiloSottile/age/security/advisories/GHSA-32gq-x56h-299c), [primary advisory/source](https://github.com/FiloSottile/age/commit/482cf6fc9babd3ab06f6606762aac10447222201), [primary advisory/source](https://github.com/str4d/rage/security/advisories/GHSA-4fg7-vxc8-qx5w), [primary advisory/source](https://github.com/advisories/GHSA-32gq-x56h-299c)

## CVE-2024-6322

**not_applicable_verified** — ReqActions-based datasource plugin authorization feature is absent; this is stronger than the original version-only rationale.

- pkg/plugins/plugins.go:193–204 Route has ReqRole but no ReqActions field.
- pkg/api/pluginproxy/ds_proxy.go:315 checks ReqRole; full pkg/conf search found no ReqActions/reqActions implementation.
- Primary advisory concerns incorrectly scoped ReqActions checks introduced in11.1; the actual current route schema does not implement that mechanism.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2024-6322/)

## CVE-2024-9264

**not_applicable_verified** — DuckDB command injection/file inclusion is not applicable: SQL Expressions execution feature is absent.

- pkg/expr/sql is absent. Case-insensitive pkg/conf search found no sqlExpressions or duckdb implementation/configuration.
- Existing SQL datasource queries and ordinary math/reduce/resample expressions are different paths, not a basis for excluding or confirming SQL Expressions. Primary advisory explicitly requires the missing feature.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2024-9264/)

## CVE-2025-3260

**not_applicable_verified** — Affected dashboard.grafana.app API implementation is absent; current source is not the11.6 dashboard API.

- No dashboard.grafana.app reference in pkg/conf production source. No corresponding API group registration found by that search.
- Primary advisory explicitly scopes /apis/dashboard.grafana.app/* (v0alpha1/v1alpha1/v2alpha1) and11.6.0–11.6.1. Older ordinary dashboard REST APIs are distinct.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2025-3260/)

## CVE-2025-41115

**not_applicable_verified** — Enterprise SCIM identity-provisioning implementation is absent from reviewed OSS source.

- pkg/enterprise is absent; no enableSCIM/auth.scim production feature/configuration references found.
- SPECS/grafana.spec:21,28 selects10.2.6 upstream grafana/grafana source, not Enterprise source.
- Primary advisory requires12.x Enterprise/Cloud SCIM enabled with user_sync_enabled. This decision covers this source build, not a separately installed Enterprise binary.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2025-41115)

## CVE-2025-41117

**not_applicable_verified** — Current Explore stack trace renderer treats stack text as a TextArea value, not raw HTML.

- public/app/features/explore/TraceView/components/TraceTimelineViewer/SpanDetail/index.tsx:357–382 passes stackTraces to a readOnly TextArea value={text}.
- The separate KeyValuesTable dangerouslySetInnerHTML occurrence is not the stack trace sink. Primary advisory lists<12.2 as unaffected; current stack path independently agrees.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2025-41117)

## CVE-2026-21724

**not_applicable_advisory_range** — Specific protected:write RBAC feature is absent; original range exclusion is supported, but provisioning contact points themselves are present.

- Full production pkg search found no alert.notifications.receivers.protected:write permission/action.
- Primary CNA ranges begin11.6.9/12.1.5/12.2.2/12.3.1; current source10.2.6 lacks that per-field authorization feature.
- Later local hardening adds ValidateRetainedSecretsDestination at provisioning/contactpoints.go:273 when reusing redacted secrets. That is a different rule; it does not establish protected:write enforcement and this decision must not be presented as universal contact-point authorization certification.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-21724)

## CVE-2026-27876

**not_applicable_verified** — SQL-expression/plugin execution chain is not applicable: SQL Expressions execution feature is absent.

- pkg/expr/sql is absent. Case-insensitive pkg/conf search found no sqlExpressions or duckdb implementation/configuration.
- Existing SQL datasource queries and ordinary math/reduce/resample expressions are different paths, not a basis for excluding or confirming SQL Expressions. Primary advisory explicitly requires the missing feature.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-27876)

## CVE-2026-27880

**not_applicable_verified** — OpenFeature evaluation HTTP endpoint is absent, not merely disabled by configuration.

- Case-insensitive pkg/conf search finds only rendering/rendering.go:50 comment saying not yet migrated to OpenFeature. No OpenFeature endpoint implementation/configuration.
- Primary advisory scopes endpoint introduced12.1; existing feature management does not expose that endpoint.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-27880)

## CVE-2026-33380

**not_applicable_verified** — SQL-expression filesystem reads is not applicable: SQL Expressions execution feature is absent.

- pkg/expr/sql is absent. Case-insensitive pkg/conf search found no sqlExpressions or duckdb implementation/configuration.
- Existing SQL datasource queries and ordinary math/reduce/resample expressions are different paths, not a basis for excluding or confirming SQL Expressions. Primary advisory explicitly requires the missing feature.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-33380)

## CVE-2026-9029

**not_applicable_verified** — Current XYZ layer sanitizes attribution before creation and does not expand template variables afterward, excluding the described interpolation bypass.

- public/app/plugins/panel/geomap/utils/layers.ts:117–122 sanitizes options.config.attribution then invokes item.create. updateLayer recreation routes back through initLayer at line73.
- layers/basemaps/generic.ts:36 passes cfg.attribution directly to XYZ; there is no template replacement in this layer.
- Primary advisory describes injecting script through a template variable in tile attribution. Do not equate presence of the older generic attribution field with presence of the vulnerable post-sanitization interpolation feature.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-9029)

## CVE-2026-21728

**not_applicable_verified** — Affected query limit allocation in the Tempo search server is absent; Grafana datasource client is not a Tempo server.

- vendor/modules.txt:1131–1137 selects Tempo v1.5.1 pseudo-version and lists only tempopb/common/pool/resource/trace packages.
- Vendored Tempo contains protocol definitions/support packages only, no query frontend/TraceQL evaluator/config HTTP server; pkg/tsdb/tempo is outbound datasource code.
- Decision does not cover the separately deployed Tempo backend.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-21728)

## CVE-2026-27878

**not_applicable_verified** — Affected TraceQL exemplars hint execution in the Tempo query engine is absent; Grafana datasource client is not a Tempo server.

- vendor/modules.txt:1131–1137 selects Tempo v1.5.1 pseudo-version and lists only tempopb/common/pool/resource/trace packages.
- Vendored Tempo contains protocol definitions/support packages only, no query frontend/TraceQL evaluator/config HTTP server; pkg/tsdb/tempo is outbound datasource code.
- Decision does not cover the separately deployed Tempo backend.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-27878)

## CVE-2026-28377

**not_applicable_verified** — Affected Tempo /status/config serializing the S3 SSE-C key is absent; Grafana datasource client is not a Tempo server.

- vendor/modules.txt:1131–1137 selects Tempo v1.5.1 pseudo-version and lists only tempopb/common/pool/resource/trace packages.
- Vendored Tempo contains protocol definitions/support packages only, no query frontend/TraceQL evaluator/config HTTP server; pkg/tsdb/tempo is outbound datasource code.
- Decision does not cover the separately deployed Tempo backend.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-28377)

## CVE-2019-3826

**not_applicable_verified** — Prometheus server web UI affected by custom UI highlighting is not shipped/served in this source build.

- vendor/github.com/prometheus/prometheus/web is absent. vendor/modules.txt:1579–1613 lists model/query/config/storage/TSDB libraries but no web/UI package.
- Prometheus replacement version is v0.43.0; non-applicability rests on absent UI rather than treating a Go library version as the Prometheus server product version.
- Grafana has its own visualization code; this does not certify external Prometheus instances.

Sources: [primary advisory/source](https://github.com/prometheus/prometheus/pull/5163)

## CVE-2026-119566

**not_applicable_verified** — Prometheus remote_write credential-injecting transport path is absent.

- vendor/github.com/prometheus/prometheus/storage/remote (including azuread) is absent and has no vendor/modules.txt entry.
- Primary CNA advisory and referenced upstream client.go scope cross-host redirects in Prometheus remote_write Azure AD/Google IAM transports. No such import exists in production source.
- This decision does not certify every unrelated HTTP client or external Prometheus server.

Sources: [primary advisory/source](https://www.vulncheck.com/advisories/prometheus-through-3.15.1-credential-leak-via-remote-write-cross-host-redirects), [primary advisory/source](https://github.com/prometheus/prometheus/blob/v3.15.1/storage/remote/client.go)

## CVE-2026-40179

**not_applicable_verified** — Prometheus server web UI affected by Graph tooltip/Metric Explorer unsafe HTML is not shipped/served in this source build.

- vendor/github.com/prometheus/prometheus/web is absent. vendor/modules.txt:1579–1613 lists model/query/config/storage/TSDB libraries but no web/UI package.
- Prometheus replacement version is v0.43.0; non-applicability rests on absent UI rather than treating a Go library version as the Prometheus server product version.
- Grafana has its own visualization code; this does not certify external Prometheus instances.

Sources: [primary advisory/source](https://github.com/prometheus/prometheus/security/advisories/GHSA-vffh-x6r8-xx99), [primary advisory/source](https://github.com/prometheus/prometheus/pull/18506), [primary advisory/source](https://github.com/prometheus/prometheus/commit/07c6232d159bfb474a077788be184d87adcfac3c)

## CVE-2026-42154

**not_applicable_verified** — Prometheus remote-read HTTP request decoder/handler is absent.

- vendor/github.com/prometheus/prometheus/storage/remote is absent and has no manifest/import entry.
- Primary advisory identifies /api/v1/read request snappy decoded-size allocation, not generic protobuf/query libraries or outbound Grafana datasource calls.

Sources: [primary advisory/source](https://github.com/prometheus/prometheus/security/advisories/GHSA-8rm2-7qqf-34qm), [primary advisory/source](https://github.com/prometheus/prometheus/pull/18584), [primary advisory/source](https://github.com/prometheus/prometheus/pull/18585), [primary advisory/source](https://github.com/prometheus/prometheus/releases/tag/v3.11.3), [primary advisory/source](https://github.com/prometheus/prometheus/releases/tag/v3.5.3)

## CVE-2026-44903

**not_applicable_verified** — Prometheus server web UI affected by legacy heatmap axis label HTML is not shipped/served in this source build.

- vendor/github.com/prometheus/prometheus/web is absent. vendor/modules.txt:1579–1613 lists model/query/config/storage/TSDB libraries but no web/UI package.
- Prometheus replacement version is v0.43.0; non-applicability rests on absent UI rather than treating a Go library version as the Prometheus server product version.
- Grafana has its own visualization code; this does not certify external Prometheus instances.

Sources: [primary advisory/source](https://github.com/prometheus/prometheus/security/advisories/GHSA-fw8g-cg8f-9j28), [primary advisory/source](https://github.com/prometheus/prometheus/commit/38f23b9075ced1de2b82d2dad8b2bebb1ecd5b7d)

## CVE-2026-73500

**not_applicable_static_callsite_verified** — Vulnerable etcd listener code remains vendored but is not instantiated by current production source.

- vendor/modules.txt:1845 selects affected3.5.9; listener_tls.go:137–146 still starts per-connection Handshake goroutines, so this is NOT fixed-version closure.
- Only external production import of go.etcd.io/etcd/client/pkg/v3/transport is vendor/k8s.io/apiserver/pkg/storage/storagebackend/factory/etcd3.go:34. Its use at286–291 constructs TLSInfo and invokes ClientConfig for outbound etcd.
- Full production source search finds NewTLSListener/NewListenerWithOpts only in transport definitions/internal calls; newTLSListener -> acceptLoop is reached only from those constructors, not init. No external listener constructor call or assignment found.
- Static source/callsite exclusion only; re-evaluate if new consumers, Enterprise code, or a separately deployed etcd server are added.

Sources: [primary advisory/source](https://github.com/etcd-io/etcd/security/advisories/GHSA-6vch-q96h-7gc3), [primary advisory/source](https://github.com/etcd-io/etcd/pull/22130), [primary advisory/source](https://github.com/etcd-io/etcd/commit/2e07efce9745004eb4773cffaada9b5cdf77cff2), [primary advisory/source](https://github.com/etcd-io/etcd/commit/89ff6d50796049d4f1136915ba21504b76e7e372), [primary advisory/source](https://github.com/etcd-io/etcd/commit/8e4dd0679a2c6b095d2a32a749fda2521c7809a3), [primary advisory/source](https://github.com/etcd-io/etcd/commit/f73cba7d920019f91a1ea1f6697833e42731f057), [primary advisory/source](https://github.com/etcd-io/etcd/releases/tag/v3.5.33), [primary advisory/source](https://github.com/etcd-io/etcd/releases/tag/v3.6.14), [primary advisory/source](https://github.com/etcd-io/etcd/releases/tag/v3.7.1)

## CVE-2026-10084

**not_applicable_verified** — Enterprise SAML single-logout request processing is absent from this OSS source build.

- pkg/enterprise is absent; authn production source has only ClientSAML identifier, not the Enterprise SLO verifier/handler.
- SPECS/grafana.spec selects OSS10.2.6 upstream source. Primary advisory specifies Grafana Enterprise configured for SAML single logout.
- Source-tree decision is not evidence that an external Enterprise deployment or its SAML code is patched.

Sources: [primary advisory/source](https://grafana.com/security/security-advisories/cve-2026-10084)
