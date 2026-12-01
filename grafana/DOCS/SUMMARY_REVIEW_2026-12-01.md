# Сводное ревью патчей Grafana — 2026-12-01

> Обновление после исправлений: замечания по SAST и трём CVE из этого отчёта устранены дополнительными патчами 2021/1053. Исходный текст ниже сохранён как история ревью; актуальные результаты см. [FOLLOWUP_2026-12-01.md](FOLLOWUP_2026-12-01.md). Ограничения сборки/webpack/Svace и отдельные вопросы совместимости остаются.

## Итог

**Комплект применим, но к выпуску без доработок не рекомендован. Подтвердить закрытие всех SAST-маркеров и отсутствие нарушений функционала нельзя.** Независимое ревью обнаружило отсутствующее исправление и дефекты защитных/функциональных изменений. Предыдущий вывод «pending=0, значит всё закрыто» неверен.

В этом проходе исходный код и патчи не менялись. DEP-0173 повторно открыт в матрице; сохранены этот отчёт и журналы. Новые регрессионные тесты не создавались.

## Объём и проверка применимости

- Проверены 94 файла патчей: один патч спеки и 93 записи source-патчей. Все локальные `.patch.new` объявлены в спеке; SHA256 совпадают с реестром.
- Чистое извлечение исходников/vendor/webpack, применение с `--fuzz=0`, без rejects. Архитектурный Patch1003 проверен через dry-run, остальные применены. Допускаемые patch offsets не равнозначны fuzz.
- Содержательное ревью всех локальных патчей 1000–1052 и 2000–2020 приведено ниже. Пропуски 1047/2018 не являются потерянными объявлениями. Исходные дистрибутивные SOURCES-патчи проверены на применение и взаимодействие с итоговой цепочкой; повторный построчный аудит всех upstream-зависимостей не выполнен.
- Журналы: `audit/review-2026-12-01/`. Чистое дерево: `/private/tmp/grafana-review-20261201/grafana-10.2.6`.

## Блокирующие замечания

| Приоритет | Патч / пункт | Дефект и необходимое действие |
|---|---|---|
| P1 | 1050 | Сравнение защищённых ключей map чувствительно к регистру, декодирование receiver-структур — нет. `{"url":"https://trusted","URL":"https://attacker"}` сохраняет проверяемый url, но меняет фактический адрес с сохранённым секретом. Проверять эффективную конфигурацию либо отклонять неоднозначные варианты ключей. |
| P1 | DEP-0173 | В urfave/cli результат `App.Command(DefaultCommand)` разыменовывается без nil-проверки. Заявленный cli-default-command.patch отсутствует. Статус исправлен на `reopened_missing_patch`. |
| P2 | 2004 | Recovery при отсутствии ReqContext поглощает panic без записи ответа: возможен пустой HTTP200 вместо HTTP500. Нужен fallback через имеющийся ResponseWriter. |
| P2 | 2011 | При нехватке имён Azure resource URI обрезается и возвращается без ошибки: может запрашиваться родительский объект. Нужна проверка соответствия сегментов. |
| P2 | 2015 | Ненулевой simplejson-wrapper над null/скаляром даёт nil из MustMap; запись directUrl в map может паниковать. Нужна проверка/инициализация map. |
| P2 | 1049 | Успешно распарсенные границы <=0 отключают фильтр времени в annotations storage. Нужна явная обработка sentinel-значений для locked public dashboard. |
| P2 | 1020 | Положительный интервал <1 секунды проходит проверку и обнуляется при преобразовании Seconds в int64: деление на ноль, восстановленное query recover. Также генерация строк не имеет общего лимита. Это остаток неполного исправления, не доказанная новая регрессия. |
| P2 | 1051 | Исторические варианты ключа URL не мигрируются/не редактируются exact-key обработчиком, хотя могут приниматься receiver. Требует совместной нормализации с 1050. |

## Изменения совместимости и ограничения

1026 исключает HS256/384/512 из общего JWT-парсера, хотя loader JWK допускает oct-ключи: прежние симметричные JWT-конфигурации могут перестать работать. Требуется явное решение о поддержке. 1021 инвалидирует локальный cache прямых user-разрешений, не обеспечивает мгновенный отзыв team/role-разрешений и межрепличную инвалидацию. Crypto-removal 1038 намеренно удаляет возможности, поэтому не является функционально нейтральным.

Frontend-исправления не попадают в старый webpack автоматически; нужна пересборка архива. Linux RPM/Koji, browser/UI, реальные IdP/cloud endpoints, HA Redis и повторный Svace не проверялись. Полная компиляция всего пакета в этом проходе не запускалась; прежние журналы сборки не выданы за свежую проверку.

## Выполненные проверки поведения

Существующие тесты запускались на чистом итоговом дереве, Go 1.27.4 darwin/arm64, `-mod=vendor -vet=off`, GOPROXY/GOSUMDB off. Успешны middleware, LDAP, librarypanels, InfluxQL converter, Prometheus converter, channels_config и JWT v5. JWT v4 и gorilla/websocket сообщили `[no test files]`: это не успешные функциональные тесты. Vet отключён, проверка vet не заявляется. Успех выбранных тестов не покрывает перечисленные граничные случаи.

В 25 патчах уже содержатся изменения тестовых файлов, созданные ранее. В этом проходе новые тесты не добавлялись; наличие старых тестов не скрывается.

## SAST: состояние маркеров

Всего 1773 записи. Отсутствие pending не означает завершённую верификацию: остаются confirmed-кандидаты, отдельные функциональные дефекты и один явно отсутствующий патч. 42 записи с полем patch ссылаются на несуществующее историческое имя `firstparty-runtime-and-diagnostics.patch`; их реальные изменения в основном находятся в 2015. Ниже приложено сопоставление 108 confirmed-записей, подготовленное до повторного открытия DEP-0173. Оно подтверждает расположение изменений, а не чистый повторный SAST.

| Статус | Количество |
|---|---:|
| confirmed_bug | 50 |
| confirmed_bug_patch_prepared | 19 |
| confirmed_cleanup | 28 |
| confirmed_fixed_candidate | 10 |
| false_positive | 801 |
| false_positive_verified | 42 |
| fixed | 2 |
| intentional | 442 |
| reopened_missing_patch | 1 |
| reviewed_false_positive | 271 |
| reviewed_intentional | 78 |
| test_mock_contract | 29 |

## Подробное содержательное ревью

Ниже — технические приложения с индивидуальными выводами; формулировка «не найден конкретный дефект» не означает доказанного отсутствия всех дефектов. Ссылки на временное дерево в приложениях относятся к идентичному по патчам предыдущему дереву; свежие application/test-журналы приведены выше.

# Read-only content review: patches 1000–1027

Reviewed PATCH/*.patch.new and relevant call flows in `/private/tmp/grafana-verify-20261130-cves/grafana-10.2.6`. Applicability was checked by the parent and is not re-certified here. No source edits, new tests, or test executions. Existing embedded test changes were inspected. “No concrete issue found” means scoped source review, not exhaustive security certification. CVE identifiers/version claims were not independently validated against external advisories.

## Findings and important limits

1. **1020 — incomplete fix, residual P2:** `pkg/tsdb/sqleng/resample.go:93` still divides by `int64(qm.Interval.Seconds())`. A positive `fillInterval: 0.5` becomes 500ms at `sql_engine.go:433`, passes the new `Interval > 0` guard at line 374 and `<= 0` check at resample line 75, then divides by zero. Query execution has a recover handler at sql_engine.go:233, so this is a failed query/panic log rather than a demonstrated process crash. It predates the patch, but the new validation does not cover it. The row-producing loop at resample.go:96 also remains unbounded by row count or cancellation; a valid 1-second fill across a huge time range can consume excessive work/memory. Do not describe this patch as complete resource-exhaustion protection. No exploit/test executed.
2. **1026 — concrete compatibility change, P2 if symmetric JWT deployments must remain supported:** `pkg/services/auth/jwt/auth.go:69` accepts RSA/PSS/ECDSA/EdDSA but drops HS256/384/512. The existing `jwk_set_file` loader (`key_sets.go:144`) still accepts a generic JSONWebKeySet, including `oct` keys, and Verify passes the selected key to Claims. Previously the unconstrained v3 parser could verify HMAC-signed tokens against those configured symmetric keys; after this change they fail at parsing, before key lookup. This is safe rejection, not an auth bypass, but a dependency migration silently changes accepted deployments. Confirm intended algorithm policy or preserve explicitly supported HMAC keys. AzureAD/Okta also now explicitly require RS256; no external IdP compatibility verification was performed.
3. **1021 — scope limit, not introduced regression:** only direct-user mutations invalidate the local permission cache. `SetTeamPermission`, `SetBuiltInRolePermission`, and `DeleteResourcePermissions` do not gain corresponding invalidation; bulk commands only clear nonzero UserID. `acimpl/service.go:134–165` caches permissions including teams/roles, with a 10-second TTL at line 35. A team/role revocation can therefore remain effective until expiry. The patch also does not broadcast local-cache invalidation across replicas. Its direct-user fix is correct, but claims of immediate universal revocation would be too broad.
4. **Known intermediate defects are fixed in the reviewed final stack:** 1010 originally omitted avatar hash from fetch URLs; final avatarFetch has the 1048 repair. 1015 originally returned `(0,0)` on parse error, which could remove annotation bounds; final helper/caller has 1049 fail-closed handling. These are dependencies on later patches, not current findings.

## Per-patch verdicts

| Patch | Verdict | Content evidence / exact limit |
|---|---|---|
| 1000 | No concrete ordering issue found; packaging-only scope | Declares and applies source patches explicitly, then supplemental fixes including 1048/1049 and SAST patches. It is intentionally applied to grafana.spec outside the source tree. Raises compiler BuildRequires to >=1.27.4. Parent owns applicability/availability verification; no RPM build performed. |
| 1001 | No concrete issue found | Both HTTPS and h2 setup install RequireAndVerifyClientCert with a fresh CA pool containing only the supplied bundle. Bad mode, absent CA, unreadable/invalid PEM, or use with HTTP/socket fail configuration. Disabled mode preserves ordinary HTTPS. Existing tests cover actual TLS1.2/1.3 handshakes, absent/untrusted/expired/wrong-EKU clients and both setup entrypoints. CA reload intentionally requires restart; it does not authenticate a Grafana user. |
| 1002 | Consistent intermediate dependency update | x/net v0.61.0 and sums are superseded by v0.62.0 in 1027. Final vendor/modules.txt names v0.62.0. No direct source adaptation in this patch; no upstream implementation audit or build done. |
| 1003 | No concrete issue found | Removes attacker-controlled QueryType as an auth exemption; only the two expression datasource UIDs bypass datasource permission checks. Existing test removes the now-invalid type-only exemption. Does not add an explicit negative spoofed-QueryType regression case. |
| 1004 | Accept only with later secret-handling patches | Marks DingDing URL secure and decrypts it into notifier-runtime configuration in both normal/test paths. Final stack additionally contains retained-secret destination/legacy plaintext protections from 1050/1051. This patch alone does not demonstrate migration/redaction of all previously stored plaintext URLs. No notifier delivery or persistence round-trip executed. |
| 1005 | No concrete bypass found in scoped flow | Anchored Prometheus resource allowlist rejects dot segments and percent escapes. QueryResource builds target from validated req.Path; req.URL contributes only RawQuery, so validating the wrong path field is not an issue here. Methods remain forwarded, but allowlisted standard Prometheus endpoints are read/query endpoints. Compatibility with every Prometheus-compatible vendor endpoint is not certified. |
| 1006 | No concrete issue found | Elasticsearch limits resources to version/mapping/field-caps/msearch, rejects dot/percent path segments, limits mapping/field caps to GET and msearch to POST. Parsed resource host/scheme are discarded; only path/query are joined to configured datasource URL. It still intentionally permits arbitrary index names under those read endpoints. No new embedded tests for this patch. |
| 1007 | No concrete issue found | Cloud-monitoring resource mux supplies endpoint-specific anchored target regexes and rejects non-GET before credentials/client lookup. /projects is an exact mux route mapped to constant /v1/projects. Target preserves one project/service segment, preventing arbitrary endpoint tails. No live Google API compatibility check. |
| 1008 | No concrete issue found | RevokeInvite looks up code and requires matching organization or Grafana admin before updating status; missing code becomes 404. Route-level authorization remains responsible for requiring invite-management privilege inside the same org. |
| 1009 | No concrete issue found; intentional display/data limit | Scene construction and classic dashboard grid cap panel titles at 5000 code units before downstream rendering. Classic path mutates PanelModel, so saving after rendering can persist truncation. No frontend execution or proof of coverage of every alternate title-rendering path. |
| 1010 | Repaired by 1048 in final stack | Replaces unbounded avatar cache with 2000-entry LRU, adds signed-in route gate and context-aware bounded-time fetches, removes leaked background task design. Initial missing hash is repaired later. Concurrent cache misses are not coalesced or globally limited, and LRU entry count alone does not bound response size; do not claim all DoS classes eliminated. Existing tests adapted for TTL/LRU. |
| 1011 | No concrete issue found | Normalizes both proxy request and route paths via CleanRelativePath before matching role-bearing routes. Keeps original route method/role checks. Route selection still uses prefix matching by design; no claim that all plugin route definitions are unambiguous. Embedded extra-slash denial test inspected. |
| 1012 | No concrete introduced issue found | Normalizes directory redirect path before trailing-slash insertion and leading slash/backslash suppression, addressing traversal-created network-path redirects. Directory existence check still gates redirect. No browser/HTTP redirect execution. |
| 1013 | No concrete bypass found within intended scope | Loki checks decoded/cleaned path remains under /loki/api/v1 before RawQuery; Tempo trace ID is restricted to nonempty hex, preventing path/query injection. Loki does not become an exact endpoint allowlist, and double-decoding by nonstandard intermediaries was not tested. Existing Tempo test changes use valid hex and reject ../. |
| 1014 | No concrete issue found | Auth-proxy cache key encodes each ordered field as byte length + colon + value, including absent slots, removing ambiguous concatenations. Hash remains FNV128a, so this establishes serialization uniqueness, not cryptographic collision resistance. Existing regression pair inspected. |
| 1015 | Repaired by 1049 in final stack | Locked public-dashboard annotations use dashboard-owned time range; user-selected request range retained only when enabled. Original parse-error `(0,0)` flaw is fixed by later fail-closed helper/caller. Treat 1049 as required. |
| 1016 | No concrete introduced issue found; legacy compatibility loss | Removes org_id=0 fallback in correlation reads/deletes, preventing cross-org ownership ambiguity. Legacy zero-org rows become inaccessible until explicitly migrated/recreated. `deleteCorrelationsByTargetUID` still filters source_uid rather than target_uid, but that typo is unchanged pre-existing code, not introduced here. |
| 1017 | No concrete issue found | MaxBytesReader wraps live push body before ReadAll at 500KiB; oversized body follows existing read-error handling. Requests above prior unlimited size now fail intentionally. No aggregate per-client limit established. |
| 1018 | No concrete issue found | Adds RLock/RUnlock around both levels of streams map lookup, matching writer Lock in getOrCreate stream path. Retrieved NamespaceStream pointer remains valid outside lock; this patch only fixes map access race, not every possible mutable field race. |
| 1019 | No concrete issue found | Plugin resource ReadAll now limited to 128MiB; wrapped MaxBytesError recognized through errors.As and converted to 413. Existing oversized streaming-reader endpoint test inspected. 128MiB per concurrent request can still be substantial; not a global memory budget. |
| 1020 | Incomplete fix; see findings | Correctly blocks zero/negative macro interval and negative resample loop, but positive subsecond division and huge generated row count remain. |
| 1021 | Correct direct-user fix with limits | Clears user/service-account local cache keys only after successful store mutation, deduplicates bulk user IDs. Team/role/deletion and other replica caches remain outside scope; see finding. |
| 1022 | Consistent intermediate dependency update | x/text v0.41.0 superseded by v0.44.0 in 1027, matching final vendor manifest. No source API adaptations or exhaustive dependency audit. |
| 1023 | Consistent dependency metadata | CIRCL v1.6.3 in go.mod and final vendor manifest. No algorithm-level upstream diff audit or crypto compatibility execution. |
| 1024 | Consistent dependency metadata | goxmldsig v1.6.1, etree v1.7.0 and clockwork v0.5.0 updated together; final vendor manifest confirms goxmldsig. XML signature interoperability/enterprise SAML not executed. |
| 1025 | No concrete API adaptation issue found; build unverified | Raises go directive to 1.26, updates x/crypto and migrates build/git import plus two tests to go-github/v73. Final vendor manifest agrees. Existing old unversioned go-github dependency is separate, not evidence that v73 migration was skipped. No build against compiler >=1.27.4 performed. |
| 1026 | Compatibility issue requires policy decision | v4 imports, Serialize calls, and AnyAudience field migration are coherent; vendored AnyAudience explicitly preserves nonempty-intersection validation. Explicit allowed algorithms improve parser policy but remove HMAC JWT configurations; see finding. Extended JWT ES256-only verification agrees with its ES256 key construction. No full auth/signing/IdP suite execution. |
| 1027 | Metadata consistency observed, broad compatibility unverified | Despite filename, patch changes go.mod/go.sum only; vendor payload is supplied separately. Final manifest agrees for x/net .62, x/text .44, x/crypto .59, CIRCL1.6.3, goxmldsig1.6.1, jose4.1.9, go-github73 and OTel1.33. OTel replace directives upgraded coherently; old exporters remain on their prior compatible-major module versions, requiring build/runtime evidence. Broad Azure, Redis, compression, OAuth2, protobuf and tooling upgrades were not audited line-by-line. jwt/v5 introduced at5.2.1 is supplemented by later1041 in stack; websocket update is supplemented by1052. No blanket “all dependencies secure/compatible” verdict is warranted from metadata alone. |


# Read-only review of patches 1028–1052

Reviewed patch contents and relevant final source in `/private/tmp/grafana-verify-20261130-cves/grafana-10.2.6`. No production changes, new tests, or test executions by this reviewer. Application/build/test results belong to the parent review; this report does not imply they passed. CVE identifiers are patch labels, not independently verified advisory equivalence. Patch 1047 does not exist in PATCH.

## Blocking findings

### 1050 — retained-secret destination check can be bypassed with JSON field case aliases (P1)

`channels_config/protected_fields.go` unmarshals settings into `map[string]any` and compares exact case-sensitive keys. Actual receiver parsers such as `vendor/github.com/grafana/alerting/receivers/webhook/config.go:NewConfig` unmarshal into structs; encoding/json matches tagged fields case-insensitively and later matching keys overwrite earlier ones.

For an existing webhook with settings `{"url":"https://trusted"}` and a stored password, submit raw receiver settings `{"url":"https://trusted","URL":"https://attacker"}` while omitting that secure password. `LoadSecureSettings` sees unchanged `url` and copies the stored secret. Webhook NewConfig resolves its tagged URL field to the later uppercase URL and sends credentials to the attacker's destination. This raw-settings route preserves the duplicate semantic fields; it does not depend on map marshal ordering. Other struct-decoded destination fields have the same mismatch. Reject case aliases/collisions for protected fields or validate the actual effective receiver configuration, including nested fields. Existing tests only exercise canonical key names, so they cannot establish this protection.

### 1049 — successfully parsed nonpositive timestamps still disable the annotation filter (P2)

`service/query.go:getAnnotationsTimeRange` now rejects parsing errors, but returns `UnixMilli()` unchanged for successfully parsed values. `pkg/services/annotations/annotationsimpl/xorm_store.go:303` adds the time predicate only if **both** From and To are positive. A locked dashboard whose saved range starts at `1970-01-01T00:00:00Z` (or before it) therefore still queries without a time restriction. This requires such a saved dashboard range; it is not an arbitrary anonymous override of an ordinary positive locked range. Reject unsupported nonpositive bounds in the public locked path or support them explicitly in the storage query. The malformed-input test does not cover this residual failure mode.

## Per-patch verdicts and limits

- **1028 — acceptable scoped change.** Removes direct token values from Generic OAuth, GitLab and Google logging, and removes offending values from retrieveRawIDToken errors. The decode operation and fallback behavior remain intact. This is not a review of every OAuth logging path.
- **1029 — allowlist is effective at the inspected boundary, with HTTP-status issue.** Validation runs before loading datasource credentials and forwarding; method/path combinations and percent/dot/empty-segment rejection are explicit. Inspected frontend subscriptions, locations, workspaces, metric-definition and metadata paths fit the list. Existing `writeResponse` ignores its code argument and always writes 400, so the new intended 403 is actually 400. This does not bypass denial. Complete Azure cloud/API live compatibility is unverified.
- **1030 — scoped nesting mitigation, not a complete resource bound.** Unary/parens/function nesting is guarded, and cached UnaryNode.Return removes repeated unary-chain work. Flat binary trees and their recursive Return/String/evaluation are not bounded by the new depth counter; do not claim every expression-driven stack/resource attack is eliminated. Also Tree.depth is not reset in startParse and increment happens before the matching defer is installed on the rejected frame, so reusing a Tree after a depth failure retains one depth unit. Normal top-level Parse allocates a fresh Tree. No demonstrated production blocker for that reuse corner.
- **1031 — acceptable for static configured routes.** AuthOptions.AllowedEndpoints reaches an SDK checker which enforces scheme, port, and either exact hostname or a dot-delimited suffix. Routes inspected are static HTTPS Azure management/loganalytics hosts. The wildcard host drops an explicit custom route port, so custom-port descendants would use the default port allowance; no such static route exists here. Current-user passthrough and redirects require separate integration coverage.
- **1032 — acceptable fail-closed authorization strengthening.** UID is resolved in the signed-in organization before constructing the guardian; lookup failure denies access. A snapshot of a subsequently deleted source dashboard can now fail with 500 rather than using embedded numeric-ID fallback; this is a compatibility consequence, not an authorization bypass.
- **1033 — scoped RBAC restriction.** General annotation roles now address organization annotations instead of all annotations. Existing dashboard annotation roles and feature-flag-dependent registration still govern dashboard annotations; this diff alone does not establish universal dashboard annotation isolation under every flag/custom grant/migration state.
- **1034 — acceptable.** SavePreferenceCommand identity fields cannot be populated from JSON; SetHomeDashboard fixes the organization query and clears TeamID. Existing callers assign these fields in Go. Included test checks body spoofing and captured command.
- **1035 — explicit feature disable, not implementation repair.** Enabling renderAuthJWT now fails RenderingService construction. This is fail-closed but deliberately prevents startup/service provisioning for deployments that enable the flag. Closure should say unsupported flag disabled, not JWT renderer functionality repaired.
- **1036 — scoped route/method hardening, with broad compatibility assumptions.** Adds Loki to denied unmatched POST/PUT/DELETE paths and allows expected rules operations with Editor roles. Final route comparison normalizes paths through CleanRelativePath. GET and other unmatched methods remain allowed; the error log claiming universal fallback to 403 is misleading. Matching uses string prefixes, not path-segment boundary matching. No demonstrated bypass of the listed write-method restriction found, but do not describe this as an all-method exact allowlist. Built/shipped plugin.json must include the changes.
- **1037 — acceptable only together with 1051.** VictorOps URL becomes Secret and secure notifier metadata; buildReceiverIntegrations patches the decrypted URL back for the older vendor parser. On its own this does not redact historical plaintext rows. 1051 supplies the legacy read/merge migration.
- **1038 — substantial intentional feature removal; cannot approve as a behavior-preserving security fix.** This patch preserves crypto-removal adaptations, including many unconditional panics (NTLM password hashes, Azure PKCS12 loading, age encryption/decryption, S2A derivation, Sprig bcrypt/scrypt, Fosite bcrypt) and deletion of exporter toolkit server/auth APIs. If reachable, these operations fail; successful compilation is not proof of supported feature compatibility. It must remain explicitly documented as the distribution's crypto restriction, with reachability/support decisions owned by the parent/project policy. No new claim that all those features remain functional.
- **1039 — valid per-template output cap with limits.** ExecuteTemplate writes into a LimitedWriter backed by bytes.Buffer and receives a recognizable error when output would exceed 1 MiB. Exactly-at-limit output is accepted unless an additional Write occurs. Limit is per definition, not aggregate across all definitions; it does not limit expensive computation or temporary strings before Write. Do not claim general template CPU/memory confinement.
- **1040 — acceptable build metadata reduction.** SDK backend build no longer collects git/environment repository/branch/hash/build/PR info automatically. Timestamp and plugin ID remain. This changes metadata availability intentionally and removes command/environment discovery; it does not affect runtime signing/verification logic.
- **1041 — acceptable bounded JWT splitting.** The helper allocates only three parts and rejects extra delimiters through strings.Cut, removing separator-count-proportional allocations. It preserves empty segments for later JWT validation. It does not impose a total input byte limit.
- **1042 — acceptable source fix; frontend rebuild required.** Both inspected See source links pass generatorURL through the existing exported textUtil.sanitizeUrl. JSX cannot execute unsafe href schemes through the previous raw value on these paths. Source edits alone do not update a prebuilt frontend bundle; other generatorURL consumers were not exhaustively audited.
- **1043 — acceptable rune-count correction.** Valid U+FFFD now increments the count and triggers truncation; invalid single-byte UTF-8 keeps the existing discard path. Existing test covers both forms, multibyte runes, zero and unlimited limits. No test execution claimed.
- **1044 — acceptable scoped log redaction.** Removes full provider configuration from a log while preserving provider creation and its log event. No behavior changes beyond diagnostic detail.
- **1045 — plausible lazy-allocation mitigation with deliberate representation change.** Metadata is validated without creating one Property per field; accessors materialize on demand and internal Item carries Metadata through New, Parse, Member(s), SetMember and String. It preserves nonempty raw representation rather than always canonicalizing through Property.String; it now tolerates empty semicolon elements. Existing tests exercise key transfers but do not prove full previous canonical-string compatibility. Properties() still allocates when explicitly called; that is the intended boundary.
- **1046 — acceptable bounded decompression backport.** CopyN permits max(250000, 10*compressed bytes), with one sentinel byte to detect excess; truncated/invalid compressed streams still fail. The limit scales with compressed input, so it is not an absolute payload cap. Reader.Close is skipped on error/over-limit paths, as on old copy errors; flate reader has no external descriptor here.
- **1047 — absent.** No patch to review.
- **1048 — acceptable regression correction.** Avatar.update now forms baseURL+hash+"?" before avatarFetch appends encoded parameters. This restores the hash path and proper query boundary for the fixed configured avatar base. Included request test observes two fetches; no test execution claimed.
- **1049 — partial repair; see blocking finding above.** Malformed locked ranges now return an error before annotation lookup, rather than returning 0,0. Ordinary valid positive ranges remain supported. Nonpositive successfully parsed bounds are still unsafe under storage's sentinel convention.
- **1050 — blocked; see case-alias bypass above.** Correctly runs before merge in raw config updates and after substitution/before persistence in provisioning updates, rejects type changes while retaining secrets, and allows fresh credential replacement. The protected-field logic and older integration schema were inspected; a canonical-key-only comparison is not sufficient with struct-decoding consumers. Templated destination values and template updates also need a separate threat-model review; equality of template source is not proof of equal eventual endpoint.
- **1051 — useful legacy migration, with casing/availability limits.** Normal lowercase `url` fields migrate to encrypted base64 SecureSettings and are deleted from plain Settings; existing secure values are preserved. Migration runs before public serialization, before current-secret merge, and during input encryption; provisioning listing additionally redacts historical plaintext URLs. Migration is in memory until a save, so this is not database-at-rest cleanup. Encryption failure now can fail read/merge paths. Case aliases such as uppercase `URL` are not migrated/redacted by the exact-key map lookup even though receiver structs accept them, so historical noncanonical plaintext fields require consideration alongside 1050's normalization fix. Existing migration test covers canonical spelling only.
- **1052 — acceptable production entropy improvement with residual assumption.** newMaskKey uses crypto/rand.Reader through io.ReadFull rather than math/rand.Uint32, and returns all four random bytes to existing client frame writers. No new test changes. Read errors are deliberately discarded, matching the stated upstream backport; on an error-returning reader the result can contain zero/partial bytes. This is not a fail-closed entropy-failure implementation, but normal platform crypto/rand entropy removes the predictable PRNG issue. Upstream commit identity/advisory match was not independently fetched during this read-only source review.


# Independent SAST patch review

Reviewed 2026-12-01 against `/private/tmp/grafana-verify-20261130-cves/grafana-10.2.6`. Read all hunks of every existing PATCH/2000–2020 patch, including bundled tests; followed relevant final-code callers and guards. No source, patch, or matrix edits. Patch 2018 is absent. This is a source review, not a fresh SAST scan or proof that all markers are closed.

## Actionable findings

1. **P1 — Missing prepared fix, DEP-0173.** Final `vendor/github.com/urfave/cli/v2/command.go:240` still resolves `dc := cCtx.App.Command(cCtx.App.DefaultCommand)` and immediately evaluates `len(dc.Subcommands)`. An absent configured default command returns nil. No 2000–2020 patch modifies this file; no other PATCH file contains the claimed `cli-default-command.patch` change. Matrix status `confirmed_fixed_candidate` accurately remains unclosed; evidence claiming a prepared artifact is not integration evidence. Integrate and verify the actual fix or explicitly leave the finding open.
2. **P2 — Patch2004 converts a recovered failure into an empty HTTP 200.** In `pkg/middleware/recovery.go:174`, absence of `ReqContext` now skips both JSON and HTML response branches. The code has already verified the response is unwritten. Recovery consumes the panic and returns normally without writing status, so net/http completes a successful empty response. Add a plain HTTP 500 fallback using the available response writer when `ctx == nil`. The nil dereference is removed but error-response behavior is incomplete.
3. **P2 — Patch2011 silently truncates Azure resource identity.** `buildResourceURI` breaks when resource names run out, then returns the partial path with nil error. For namespace `Microsoft.Compute/virtualMachines/extensions` and resource `vm1`, the returned target is the parent VM instead of the requested extension. A missing first name yields a provider-only path. Return an explicit mismatched-resource error (after the existing Storage/default normalization) instead of issuing a different request. This is a bad-input handling defect, not evidence that valid complete resource paths regress.
4. **P2 — Patch2015 assumes MustMap always returns writable storage.** `frontendsettings.go` sets `dsDTO.JSONData = ds.JsonData.MustMap()` when the wrapper is nonnil; `simplejson.MustMap()` returns its nil default for JSON null/non-object. The new direct assignment `dsDTO.JSONData["directUrl"] = ds.URL` therefore panics for a Prometheus source with a nonnil null/scalar/array wrapper, whereas the old `Json.Set` returned without writing when Map() failed. Ensure the DTO map is nonnil after extraction. The originally reported nil-wrapper case is fixed; a general nil-map-safety closure is not justified.

## Per-patch verdicts

| Patch | Verdict | Review evidence / limits |
|---|---|---|
| 2000 | Accept for reported nil receiver | OrgID is obtained within the same nonnil/non-IsNil identity guard as UserID. Valid identity behavior unchanged; absent identity uses zero organization. Related preference error fallthrough is separately fixed in 2015. |
| 2001 | Accept, small API caveat | Deferred close covers both write failures and success. Sole production caller only uses Name(); existing tests reopen by path, so returning closed *os.File does not break these callers. Close errors are ignored and signature misleading; prefer name return/explicit close in future, not a demonstrated current regression. |
| 2002 | Accept | Empty average remains NaN, matching prior 0/0 IEEE result; avoids flagged zero divisor. Nonempty Sum behavior unchanged. This is explicit behavior rather than new security protection. |
| 2003 | Accept scoped guard | Skips indexing a nil metric-name pointer. It does not filter unnamed families from returned slice or guard nil family objects; do not describe it as full validation of arbitrary Gatherer output. |
| 2004 | Changes requested | Nil dereference removed but missing-context panic returns implicit successful response; finding 2. |
| 2005 | Accept | Nil dashboard Data leaves existing slug unchanged instead of panicking. Ordinary slug calculation unchanged; not a guard for nil Dashboard receiver. |
| 2006 | Accept in final sequence | Nil cfg safely returns no LDAP configuration. Original redundant nested branch is simplified by 2019; final code is `cfg == nil || !cfg.LDAPAuthEnabled`. |
| 2007 | Accept | Missing Alertmanager Config/Original is rejected before YAML dereference. Valid status deserialization unchanged. |
| 2008 | Accept | Workspace-list response Body is closed locally on all exits; distinct returned workspace response remains owned by caller. Renaming prevents accidentally closing the returned response. |
| 2009 | Accept | Allocates optional AzureTraces before setting link-specific fields. Existing nonnil query metadata is preserved. |
| 2010 | Accept | Nil legacy Filter now retains the existing dimension object instead of dereferencing; modern Filters and explicit legacy values retain prior conversion. |
| 2011 | Changes requested | Prevents index panic by returning an incomplete target as success; finding 3. |
| 2012 | Accept with 2015 | rspErr avoids dereferencing an uninitialized response on iterator failure. Empty field guards protect helper indexing; 2015 supplies outer response/series shape guards. |
| 2013 | Accept production change | Correctly marks linkable object sources EXTERNAL_OBJECT rather than unrelated sources in both bundled node-gyp versions. Two tests are already included; do not claim the patch set contains no added regression tests. |
| 2014 | Accept inspected hunks | cpuid corrects L1D assignment and recognizes zero initialized Intel caches; JWT checks actual sign error; pq closes failed deadline connection; ANTLR checks corresponding symbolic table; JMESPath rejects boundary rune before fixed-array indexing; Azure/OpenAPI propagate the actual error; OpenAPI title preserves description; PDF compares fill/text color; proto rejects missing range start; zstd diagnostic prints t. These are narrow changes. Missing urfave fix is not part of this patch despite matrix provenance claim. |
| 2015 | Changes requested / otherwise scoped | DirectUrl nil-map regression in finding 4. Remaining hunks propagate errors, validate metadata/legacy query shapes and response fields, correct diagnostics/shadowing, bound allocation hints, and restore intended Redis-cache selection. Redis change enables previously dead distributed-cache behavior and deserves HA integration coverage; no new cache correctness proof here. Elasticsearch malformed top metrics are silently omitted by explicit design. WebDAV validates constructors, not arbitrary package-local struct mutation. |
| 2016 | Accept scoped changes | mime formatter encodes filename as one parameter; reset nil-rule guard removes dereference but intentionally performs no deletion without a key; stored public-dashboard date parse failures now surface and caller checks error; CloudWatch rejects unknown IDs; simulations reject NaN/Inf and return HTTP500 on marshal error. Valid time ranges retain epoch conversion. Existing query tests updated for signature change. |
| 2017 | Accept scoped changes | Arrow casts unwrapped storage type; CUE validates string literal errors, decimal finiteness, zero Bytes/Reader, stat failures and typed-nil conversion; JWT returns false on Number parse errors; OpenAPI skips failed group; xorm propagates metadata errors/rejects missing update table; bluge nil snapshot returns established ErrClosed; no-listener Kubernetes lifecycle receives closed completion channels. Bluge guard does NOT solve concurrent Close/Batch deadlocks or all write-after-close cases; it closes only reported snapshot dereference. JWT change does not add blanket validation for programmatically supplied float64 NaN/Inf. |
| 2018 | Absent | No patch with this number exists. A gap is not itself a defect; do not list as applied. |
| 2019 | Accept cleanup | Removed errors are either never assigned or already checked before the switch/loop. Recursive library-panel context was unused. Actual iterator error checks remain at loop entry. No claim that all malformed-array semantics have been reworked. |
| 2020 | Accept source fix | MigrateWAL has named err result: returning Wrap(decErr) both propagates decoder failure and makes deferred cleanup observe failure. Independent callback write error remains checked afterward. No new corrupt-WAL runtime test run in this review. |

## Verification

- Source review includes callers for conflict file generation, recovery output, Azure resource URI construction, final InfluxQL guards, CUE kind/runtime paths, Arrow extension storage, cpuid initialization, and WAL named-return cleanup.
- Existing `pkg/expr/mathexp` tests passed in this review with Go 1.27.4 and writable cache.
- Root reviewer separately reports middleware, LDAP, librarypanels, InfluxQL converter, and Prometheus converter existing tests passing; these are reported results, not independently rerun evidence here.
- Initial test attempt hit sandbox denial of default Go cache and vendor package-selection failures. Retried first-party tests with GOCACHE=/private/tmp/grafana-go-cache; remaining results are recorded below if available. No new tests written.
- Unit tests passing do not invalidate missing-context HTTP status or incomplete Azure identity findings; their triggering paths need explicit coverage if fixed.

## Audit closure / mapping

The matrix has 108 `confirmed*` rows: 50 confirmed_bug, 28 confirmed_cleanup, 11 confirmed_fixed_candidate, 19 confirmed_bug_patch_prepared. None of these names means verified closure. Forty-two rows reference nonexistent `firstparty-runtime-and-diagnostics.patch`; their changes are generally in 2015. Dependency rows generally lack a concrete `patch` field, even when evidence names intermediate artifacts. Normalize to actual numbered artifacts and retain separate validation evidence; do not mass-relabel as closed based solely on zero pending.

Per-row mapping below is a source-change mapping, not a blanket final disposition. IDs 38 and 487 are fixed at their callees (2015 converter, 2016 state manager). DEP-0173 remains genuinely unmapped/unfixed. Row 17 has the residual nonnil-wrapper/nil-map concern above. Rows mapping to 2017 bluge should retain its explicit limited scope. Cleanup rows are not security vulnerabilities and should have an intentional-cleanup disposition if the audit schema permits it.

| Finding | Current status | Concrete numbered patch mapping |
|---|---|---|
| 4 | confirmed_bug | 2015 |
| DEP-0024 | confirmed_fixed_candidate | 2014 |
| DEP-0029 | confirmed_fixed_candidate | 2014 |
| DEP-0031 | confirmed_bug_patch_prepared | 2014 |
| 6 | confirmed_bug | 2015 |
| 8 | confirmed_bug | 2015 |
| 10 | confirmed_bug | 2015 |
| DEP-0042 | confirmed_fixed_candidate | 2014 |
| DEP-0048 | confirmed_fixed_candidate | 2014 |
| DEP-0057 | confirmed_fixed_candidate | 2014 |
| DEP-0061 | confirmed_bug_patch_prepared | 2020 |
| DEP-0062 | confirmed_fixed_candidate | 2014 |
| 12 | confirmed_bug | 2015 |
| DEP-0084 | confirmed_bug_patch_prepared | 2017 |
| 15 | confirmed_bug | 2015 |
| 17 | confirmed_bug | 2015 |
| 18 | confirmed_bug | 2015 |
| 19 | confirmed_bug | 2015 |
| DEP-0089 | confirmed_fixed_candidate | 2014 |
| 20 | confirmed_bug | 2015 |
| 22 | confirmed_bug | 2015 |
| 23 | confirmed_bug | 2012, 2015, 2019 |
| 36 | confirmed_bug | 2015 |
| 38 | confirmed_bug | 2015 (converter callee) |
| 73 | confirmed_bug | 2015 |
| 102 | confirmed_bug | 2015 |
| 106 | confirmed_bug | 2015 |
| 112 | confirmed_bug | 2015 |
| 125 | confirmed_bug | 2015 |
| 126 | confirmed_bug | 2015 |
| DEP-0184 | confirmed_bug_patch_prepared | 2017 |
| DEP-0219 | confirmed_bug_patch_prepared | 2017 |
| DEP-0227 | confirmed_bug_patch_prepared | 2017 |
| DEP-0228 | confirmed_bug_patch_prepared | 2017 |
| 158 | confirmed_bug | 2015 |
| DEP-0234 | confirmed_bug_patch_prepared | 2017 |
| DEP-0247 | confirmed_bug_patch_prepared | 2017 |
| DEP-0252 | confirmed_bug_patch_prepared | 2017 |
| DEP-0261 | confirmed_fixed_candidate | 2014 |
| DEP-0274 | confirmed_fixed_candidate | 2014 |
| DEP-0373 | confirmed_fixed_candidate | 2014 |
| 200 | confirmed_cleanup | 2019 |
| 201 | confirmed_cleanup | 2012, 2015, 2019 |
| 202 | confirmed_cleanup | 2019 |
| 203 | confirmed_bug | 2015 |
| 204 | confirmed_cleanup | 2019 |
| 205 | confirmed_cleanup | 2019 |
| 206 | confirmed_cleanup | 2019 |
| 207 | confirmed_cleanup | 2019 |
| 208 | confirmed_cleanup | 2019 |
| 209 | confirmed_cleanup | 2009, 2019 |
| 210 | confirmed_cleanup | 2019 |
| 211 | confirmed_cleanup | 2019 |
| 212 | confirmed_cleanup | 2019 |
| 213 | confirmed_cleanup | 2019 |
| 238 | confirmed_bug | 2015 |
| 247 | confirmed_bug | 2016 |
| 248 | confirmed_bug | 2016 |
| 251 | confirmed_bug | 2016 |
| 257 | confirmed_bug | 2016 |
| 262 | confirmed_bug | 2015 |
| DEP-0616 | confirmed_bug_patch_prepared | 2017 |
| 280 | confirmed_bug | 2015 |
| 312 | confirmed_bug | 2015 |
| 317 | confirmed_bug | 2015 |
| DEP-0639 | confirmed_bug_patch_prepared | 2017 |
| 320 | confirmed_bug | 2015 |
| 330 | confirmed_bug | 2015 |
| DEP-0643 | confirmed_bug_patch_prepared | 2017 |
| 337 | confirmed_bug | 2015 |
| 340 | confirmed_bug | 2015 |
| DEP-0660 | confirmed_bug_patch_prepared | 2017 |
| 367 | confirmed_bug | 2015 |
| 371 | confirmed_bug | 2015 |
| 372 | confirmed_bug | 2015 |
| 376 | confirmed_bug | 2015 |
| 384 | confirmed_bug | 2015 |
| 425 | confirmed_bug | 2016 |
| DEP-0765 | confirmed_bug_patch_prepared | 2017 |
| 453 | confirmed_bug | 2015 |
| 458 | confirmed_bug | 2000, 2015 |
| DEP-0785 | confirmed_bug_patch_prepared | 2017 |
| 462 | confirmed_bug | 2016 |
| 463 | confirmed_bug | 2016 |
| DEP-0790 | confirmed_bug_patch_prepared | 2017 |
| 471 | confirmed_bug | 2015 |
| 472 | confirmed_bug | 2015 |
| DEP-0826 | confirmed_bug_patch_prepared | 2017 |
| DEP-0829 | confirmed_bug_patch_prepared | 2017 |
| 487 | confirmed_bug | 2016 (state manager callee) |
| 494 | confirmed_cleanup | 2019 |
| 496 | confirmed_cleanup | 2012, 2015, 2019 |
| 500 | confirmed_cleanup | 2019 |
| 501 | confirmed_cleanup | 2006, 2019 |
| 504 | confirmed_bug | 2015 |
| 506 | confirmed_cleanup | 2019 |
| 510 | confirmed_cleanup | 2019 |
| 521 | confirmed_cleanup | 2019 |
| 523 | confirmed_cleanup | 2019 |
| 526 | confirmed_bug | 2015 |
| 527 | confirmed_cleanup | 2019 |
| 529 | confirmed_cleanup | 2009, 2019 |
| 530 | confirmed_cleanup | 2019 |
| 536 | confirmed_cleanup | 2019 |
| 541 | confirmed_cleanup | 2019 |
| 542 | confirmed_cleanup | 2019 |
| 547 | confirmed_cleanup | 2019 |

Final independent test result: all four requested first-party suites passed (`pkg/expr/mathexp`, `pkg/tsdb/azuremonitor/metrics`, `pkg/tsdb/influxdb/influxql/converter`, `pkg/tsdb/influxdb/influxql/buffered`) using Go 1.27.4, `GOTOOLCHAIN=local GOWORK=off GOPROXY=off`, writable GOCACHE, `-mod=vendor -vet=off`. No production fixes made.

Coordination note: parent reviewer reopened DEP-0173 after the table snapshot. The table intentionally records reviewed input statuses; use the current matrix for subsequent state.


## Полный инвентарь файлов патчей

| Файл | Изменённых путей | Тестовых путей |
|---|---:|---:|
| PATCH/grafana.spec.patch | 1 | 0 |
| PATCH/1001-add-optional-mTLS-for-HTTPS-and-HTTP-2.patch.new | 7 | 3 |
| PATCH/1002-fix-go-mod-x-net-v0.61.0.patch.new | 2 | 0 |
| PATCH/1003-fix-CVE-2026-17183.patch.new | 2 | 1 |
| PATCH/1004-fix-CVE-2025-3415.patch.new | 3 | 0 |
| PATCH/1005-fix-CVE-2026-106472.patch.new | 3 | 1 |
| PATCH/1006-fix-CVE-2026-106475.patch.new | 1 | 0 |
| PATCH/1007-fix-CVE-2026-107365.patch.new | 2 | 1 |
| PATCH/1008-fix-CVE-2024-10452.patch.new | 1 | 0 |
| PATCH/1009-fix-CVE-2025-1088.patch.new | 2 | 0 |
| PATCH/1010-fix-CVE-2026-21720.patch.new | 3 | 1 |
| PATCH/1011-fix-CVE-2025-3454.patch.new | 2 | 1 |
| PATCH/1012-fix-CVE-2025-6023.patch.new | 1 | 0 |
| PATCH/1013-fix-CVE-2026-10601-42129.patch.new | 3 | 1 |
| PATCH/1014-fix-CVE-2026-14199.patch.new | 2 | 1 |
| PATCH/1015-fix-CVE-2026-21722.patch.new | 1 | 0 |
| PATCH/1016-fix-CVE-2026-21727.patch.new | 1 | 0 |
| PATCH/1017-fix-CVE-2026-28376.patch.new | 1 | 0 |
| PATCH/1018-fix-CVE-2026-28379.patch.new | 1 | 0 |
| PATCH/1019-fix-CVE-2026-28383.patch.new | 2 | 1 |
| PATCH/1020-fix-CVE-2026-33378.patch.new | 5 | 0 |
| PATCH/1021-fix-CVE-2026-33381.patch.new | 1 | 0 |
| PATCH/1022-update-golang-x-text-0.41.0.patch.new | 2 | 0 |
| PATCH/1023-update-cloudflare-circl-1.6.3.patch.new | 2 | 0 |
| PATCH/1024-update-goxmldsig-1.6.1.patch.new | 2 | 0 |
| PATCH/1025-update-x-crypto-0.59.0-go-github-v73.patch.new | 5 | 2 |
| PATCH/1026-update-go-jose-v4.1.9.patch.new | 28 | 8 |
| PATCH/1027-update-go-deps-vendor.patch.new | 2 | 0 |
| PATCH/1028-fix-CVE-2026-79656.patch.new | 4 | 0 |
| PATCH/1029-fix-CVE-2026-93294.patch.new | 2 | 0 |
| PATCH/1030-fix-CVE-2026-88858.patch.new | 2 | 0 |
| PATCH/1031-fix-CVE-2026-88967.patch.new | 1 | 0 |
| PATCH/1032-fix-CVE-2026-28380.patch.new | 1 | 0 |
| PATCH/1033-fix-CVE-2026-28374.patch.new | 1 | 0 |
| PATCH/1034-fix-CVE-2026-82014.patch.new | 4 | 1 |
| PATCH/1035-fix-CVE-2026-102589.patch.new | 1 | 0 |
| PATCH/1036-fix-CVE-2026-9703.patch.new | 2 | 0 |
| PATCH/1037-fix-CVE-2024-11741.patch.new | 3 | 0 |
| PATCH/1038-vendor-patch-removed-backend-crypto.patch.new | 27 | 0 |
| PATCH/1039-fix-CVE-2026-21723-template-limit.patch.new | 3 | 0 |
| PATCH/1040-vendor-fix-CVE-2024-8986-sdk-build-info.patch.new | 2 | 0 |
| PATCH/1041-fix-jwt-v5-CVE-2025-30204.patch.new | 2 | 1 |
| PATCH/1042-fix-CVE-2026-17033-alert-source-url.patch.new | 2 | 0 |
| PATCH/1043-fix-CVE-2026-128085-otel-attribute-limit.patch.new | 2 | 1 |
| PATCH/1044-fix-CVE-2026-81870-otel-config-log.patch.new | 1 | 0 |
| PATCH/1045-fix-CVE-2026-128086-otel-lazy-baggage.patch.new | 3 | 1 |
| PATCH/1046-limit-square-go-jose-v2-decompression.patch.new | 2 | 1 |
| PATCH/1048-fix-avatar-request-hash-regression.patch.new | 2 | 1 |
| PATCH/1049-fix-CVE-2026-21722-fail-closed-time-range.patch.new | 3 | 2 |
| PATCH/1050-fix-CVE-2025-12141-protect-retained-secret-destinations.patch.new | 4 | 1 |
| PATCH/1051-fix-legacy-DingDing-VictorOps-secret-URLs.patch.new | 4 | 1 |
| PATCH/1052-fix-GO-2026-6278-websocket-mask.patch.new | 1 | 0 |
| PATCH/2000.SAST-pkg.api.login.go.patch.new | 1 | 0 |
| PATCH/2001.SAST-pkg.cmd.grafana-cli.commands.conflict_user_command.go.patch.new | 1 | 0 |
| PATCH/2002.SAST-pkg.expr.mathexp.reduce.go.patch.new | 1 | 0 |
| PATCH/2003.SAST-pkg.infra.metrics.service.go.patch.new | 1 | 0 |
| PATCH/2004.SAST-pkg.middleware.recovery.go.patch.new | 1 | 0 |
| PATCH/2005.SAST-pkg.services.dashboards.models.go.patch.new | 1 | 0 |
| PATCH/2006.SAST-pkg.services.ldap.settings.go.patch.new | 1 | 0 |
| PATCH/2007.SAST-pkg.services.ngalert.api.tooling.definitions.alertmanager.go.patch.new | 1 | 0 |
| PATCH/2008.SAST-pkg.tsdb.azuremonitor.azuremonitor.go.patch.new | 1 | 0 |
| PATCH/2009.SAST-pkg.tsdb.azuremonitor.loganalytics.azure-log-analytics-datasource.go.patch.new | 1 | 0 |
| PATCH/2010.SAST-pkg.tsdb.azuremonitor.metrics.migrations.go.patch.new | 1 | 0 |
| PATCH/2011.SAST-pkg.tsdb.azuremonitor.metrics.url-builder.go.patch.new | 1 | 0 |
| PATCH/2012.SAST-pkg.tsdb.influxdb.influxql.converter.converter.go.patch.new | 1 | 0 |
| PATCH/2013.SAST-node-gyp-cmake-external-objects.patch.new | 4 | 0 |
| PATCH/2014.SAST-vendor-runtime-errors.patch.new | 21 | 10 |
| PATCH/2015.SAST-firstparty-runtime-errors.patch.new | 40 | 12 |
| PATCH/2016.SAST-firstparty-validation-and-time-ranges.patch.new | 11 | 6 |
| PATCH/2017.SAST-vendor-result-validation.patch.new | 12 | 0 |
| PATCH/2019.SAST-remove-redundant-error-checks.patch.new | 8 | 0 |
| PATCH/2020.SAST-prometheus-wal-decode-error.patch.new | 1 | 0 |
| SOURCES/0001-update-grafana-cli-script-with-distro-specific-paths.patch | 1 | 0 |
| SOURCES/0002-add-manpages.patch | 2 | 0 |
| SOURCES/0003-update-default-configuration.patch | 2 | 0 |
| SOURCES/0004-remove-unused-backend-dependencies.patch | 3 | 0 |
| SOURCES/0005-remove-unused-frontend-crypto.patch | 2 | 0 |
| SOURCES/0006-skip-marketplace-plugin-install-test.patch | 1 | 1 |
| SOURCES/0007-redact-weak-ciphers.patch | 1 | 0 |
| SOURCES/0008-replace-faulty-slices-sort.patch | 1 | 0 |
| SOURCES/0009-update-wrappers-and-systemd-with-distro-paths.patch | 3 | 0 |
| SOURCES/0010-remove-bcrypt-references.patch | 1 | 0 |
| SOURCES/0011-fix-dompurify-CVE.patch | 3 | 0 |
| SOURCES/0012-fix-jwt-CVE.patch | 2 | 0 |
| SOURCES/0013-fix-CVE-2025-4123.patch | 2 | 0 |
| SOURCES/0014-Fix-CVE-2026-21721.patch | 1 | 0 |
| SOURCES/0015-Fix-CVE-2026-27877.patch | 3 | 0 |
| SOURCES/0016-fix-x-net-CVE.patch | 4 | 0 |
| SOURCES/0017-fix-CVE-2026-42127.patch | 5 | 2 |
| SOURCES/0018-fix-CVE-2026-33376.patch | 1 | 0 |
| SOURCES/0019-fix-CVE-2026-33377.patch | 1 | 0 |
| SOURCES/0020-fix-CVE-2026-8609.patch | 1 | 0 |
| SOURCES/0021-fix-CVE-2026-33382.patch | 4 | 0 |
| SOURCES/1003-vendor-skip-goldenfiles-tests.patch | 1 | 0 |
