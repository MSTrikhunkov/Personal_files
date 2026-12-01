# Решение по каждому идентификатору infocves

Дата: 2026-12-01. Объект: Grafana OSS10.2.6, текущие архивы SOURCES и цепочка95 source-патчей. Документ сводит актуальную CVE-матрицу и ранее выполненные проверки; это не новая независимая проверка всех advisory и не подтверждение установленного RPM.

## Полнота и чтение отчёта

Исходный список содержит145 уникальных CVE/GO/GHSA; все145 разобраны ниже. Дополнительно включён GO-2026-6278, итого146 карточек. Повторы и алиасы в исходном списке сохранены в приложении и не выдаются за разные уникальные уязвимости. Версии из infocves описывают входной анализ, а версии в карточках — итоговый vendor.

Патчи применяются совместно в порядке спеки; отдельный файл не всегда является самостоятельным полным исправлением. Исходные архивы содержат часть обновлённых vendor-реализаций: изменение go.mod без соответствующего vendor недостаточно. Патч спеки: [grafana.spec.patch](../PATCH/grafana.spec.patch). Все95 source-патчей проверены на применение, но это не заменяет проверку бинарного выпуска.

23 записи требуют подтверждения toolchain/buildroot и2 — нового webpack. До этого их нельзя считать закрытыми в выпущенном RPM. Go/CVE алиасы входят в эти25 записей. Новые регрессионные тесты при подготовке документа не создавались.

Основы: [CVE-матрица](audit/cve-matrix.json), [проверка30 обоснований неприменимости](NONAPPLICABILITY_REVIEW_2026-12-01.md), [последующие исправления](FOLLOWUP_2026-12-01.md).

## Указатель

- [CVE-2026-78661](#cve-2026-78661)
- [CVE-2026-97045](#cve-2026-97045)
- [GO-2026-6629](#go-2026-6629)
- [CVE-2026-56851](#cve-2026-56851)
- [GO-2026-6603](#go-2026-6603)
- [CVE-2026-78659](#cve-2026-78659)
- [GO-2026-6610](#go-2026-6610)
- [CVE-2026-78660](#cve-2026-78660)
- [GO-2026-6611](#go-2026-6611)
- [CVE-2026-78669](#cve-2026-78669)
- [GO-2026-6612](#go-2026-6612)
- [CVE-2026-78663](#cve-2026-78663)
- [GO-2026-6617](#go-2026-6617)
- [CVE-2026-97032](#cve-2026-97032)
- [CVE-2026-56852](#cve-2026-56852)
- [GO-2026-5932](#go-2026-5932)
- [CVE-2026-81870](#cve-2026-81870)
- [CVE-2026-97394](#cve-2026-97394)
- [CVE-2026-100353](#cve-2026-100353)
- [CVE-2026-100352](#cve-2026-100352)
- [CVE-2026-100351](#cve-2026-100351)
- [CVE-2026-100350](#cve-2026-100350)
- [CVE-2026-100349](#cve-2026-100349)
- [CVE-2020-8911](#cve-2020-8911)
- [CVE-2020-8912](#cve-2020-8912)
- [CVE-2026-97033](#cve-2026-97033)
- [CVE-2026-97034](#cve-2026-97034)
- [CVE-2026-97035](#cve-2026-97035)
- [CVE-2026-97036](#cve-2026-97036)
- [CVE-2026-97037](#cve-2026-97037)
- [CVE-2026-97038](#cve-2026-97038)
- [CVE-2026-97039](#cve-2026-97039)
- [CVE-2026-97040](#cve-2026-97040)
- [CVE-2026-97042](#cve-2026-97042)
- [CVE-2026-97043](#cve-2026-97043)
- [CVE-2026-97054](#cve-2026-97054)
- [GHSA-32gq-x56h-299c](#ghsa-32gq-x56h-299c)
- [CVE-2024-35255](#cve-2024-35255)
- [CVE-2026-32952](#cve-2026-32952)
- [CVE-2026-111497](#cve-2026-111497)
- [CVE-2025-8556](#cve-2025-8556)
- [CVE-2026-1229](#cve-2026-1229)
- [CVE-2024-28180](#cve-2024-28180)
- [CVE-2025-27144](#cve-2025-27144)
- [CVE-2026-116585](#cve-2026-116585)
- [CVE-2026-116586](#cve-2026-116586)
- [CVE-2026-116587](#cve-2026-116587)
- [CVE-2026-34986](#cve-2026-34986)
- [CVE-2024-45339](#cve-2024-45339)
- [GHSA-w67g-5rqw-f597](#ghsa-w67g-5rqw-f597)
- [CVE-2018-18624](#cve-2018-18624)
- [CVE-2019-19499](#cve-2019-19499)
- [CVE-2020-11110](#cve-2020-11110)
- [CVE-2020-12245](#cve-2020-12245)
- [CVE-2020-12458](#cve-2020-12458)
- [CVE-2020-12459](#cve-2020-12459)
- [CVE-2020-13430](#cve-2020-13430)
- [CVE-2020-24303](#cve-2020-24303)
- [CVE-2022-31097](#cve-2022-31097)
- [CVE-2022-31107](#cve-2022-31107)
- [CVE-2022-31123](#cve-2022-31123)
- [CVE-2022-31130](#cve-2022-31130)
- [CVE-2022-35957](#cve-2022-35957)
- [CVE-2022-36062](#cve-2022-36062)
- [CVE-2022-39201](#cve-2022-39201)
- [CVE-2022-39229](#cve-2022-39229)
- [CVE-2022-39306](#cve-2022-39306)
- [CVE-2022-39307](#cve-2022-39307)
- [CVE-2022-39324](#cve-2022-39324)
- [CVE-2022-39328](#cve-2022-39328)
- [CVE-2024-10452](#cve-2024-10452)
- [CVE-2024-11741](#cve-2024-11741)
- [CVE-2024-1313](#cve-2024-1313)
- [CVE-2024-1442](#cve-2024-1442)
- [CVE-2024-6322](#cve-2024-6322)
- [CVE-2024-9264](#cve-2024-9264)
- [CVE-2025-1088](#cve-2025-1088)
- [CVE-2025-12141](#cve-2025-12141)
- [CVE-2025-3260](#cve-2025-3260)
- [CVE-2025-3415](#cve-2025-3415)
- [CVE-2025-3454](#cve-2025-3454)
- [CVE-2025-41115](#cve-2025-41115)
- [CVE-2025-41117](#cve-2025-41117)
- [CVE-2025-4123](#cve-2025-4123)
- [CVE-2025-6023](#cve-2025-6023)
- [CVE-2026-102589](#cve-2026-102589)
- [CVE-2026-10601](#cve-2026-10601)
- [CVE-2026-14199](#cve-2026-14199)
- [CVE-2026-17033](#cve-2026-17033)
- [CVE-2026-17183](#cve-2026-17183)
- [CVE-2026-21720](#cve-2026-21720)
- [CVE-2026-21721](#cve-2026-21721)
- [CVE-2026-21722](#cve-2026-21722)
- [CVE-2026-21723](#cve-2026-21723)
- [CVE-2026-21724](#cve-2026-21724)
- [CVE-2026-21727](#cve-2026-21727)
- [CVE-2026-27876](#cve-2026-27876)
- [CVE-2026-27877](#cve-2026-27877)
- [CVE-2026-27880](#cve-2026-27880)
- [CVE-2026-28374](#cve-2026-28374)
- [CVE-2026-28376](#cve-2026-28376)
- [CVE-2026-28379](#cve-2026-28379)
- [CVE-2026-28380](#cve-2026-28380)
- [CVE-2026-28383](#cve-2026-28383)
- [CVE-2026-33376](#cve-2026-33376)
- [CVE-2026-33377](#cve-2026-33377)
- [CVE-2026-33378](#cve-2026-33378)
- [CVE-2026-33380](#cve-2026-33380)
- [CVE-2026-33381](#cve-2026-33381)
- [CVE-2026-42127](#cve-2026-42127)
- [CVE-2026-42129](#cve-2026-42129)
- [CVE-2026-79656](#cve-2026-79656)
- [CVE-2026-82014](#cve-2026-82014)
- [CVE-2026-88858](#cve-2026-88858)
- [CVE-2026-88967](#cve-2026-88967)
- [CVE-2026-9029](#cve-2026-9029)
- [CVE-2026-93294](#cve-2026-93294)
- [CVE-2026-9703](#cve-2026-9703)
- [CVE-2024-8986](#cve-2024-8986)
- [CVE-2026-21728](#cve-2026-21728)
- [CVE-2026-27878](#cve-2026-27878)
- [CVE-2026-28377](#cve-2026-28377)
- [CVE-2024-6104](#cve-2024-6104)
- [CVE-2019-3826](#cve-2019-3826)
- [CVE-2026-119566](#cve-2026-119566)
- [CVE-2026-40179](#cve-2026-40179)
- [CVE-2026-42154](#cve-2026-42154)
- [CVE-2026-44903](#cve-2026-44903)
- [CVE-2025-29923](#cve-2025-29923)
- [CVE-2025-47908](#cve-2025-47908)
- [CVE-2026-33487](#cve-2026-33487)
- [CVE-2026-73500](#cve-2026-73500)
- [CVE-2026-2303](#cve-2026-2303)
- [CVE-2026-81869](#cve-2026-81869)
- [CVE-2026-56864](#cve-2026-56864)
- [CVE-2026-56865](#cve-2026-56865)
- [CVE-2025-22868](#cve-2025-22868)
- [CVE-2024-24786](#cve-2024-24786)
- [CVE-2026-106472](#cve-2026-106472)
- [CVE-2026-106475](#cve-2026-106475)
- [CVE-2026-107365](#cve-2026-107365)
- [CVE-2026-128085](#cve-2026-128085)
- [CVE-2025-30204](#cve-2025-30204)
- [CVE-2026-10084](#cve-2026-10084)
- [CVE-2026-128086](#cve-2026-128086)
- [GO-2026-6278](#go-2026-6278) — дополнение вне infocves

## CVE-2026-78661

**Вход:** infocves.txt, строки 1, 143.

**Компонент:** golang.org/x/net.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/849365), [источник 2](https://go.dev/issue/82224), [источник 3](https://groups.google.com/g/golang-announce/c/sqrs2vTx_Xs), [источник 4](https://pkg.go.dev/vuln/GO-2026-6860).

## CVE-2026-97045

**Вход:** infocves.txt, строки 2, 144.

**Компонент:** golang.org/x/net.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/855121), [источник 2](https://go.dev/issue/82622), [источник 3](https://groups.google.com/g/golang-announce/c/sqrs2vTx_Xs), [источник 4](https://pkg.go.dev/vuln/GO-2026-6866).

## GO-2026-6629

**Вход:** infocves.txt, строки 3.

**Компонент:** golang.org/x/text.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `golang.org/x/text v0.44.0`.

**Обоснование:** Alias of CVE-2026-56851; all92 vendored x/text0.44.0 files match upstream, beyond fixed0.41.0.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/text", "version": "v0.44.0", "matching_files": 92, "source": "https://proxy.golang.org/golang.org/x/text/@v/v0.44.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/793360), [источник 2](https://go.dev/issue/80112).

## CVE-2026-56851

**Вход:** infocves.txt, строки 3, 10.

**Компонент:** golang.org/x/text.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `golang.org/x/text v0.44.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/text", "version": "v0.44.0", "matching_files": 92, "source": "https://proxy.golang.org/golang.org/x/text/@v/v0.44.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/793360), [источник 2](https://go.dev/issue/80112), [источник 3](https://pkg.go.dev/vuln/GO-2026-6629).

## GO-2026-6603

**Вход:** infocves.txt, строки 4.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847185), [источник 2](https://go.dev/cl/847314), [источник 3](https://go.dev/issue/81857), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs).

## CVE-2026-78659

**Вход:** infocves.txt, строки 4.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847185), [источник 2](https://go.dev/cl/847314), [источник 3](https://go.dev/issue/81857), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs), [источник 6](https://pkg.go.dev/vuln/GO-2026-6603).

## GO-2026-6610

**Вход:** infocves.txt, строки 5.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/835145), [источник 2](https://go.dev/cl/836385), [источник 3](https://go.dev/issue/81115), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI).

## CVE-2026-78660

**Вход:** infocves.txt, строки 5.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/835145), [источник 2](https://go.dev/cl/836385), [источник 3](https://go.dev/issue/81115), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://pkg.go.dev/vuln/GO-2026-6610).

## GO-2026-6611

**Вход:** infocves.txt, строки 6.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847186), [источник 2](https://go.dev/cl/847308), [источник 3](https://go.dev/issue/81742), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs).

## CVE-2026-78669

**Вход:** infocves.txt, строки 6.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847186), [источник 2](https://go.dev/cl/847308), [источник 3](https://go.dev/issue/81742), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs), [источник 6](https://pkg.go.dev/vuln/GO-2026-6611).

## GO-2026-6612

**Вход:** infocves.txt, строки 7.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847187), [источник 2](https://go.dev/cl/847310), [источник 3](https://go.dev/issue/81743), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs).

## CVE-2026-78663

**Вход:** infocves.txt, строки 7.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847187), [источник 2](https://go.dev/cl/847310), [источник 3](https://go.dev/issue/81743), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs), [источник 6](https://pkg.go.dev/vuln/GO-2026-6612).

## GO-2026-6617

**Вход:** infocves.txt, строки 8.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847188), [источник 2](https://go.dev/cl/847313), [источник 3](https://go.dev/issue/81867), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs).

## CVE-2026-97032

**Вход:** infocves.txt, строки 8, 11.

**Компонент:** golang.org/x/net.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** All327 vendored x/net0.62.0 implementation files match upstream fixed release. Advisory ALSO covers net/http stdlib; Go1.27.4 claim needs binary/build evidence. Do not close whole identifier from x/net only. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/847188), [источник 2](https://go.dev/cl/847313), [источник 3](https://go.dev/issue/81867), [источник 4](https://groups.google.com/g/golang-announce/c/U2fTuyDJznI), [источник 5](https://groups.google.com/g/golang-announce/c/ZPwCyRUuGBs), [источник 6](https://pkg.go.dev/vuln/GO-2026-6617).

## CVE-2026-56852

**Вход:** infocves.txt, строки 9.

**Компонент:** golang.org/x/text.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `golang.org/x/text v0.44.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/text", "version": "v0.44.0", "matching_files": 92, "source": "https://proxy.golang.org/golang.org/x/text/@v/v0.44.0.zip"}

**Источники:** [источник 1](https://go.dev/issue/80142), [источник 2](https://go.dev/cl/794100), [источник 3](https://pkg.go.dev/vuln/GO-2026-5970).

## GO-2026-5932

**Вход:** infocves.txt, строки 12.

**Компонент:** golang.org/x/crypto.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `golang.org/x/crypto v0.59.0`.

**Обоснование:** Affected unmaintained x/crypto OpenPGP implementation is absent, independently of other maintained OpenPGP forks.

**Доказательства / участки кода:**

- vendor/golang.org/x/crypto/openpgp is absent; vendor/modules.txt:2030 selects x/crypto v0.59.0 and lists no openpgp package.
- Full production Go source/import search found only a documentation link in go-github/v73/git_commits.go, not an import. ProtonMail fork is a different implementation and is not declared safe by this decision.

**Источники:** [источник 1](https://pkg.go.dev/vuln/GO-2026-5932).

## CVE-2026-81870

**Вход:** infocves.txt, строки 13.

**Компонент:** go.opentelemetry.io/otel/sdk.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1044-fix-CVE-2026-81870-otel-config-log.patch.new](../PATCH/1044-fix-CVE-2026-81870-otel-config-log.patch.new).

**Итоговые версии:** `go.opentelemetry.io/otel/sdk v1.33.0`.

**Обоснование:** Removed tracer-provider diagnostic configuration values; SDK trace package tests pass.

**Доказательства / участки кода:**

- `vendor/go.opentelemetry.io/otel/sdk/trace/provider.go:114` — global.Info("TracerProvider created", "config", o)

**Источники:** [источник 1](https://github.com/open-telemetry/opentelemetry-go/security/advisories/GHSA-8wmf-6v46-5gfg), [источник 2](https://github.com/open-telemetry/opentelemetry-go/pull/8438), [источник 3](https://github.com/open-telemetry/opentelemetry-go/commit/3a1412d2b3bc4e4231fbeac2ed42117ae541bb38), [источник 4](https://github.com/open-telemetry/opentelemetry-go/releases/tag/exporters/zipkin/v1.45.0), [источник 5](https://github.com/open-telemetry/opentelemetry-go/releases/tag/sdk/v1.45.0).

## CVE-2026-97394

**Вход:** infocves.txt, строки 16.

**Компонент:** github.com/getkin/kin-openapi.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/getkin/kin-openapi v0.120.0`.

**Обоснование:** OpenAPI 3.1 nil Items decoder panic is not applicable because the affected package is absent.

**Доказательства / участки кода:**

- Advisory concerns form/multipart/array decoders in openapi3filter and starts at0.136.0; selected0.120.0 predates that support.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

**Источники:** [источник 1](https://github.com/getkin/kin-openapi/security/advisories/GHSA-p6wj-qrr4-pgh5), [источник 2](https://github.com/getkin/kin-openapi/commit/30e292371a89ca6d1f91a9553e0aa518b49f838d), [источник 3](https://github.com/getkin/kin-openapi/releases/tag/v0.143.0).

## CVE-2026-100353

**Вход:** infocves.txt, строки 17.

**Компонент:** github.com/getkin/kin-openapi.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/getkin/kin-openapi v0.120.0`.

**Обоснование:** Three remaining nil Items decoder paths is not applicable because the affected package is absent.

**Доказательства / участки кода:**

- Advisory identifies urlValuesDecoder.parseArray/buildResObj in openapi3filter; none of those implementations is shipped.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

**Источники:** [источник 1](https://github.com/getkin/kin-openapi/security/advisories/GHSA-vrcc-3ch7-hppw), [источник 2](https://github.com/getkin/kin-openapi/commit/9814d1f2b212f3508bf52296aa9e248b2122a5a9), [источник 3](https://github.com/getkin/kin-openapi/releases/tag/v0.149.0).

## CVE-2026-100352

**Вход:** infocves.txt, строки 18.

**Компонент:** github.com/getkin/kin-openapi.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/getkin/kin-openapi v0.120.0`.

**Обоснование:** Corrected rationale: OAS3.1 JSON Schema2020 validation path and its jsonschema/v6 dependency are absent; absence of openapi3filter alone is insufficient to explain this advisory.

**Доказательства / участки кода:**

- vendor/modules.txt:711 selects kin-openapi v0.120.0.
- vendor/.../kin-openapi/openapi3/schema_jsonschema_validator.go and vendor/github.com/santhosh-tekuri/jsonschema/v6 are absent; production source search has no useJSONSchema2020.
- Primary GHSA-rj39-cv6w-8wv7 identifies Schema.VisitJSON -> useJSONSchema2020 -> jsonschema/v6 numeric validation on YAML NaN/Inf. Present older openapi3 package must not be confused with that absent path.

**Источники:** [источник 1](https://github.com/getkin/kin-openapi/security/advisories/GHSA-rj39-cv6w-8wv7), [источник 2](https://github.com/getkin/kin-openapi/commit/4487f198ab8be0c37d6ca72c54f5dca4dc25270e), [источник 3](https://github.com/getkin/kin-openapi/releases/tag/v0.148.0).

## CVE-2026-100351

**Вход:** infocves.txt, строки 19.

**Компонент:** github.com/getkin/kin-openapi.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/getkin/kin-openapi v0.120.0`.

**Обоснование:** ValidationHandler encoded-path security mismatch is not applicable because the affected package is absent.

**Доказательства / участки кода:**

- Do not rely only on the stated>=0.144 range: primary advisory says earlier introduction is unknown. The security-gating ValidationHandler.Middleware implementation itself is absent.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

**Источники:** [источник 1](https://github.com/getkin/kin-openapi/security/advisories/GHSA-23vg-4cjm-66q5), [источник 2](https://github.com/getkin/kin-openapi/commit/eda80e2676e9f577ceed2dd80e64f16083edb041), [источник 3](https://github.com/getkin/kin-openapi/releases/tag/v0.147.0).

## CVE-2026-100350

**Вход:** infocves.txt, строки 20.

**Компонент:** github.com/getkin/kin-openapi.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/getkin/kin-openapi v0.120.0`.

**Обоснование:** deepObject loop-invariant regexp compilation is not applicable because the affected package is absent.

**Доказательства / участки кода:**

- Advisory locates urlValuesDecoder.DecodeObject in openapi3filter/req_resp_decoder.go; that entire package is absent.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

**Источники:** [источник 1](https://github.com/getkin/kin-openapi/security/advisories/GHSA-h4r5-mxv5-8mjc), [источник 2](https://github.com/getkin/kin-openapi/commit/d090e36b2f1c42c898ba2a687a8f6e25f5ca727f), [источник 3](https://github.com/getkin/kin-openapi/releases/tag/v0.146.0).

## CVE-2026-100349

**Вход:** infocves.txt, строки 21.

**Компонент:** github.com/getkin/kin-openapi.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/getkin/kin-openapi v0.120.0`.

**Обоснование:** ValidateResponse nil content-header schema is not applicable because the affected package is absent.

**Доказательства / участки кода:**

- The broad<=0.145 range includes0.120.0, so version alone is NOT an exclusion. The affected ValidateResponse implementation in openapi3filter is not shipped.
- vendor/modules.txt:711–717 selects kin-openapi v0.120.0, containing openapi2/openapi2conv/openapi3/routers/gorillamux only.
- vendor/github.com/getkin/kin-openapi/openapi3filter is absent. Full production .go search finds only a documentation mention in routers/types.go:17, no imports.

**Источники:** [источник 1](https://github.com/getkin/kin-openapi/security/advisories/GHSA-74vm-87hj-r66f), [источник 2](https://github.com/getkin/kin-openapi/commit/f5441d67f855ed34d975b3b85665764644ab1459), [источник 3](https://github.com/getkin/kin-openapi/releases/tag/v0.146.0).

## CVE-2020-8911

**Вход:** infocves.txt, строки 22.

**Компонент:** github.com/aws/aws-sdk-go.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/aws/aws-sdk-go v1.44.325`.

**Обоснование:** AWS S3 client-side encryption AES-CBC padding oracle implementation is not shipped.

**Доказательства / участки кода:**

- vendor/github.com/aws/aws-sdk-go/service/s3/s3crypto is absent and vendor/modules.txt has no package entry.
- Production source search finds only s3/doc_custom.go documentation references, no s3crypto import. Ordinary S3 service use does not instantiate this crypto client.

**Источники:** [источник 1](https://github.com/google/security-research/security/advisories/GHSA-f5pg-7wfw-84q9).

## CVE-2020-8912

**Вход:** infocves.txt, строки 23.

**Компонент:** github.com/aws/aws-sdk-go.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/aws/aws-sdk-go v1.44.325`.

**Обоснование:** AWS S3 client-side encryption in-band algorithm downgrade/key negotiation implementation is not shipped.

**Доказательства / участки кода:**

- vendor/github.com/aws/aws-sdk-go/service/s3/s3crypto is absent and vendor/modules.txt has no package entry.
- Production source search finds only s3/doc_custom.go documentation references, no s3crypto import. Ordinary S3 service use does not instantiate this crypto client.

**Источники:** [источник 1](https://github.com/google/security-research/security/advisories/GHSA-7f33-f4f5-xwgw).

## CVE-2026-97033

**Вход:** infocves.txt, строки 24.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862146), [источник 2](https://go.dev/issue/82577), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6858).

## CVE-2026-97034

**Вход:** infocves.txt, строки 25.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862147), [источник 2](https://go.dev/issue/82576), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6857).

## CVE-2026-97035

**Вход:** infocves.txt, строки 26.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862148), [источник 2](https://go.dev/issue/82575), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6856).

## CVE-2026-97036

**Вход:** infocves.txt, строки 27.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862149), [источник 2](https://go.dev/issue/82574), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6855).

## CVE-2026-97037

**Вход:** infocves.txt, строки 28.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862150), [источник 2](https://go.dev/issue/82573), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6854).

## CVE-2026-97038

**Вход:** infocves.txt, строки 29.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862151), [источник 2](https://go.dev/issue/82572), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6853).

## CVE-2026-97039

**Вход:** infocves.txt, строки 30.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862152), [источник 2](https://go.dev/issue/82571), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6852).

## CVE-2026-97040

**Вход:** infocves.txt, строки 31.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862153), [источник 2](https://go.dev/issue/82570), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6851).

## CVE-2026-97042

**Вход:** infocves.txt, строки 32.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862155), [источник 2](https://go.dev/issue/82568), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6849).

## CVE-2026-97043

**Вход:** infocves.txt, строки 33.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** CNA describes BUILD-TIME toolchain issue, not generally Grafana runtime stdlib. Claimed Go1.27.4 is fixed but no Koji buildroot logs/toolchain artifact or binary evidence provided; Darwin-only97036 is not Linux runtime applicable. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862156), [источник 2](https://go.dev/issue/82567), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6848).

## CVE-2026-97054

**Вход:** infocves.txt, строки 34.

**Компонент:** stdlib.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `pending_build_evidence`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Обоснование:** Runtime net/http fix requires Go1.26.11/1.27.4. Changelog claims1.27.4 but shipped RPM binary/build evidence absent. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Источники:** [источник 1](https://go.dev/cl/862185), [источник 2](https://go.dev/issue/82563), [источник 3](https://groups.google.com/g/golang-announce/c/iY8TY0wWgbM), [источник 4](https://pkg.go.dev/vuln/GO-2026-6859).

## GHSA-32gq-x56h-299c

**Вход:** infocves.txt, строки 35.

**Компонент:** filippo.io/age.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `filippo.io/age v1.2.1`.

**Обоснование:** Affected age plugin/CLI process-launch path is absent; selected age version is also1.2.1.

**Доказательства / участки кода:**

- vendor/filippo.io/age/plugin and vendor/filippo.io/age/cmd are absent; no plugin imports.
- vendor/modules.txt:113–118 lists age v1.2.1 and only core encryption/internal support packages. Advisory scopes arbitrary execution to plugin identity/recipient names and CLI/plugin constructors.

**Источники:** [источник 1](https://github.com/FiloSottile/age/security/advisories/GHSA-32gq-x56h-299c), [источник 2](https://github.com/FiloSottile/age/commit/482cf6fc9babd3ab06f6606762aac10447222201), [источник 3](https://github.com/str4d/rage/security/advisories/GHSA-4fg7-vxc8-qx5w), [источник 4](https://github.com/advisories/GHSA-32gq-x56h-299c).

## CVE-2024-35255

**Вход:** infocves.txt, строки 36.

**Компонент:** github.com/Azure/azure-sdk-for-go/sdk/azidentity.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_security_files_verified`.

**Итоговые версии:** `github.com/Azure/azure-sdk-for-go/sdk/azidentity v1.6.0`.

**Обоснование:** Fixed by azidentity v1.6.0 (GO-2024-2918 fixes versions before1.6.0). go.mod, vendor/modules.txt and version.go agree. Rechecked managed_identity_client.go: Arc expected directory, .key suffix and4096-byte size checks present; source archive member equals final file. Component is present, so classify as fixed, not feature-absence non-applicability. Additional patch unnecessary; installed RPM requires build provenance.

**Доказательства / участки кода:**

- DOCS/audit/CVE-2024-35255-verification.json

**Источники:** [источник 1](https://pkg.go.dev/vuln/GO-2024-2918), [источник 2](https://github.com/Azure/azure-sdk-for-go/commit/50774cd9709905523136fb05e8c85a50e8984499), [источник 3](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-35255).

## CVE-2026-32952

**Вход:** infocves.txt, строки 37.

**Компонент:** github.com/Azure/go-ntlmssp.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_security_files_verified`.

**Итоговые версии:** `github.com/Azure/go-ntlmssp v0.1.1`.

**Обоснование:** Azure/go-ntlmssp0.1.1 challenge/security-buffer files match fixed upstream. Only nlmp.go differs for distro crypto adaptation; not the malformed challenge bounds implementation.

**Источники:** [источник 1](https://github.com/Azure/go-ntlmssp/security/advisories/GHSA-pjcq-xvwq-hhpj), [источник 2](https://github.com/Azure/go-ntlmssp/releases/tag/v0.1.1).

## CVE-2026-111497

**Вход:** infocves.txt, строки 38.

**Компонент:** github.com/andybalholm/brotli.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/andybalholm/brotli v1.2.7`.

**Обоснование:** CNA references Go port v1.2.7 release. Upstream release explicitly ports Google Brotli security commit0ed4268a; all76 vendored implementation files match v1.2.7 byte-for-byte.

**Проверка содержимого из матрицы:** {"module": "github.com/andybalholm/brotli", "version": "v1.2.7", "matching_files": 76, "source": "https://proxy.golang.org/github.com/andybalholm/brotli/@v/v1.2.7.zip"}

**Источники:** [источник 1](https://github.com/andybalholm/brotli/releases/tag/v1.2.7), [источник 2](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases#nodejs-brotli-decoder-out-of-bounds-write-permits-remote-code-execution-cve-2026-111497---high).

## CVE-2025-8556

**Вход:** infocves.txt, строки 39.

**Компонент:** github.com/cloudflare/circl.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/cloudflare/circl v1.6.3`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/cloudflare/circl", "version": "v1.6.3", "matching_files": 67, "source": "https://proxy.golang.org/github.com/cloudflare/circl/@v/v1.6.3.zip"}

**Источники:** [источник 1](https://access.redhat.com/security/cve/CVE-2025-8556), [источник 2](https://bugzilla.redhat.com/show_bug.cgi?id=2371624), [источник 3](https://github.com/cloudflare/circl), [источник 4](https://github.com/cloudflare/circl/security/advisories/GHSA-2x5j-vhc8-9cwm), [источник 5](https://github.com/cloudflare/circl/tree/v1.6.1).

## CVE-2026-1229

**Вход:** infocves.txt, строки 40.

**Компонент:** github.com/cloudflare/circl.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/cloudflare/circl v1.6.3`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/cloudflare/circl", "version": "v1.6.3", "matching_files": 67, "source": "https://proxy.golang.org/github.com/cloudflare/circl/@v/v1.6.3.zip"}

**Источники:** [источник 1](https://github.com/cloudflare/circl).

## CVE-2024-28180

**Вход:** infocves.txt, строки 41, 137.

**Компонент:** github.com/go-jose/go-jose/v3, gopkg.in/square/go-jose.v2.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1046-limit-square-go-jose-v2-decompression.patch.new](../PATCH/1046-limit-square-go-jose-v2-decompression.patch.new).

**Итоговые версии:** `gopkg.in/square/go-jose.v2 v2.6.0`.

**Обоснование:** Bounded DEFLATE output in square/go-jose.v2 using upstream v2.6.3 limit; native bomb and valid-boundary regressions pass. go-jose/v4 already verified fixed.

**Доказательства / участки кода:**

- `vendor/gopkg.in/square/go-jose.v2/compression.go` — {"path": "vendor/gopkg.in/square/go-jose.v2/compression.go", "observation": "absent"}

**Источники:** [источник 1](https://github.com/go-jose/go-jose/security/advisories/GHSA-c5q2-7r4c-mv6g), [источник 2](https://github.com/go-jose/go-jose/commit/0dd4dd541c665fb292d664f77604ba694726f298), [источник 3](https://github.com/go-jose/go-jose/commit/add6a284ea0f844fd6628cba637be5451fe4b28a), [источник 4](https://github.com/go-jose/go-jose/commit/f4c051a0653d78199a053892f7619ebf96339502), [источник 5](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/XJDO5VSIAOGT2WP63AXAAWNRSVJCNCRH/), [источник 6](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/KXKGNCRU7OTM5AHC7YIYBNOWI742PRMY/), [источник 7](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/I6MMWFBOXJA6ZCXNVPDFJ4XMK5PVG5RG/), [источник 8](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/UJO2U5ACZVACNQXJ5EBRFLFW6DP5BROY/), [источник 9](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/UG5FSEYJ3GP27FZXC5YAAMMEC5XWKJHG/), [источник 10](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/IJ6LAJJ2FTA2JVVOACCV5RZTOIZLXUNJ/), [источник 11](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/JNPMXL36YGS3GQEVI3Q5HKHJ7YAAQXL5/), [источник 12](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/MSOMHDKRPU3A2JEMRODT2IREDFBLVPGS/), [источник 13](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/GD2GSBQTBLYADASUBHHZV2CZPTSLIPQJ/).

## CVE-2025-27144

**Вход:** infocves.txt, строки 42.

**Компонент:** github.com/go-jose/go-jose/v3.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Патч миграции:** [1026-update-go-jose-v4.1.9.patch.new](../PATCH/1026-update-go-jose-v4.1.9.patch.new).

**Итоговая зависимость:** `github.com/go-jose/go-jose/v4 v4.1.9`; уязвимая ветка v3 удалена.

**Обоснование:** Requested go-jose/v3 is removed and replaced by v4.1.9; all29 vendored v4 implementation files match upstream. Square/v2 exposure tracked separately under CVE-2024-28180.

**Доказательства / участки кода:**

- `vendor/modules.txt:730` — # github.com/go-jose/go-jose/v4 v4.1.9
- `vendor/modules.txt:732` — github.com/go-jose/go-jose/v4
- `vendor/modules.txt:733` — github.com/go-jose/go-jose/v4/cipher
- `vendor/modules.txt:734` — github.com/go-jose/go-jose/v4/json
- `vendor/modules.txt:735` — github.com/go-jose/go-jose/v4/jwt
- `vendor/modules.txt:2383` — # gopkg.in/square/go-jose.v2 v2.6.0
- `vendor/modules.txt:2385` — gopkg.in/square/go-jose.v2
- `vendor/modules.txt:2386` — gopkg.in/square/go-jose.v2/cipher

**Источники:** [источник 1](https://github.com/go-jose/go-jose/security/advisories/GHSA-c6gw-w398-hv78), [источник 2](https://github.com/go-jose/go-jose/commit/99b346cec4e86d102284642c5dcbe9bb0cacfc22), [источник 3](https://github.com/go-jose/go-jose/releases/tag/v4.0.5).

## CVE-2026-116585

**Вход:** infocves.txt, строки 43.

**Компонент:** github.com/go-jose/go-jose/v3.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Патч миграции:** [1026-update-go-jose-v4.1.9.patch.new](../PATCH/1026-update-go-jose-v4.1.9.patch.new).

**Итоговая зависимость:** `github.com/go-jose/go-jose/v4 v4.1.9`; уязвимая ветка v3 удалена.

**Обоснование:** Requested go-jose/v3 is removed and replaced by v4.1.9; all29 vendored v4 implementation files match upstream. Square/v2 exposure tracked separately under CVE-2024-28180.

**Доказательства / участки кода:**

- `vendor/modules.txt:730` — # github.com/go-jose/go-jose/v4 v4.1.9
- `vendor/modules.txt:732` — github.com/go-jose/go-jose/v4
- `vendor/modules.txt:733` — github.com/go-jose/go-jose/v4/cipher
- `vendor/modules.txt:734` — github.com/go-jose/go-jose/v4/json
- `vendor/modules.txt:735` — github.com/go-jose/go-jose/v4/jwt
- `vendor/modules.txt:2383` — # gopkg.in/square/go-jose.v2 v2.6.0
- `vendor/modules.txt:2385` — gopkg.in/square/go-jose.v2
- `vendor/modules.txt:2386` — gopkg.in/square/go-jose.v2/cipher

**Источники:** [источник 1](https://github.com/go-jose/go-jose/security/advisories/GHSA-4w3g-jfj2-cw2q), [источник 2](https://github.com/go-jose/go-jose/pull/292), [источник 3](https://github.com/go-jose/go-jose/commit/35883f7999e87cbd1b1f4cda07fdad8cd71c3dd6), [источник 4](https://github.com/go-jose/go-jose/commit/74114c2fa22669a2b2a296746eaa82e15566fd54), [источник 5](https://github.com/go-jose/go-jose/releases/tag/v4.1.5).

## CVE-2026-116586

**Вход:** infocves.txt, строки 44.

**Компонент:** github.com/go-jose/go-jose/v3.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Патч миграции:** [1026-update-go-jose-v4.1.9.patch.new](../PATCH/1026-update-go-jose-v4.1.9.patch.new).

**Итоговая зависимость:** `github.com/go-jose/go-jose/v4 v4.1.9`; уязвимая ветка v3 удалена.

**Обоснование:** Requested go-jose/v3 is removed and replaced by v4.1.9; all29 vendored v4 implementation files match upstream. Square/v2 exposure tracked separately under CVE-2024-28180.

**Доказательства / участки кода:**

- `vendor/modules.txt:730` — # github.com/go-jose/go-jose/v4 v4.1.9
- `vendor/modules.txt:732` — github.com/go-jose/go-jose/v4
- `vendor/modules.txt:733` — github.com/go-jose/go-jose/v4/cipher
- `vendor/modules.txt:734` — github.com/go-jose/go-jose/v4/json
- `vendor/modules.txt:735` — github.com/go-jose/go-jose/v4/jwt
- `vendor/modules.txt:2383` — # gopkg.in/square/go-jose.v2 v2.6.0
- `vendor/modules.txt:2385` — gopkg.in/square/go-jose.v2
- `vendor/modules.txt:2386` — gopkg.in/square/go-jose.v2/cipher

**Источники:** [источник 1](https://github.com/go-jose/go-jose/security/advisories/GHSA-vvm8-gf78-28g4), [источник 2](https://github.com/go-jose/go-jose/pull/290), [источник 3](https://github.com/go-jose/go-jose/commit/a31af25836222f4c45d366d6e8f9b1049dd9935a), [источник 4](https://github.com/go-jose/go-jose/releases/tag/v4.1.5).

## CVE-2026-116587

**Вход:** infocves.txt, строки 45.

**Компонент:** github.com/go-jose/go-jose/v3.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Патч миграции:** [1026-update-go-jose-v4.1.9.patch.new](../PATCH/1026-update-go-jose-v4.1.9.patch.new).

**Итоговая зависимость:** `github.com/go-jose/go-jose/v4 v4.1.9`; уязвимая ветка v3 удалена.

**Обоснование:** Requested go-jose/v3 is removed and replaced by v4.1.9; all29 vendored v4 implementation files match upstream. Square/v2 exposure tracked separately under CVE-2024-28180.

**Доказательства / участки кода:**

- `vendor/modules.txt:730` — # github.com/go-jose/go-jose/v4 v4.1.9
- `vendor/modules.txt:732` — github.com/go-jose/go-jose/v4
- `vendor/modules.txt:733` — github.com/go-jose/go-jose/v4/cipher
- `vendor/modules.txt:734` — github.com/go-jose/go-jose/v4/json
- `vendor/modules.txt:735` — github.com/go-jose/go-jose/v4/jwt
- `vendor/modules.txt:2383` — # gopkg.in/square/go-jose.v2 v2.6.0
- `vendor/modules.txt:2385` — gopkg.in/square/go-jose.v2
- `vendor/modules.txt:2386` — gopkg.in/square/go-jose.v2/cipher

**Источники:** [источник 1](https://github.com/go-jose/go-jose/security/advisories/GHSA-mgcc-cww5-fp2q), [источник 2](https://github.com/go-jose/go-jose/commit/a0111f82742fa92bceec9ede40845e73319e6230), [источник 3](https://github.com/go-jose/go-jose/releases/tag/v4.1.6).

## CVE-2026-34986

**Вход:** infocves.txt, строки 46.

**Компонент:** github.com/go-jose/go-jose/v3.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Патч миграции:** [1026-update-go-jose-v4.1.9.patch.new](../PATCH/1026-update-go-jose-v4.1.9.patch.new).

**Итоговая зависимость:** `github.com/go-jose/go-jose/v4 v4.1.9`; уязвимая ветка v3 удалена.

**Обоснование:** Requested go-jose/v3 is removed and replaced by v4.1.9; all29 vendored v4 implementation files match upstream. Square/v2 exposure tracked separately under CVE-2024-28180.

**Доказательства / участки кода:**

- `vendor/modules.txt:730` — # github.com/go-jose/go-jose/v4 v4.1.9
- `vendor/modules.txt:732` — github.com/go-jose/go-jose/v4
- `vendor/modules.txt:733` — github.com/go-jose/go-jose/v4/cipher
- `vendor/modules.txt:734` — github.com/go-jose/go-jose/v4/json
- `vendor/modules.txt:735` — github.com/go-jose/go-jose/v4/jwt
- `vendor/modules.txt:2383` — # gopkg.in/square/go-jose.v2 v2.6.0
- `vendor/modules.txt:2385` — gopkg.in/square/go-jose.v2
- `vendor/modules.txt:2386` — gopkg.in/square/go-jose.v2/cipher

**Источники:** [источник 1](https://github.com/go-jose/go-jose/security/advisories/GHSA-78h2-9frx-2jm8), [источник 2](https://pkg.go.dev/github.com/go-jose/go-jose/v4#pkg-constants).

## CVE-2024-45339

**Вход:** infocves.txt, строки 47.

**Компонент:** github.com/golang/glog.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/golang/glog v1.2.5`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/golang/glog", "version": "v1.2.5", "matching_files": 11, "source": "https://proxy.golang.org/github.com/golang/glog/@v/v1.2.5.zip"}

**Источники:** [источник 1](https://github.com/golang/glog/pull/74/commits/b8741656e406e66d6992bc2c9575e460ecaa0ec2), [источник 2](https://github.com/golang/glog/pull/74), [источник 3](https://groups.google.com/g/golang-announce/c/H-Q4ouHWyKs), [источник 4](https://owasp.org/www-community/vulnerabilities/Insecure_Temporary_File), [источник 5](https://pkg.go.dev/vuln/GO-2025-3372).

## GHSA-w67g-5rqw-f597

**Вход:** infocves.txt, строки 48.

**Компонент:** github.com/gorilla/websocket.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/gorilla/websocket v1.5.3`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/gorilla/websocket", "version": "v1.5.3", "matching_files": 15, "source": "https://proxy.golang.org/github.com/gorilla/websocket/@v/v1.5.3.zip"}

**Источники:** [источник 1](https://github.com/canolgun-commits/websocket/security/advisories/GHSA-w67g-5rqw-f597), [источник 2](https://github.com/gorilla/websocket/commit/d67f41855da42d7bccd9ef050c49f7e54e783b95), [источник 3](https://github.com/gorilla/websocket/releases/tag/v1.5.3), [источник 4](https://github.com/advisories/GHSA-w67g-5rqw-f597).

## CVE-2018-18624

**Вход:** infocves.txt, строки 49.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `public/app/plugins/panel/table-old/renderer.ts:62` — column.title = textUtil.escapeHtml(column.text.replace(regex, style.alias));
- `public/app/plugins/panel/table-old/renderer.ts:309` — const cellLinkTooltip = textUtil.escapeHtml(this.templateSrv.replace(column.style.linkTooltip, scopedVars));

**Источники:** [источник 1](https://github.com/grafana/grafana/pull/11813), [источник 2](https://security.netapp.com/advisory/ntap-20200608-0008/).

## CVE-2019-19499

**Вход:** infocves.txt, строки 50.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/tsdb/mysql/mysql.go:43` — func characterEscape(s string, escapeChar string) string {
- `pkg/tsdb/mysql/mysql.go:103` — characterEscape(dsInfo.User, ":"),
- `pkg/tsdb/mysql/mysql.go:106` — characterEscape(dsInfo.URL, ")"),
- `pkg/tsdb/mysql/mysql.go:107` — characterEscape(dsInfo.Database, "?"),

**Источники:** [источник 1](https://swarm.ptsecurity.com/grafana-6-4-3-arbitrary-file-read/), [источник 2](https://security.netapp.com/advisory/ntap-20200918-0003/).

## CVE-2020-11110

**Вход:** infocves.txt, строки 51.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `public/app/features/dashboard/components/DashNav/DashNav.tsx:88` — window.location.href = textUtil.sanitizeUrl(props.dashboard.snapshot.originalUrl);
- `public/app/features/dashboard/components/DashNav/DashNav.tsx:94` — const sanitizedUrl = new URL(textUtil.sanitizeUrl(originalUrl), config.appUrl);

**Источники:** [источник 1](https://github.com/grafana/grafana/blob/master/CHANGELOG.md), [источник 2](https://security.netapp.com/advisory/ntap-20200810-0002/).

## CVE-2020-12245

**Вход:** infocves.txt, строки 52.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `public/app/plugins/panel/table-old/renderer.ts:62` — column.title = textUtil.escapeHtml(column.text.replace(regex, style.alias));
- `public/app/plugins/panel/table-old/renderer.ts:309` — const cellLinkTooltip = textUtil.escapeHtml(this.templateSrv.replace(column.style.linkTooltip, scopedVars));

**Источники:** [источник 1](https://github.com/grafana/grafana/blob/master/CHANGELOG.md#673-2020-04-23), [источник 2](https://community.grafana.com/t/release-notes-v6-7-x/27119), [источник 3](https://github.com/grafana/grafana/pull/23816), [источник 4](https://security.netapp.com/advisory/ntap-20200511-0001/), [источник 5](http://lists.opensuse.org/opensuse-security-announce/2020-06/msg00060.html), [источник 6](http://lists.opensuse.org/opensuse-security-announce/2020-07/msg00083.html), [источник 7](http://lists.opensuse.org/opensuse-security-announce/2020-10/msg00009.html), [источник 8](http://lists.opensuse.org/opensuse-security-announce/2020-10/msg00017.html).

## CVE-2020-12458

**Вход:** infocves.txt, строки 53.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/services/sqlstore/sqlstore.go:383` — const perms = 0640
- `../grafana.spec:1051` — %attr(0750, root, %{GRAFANA_GROUP}) %dir %{_sysconfdir}/%{name}/provisioning/datasources
- `../grafana.spec:1054` — %attr(0640, root, %{GRAFANA_GROUP}) %config(noreplace) %{_sysconfdir}/%{name}/grafana.ini
- `../grafana.spec:1055` — %attr(0640, root, %{GRAFANA_GROUP}) %config(noreplace) %{_sysconfdir}/%{name}/ldap.toml
- `../grafana.spec:1058` — %attr(0750, %{GRAFANA_USER}, %{GRAFANA_GROUP}) %dir %{_sharedstatedir}/%{name}
- `../grafana.spec:1195` — - no-op: CVE-2020-12458 - fixed upstream in grafana 7.2.1, our version 10.2.6 is not affected (SQLite database file is created with 0640 permissions in pkg/services/sqlstore/sqlstore.go, package installs /var/lib/grafana as 0750 and grafana.db as 0640)
- `../grafana.spec:1198` — - no-op: CVE-2020-12459 - fixed upstream in grafana 7.2.1, our version 10.2.6 is not affected (grafana.ini and ldap.toml are installed with mode 0640 and %attr(0640) in SPECS/grafana.spec, so they are not world readable)

**Источники:** [источник 1](https://github.com/grafana/grafana/issues/8283), [источник 2](https://bugzilla.redhat.com/show_bug.cgi?id=1827765), [источник 3](https://access.redhat.com/security/cve/CVE-2020-12458), [источник 4](https://lists.fedoraproject.org/archives/list/package-announce%40lists.fedoraproject.org/message/CTQCKJZZYXMCSHJFZZ3YXEO5NUBANGZS/), [источник 5](https://lists.fedoraproject.org/archives/list/package-announce%40lists.fedoraproject.org/message/WEBCIEVSYIDDCA7FTRS2IFUOYLIQU34A/), [источник 6](https://security.netapp.com/advisory/ntap-20200518-0001/).

## CVE-2020-12459

**Вход:** infocves.txt, строки 54.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** RPM install/file manifest uses0640 for grafana.ini and ldap.toml; not world-readable.

**Доказательства / участки кода:**

- `../grafana.spec:1051` — %attr(0750, root, %{GRAFANA_GROUP}) %dir %{_sysconfdir}/%{name}/provisioning/datasources
- `../grafana.spec:1054` — %attr(0640, root, %{GRAFANA_GROUP}) %config(noreplace) %{_sysconfdir}/%{name}/grafana.ini
- `../grafana.spec:1055` — %attr(0640, root, %{GRAFANA_GROUP}) %config(noreplace) %{_sysconfdir}/%{name}/ldap.toml
- `../grafana.spec:1058` — %attr(0750, %{GRAFANA_USER}, %{GRAFANA_GROUP}) %dir %{_sharedstatedir}/%{name}
- `../grafana.spec:1195` — - no-op: CVE-2020-12458 - fixed upstream in grafana 7.2.1, our version 10.2.6 is not affected (SQLite database file is created with 0640 permissions in pkg/services/sqlstore/sqlstore.go, package installs /var/lib/grafana as 0750 and grafana.db as 0640)
- `../grafana.spec:1198` — - no-op: CVE-2020-12459 - fixed upstream in grafana 7.2.1, our version 10.2.6 is not affected (grafana.ini and ldap.toml are installed with mode 0640 and %attr(0640) in SPECS/grafana.spec, so they are not world readable)

**Источники:** [источник 1](https://github.com/grafana/grafana/issues/8283), [источник 2](https://access.redhat.com/security/cve/CVE-2020-12459), [источник 3](https://bugzilla.redhat.com/show_bug.cgi?id=1829724), [источник 4](https://src.fedoraproject.org/rpms/grafana/c/fab93d67363eb0a9678d9faf160cc88237f26277), [источник 5](https://lists.fedoraproject.org/archives/list/package-announce%40lists.fedoraproject.org/message/CTQCKJZZYXMCSHJFZZ3YXEO5NUBANGZS/), [источник 6](https://lists.fedoraproject.org/archives/list/package-announce%40lists.fedoraproject.org/message/WEBCIEVSYIDDCA7FTRS2IFUOYLIQU34A/), [источник 7](https://security.netapp.com/advisory/ntap-20200518-0004/).

## CVE-2020-13430

**Вход:** infocves.txt, строки 55.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `public/app/plugins/datasource/opentsdb/components/OpenTsdbQueryEditor.tsx:98` — value: textUtil.escapeHtml(value),
- `public/app/plugins/datasource/opentsdb/components/OpenTsdbQueryEditor.tsx:105` — value: textUtil.escapeHtml(value.text),

**Источники:** [источник 1](https://github.com/grafana/grafana/releases/tag/v7.0.0), [источник 2](https://github.com/grafana/grafana/pull/24539), [источник 3](https://security.netapp.com/advisory/ntap-20200528-0003/).

## CVE-2020-24303

**Вход:** infocves.txt, строки 56.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `public/app/plugins/panel/graph/series_overrides_ctrl.ts:85` — return textUtil.escapeHtml(series.alias);

**Источники:** [источник 1](https://github.com/grafana/grafana/blob/master/CHANGELOG.md#710-beta-1-2020-07-01), [источник 2](https://github.com/grafana/grafana/pull/25401), [источник 3](https://security.netapp.com/advisory/ntap-20201123-0002/).

## CVE-2022-31097

**Вход:** infocves.txt, строки 57.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `public/app/features/alerting/unified/components/rules/RuleDetailsActionButtons.tsx:128` — href={textUtil.sanitizeUrl(rule.annotations[Annotation.runbookURL])}

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-vw7q-p2qg-4m5f), [источник 2](https://grafana.com/docs/grafana/latest/release-notes/release-notes-9-0-3/), [источник 3](https://grafana.com/docs/grafana/next/release-notes/release-notes-8-4-10/), [источник 4](https://grafana.com/docs/grafana/latest/release-notes/release-notes-8-5-9/), [источник 5](https://security.netapp.com/advisory/ntap-20220901-0010/).

## CVE-2022-31107

**Вход:** infocves.txt, строки 58.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/services/authn/clients/oauth.go:84` — r.SetMeta(authn.MetaKeyAuthModule, c.moduleName)
- `pkg/services/authn/clients/oauth.go:144` — lookupParams := login.UserLookupParams{}

**Источники:** [источник 1](https://grafana.com/docs/grafana/next/release-notes/release-notes-8-4-10/), [источник 2](https://github.com/grafana/grafana/security/advisories/GHSA-mx47-6497-3fv2), [источник 3](https://grafana.com/docs/grafana/next/release-notes/release-notes-8-5-9/), [источник 4](https://grafana.com/docs/grafana/next/release-notes/release-notes-9-0-3/), [источник 5](https://security.netapp.com/advisory/ntap-20220901-0010/).

## CVE-2022-31123

**Вход:** infocves.txt, строки 59.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/plugins/manager/signature/manifest.go:43` — Version string            `json:"version"`
- `pkg/plugins/manager/signature/manifest.go:48` — // V2 supported fields
- `pkg/plugins/manager/signature/manifest.go:49` — ManifestVersion string                `json:"manifestVersion"`
- `pkg/plugins/manager/signature/manifest.go:56` — func (m *PluginManifest) isV2() bool {
- `pkg/plugins/manager/signature/manifest.go:57` — return strings.HasPrefix(m.ManifestVersion, "2.")
- `pkg/plugins/manager/signature/manifest.go:164` — if !manifest.isV2() {
- `pkg/plugins/manager/signature/manifest.go:171` — if manifest.Plugin != plugin.JSONData.ID || manifest.Version != plugin.JSONData.Info.Version {
- `pkg/plugins/manager/signature/manifest.go:317` — if len(m.Version) == 0 {

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-rhxj-gh46-jvw8), [источник 2](https://github.com/grafana/grafana/releases/tag/v9.1.8), [источник 3](https://security.netapp.com/advisory/ntap-20221124-0002/).

## CVE-2022-31130

**Вход:** infocves.txt, строки 60.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Auth header removal middleware clears configured authentication headers and is installed in pluginsintegration.go168; reverse proxy uses same auth header context. Historical fixed upstream release predates10.2.6.

**Доказательства / участки кода:**

- `pkg/services/pluginsintegration/clientmiddleware/clear_auth_headers_middleware.go:26` — {"path": "pkg/services/pluginsintegration/clientmiddleware/clear_auth_headers_middleware.go", "line": 26}
- `pkg/services/pluginsintegration/pluginsintegration.go:168` — {"path": "pkg/services/pluginsintegration/pluginsintegration.go", "line": 168}

**Источники:** [источник 1](https://github.com/grafana/grafana/releases/tag/v9.1.8), [источник 2](https://github.com/grafana/grafana/security/advisories/GHSA-jv32-5578-pxjc), [источник 3](https://github.com/grafana/grafana/commit/4dd56e4dabce10007bf4ba1059bf54178c35b177), [источник 4](https://github.com/grafana/grafana/commit/9da278c044ba605eb5a1886c48df9a2cb0d3885f).

## CVE-2022-35957

**Вход:** infocves.txt, строки 61.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/api/datasources.go:347` — if cfg.AuthProxyEnabled {
- `pkg/api/datasources.go:349` — if strings.HasPrefix(key, datasources.CustomHeaderName) {
- `pkg/api/datasources.go:351` — if http.CanonicalHeaderKey(header) == http.CanonicalHeaderKey(cfg.AuthProxyHeaderName) {

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-ff5c-938w-8c9q), [источник 2](https://lists.fedoraproject.org/archives/list/package-announce%40lists.fedoraproject.org/message/WYU5C2RITLHVZSTCWNGQWA6KSPYNXM2H/), [источник 3](https://security.netapp.com/advisory/ntap-20221215-0001/).

## CVE-2022-36062

**Вход:** infocves.txt, строки 62.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/services/sqlstore/migrations/accesscontrol/admin_only.go:12` — func AddAdminOnlyMigration(mg *migrator.Migrator) {
- `pkg/services/sqlstore/migrations/accesscontrol/admin_only.go:20` — func (m *adminOnlyMigrator) SQL(dialect migrator.Dialect) string {
- `pkg/services/sqlstore/migrations/accesscontrol/admin_only.go:24` — func (m *adminOnlyMigrator) Exec(sess *xorm.Session, mg *migrator.Migrator) error {
- `pkg/services/sqlstore/migrations/accesscontrol/admin_only.go:89` — removeSQL := `DELETE FROM permission WHERE scope = ? AND role_id IN(?` + strings.Repeat(", ?", len(roleIDS)-1) + `) `

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-p978-56hq-r492), [источник 2](https://security.netapp.com/advisory/ntap-20221215-0001/).

## CVE-2022-39201

**Вход:** infocves.txt, строки 63.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/util/proxyutil/proxyutil.go:49` — // ClearCookieHeader clear cookie header, except for cookies specified to be kept (keepCookiesNames) if not in skipCookiesNames.
- `pkg/util/proxyutil/proxyutil.go:50` — func ClearCookieHeader(req *http.Request, keepCookiesNames []string, skipCookiesNames []string) {
- `pkg/util/proxyutil/proxyutil.go:75` — for _, v := range skipCookiesNames {

**Источники:** [источник 1](https://github.com/grafana/grafana/releases/tag/v9.1.8), [источник 2](https://github.com/grafana/grafana/security/advisories/GHSA-x744-mm8v-vpgr), [источник 3](https://github.com/grafana/grafana/commit/b571acc1dc130a33f24742c1f93b93216da6cf57), [источник 4](https://github.com/grafana/grafana/commit/c658816f5229d17f877579250c07799d3bbaebc9).

## CVE-2022-39229

**Вход:** infocves.txt, строки 64.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/services/user/userimpl/store.go:26` — LoginConflict(ctx context.Context, login, email string, caseInsensitive bool) error
- `pkg/services/user/userimpl/store.go:94` — where := "email=? OR login=?"
- `pkg/services/user/userimpl/store.go:96` — email := usr.Email
- `pkg/services/user/userimpl/store.go:98` — where = "LOWER(email)=LOWER(?) OR LOWER(login)=LOWER(?)"
- `pkg/services/user/userimpl/store.go:101` — exists, err := sess.Where(where, email, login).Get(ret)
- `pkg/services/user/userimpl/store.go:168` — func (ss *sqlStore) CaseInsensitiveLoginConflict(ctx context.Context, login, email string) error {
- `pkg/services/user/userimpl/store.go:171` — if err := sess.Where("LOWER(email)=LOWER(?) OR LOWER(login)=LOWER(?)",
- `pkg/services/user/userimpl/store.go:172` — email, login).Find(&users); err != nil {

**Источники:** [источник 1](https://github.com/grafana/grafana/releases/tag/v9.1.8), [источник 2](https://github.com/grafana/grafana/security/advisories/GHSA-gj7m-853r-289r), [источник 3](https://github.com/grafana/grafana/commit/5644758f0c5ae9955a4e5480d71f9bef57fdce35).

## CVE-2022-39306

**Вход:** infocves.txt, строки 65.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/api/org_invite.go:75` — userQuery := user.GetUserByLoginQuery{LoginOrEmail: inviteDto.LoginOrEmail}
- `pkg/api/org_invite.go:100` — cmd.Email = inviteDto.LoginOrEmail
- `pkg/api/org_invite.go:128` — // send invite email
- `pkg/api/org_invite.go:129` — if inviteDto.SendEmail && util.IsEmail(inviteDto.LoginOrEmail) {
- `pkg/api/org_invite.go:130` — emailCmd := notifications.SendEmailCommand{
- `pkg/api/org_invite.go:131` — To:       []string{inviteDto.LoginOrEmail},
- `pkg/api/org_invite.go:134` — "Name":      util.StringsFallback2(cmd.Name, cmd.Email),
- `pkg/api/org_invite.go:136` — "Email":     c.SignedInUser.GetEmail(),

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-2x6g-h2hg-rq84), [источник 2](https://security.netapp.com/advisory/ntap-20221215-0004/).

## CVE-2022-39307

**Вход:** infocves.txt, строки 66.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/api/password.go:34` — return response.Error(http.StatusOK, "Email sent", nil)
- `pkg/api/password.go:39` — return response.Error(http.StatusOK, "Email sent", nil)
- `pkg/api/password.go:55` — return response.Success("Email sent")

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-3p62-42x7-gxg5), [источник 2](https://security.netapp.com/advisory/ntap-20221215-0004/).

## CVE-2022-39324

**Вход:** infocves.txt, строки 67.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/api/dashboard_snapshot.go:89` — func createOriginalDashboardURL(cmd *dashboardsnapshots.CreateDashboardSnapshotCommand) (string, error) {
- `pkg/api/dashboard_snapshot.go:133` — originalDashboardURL, err := createOriginalDashboardURL(&cmd)
- `pkg/api/dashboard_snapshot.go:159` — cmd.Dashboard.SetPath([]string{"snapshot", "originalUrl"}, originalDashboardURL)

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-4724-7jwc-3fpw), [источник 2](https://github.com/grafana/grafana/pull/60232), [источник 3](https://github.com/grafana/grafana/pull/60256), [источник 4](https://github.com/grafana/grafana/commit/239888f22983010576bb3a9135a7294e88c0c74a), [источник 5](https://github.com/grafana/grafana/commit/d7dcea71ea763780dc286792a0afd560bff2985c).

## CVE-2022-39328

**Вход:** infocves.txt, строки 68.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/web/macaron.go:146` — mws := make([]Middleware, len(m.mws))
- `pkg/web/macaron.go:147` — copy(mws, m.mws)

**Источники:** [источник 1](https://github.com/grafana/grafana/security/advisories/GHSA-vqc4-mpj8-jxch), [источник 2](https://security.netapp.com/advisory/ntap-20221215-0003/).

## CVE-2024-10452

**Вход:** infocves.txt, строки 69.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1008-fix-CVE-2024-10452.patch.new](../PATCH/1008-fix-CVE-2024-10452.patch.new).

**Обоснование:** RevokeInvite now fetches invite by code and checks invite.OrgID equals requester org or Grafana administrator before changing status. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/org_invite.go:204` — query := tempuser.GetTempUserByCodeQuery{Code: web.Params(c.Req)[":code"]}
- `pkg/api/org_invite.go:205` — queryResult, err := hs.tempUserService.GetTempUserByCode(c.Req.Context(), &query)
- `pkg/api/org_invite.go:207` — if errors.Is(err, tempuser.ErrTempUserNotFound) {
- `pkg/api/org_invite.go:208` — return response.Error(http.StatusNotFound, "Invite not found", nil)
- `pkg/api/org_invite.go:210` — return response.Error(http.StatusInternalServerError, "Failed to get invite", err)
- `pkg/api/org_invite.go:213` — canRevoke := c.SignedInUser.GetOrgID() == queryResult.OrgID || c.SignedInUser.GetIsGrafanaAdmin()
- `pkg/api/org_invite.go:215` — return response.Error(http.StatusForbidden, "Permission denied: not permitted to revoke invite", nil)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-10452).

## CVE-2024-11741

**Вход:** infocves.txt, строки 70.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1037-fix-CVE-2024-11741.patch.new](../PATCH/1037-fix-CVE-2024-11741.patch.new), [1051-fix-legacy-DingDing-VictorOps-secret-URLs.patch.new](../PATCH/1051-fix-legacy-DingDing-VictorOps-secret-URLs.patch.new), [1053-fix-CVE-review-followup.patch.new](../PATCH/1053-fix-CVE-review-followup.patch.new).

**Обоснование:** Corrected the original patch target to VictorOps URL; 1051 additionally migrates/redacts legacy plaintext URLs. Notifier and provisioning suites pass.

**Доказательства / участки кода:**

- `pkg/services/ngalert/api/tooling/definitions/contact_points.go:59` — URL Secret `json:"url" yaml:"url" hcl:"url"`
- `pkg/services/ngalert/notifier/alertmanager.go:391` — err := patchSettingsFromSecureSettings(ctx, integration, "url", decrypt)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-11741/).

## CVE-2024-1313

**Вход:** infocves.txt, строки 71.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/api/dashboard_snapshot.go:359` — if queryResult.OrgID != c.OrgID {

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-1313/), [источник 2](https://security.netapp.com/advisory/ntap-20240524-0008/).

## CVE-2024-1442

**Вход:** infocves.txt, строки 72.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Базовое исправление:** Grafana10.2.6; отдельного нового патча в матрице не требуется. Проверенные участки исходников/спеки перечислены ниже.

**Обоснование:** Historical fixed release predates/equal10.2.6; inspected corresponding source guard. See code anchors and authoritative advisory ranges.

**Доказательства / участки кода:**

- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:68` — return nil
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:106` — return nil, err
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:128` — return nil, err
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:146` — return nil
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:151` — return nil, err
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:158` — return nil, err
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:164` — return nil, err
- `pkg/services/accesscontrol/ossaccesscontrol/permissions_services.go:188` — return nil, err

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-1442/).

## CVE-2024-6322

**Вход:** infocves.txt, строки 73.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** ReqActions-based datasource plugin authorization feature is absent; this is stronger than the original version-only rationale.

**Доказательства / участки кода:**

- pkg/plugins/plugins.go:193–204 Route has ReqRole but no ReqActions field.
- pkg/api/pluginproxy/ds_proxy.go:315 checks ReqRole; full pkg/conf search found no ReqActions/reqActions implementation.
- Primary advisory concerns incorrectly scoped ReqActions checks introduced in11.1; the actual current route schema does not implement that mechanism.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-6322/).

## CVE-2024-9264

**Вход:** infocves.txt, строки 74.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** DuckDB command injection/file inclusion is not applicable: SQL Expressions execution feature is absent.

**Доказательства / участки кода:**

- pkg/expr/sql is absent. Case-insensitive pkg/conf search found no sqlExpressions or duckdb implementation/configuration.
- Existing SQL datasource queries and ordinary math/reduce/resample expressions are different paths, not a basis for excluding or confirming SQL Expressions. Primary advisory explicitly requires the missing feature.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-9264/).

## CVE-2025-1088

**Вход:** infocves.txt, строки 75.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исходники исправлены; необходима пересборка webpack и включение нового архива в RPM. Статус матрицы: `source_fixed_frontend_rebuild_required`.

**Патчи:** [1009-fix-CVE-2025-1088.patch.new](../PATCH/1009-fix-CVE-2025-1088.patch.new).

**Обоснование:** Both dashboard scene serializer and grid truncate titles5000 chars. Existing webpack archive source maps still have unpatched assignments; user-authorized separate frontend rebuild is required before deployment.

**Доказательства / участки кода:**

- `public/app/features/dashboard-scene/serialization/transformSaveModelToScene.ts:409` — title: panel.title?.substring(0, 5000),
- `public/app/features/dashboard/dashgrid/DashboardGrid.tsx:113` — panel.title = panel.title?.substring(0, 5000);

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-1088/).

## CVE-2025-12141

**Вход:** infocves.txt, строки 76.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1053-fix-CVE-review-followup.patch.new](../PATCH/1053-fix-CVE-review-followup.patch.new), [1050-fix-CVE-2025-12141-protect-retained-secret-destinations.patch.new](../PATCH/1050-fix-CVE-2025-12141-protect-retained-secret-destinations.patch.new).

**Обоснование:** Patch1053 rejects case-fold aliases at protected destination path segments and duplicate JSON object keys before retained-secret comparison; legacy DingDing/VictorOps URL normalization preserves effective struct-decoded value and removes aliases. Complements1050/1051. Existing notifier/provisioning tests pass; no new tests or live delivery verification.

**Доказательства / участки кода:**

- `pkg/services/ngalert/api/api_alertmanager.go:27` — defaultTestReceiversTimeout = 15 * time.Second
- `pkg/services/ngalert/api/api_alertmanager.go:28` — maxTestReceiversTimeout     = 30 * time.Second
- `pkg/services/ngalert/api/api_alertmanager.go:310` — func (srv AlertmanagerSrv) RoutePostTestReceivers(c *contextmodel.ReqContext, body apimodels.TestReceiversConfigBodyParams) response.Response {
- `pkg/services/ngalert/api/api_alertmanager.go:311` — if err := srv.crypto.ProcessSecureSettings(c.Req.Context(), c.SignedInUser.GetOrgID(), body.Receivers); err != nil {
- `pkg/services/ngalert/api/api_alertmanager.go:322` — defaultTestReceiversTimeout,
- `pkg/services/ngalert/api/api_alertmanager.go:323` — maxTestReceiversTimeout)
- `pkg/services/ngalert/api/api_alertmanager.go:334` — result, err := am.TestReceivers(ctx, body)
- `pkg/services/ngalert/api/api_alertmanager.go:342` — return response.JSON(statusForTestReceivers(result.Receivers), newTestReceiversResult(result))
- `pkg/services/ngalert/notifier/crypto.go:110` — cgmr, ok := currentReceiverMap[gr.UID]
- `pkg/services/ngalert/notifier/crypto.go:124` — receivers[i].PostableGrafanaReceivers.GrafanaManagedReceivers[j].SecureSettings[key] = encryptedValue

**Проверка:** 2026-12-01: fresh95-patch apply, existing tests; no Svace rescan

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-12141/).

## CVE-2025-3260

**Вход:** infocves.txt, строки 77.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** Affected dashboard.grafana.app API implementation is absent; current source is not the11.6 dashboard API.

**Доказательства / участки кода:**

- No dashboard.grafana.app reference in pkg/conf production source. No corresponding API group registration found by that search.
- Primary advisory explicitly scopes /apis/dashboard.grafana.app/* (v0alpha1/v1alpha1/v2alpha1) and11.6.0–11.6.1. Older ordinary dashboard REST APIs are distinct.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-3260/).

## CVE-2025-3415

**Вход:** infocves.txt, строки 78.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1004-fix-CVE-2025-3415.patch.new](../PATCH/1004-fix-CVE-2025-3415.patch.new), [1051-fix-legacy-DingDing-VictorOps-secret-URLs.patch.new](../PATCH/1051-fix-legacy-DingDing-VictorOps-secret-URLs.patch.new), [1053-fix-CVE-review-followup.patch.new](../PATCH/1053-fix-CVE-review-followup.patch.new).

**Обоснование:** Legacy DingDing/VictorOps plaintext URL values migrated into secure fields before serialization and merge; native migration tests and notifier/provisioning suites pass.

**Доказательства / участки кода:**

- `pkg/services/ngalert/notifier/alertmanager.go:357` — err := patchNewSecureFields(context.Background(), receiver, am.decryptFn)
- `pkg/services/ngalert/notifier/alertmanager.go:387` — func patchNewSecureFields(ctx context.Context, api *alertingNotify.APIReceiver, decrypt alertingNotify.GetDecryptedValueFn) error {
- `pkg/services/ngalert/notifier/alertmanager.go:388` — for _, integration := range api.Integrations {
- `pkg/services/ngalert/notifier/alertmanager.go:389` — switch integration.Type {
- `pkg/services/ngalert/notifier/alertmanager.go:391` — err := patchSettingsFromSecureSettings(ctx, integration, "url", decrypt)
- `pkg/services/ngalert/notifier/alertmanager.go:405` — func patchSettingsFromSecureSettings(ctx context.Context, integration *alertingNotify.GrafanaIntegrationConfig, key string, decrypt alertingNotify.GetDecryptedValueFn) error {
- `pkg/services/ngalert/notifier/alertmanager.go:408` — if encrypted, ok = integration.SecureSettings[key]; !ok {
- `pkg/services/ngalert/notifier/alertmanager.go:411` — decoded, err := decode(encrypted)
- `pkg/services/ngalert/notifier/alertmanager.go:415` — settings := map[string]any{}
- `pkg/services/ngalert/notifier/alertmanager.go:416` — err = json.Unmarshal(integration.Settings, &settings)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-3415).

## CVE-2025-3454

**Вход:** infocves.txt, строки 79.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1011-fix-CVE-2025-3454.patch.new](../PATCH/1011-fix-CVE-2025-3454.patch.new).

**Обоснование:** Added missing production path normalization from upstream v11.6.1 to the original test-only patch. Full pluginproxy tests pass including duplicate-slash regression.

**Доказательства / участки кода:**

- `pkg/api/pluginproxy/ds_proxy_test.go:199` — t.Run("path with slashes and user is editor", func(t *testing.T) {
- `pkg/api/pluginproxy/ds_proxy_test.go:201` — proxy, err := setupDSProxyTest(t, ctx, ds, routes, "//api//admin")
- `pkg/api/pluginproxy/ds_proxy_test.go:177` — require.NoError(t, err)
- `pkg/api/pluginproxy/ds_proxy_test.go:178` — err = proxy.validateRequest()
- `pkg/api/pluginproxy/ds_proxy_test.go:187` — require.Error(t, err)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-3454/).

## CVE-2025-41115

**Вход:** infocves.txt, строки 80.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** Enterprise SCIM identity-provisioning implementation is absent from reviewed OSS source.

**Доказательства / участки кода:**

- pkg/enterprise is absent; no enableSCIM/auth.scim production feature/configuration references found.
- SPECS/grafana.spec:21,28 selects10.2.6 upstream grafana/grafana source, not Enterprise source.
- Primary advisory requires12.x Enterprise/Cloud SCIM enabled with user_sync_enabled. This decision covers this source build, not a separately installed Enterprise binary.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-41115).

## CVE-2025-41117

**Вход:** infocves.txt, строки 81.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** Current Explore stack trace renderer treats stack text as a TextArea value, not raw HTML.

**Доказательства / участки кода:**

- public/app/features/explore/TraceView/components/TraceTimelineViewer/SpanDetail/index.tsx:357–382 passes stackTraces to a readOnly TextArea value={text}.
- The separate KeyValuesTable dangerouslySetInnerHTML occurrence is not the stack trace sink. Primary advisory lists<12.2 as unaffected; current stack path independently agrees.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-41117).

## CVE-2025-4123

**Вход:** infocves.txt, строки 82.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Патчи:** [0013-fix-CVE-2025-4123.patch](../SOURCES/0013-fix-CVE-2025-4123.patch), [1012-fix-CVE-2025-6023.patch.new](../PATCH/1012-fix-CVE-2025-6023.patch.new).

**Обоснование:** Original 0114 (renamed 1012) provides the production redirect fix: pkg/api/static/static.go is byte-identical to upstream fixed commit c7a690348df7 (SHA256 acf150f7e26772bfc48c1c2405b49f1a130551eb8a344c51fe20ff4e6748ae65). Original 0013 also enables CSP mitigation.

**Доказательства / участки кода:**

- `conf/defaults.ini:374` — content_security_policy = true
- `conf/sample.ini:367` — ;content_security_policy = true
- `pkg/api/static/static.go:1` — Byte-identical to upstream fixed file; root independently verified hash.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-4123/), [источник 2](https://grafana.com/blog/2025/05/23/grafana-security-release-medium-and-high-severity-security-fixes-for-cve-2025-4123-and-cve-2025-3580/), [источник 3](https://github.com/grafana/grafana/commit/c7a690348df7).

## CVE-2025-6023

**Вход:** infocves.txt, строки 83.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1012-fix-CVE-2025-6023.patch.new](../PATCH/1012-fix-CVE-2025-6023.patch.new).

**Обоснование:** Directory redirect normalizes path.Clean and collapses leading slash/backslash redirect prefixes before http.Redirect. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/static/static.go:162` — redirectPath := path.Clean(ctx.Req.URL.Path)
- `pkg/api/static/static.go:163` — redirectPath = fmt.Sprintf("%s/", redirectPath)
- `pkg/api/static/static.go:164` — if !strings.HasPrefix(redirectPath, "/") {
- `pkg/api/static/static.go:166` — redirectPath = fmt.Sprintf("/%s", redirectPath)
- `pkg/api/static/static.go:170` — redirectPath = rePrefix.ReplaceAllString(redirectPath, "/")
- `pkg/api/static/static.go:172` — http.Redirect(ctx.Resp, ctx.Req, redirectPath, http.StatusFound)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2025-6023/), [источник 2](https://grafana.com/blog/2025/07/17/grafana-security-release-medium-and-high-severity-fixes-for-cve-2025-6197-and-cve-2025-6023/).

## CVE-2026-102589

**Вход:** infocves.txt, строки 84.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1035-fix-CVE-2026-102589.patch.new](../PATCH/1035-fix-CVE-2026-102589.patch.new).

**Обоснование:** Renderer startup refuses renderAuthJWT feature; unsupported token authentication path cannot be enabled. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/rendering/rendering.go:50` — //nolint:staticcheck // not yet migrated to OpenFeature
- `pkg/services/rendering/rendering.go:51` — if features.IsEnabledGlobally(featuremgmt.FlagRenderAuthJWT) {
- `pkg/services/rendering/rendering.go:52` — return nil, fmt.Errorf("renderAuthJWT is not supported in Grafana 10.2.6; disable it to use cache-based render authentication")

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-102589).

## CVE-2026-10601

**Вход:** infocves.txt, строки 85.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1013-fix-CVE-2026-10601-42129.patch.new](../PATCH/1013-fix-CVE-2026-10601-42129.patch.new).

**Обоснование:** Loki decoded cleaned resource path constrained to fixed API prefix; Tempo traceID limited to hexadecimal before URL construction. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/tsdb/loki/loki.go:140` — // Reject resource paths that escape the /loki/api/v1/ prefix. neturl.Parse
- `pkg/tsdb/loki/loki.go:141` — // decodes percent-encoded segments so this catches both raw and encoded "../".
- `pkg/tsdb/loki/loki.go:142` — parsed, perr := neturl.Parse(lokiURL)
- `pkg/tsdb/loki/loki.go:144` — return sender.Send(&backend.CallResourceResponse{Status: http.StatusBadRequest})
- `pkg/tsdb/loki/loki.go:146` — if cleaned := path.Clean(parsed.Path); cleaned != "/loki/api/v1" && !strings.HasPrefix(cleaned, "/loki/api/v1/") {
- `pkg/tsdb/loki/loki.go:144` — return sender.Send(&backend.CallResourceResponse{Status: http.StatusBadRequest})
- `pkg/tsdb/tempo/trace.go:21` — var traceIDPattern = regexp.MustCompile(`^[0-9A-Fa-f]+$`)
- `pkg/tsdb/tempo/trace.go:119` — if !traceIDPattern.MatchString(traceID) {
- `pkg/tsdb/tempo/trace.go:120` — return nil, fmt.Errorf("invalid trace id")
- `pkg/tsdb/tempo/trace_test.go:15` — req, err := service.createRequest(context.Background(), &Datasource{}, "abc123", 0, 0)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-10601).

## CVE-2026-14199

**Вход:** infocves.txt, строки 86.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1014-fix-CVE-2026-14199.patch.new](../PATCH/1014-fix-CVE-2026-14199.patch.new).

**Обоснование:** Auth proxy cache hashes length-prefixed fields, removing ambiguous concatenation identity collisions. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/authn/clients/proxy.go:233` — hash := fnv.New128a()
- `pkg/services/authn/clients/proxy.go:235` — // Length-prefix each field so concatenation can't produce ambiguous field boundaries.
- `pkg/services/authn/clients/proxy.go:236` — writeField := func(v string) bool {
- `pkg/services/authn/clients/proxy.go:237` — _, err := fmt.Fprintf(hash, "%d:%s", len(v), v)
- `pkg/services/authn/clients/proxy.go:241` — if !writeField(username) {
- `pkg/services/authn/clients/proxy.go:224` — for _, k := range proxyFields {
- `pkg/services/authn/clients/proxy.go:245` — if !writeField(additional[k]) {
- `pkg/services/authn/clients/proxy_test.go:126` — func TestGetProxyCacheKey_NoCollision(t *testing.T) {
- `pkg/services/authn/clients/proxy_test.go:127` — key1, ok1 := getProxyCacheKey("admin", map[string]string{proxyFieldEmail: "admin@corp.com"})
- `pkg/services/authn/clients/proxy_test.go:128` — key2, ok2 := getProxyCacheKey("admina", map[string]string{proxyFieldEmail: "dmin@corp.com"})

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-14199).

## CVE-2026-17033

**Вход:** infocves.txt, строки 87.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исходники исправлены; необходима пересборка webpack и включение нового архива в RPM. Статус матрицы: `source_fixed_frontend_rebuild_required`.

**Патчи:** [1042-fix-CVE-2026-17033-alert-source-url.patch.new](../PATCH/1042-fix-CVE-2026-17033-alert-source-url.patch.new).

**Обоснование:** Both AlertDetails and panel alert-group links use textUtil.sanitizeUrl. Source patch supplied; separate webpack rebuild required.

**Доказательства / участки кода:**

- `public/app/features/alerting/unified/components/alert-groups/AlertDetails.tsx:61` — {isSeeSourceButtonEnabled && alert.generatorURL && (
- `public/app/features/alerting/unified/components/alert-groups/AlertDetails.tsx:62` — <LinkButton className={styles.button} href={alert.generatorURL} icon={'chart-line'} size={'sm'}>

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-17033).

## CVE-2026-17183

**Вход:** infocves.txt, строки 88.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1003-fix-CVE-2026-17183.patch.new](../PATCH/1003-fix-CVE-2026-17183.patch.new).

**Обоснование:** Datasource authorization exemption now only uses reserved expression datasourceUID, not caller-supplied query.QueryType. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/ngalert/accesscontrol/rules.go:62` — if query.DatasourceUID == expr.DatasourceUID || query.DatasourceUID == expr.OldDatasourceUID {
- `pkg/services/ngalert/accesscontrol/rules_test.go:370` — data = append(data, expressionByUID)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-17183).

## CVE-2026-21720

**Вход:** infocves.txt, строки 89.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1010-fix-CVE-2026-21720.patch.new](../PATCH/1010-fix-CVE-2026-21720.patch.new), [1048-fix-avatar-request-hash-regression.patch.new](../PATCH/1048-fix-avatar-request-hash-regression.patch.new).

**Обоснование:** Leaking Thunder queue/goroutines removed; context-aware bounded HTTP client fetch and LRU2000 entries.1048 additionally repairs missing hash functional regression. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/api.go:630` — r.Get("/avatar/:hash", requestmeta.SetSLOGroup(requestmeta.SLOGroupHighSlow), reqSignedIn, hs.AvatarCacheServer.Handler)
- `pkg/api/avatar/avatar.go:24` — lru "github.com/hashicorp/golang-lru/v2"
- `pkg/api/avatar/avatar.go:34` — // avatarCacheSize is the maximum number of avatars kept in the in-memory cache.
- `pkg/api/avatar/avatar.go:35` — // It keeps the memory usage bounded when many distinct hashes are requested.
- `pkg/api/avatar/avatar.go:36` — avatarCacheSize = 2000
- `pkg/api/avatar/avatar.go:37` — // avatarCacheTTL is the time after which a cached avatar is fetched again.
- `pkg/api/avatar/avatar.go:38` — avatarCacheTTL = time.Hour
- `pkg/api/avatar/avatar.go:72` — return time.Since(a.timestamp) > avatarCacheTTL
- `pkg/api/avatar/avatar.go:80` — func (a *Avatar) update(ctx context.Context, baseUrl string) error {
- `pkg/api/avatar/avatar.go:81` — return avatarFetch(ctx, a, baseUrl)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21720).

## CVE-2026-21721

**Вход:** infocves.txt, строки 90.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [0014-Fix-CVE-2026-21721.patch](../SOURCES/0014-Fix-CVE-2026-21721.patch).

**Обоснование:** Dashboard permission routes authorize on requested dashboard ID/UID scope instead of unrelated or global scope. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/api.go:464` — dashUIDScope := dashboards.ScopeDashboardsProvider.GetResourceScopeUID(ac.Parameter(":uid"))
- `pkg/api/api.go:469` — dashboardPermissionRoute.Get("/", authorize(ac.EvalPermission(dashboards.ActionDashboardsPermissionsRead, dashUIDScope)), routing.Wrap(hs.GetDashboardPermissionList))
- `pkg/api/api.go:470` — dashboardPermissionRoute.Post("/", authorize(ac.EvalPermission(dashboards.ActionDashboardsPermissionsWrite, dashUIDScope)), routing.Wrap(hs.UpdateDashboardPermissions))
- `pkg/api/api.go:485` — dashIDScope := dashboards.ScopeDashboardsProvider.GetResourceScope(ac.Parameter(":dashboardId"))
- `pkg/api/api.go:491` — dashboardPermissionRoute.Get("/", authorize(ac.EvalPermission(dashboards.ActionDashboardsPermissionsRead, dashIDScope)), routing.Wrap(hs.GetDashboardPermissionList))
- `pkg/api/api.go:492` — dashboardPermissionRoute.Post("/", authorize(ac.EvalPermission(dashboards.ActionDashboardsPermissionsWrite, dashIDScope)), routing.Wrap(hs.UpdateDashboardPermissions))

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21721).

## CVE-2026-21722

**Вход:** infocves.txt, строки 91.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1015-fix-CVE-2026-21722.patch.new](../PATCH/1015-fix-CVE-2026-21722.patch.new), [1053-fix-CVE-review-followup.patch.new](../PATCH/1053-fix-CVE-review-followup.patch.new), [1049-fix-CVE-2026-21722-fail-closed-time-range.patch.new](../PATCH/1049-fix-CVE-2026-21722-fail-closed-time-range.patch.new).

**Обоснование:** Patch1053 rejects parsed locked annotation bounds <=0, preventing the storage no-time-filter sentinel; complements1049 parse-error rejection. Existing publicdashboard service suite passes.

**Доказательства / участки кода:**

- `pkg/services/publicdashboards/service/query.go:39` — // Use the dashboard time range if time selection is disabled, otherwise use the request time range.
- `pkg/services/publicdashboards/service/query.go:40` — from, to := getAnnotationsTimeRange(dash, reqDTO, pub.TimeSelectionEnabled)
- `pkg/services/publicdashboards/service/query.go:423` — // getAnnotationsTimeRange returns the time range to use when querying annotations for a public dashboard.
- `pkg/services/publicdashboards/service/query.go:424` — // When time selection is disabled the request time range is ignored and the dashboard's own (locked) time
- `pkg/services/publicdashboards/service/query.go:425` — // range is used, so annotations outside of it cannot be read.
- `pkg/services/publicdashboards/service/query.go:426` — func getAnnotationsTimeRange(d *dashboards.Dashboard, reqDTO models.AnnotationsQueryDTO, timeSelectionEnabled bool) (int64, int64) {
- `pkg/services/publicdashboards/service/query.go:427` — // Use request time range if time selection is enabled
- `pkg/services/publicdashboards/service/query.go:401` — if timeSelectionEnabled {
- `pkg/services/publicdashboards/service/query.go:429` — return reqDTO.From, reqDTO.To
- `pkg/services/publicdashboards/service/query.go:396` — from := d.Data.GetPath("time", "from").MustString()

**Проверка:** 2026-12-01: fresh95-patch apply, existing tests; no Svace rescan

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21722).

## CVE-2026-21723

**Вход:** infocves.txt, строки 92.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1039-fix-CVE-2026-21723-template-limit.patch.new](../PATCH/1039-fix-CVE-2026-21723-template-limit.patch.new).

**Обоснование:** Template execution output goes through LimitedWriter capped1MiB and propagates limit error. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `vendor/github.com/grafana/alerting/notify/templates.go:12` — "github.com/grafana/alerting/utils"
- `vendor/github.com/grafana/alerting/notify/templates.go:64` — MaxTemplateOutputSize  = 1024 * 1024 // 1MB
- `vendor/github.com/grafana/alerting/notify/templates.go:119` — err := newTextTmpl.ExecuteTemplate(utils.NewLimitedWriter(&buf, MaxTemplateOutputSize), def, data)
- `vendor/github.com/grafana/alerting/notify/templates.go:120` — if err != nil && errors.Is(err, utils.ErrWriteLimitExceeded) {
- `vendor/github.com/grafana/alerting/notify/templates.go:121` — err = errors.New("template output exceeded the maximum size")
- `vendor/github.com/grafana/alerting/utils/limited_writer.go:8` — var ErrWriteLimitExceeded = errors.New("write limit exceeded")
- `vendor/github.com/grafana/alerting/utils/limited_writer.go:10` — // LimitedWriter wraps an io.Writer and limits the total bytes written.
- `vendor/github.com/grafana/alerting/utils/limited_writer.go:11` — type LimitedWriter struct {
- `vendor/github.com/grafana/alerting/utils/limited_writer.go:12` — w       io.Writer // underlying writer
- `vendor/github.com/grafana/alerting/utils/limited_writer.go:13` — limit   int64     // max bytes allowed

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21723).

## CVE-2026-21724

**Вход:** infocves.txt, строки 93.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_advisory_range`.

**Обоснование:** Specific protected:write RBAC feature is absent; original range exclusion is supported, but provisioning contact points themselves are present.

**Доказательства / участки кода:**

- Full production pkg search found no alert.notifications.receivers.protected:write permission/action.
- Primary CNA ranges begin11.6.9/12.1.5/12.2.2/12.3.1; current source10.2.6 lacks that per-field authorization feature.
- Later local hardening adds ValidateRetainedSecretsDestination at provisioning/contactpoints.go:273 when reusing redacted secrets. That is a different rule; it does not establish protected:write enforcement and this decision must not be presented as universal contact-point authorization certification.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21724).

## CVE-2026-21727

**Вход:** infocves.txt, строки 94.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1016-fix-CVE-2026-21727.patch.new](../PATCH/1016-fix-CVE-2026-21727.patch.new).

**Обоснование:** Correlation joins require datasource.org_id=correlation.org_id and caller OrgId, excluding legacy org0 cross-tenant rows. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/correlations/database.go:173` — found, err := session.Select("correlation.*").Join("", "data_source AS dss", "correlation.source_uid = dss.uid and dss.org_id = correlation.org_id and dss.org_id = ?", cmd.OrgId).Join("", "data_source AS dst", "correlation.target_uid = dst.uid and dst.org_id = ?", cmd.OrgId).Where("correlation.uid = ? AND correlation.source_uid = ?", correlation.UID, correlation.SourceUID).Get(&correlation)
- `pkg/services/correlations/database.go:223` — return session.Select("correlation.*").Join("", "data_source AS dss", "correlation.source_uid = dss.uid and dss.org_id = correlation.org_id and dss.org_id = ?", cmd.OrgId).Join("", "data_source AS dst", "correlation.target_uid = dst.uid and dst.org_id = ?", cmd.OrgId).Where("correlation.source_uid = ?", cmd.SourceUID).Find(&correlations)
- `pkg/services/correlations/database.go:243` — q := session.Select("correlation.*").Join("", "data_source AS dss", "correlation.source_uid = dss.uid and dss.org_id = correlation.org_id and dss.org_id = ? ", cmd.OrgId).Join("", "data_source AS dst", "correlation.target_uid = dst.uid and dst.org_id = ?", cmd.OrgId)
- `pkg/services/correlations/database.go:273` — db := session.Where("source_uid = ? and org_id = ?", cmd.SourceUID, cmd.OrgId)
- `pkg/services/correlations/database.go:286` — _, err := session.Where("source_uid = ? and org_id = ?", cmd.TargetUID, cmd.OrgId).Delete(&Correlation{})

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21727).

## CVE-2026-27876

**Вход:** infocves.txt, строки 95.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** SQL-expression/plugin execution chain is not applicable: SQL Expressions execution feature is absent.

**Доказательства / участки кода:**

- pkg/expr/sql is absent. Case-insensitive pkg/conf search found no sqlExpressions or duckdb implementation/configuration.
- Existing SQL datasource queries and ordinary math/reduce/resample expressions are different paths, not a basis for excluding or confirming SQL Expressions. Primary advisory explicitly requires the missing feature.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-27876).

## CVE-2026-27877

**Вход:** infocves.txt, строки 96.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [0015-Fix-CVE-2026-27877.patch](../SOURCES/0015-Fix-CVE-2026-27877.patch).

**Обоснование:** Public dashboard datasource list is filtered to references obtained from the actual published dashboard. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/frontendsettings.go:22` — dashboardkind "github.com/grafana/grafana/pkg/services/store/kind/dashboard"
- `pkg/api/frontendsettings.go:302` — // But we can filter to only include datasources actually used by the dashboard
- `pkg/api/frontendsettings.go:303` — filtered, err := hs.publicDashFilterUsedDataSources(c, dataSources)
- `pkg/api/frontendsettings.go:307` — orgDataSources = filtered
- `pkg/api/frontendsettings.go:644` — func (hs *HTTPServer) publicDashFilterUsedDataSources(c *contextmodel.ReqContext, allDataSources []*datasources.DataSource) ([]*datasources.DataSource, error) {
- `pkg/api/frontendsettings.go:645` — _, dash, err := hs.PublicDashboardsApi.PublicDashboardService.FindPublicDashboardAndDashboardByAccessToken(c.Req.Context(), c.PublicDashboardAccessToken)
- `pkg/api/frontendsettings.go:650` — payload, err := dash.Data.Encode()
- `pkg/api/frontendsettings.go:652` — return nil, fmt.Errorf("failed to encode dashboard data: %w", err)
- `pkg/api/frontendsettings.go:655` — lookup := dashboardkind.CreateDatasourceLookup([]*dashboardkind.DatasourceQueryResult{})
- `pkg/api/frontendsettings.go:657` — usedDSRefs, err := dashboardkind.ReadDashboard(bytes.NewReader(payload), lookup)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-27877).

## CVE-2026-27880

**Вход:** infocves.txt, строки 97.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** OpenFeature evaluation HTTP endpoint is absent, not merely disabled by configuration.

**Доказательства / участки кода:**

- Case-insensitive pkg/conf search finds only rendering/rendering.go:50 comment saying not yet migrated to OpenFeature. No OpenFeature endpoint implementation/configuration.
- Primary advisory scopes endpoint introduced12.1; existing feature management does not expose that endpoint.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-27880).

## CVE-2026-28374

**Вход:** infocves.txt, строки 98.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1033-fix-CVE-2026-28374.patch.new](../PATCH/1033-fix-CVE-2026-28374.patch.new).

**Обоснование:** Annotation role permissions are narrowed to organization annotation type; dashboard annotation access no longer implied by broad scope. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/accesscontrol.go:313` — {Action: ac.ActionAnnotationsRead, Scope: ac.ScopeAnnotationsTypeOrganization},
- `pkg/api/accesscontrol.go:343` — {Action: ac.ActionAnnotationsCreate, Scope: ac.ScopeAnnotationsTypeOrganization},
- `pkg/api/accesscontrol.go:344` — {Action: ac.ActionAnnotationsDelete, Scope: ac.ScopeAnnotationsTypeOrganization},
- `pkg/api/accesscontrol.go:345` — {Action: ac.ActionAnnotationsWrite, Scope: ac.ScopeAnnotationsTypeOrganization},

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-28374).

## CVE-2026-28376

**Вход:** infocves.txt, строки 99.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1017-fix-CVE-2026-28376.patch.new](../PATCH/1017-fix-CVE-2026-28376.patch.new).

**Обоснование:** Live push body uses http.MaxBytesReader limit500KiB before decoding messages. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/live/pushhttp/push.go:62` — ctx.Req.Body = http.MaxBytesReader(ctx.Resp, ctx.Req.Body, 500*1024) // 500k for each message

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-28376).

## CVE-2026-28379

**Вход:** infocves.txt, строки 100.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1018-fix-CVE-2026-28379.patch.new](../PATCH/1018-fix-CVE-2026-28379.patch.new).

**Обоснование:** Managed stream map access occurs under Runner.mu.RLock matching writers lock. Static source review completed; RPM execution/build validation separate.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-28379).

## CVE-2026-28380

**Вход:** infocves.txt, строки 101.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1032-fix-CVE-2026-28380.patch.new](../PATCH/1032-fix-CVE-2026-28380.patch.new).

**Обоснование:** Snapshot dashboard UID is resolved within caller organization to actual ID before guardian check. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/dashboard_snapshot.go:376` — // If the UID is set, fetch the dashboard ID from the UID
- `pkg/api/dashboard_snapshot.go:377` — dashboardUID := queryResult.Dashboard.Get("uid").MustString()
- `pkg/api/dashboard_snapshot.go:378` — if dashboardUID != "" {
- `pkg/api/dashboard_snapshot.go:379` — query := &dashboards.GetDashboardQuery{UID: dashboardUID, OrgID: c.SignedInUser.GetOrgID()}
- `pkg/api/dashboard_snapshot.go:380` — dashboard, err := hs.DashboardService.GetDashboard(c.Req.Context(), query)
- `pkg/api/dashboard_snapshot.go:382` — return response.Error(http.StatusInternalServerError, "Failed to get dashboard by UID", err)
- `pkg/api/dashboard_snapshot.go:384` — dashboardID = dashboard.ID

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-28380).

## CVE-2026-28383

**Вход:** infocves.txt, строки 102.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1019-fix-CVE-2026-28383.patch.new](../PATCH/1019-fix-CVE-2026-28383.patch.new).

**Обоснование:** Plugin resource body capped128MiB using MaxBytesReader and io.ReadAll; oversized input yields413. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/plugin_resource.go:22` — const maxResourceBodySize = 128 * 1024 * 1024 // 128 MiB
- `pkg/api/plugin_resource.go:110` — body, err := io.ReadAll(http.MaxBytesReader(w, req.Body, maxResourceBodySize))
- `pkg/api/plugin_resource.go:129` — var maxBytesErr *http.MaxBytesError
- `pkg/api/plugin_resource.go:130` — if errors.As(err, &maxBytesErr) {
- `pkg/api/plugin_resource.go:131` — resp := response.Error(http.StatusRequestEntityTooLarge, "Request body too large", err)
- `pkg/api/plugin_resource_test.go:134` — t.Run("Test oversized request body returns 413", func(t *testing.T) {
- `pkg/api/plugin_resource_test.go:135` — // Send a body that exceeds the limit by 1 byte.
- `pkg/api/plugin_resource_test.go:136` — oversizedBody := io.LimitReader(zeroReader{}, maxResourceBodySize+1)
- `pkg/api/plugin_resource_test.go:137` — req := srv.NewPostRequest("/api/plugins/grafana-testdata-datasource/resources/test", oversizedBody)
- `pkg/api/plugin_resource_test.go:70` — webtest.RequestWithSignedInUser(req, &user.SignedInUser{UserID: 1, OrgID: 1, Permissions: map[int64]map[string][]string{

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-28383).

## CVE-2026-33376

**Вход:** infocves.txt, строки 103.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [0018-fix-CVE-2026-33376.patch](../SOURCES/0018-fix-CVE-2026-33376.patch).

**Обоснование:** Auth proxy IP parser checks net.ParseIP nil before deriving subnet mask; malformed value fails instead of unintended subnet. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/authn/clients/proxy.go:191` — ip := net.ParseIP(proxyAddr)
- `pkg/services/authn/clients/proxy.go:193` — return nil, fmt.Errorf("could not parse the network: invalid IP address")
- `pkg/services/authn/clients/proxy.go:201` — proxyAddr = fmt.Sprintf("%s/%d", proxyAddr, mask)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-33376).

## CVE-2026-33377

**Вход:** infocves.txt, строки 104.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [0019-fix-CVE-2026-33377.patch](../SOURCES/0019-fix-CVE-2026-33377.patch).

**Обоснование:** Default dashboard permissions are set only for newly created dashboards (ID0), preserving existing restrictions on update. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/dashboards/service/dashboard_service.go:428` — // new dashboard created
- `pkg/services/dashboards/service/dashboard_service.go:345` — if dto.Dashboard.ID == 0 {
- `pkg/services/dashboards/service/dashboard_service.go:430` — dr.setDefaultPermissions(ctx, dto, dash, false)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-33377).

## CVE-2026-33378

**Вход:** infocves.txt, строки 105.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1020-fix-CVE-2026-33378.patch.new](../PATCH/1020-fix-CVE-2026-33378.patch.new), [1053-fix-CVE-review-followup.patch.new](../PATCH/1053-fix-CVE-review-followup.patch.new).

**Обоснование:** 1020 rejects nonpositive intervals;1053 additionally rejects positive subsecond intervals and reversed ranges, and caps resampling at1000000 rows with preflight and runtime bound. Existing sqleng tests pass. Cap bounds rows, not total bytes/cells.

**Доказательства / участки кода:**

- `pkg/tsdb/grafana-postgresql-datasource/macros.go:101` — return "", fmt.Errorf("interval must be positive, got %v", args[1])
- `pkg/tsdb/grafana-postgresql-datasource/macros.go:101` — return "", fmt.Errorf("interval must be positive, got %v", args[1])
- `pkg/tsdb/mssql/macros.go:82` — return "", fmt.Errorf("interval must be positive, got %v", args[1])
- `pkg/tsdb/mssql/macros.go:82` — return "", fmt.Errorf("interval must be positive, got %v", args[1])
- `pkg/tsdb/mysql/macros.go:93` — return "", fmt.Errorf("interval must be positive, got %v", args[1])
- `pkg/tsdb/mysql/macros.go:93` — return "", fmt.Errorf("interval must be positive, got %v", args[1])
- `pkg/tsdb/sqleng/resample.go:75` — if qm.Interval <= 0 {
- `pkg/tsdb/sqleng/sql_engine.go:374` — if qm.FillMissing != nil && qm.Interval > 0 {

**Проверка:** 2026-12-01: fresh95-patch apply, existing tests; no Svace rescan

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-33378).

## CVE-2026-33380

**Вход:** infocves.txt, строки 106.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** SQL-expression filesystem reads is not applicable: SQL Expressions execution feature is absent.

**Доказательства / участки кода:**

- pkg/expr/sql is absent. Case-insensitive pkg/conf search found no sqlExpressions or duckdb implementation/configuration.
- Existing SQL datasource queries and ordinary math/reduce/resample expressions are different paths, not a basis for excluding or confirming SQL Expressions. Primary advisory explicitly requires the missing feature.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-33380).

## CVE-2026-33381

**Вход:** infocves.txt, строки 107.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1021-fix-CVE-2026-33381.patch.new](../PATCH/1021-fix-CVE-2026-33381.patch.new).

**Обоснование:** User resource permission changes invalidate user and service-account permission cache only after successful database operation; bulk user updates covered. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/accesscontrol/resourcepermissions/service.go:155` — result, err := s.store.SetUserResourcePermission(ctx, orgID, user, SetResourcePermissionCommand{
- `pkg/services/accesscontrol/resourcepermissions/service.go:167` — s.clearUserPermissionCache(orgID, user.ID)
- `pkg/services/accesscontrol/resourcepermissions/service.go:261` — result, err := s.store.SetResourcePermissions(ctx, orgID, dbCommands, ResourceHooks{
- `pkg/services/accesscontrol/resourcepermissions/service.go:270` — clearedUsers := make(map[int64]bool)
- `pkg/services/accesscontrol/resourcepermissions/service.go:227` — for _, cmd := range commands {
- `pkg/services/accesscontrol/resourcepermissions/service.go:272` — if cmd.UserID != 0 && !clearedUsers[cmd.UserID] {
- `pkg/services/accesscontrol/resourcepermissions/service.go:273` — s.clearUserPermissionCache(orgID, cmd.UserID)
- `pkg/services/accesscontrol/resourcepermissions/service.go:274` — clearedUsers[cmd.UserID] = true
- `pkg/services/accesscontrol/resourcepermissions/service.go:298` — // clearUserPermissionCache invalidates the RBAC permission cache for a user.
- `pkg/services/accesscontrol/resourcepermissions/service.go:299` — // It clears both regular user and service account cache keys since we don't

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-33381).

## CVE-2026-42127

**Вход:** infocves.txt, строки 108.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [0017-fix-CVE-2026-42127.patch](../SOURCES/0017-fix-CVE-2026-42127.patch).

**Обоснование:** Public dashboard query validates access token before binding body; query/mutation bodies capped10KiB. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/services/publicdashboards/api/api.go:23` — // The struct size the request body unmarshals to is a few bytes and much deviation from that would mean a malformed body.
- `pkg/services/publicdashboards/api/api.go:25` — maxQueryBodySize  = 10 * 1024 // 10 KiB
- `pkg/services/publicdashboards/api/api.go:26` — maxMutateBodySize = 10 * 1024 // 10 KiB
- `pkg/services/publicdashboards/api/api.go:185` — c.Req.Body = http.MaxBytesReader(c.Resp, c.Req.Body, maxMutateBodySize)
- `pkg/services/publicdashboards/api/api.go:185` — c.Req.Body = http.MaxBytesReader(c.Resp, c.Req.Body, maxMutateBodySize)
- `pkg/services/publicdashboards/api/query.go:60` — _, err := api.PublicDashboardService.FindByAccessToken(c.Req.Context(), accessToken)
- `pkg/services/publicdashboards/api/query.go:36` — return response.Err(err)
- `pkg/services/publicdashboards/api/query.go:65` — c.Req.Body = http.MaxBytesReader(c.Resp, c.Req.Body, maxQueryBodySize)
- `pkg/services/publicdashboards/api/query_test.go:101` — service.On("FindByAccessToken", mock.Anything, validAccessToken).Return(nil, nil).Maybe()
- `pkg/services/publicdashboards/api/query_test.go:206` — service.On("FindByAccessToken", mock.Anything, validAccessToken).Return(nil, nil).Maybe()

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-42127).

## CVE-2026-42129

**Вход:** infocves.txt, строки 109.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1013-fix-CVE-2026-10601-42129.patch.new](../PATCH/1013-fix-CVE-2026-10601-42129.patch.new).

**Обоснование:** Covered by0116: net/url parses decoded Loki path; path.Clean result must remain under/loki/api/v1. Tempo separate hexadecimal traceID guard addresses companion10601.

**Доказательства / участки кода:**

- `pkg/tsdb/loki/loki.go:140` — // Reject resource paths that escape the /loki/api/v1/ prefix. neturl.Parse
- `pkg/tsdb/loki/loki.go:141` — // decodes percent-encoded segments so this catches both raw and encoded "../".
- `pkg/tsdb/loki/loki.go:142` — parsed, perr := neturl.Parse(lokiURL)
- `pkg/tsdb/loki/loki.go:144` — return sender.Send(&backend.CallResourceResponse{Status: http.StatusBadRequest})
- `pkg/tsdb/loki/loki.go:146` — if cleaned := path.Clean(parsed.Path); cleaned != "/loki/api/v1" && !strings.HasPrefix(cleaned, "/loki/api/v1/") {
- `pkg/tsdb/loki/loki.go:144` — return sender.Send(&backend.CallResourceResponse{Status: http.StatusBadRequest})
- `pkg/tsdb/tempo/trace.go:21` — var traceIDPattern = regexp.MustCompile(`^[0-9A-Fa-f]+$`)
- `pkg/tsdb/tempo/trace.go:119` — if !traceIDPattern.MatchString(traceID) {
- `pkg/tsdb/tempo/trace.go:120` — return nil, fmt.Errorf("invalid trace id")
- `pkg/tsdb/tempo/trace_test.go:15` — req, err := service.createRequest(context.Background(), &Datasource{}, "abc123", 0, 0)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-42129).

## CVE-2026-79656

**Вход:** infocves.txt, строки 110.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1028-fix-CVE-2026-79656.patch.new](../PATCH/1028-fix-CVE-2026-79656.patch.new).

**Обоснование:** OAuth connectors remove raw token debug logging and token-valued parse error strings. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/login/social/connectors/generic_oauth.go:278` — s.log.Debug("No id_token found")
- `pkg/login/social/connectors/generic_oauth.go:284` — s.log.Warn("Error retrieving id_token", "error", err)
- `pkg/login/social/connectors/gitlab_oauth.go:255` — s.log.Debug("No id_token found, defaulting to API access")
- `pkg/login/social/connectors/gitlab_oauth.go:261` — s.log.Warn("Error retrieving id_token", "error", err)
- `pkg/login/social/connectors/google_oauth.go:190` — s.log.Debug("No id_token found, defaulting to API access")
- `pkg/login/social/connectors/google_oauth.go:196` — s.log.Warn("Error retrieving id_token", "error", err)
- `pkg/login/social/connectors/social_base.go:168` — return nil, fmt.Errorf("id_token is not a string")
- `pkg/login/social/connectors/social_base.go:174` — return nil, fmt.Errorf("id_token is not in JWT format")

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-79656).

## CVE-2026-82014

**Вход:** infocves.txt, строки 111.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1034-fix-CVE-2026-82014.patch.new](../PATCH/1034-fix-CVE-2026-82014.patch.new).

**Обоснование:** Set-home-dashboard clears supplied TeamID and scopes dashboard lookup by caller org. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/api/preferences.go:32` — cmd.TeamID = 0 // clear the team ID as this is a user preference
- `pkg/api/preferences.go:38` — query := dashboards.GetDashboardQuery{UID: *cmd.HomeDashboardUID, OrgID: cmd.OrgID}
- `pkg/api/preferences_test.go:206` — func TestAPIEndpoint_SetHomeDashboard(t *testing.T) {
- `pkg/api/preferences_test.go:207` — prefSvc := preftest.NewPreferenceServiceFake()
- `pkg/api/preferences_test.go:40` — dashSvc := dashboards.NewFakeDashboardService(t)
- `pkg/api/preferences_test.go:210` — dashSvc.On("GetDashboard", mock.Anything, mock.MatchedBy(func(q *dashboards.GetDashboardQuery) bool {
- `pkg/api/preferences_test.go:211` — return q.UID == "home" && q.OrgID == 1
- `pkg/api/preferences_test.go:212` — })).Return(&dashboards.Dashboard{UID: "home", ID: 1}, nil)
- `pkg/api/preferences_test.go:44` — server := SetupAPITestServer(t, func(hs *HTTPServer) {
- `pkg/api/preferences_test.go:45` — hs.Cfg = setting.NewCfg()

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-82014).

## CVE-2026-88858

**Вход:** infocves.txt, строки 112.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1030-fix-CVE-2026-88858.patch.new](../PATCH/1030-fix-CVE-2026-88858.patch.new).

**Обоснование:** Expression parser recursion depth bounded100; UnaryNode.Return memoized to prevent quadratic work. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/expr/mathexp/parse/node.go:342` — // retType/retComputed cache the result of Return(), since Return() walks
- `pkg/expr/mathexp/parse/node.go:343` — // the full chain of nested unary nodes and Check() calls it once per
- `pkg/expr/mathexp/parse/node.go:344` — // nesting level. Without caching, a chain of n unary nodes costs O(n^2)
- `pkg/expr/mathexp/parse/node.go:346` — retType     ReturnType
- `pkg/expr/mathexp/parse/node.go:377` — u.retType = u.Arg.Return()
- `pkg/expr/mathexp/parse/parse.go:29` — depth     int // current recursion depth of nested parens/unary ops/func calls
- `pkg/expr/mathexp/parse/parse.go:32` — // maxParseDepth bounds the nesting depth of parenthesized groups, unary
- `pkg/expr/mathexp/parse/parse.go:33` — // operator chains, and function-call arguments. Without it, a deeply nested
- `pkg/expr/mathexp/parse/parse.go:34` — // expression (e.g. hundreds of thousands of parens) drives the recursive
- `pkg/expr/mathexp/parse/parse.go:35` — // descent parser's call stack into a fatal, unrecoverable stack overflow,

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-88858).

## CVE-2026-88967

**Вход:** infocves.txt, строки 113.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1031-fix-CVE-2026-88967.patch.new](../PATCH/1031-fix-CVE-2026-88967.patch.new).

**Обоснование:** Azure client attaches tokens only for configured route endpoint and its explicitly allowed subdomains through SDK AllowedEndpoints. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/tsdb/azuremonitor/httpclient.go:44` — // The SDK attaches the Azure token only for hosts on this list.
- `pkg/tsdb/azuremonitor/httpclient.go:45` — // "*.host" matches any subdomain of the route host, so regional
- `pkg/tsdb/azuremonitor/httpclient.go:46` — // data-plane hosts such as westus2.metrics.monitor.azure.com stay reachable.
- `pkg/tsdb/azuremonitor/httpclient.go:47` — endpoints, err := azureAllowedEndpoints(route.URL)
- `pkg/tsdb/azuremonitor/httpclient.go:51` — if err := authOpts.AllowedEndpoints(endpoints); err != nil {
- `pkg/tsdb/azuremonitor/httpclient.go:52` — return nil, fmt.Errorf("failed to configure Azure endpoint allow list: %w", err)
- `pkg/tsdb/azuremonitor/httpclient.go:61` — func azureAllowedEndpoints(routeURL string) ([]string, error) {
- `pkg/tsdb/azuremonitor/httpclient.go:62` — u, err := url.Parse(routeURL)
- `pkg/tsdb/azuremonitor/httpclient.go:63` — if err != nil || u.Scheme == "" || u.Hostname() == "" {
- `pkg/tsdb/azuremonitor/httpclient.go:64` — return nil, fmt.Errorf("invalid Azure route URL %q", routeURL)

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-88967).

## CVE-2026-9029

**Вход:** infocves.txt, строки 114.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** Current XYZ layer sanitizes attribution before creation and does not expand template variables afterward, excluding the described interpolation bypass.

**Доказательства / участки кода:**

- public/app/plugins/panel/geomap/utils/layers.ts:117–122 sanitizes options.config.attribution then invokes item.create. updateLayer recreation routes back through initLayer at line73.
- layers/basemaps/generic.ts:36 passes cfg.attribution directly to XYZ; there is no template replacement in this layer.
- Primary advisory describes injecting script through a template variable in tile attribution. Do not equate presence of the older generic attribution field with presence of the vulnerable post-sanitization interpolation feature.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-9029).

## CVE-2026-93294

**Вход:** infocves.txt, строки 115.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1029-fix-CVE-2026-93294.patch.new](../PATCH/1029-fix-CVE-2026-93294.patch.new).

**Обоснование:** Azure resource proxy restricts methods and API path patterns to supported resource operations before sending credentials. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/tsdb/azuremonitor/resource_allowlist.go:9` — // allowedResourcePaths enumerates the exact (method, path) shapes the
- `pkg/tsdb/azuremonitor/resource_allowlist.go:10` — // frontend issues through the resource proxy (see url_builder.ts et al. in
- `pkg/tsdb/azuremonitor/resource_allowlist.go:11` — // public/app/plugins/datasource/azuremonitor). Patterns anchor on the fixed
- `pkg/tsdb/azuremonitor/resource_allowlist.go:12` — // trailing operation rather than the arbitrary resource-identity prefix --
- `pkg/tsdb/azuremonitor/resource_allowlist.go:13` — // only the operation needs restricting.
- `pkg/tsdb/azuremonitor/resource_allowlist.go:14` — var allowedResourcePaths = map[string][]struct {
- `pkg/tsdb/azuremonitor/resource_allowlist.go:16` — pattern *regexp.Regexp
- `pkg/tsdb/azuremonitor/resource_allowlist.go:19` — {http.MethodGet, regexp.MustCompile(`^/subscriptions$`)},
- `pkg/tsdb/azuremonitor/resource_allowlist.go:20` — {http.MethodGet, regexp.MustCompile(`^/subscriptions/[^/%]+/locations$`)},
- `pkg/tsdb/azuremonitor/resource_allowlist.go:21` — {http.MethodGet, regexp.MustCompile(`(?i)^/subscriptions/[^/%]+/providers/microsoft\.operationalinsights/workspaces$`)},

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-93294).

## CVE-2026-9703

**Вход:** infocves.txt, строки 116.

**Компонент:** golang.org/x/net, stdlib, github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Патчи:** [1036-fix-CVE-2026-9703.patch.new](../PATCH/1036-fix-CVE-2026-9703.patch.new).

**Итоговые версии:** `golang.org/x/net v0.62.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/net", "version": "v0.62.0", "matching_files": 327, "source": "https://proxy.golang.org/golang.org/x/net/@v/v0.62.0.zip"}

**Доказательства / участки кода:**

- `pkg/api/pluginproxy/ds_proxy.go:318` — if proxy.ds.Type == datasources.DS_PROMETHEUS || proxy.ds.Type == datasources.DS_LOKI {
- `pkg/api/pluginproxy/ds_proxy.go:319` — ctxLogger := logger.FromContext(proxy.ctx.Req.Context())
- `pkg/api/pluginproxy/ds_proxy.go:320` — ctxLogger.Error("plugin route is not covered by RBAC and disabled default falling back to 403", "route", proxy.ctx.Req.URL.Path, "method", proxy.ctx.Req.Method, "datasource", proxy.ds.Type)
- `pkg/api/pluginproxy/ds_proxy.go:322` — return errors.New("non allow-listed DELETEs not allowed on proxied Prometheus or Loki datasource")
- `pkg/api/pluginproxy/ds_proxy.go:325` — return errors.New("non allow-listed PUTs not allowed on proxied Prometheus or Loki datasource")
- `pkg/api/pluginproxy/ds_proxy.go:328` — return errors.New("non allow-listed POSTs not allowed on proxied Prometheus or Loki datasource")
- `public/app/plugins/datasource/loki/plugin.json:18` — { "method": "GET", "path": "api/v1/query", "reqRole": "Viewer" },
- `public/app/plugins/datasource/loki/plugin.json:19` — { "method": "GET", "path": "api/v1/query_range", "reqRole": "Viewer" },
- `public/app/plugins/datasource/loki/plugin.json:21` — { "method": "GET", "path": "api/v1/labels", "reqRole": "Viewer" },
- `public/app/plugins/datasource/loki/plugin.json:22` — { "method": "GET", "path": "api/v1/label", "reqRole": "Viewer" },

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-9703).

## CVE-2024-8986

**Вход:** infocves.txt, строки 117.

**Компонент:** github.com/grafana/grafana-plugin-sdk-go.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1040-vendor-fix-CVE-2024-8986-sdk-build-info.patch.new](../PATCH/1040-vendor-fix-CVE-2024-8986-sdk-build-info.patch.new).

**Итоговые версии:** `github.com/grafana/grafana-plugin-sdk-go v0.196.0`.

**Обоснование:** SDK build metadata no longer includes git remote URL; credential-bearing remote cannot be embedded in shipped build info. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `vendor/github.com/grafana/grafana-plugin-sdk-go/build/common.go:100` — Time: now().UnixNano() / int64(time.Millisecond),

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2024-8986/).

## CVE-2026-21728

**Вход:** infocves.txt, строки 118.

**Компонент:** github.com/grafana/tempo.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/grafana/tempo v1.5.1-0.20230524121406-1dc1bfe7085b`.

**Обоснование:** Affected query limit allocation in the Tempo search server is absent; Grafana datasource client is not a Tempo server.

**Доказательства / участки кода:**

- vendor/modules.txt:1131–1137 selects Tempo v1.5.1 pseudo-version and lists only tempopb/common/pool/resource/trace packages.
- Vendored Tempo contains protocol definitions/support packages only, no query frontend/TraceQL evaluator/config HTTP server; pkg/tsdb/tempo is outbound datasource code.
- Decision does not cover the separately deployed Tempo backend.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-21728).

## CVE-2026-27878

**Вход:** infocves.txt, строки 119.

**Компонент:** github.com/grafana/tempo.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/grafana/tempo v1.5.1-0.20230524121406-1dc1bfe7085b`.

**Обоснование:** Affected TraceQL exemplars hint execution in the Tempo query engine is absent; Grafana datasource client is not a Tempo server.

**Доказательства / участки кода:**

- vendor/modules.txt:1131–1137 selects Tempo v1.5.1 pseudo-version and lists only tempopb/common/pool/resource/trace packages.
- Vendored Tempo contains protocol definitions/support packages only, no query frontend/TraceQL evaluator/config HTTP server; pkg/tsdb/tempo is outbound datasource code.
- Decision does not cover the separately deployed Tempo backend.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-27878).

## CVE-2026-28377

**Вход:** infocves.txt, строки 120.

**Компонент:** github.com/grafana/tempo.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/grafana/tempo v1.5.1-0.20230524121406-1dc1bfe7085b`.

**Обоснование:** Affected Tempo /status/config serializing the S3 SSE-C key is absent; Grafana datasource client is not a Tempo server.

**Доказательства / участки кода:**

- vendor/modules.txt:1131–1137 selects Tempo v1.5.1 pseudo-version and lists only tempopb/common/pool/resource/trace packages.
- Vendored Tempo contains protocol definitions/support packages only, no query frontend/TraceQL evaluator/config HTTP server; pkg/tsdb/tempo is outbound datasource code.
- Decision does not cover the separately deployed Tempo backend.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-28377).

## CVE-2024-6104

**Вход:** infocves.txt, строки 121.

**Компонент:** github.com/hashicorp/go-retryablehttp.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/hashicorp/go-retryablehttp v0.7.7`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/hashicorp/go-retryablehttp", "version": "v0.7.7", "matching_files": 4, "source": "https://proxy.golang.org/github.com/hashicorp/go-retryablehttp/@v/v0.7.7.zip"}

**Источники:** [источник 1](https://discuss.hashicorp.com/c/security).

## CVE-2019-3826

**Вход:** infocves.txt, строки 122.

**Компонент:** github.com/prometheus/prometheus.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/prometheus/prometheus v1.8.2-0.20221021121301-51a44e6657c3`.

**Обоснование:** Prometheus server web UI affected by custom UI highlighting is not shipped/served in this source build.

**Доказательства / участки кода:**

- vendor/github.com/prometheus/prometheus/web is absent. vendor/modules.txt:1579–1613 lists model/query/config/storage/TSDB libraries but no web/UI package.
- Prometheus replacement version is v0.43.0; non-applicability rests on absent UI rather than treating a Go library version as the Prometheus server product version.
- Grafana has its own visualization code; this does not certify external Prometheus instances.

**Источники:** [источник 1](https://github.com/prometheus/prometheus/pull/5163).

## CVE-2026-119566

**Вход:** infocves.txt, строки 123.

**Компонент:** github.com/prometheus/prometheus.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/prometheus/prometheus v1.8.2-0.20221021121301-51a44e6657c3`.

**Обоснование:** Prometheus remote_write credential-injecting transport path is absent.

**Доказательства / участки кода:**

- vendor/github.com/prometheus/prometheus/storage/remote (including azuread) is absent and has no vendor/modules.txt entry.
- Primary CNA advisory and referenced upstream client.go scope cross-host redirects in Prometheus remote_write Azure AD/Google IAM transports. No such import exists in production source.
- This decision does not certify every unrelated HTTP client or external Prometheus server.

**Источники:** [источник 1](https://www.vulncheck.com/advisories/prometheus-through-3.15.1-credential-leak-via-remote-write-cross-host-redirects), [источник 2](https://github.com/prometheus/prometheus/blob/v3.15.1/storage/remote/client.go).

## CVE-2026-40179

**Вход:** infocves.txt, строки 124.

**Компонент:** github.com/prometheus/prometheus.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/prometheus/prometheus v1.8.2-0.20221021121301-51a44e6657c3`.

**Обоснование:** Prometheus server web UI affected by Graph tooltip/Metric Explorer unsafe HTML is not shipped/served in this source build.

**Доказательства / участки кода:**

- vendor/github.com/prometheus/prometheus/web is absent. vendor/modules.txt:1579–1613 lists model/query/config/storage/TSDB libraries but no web/UI package.
- Prometheus replacement version is v0.43.0; non-applicability rests on absent UI rather than treating a Go library version as the Prometheus server product version.
- Grafana has its own visualization code; this does not certify external Prometheus instances.

**Источники:** [источник 1](https://github.com/prometheus/prometheus/security/advisories/GHSA-vffh-x6r8-xx99), [источник 2](https://github.com/prometheus/prometheus/pull/18506), [источник 3](https://github.com/prometheus/prometheus/commit/07c6232d159bfb474a077788be184d87adcfac3c).

## CVE-2026-42154

**Вход:** infocves.txt, строки 125.

**Компонент:** github.com/prometheus/prometheus.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/prometheus/prometheus v1.8.2-0.20221021121301-51a44e6657c3`.

**Обоснование:** Prometheus remote-read HTTP request decoder/handler is absent.

**Доказательства / участки кода:**

- vendor/github.com/prometheus/prometheus/storage/remote is absent and has no manifest/import entry.
- Primary advisory identifies /api/v1/read request snappy decoded-size allocation, not generic protobuf/query libraries or outbound Grafana datasource calls.

**Источники:** [источник 1](https://github.com/prometheus/prometheus/security/advisories/GHSA-8rm2-7qqf-34qm), [источник 2](https://github.com/prometheus/prometheus/pull/18584), [источник 3](https://github.com/prometheus/prometheus/pull/18585), [источник 4](https://github.com/prometheus/prometheus/releases/tag/v3.11.3), [источник 5](https://github.com/prometheus/prometheus/releases/tag/v3.5.3).

## CVE-2026-44903

**Вход:** infocves.txt, строки 126.

**Компонент:** github.com/prometheus/prometheus.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Итоговые версии:** `github.com/prometheus/prometheus v1.8.2-0.20221021121301-51a44e6657c3`.

**Обоснование:** Prometheus server web UI affected by legacy heatmap axis label HTML is not shipped/served in this source build.

**Доказательства / участки кода:**

- vendor/github.com/prometheus/prometheus/web is absent. vendor/modules.txt:1579–1613 lists model/query/config/storage/TSDB libraries but no web/UI package.
- Prometheus replacement version is v0.43.0; non-applicability rests on absent UI rather than treating a Go library version as the Prometheus server product version.
- Grafana has its own visualization code; this does not certify external Prometheus instances.

**Источники:** [источник 1](https://github.com/prometheus/prometheus/security/advisories/GHSA-fw8g-cg8f-9j28), [источник 2](https://github.com/prometheus/prometheus/commit/38f23b9075ced1de2b82d2dad8b2bebb1ecd5b7d).

## CVE-2025-29923

**Вход:** infocves.txt, строки 127.

**Компонент:** github.com/redis/go-redis/v9.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/redis/go-redis/v9 v9.5.5`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/redis/go-redis/v9", "version": "v9.5.5", "matching_files": 59, "source": "https://proxy.golang.org/github.com/redis/go-redis/v9/@v/v9.5.5.zip"}

**Источники:** [источник 1](https://github.com/redis/go-redis/security/advisories/GHSA-92cp-5422-2mw7), [источник 2](https://github.com/redis/go-redis/pull/3295), [источник 3](https://github.com/redis/go-redis/commit/d236865b0cfa1b752ea4b7da666b1fdcd0acebb6).

## CVE-2025-47908

**Вход:** infocves.txt, строки 128.

**Компонент:** github.com/rs/cors.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/rs/cors v1.11.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/rs/cors", "version": "v1.11.0", "matching_files": 3, "source": "https://proxy.golang.org/github.com/rs/cors/@v/v1.11.0.zip"}

**Источники:** [источник 1](https://github.com/rs/cors/pull/171), [источник 2](https://github.com/rs/cors/issues/170), [источник 3](https://pkg.go.dev/vuln/GO-2024-2883).

## CVE-2026-33487

**Вход:** infocves.txt, строки 129.

**Компонент:** github.com/russellhaering/goxmldsig.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `github.com/russellhaering/goxmldsig v1.6.1`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "github.com/russellhaering/goxmldsig", "version": "v1.6.1", "matching_files": 12, "source": "https://proxy.golang.org/github.com/russellhaering/goxmldsig/@v/v1.6.1.zip"}

**Источники:** [источник 1](https://github.com/russellhaering/goxmldsig/security/advisories/GHSA-479m-364c-43vc).

## CVE-2026-73500

**Вход:** infocves.txt, строки 130.

**Компонент:** go.etcd.io/etcd/client/pkg/v3.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_static_callsite_verified`.

**Итоговые версии:** `go.etcd.io/etcd/client/pkg/v3 v3.5.9`.

**Обоснование:** Vulnerable etcd listener code remains vendored but is not instantiated by current production source.

**Доказательства / участки кода:**

- vendor/modules.txt:1845 selects affected3.5.9; listener_tls.go:137–146 still starts per-connection Handshake goroutines, so this is NOT fixed-version closure.
- Only external production import of go.etcd.io/etcd/client/pkg/v3/transport is vendor/k8s.io/apiserver/pkg/storage/storagebackend/factory/etcd3.go:34. Its use at286–291 constructs TLSInfo and invokes ClientConfig for outbound etcd.
- Full production source search finds NewTLSListener/NewListenerWithOpts only in transport definitions/internal calls; newTLSListener -> acceptLoop is reached only from those constructors, not init. No external listener constructor call or assignment found.
- Static source/callsite exclusion only; re-evaluate if new consumers, Enterprise code, or a separately deployed etcd server are added.

**Источники:** [источник 1](https://github.com/etcd-io/etcd/security/advisories/GHSA-6vch-q96h-7gc3), [источник 2](https://github.com/etcd-io/etcd/pull/22130), [источник 3](https://github.com/etcd-io/etcd/commit/2e07efce9745004eb4773cffaada9b5cdf77cff2), [источник 4](https://github.com/etcd-io/etcd/commit/89ff6d50796049d4f1136915ba21504b76e7e372), [источник 5](https://github.com/etcd-io/etcd/commit/8e4dd0679a2c6b095d2a32a749fda2521c7809a3), [источник 6](https://github.com/etcd-io/etcd/commit/f73cba7d920019f91a1ea1f6697833e42731f057), [источник 7](https://github.com/etcd-io/etcd/releases/tag/v3.5.33), [источник 8](https://github.com/etcd-io/etcd/releases/tag/v3.6.14), [источник 9](https://github.com/etcd-io/etcd/releases/tag/v3.7.1).

## CVE-2026-2303

**Вход:** infocves.txt, строки 131.

**Компонент:** go.mongodb.org/mongo-driver.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `go.mongodb.org/mongo-driver v1.17.7`.

**Обоснование:** Actual mongo-driver1.17.7: all69 implementation files present match upstream fixed release byte-for-byte; includes GSSAPI C wrapper bounds fix.

**Проверка содержимого из матрицы:** {"module": "go.mongodb.org/mongo-driver", "version": "v1.17.7", "matching_files": 69}

**Источники:** [источник 1](https://jira.mongodb.org/browse/GODRIVER-3770).

## CVE-2026-81869

**Вход:** infocves.txt, строки 132.

**Компонент:** go.opentelemetry.io/otel/sdk.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Итоговые версии:** `go.opentelemetry.io/otel/sdk v1.33.0`.

**Обоснование:** SDK OpenTelemetry1.33.0 содержит базовое исправление. Связанный отдельный дефект CVE-2026-128085 дополнительно исправлен патчем1043; прежняя фраза о том, что он ещё открыт, устарела.

**Доказательства / участки кода:**

- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:344` — func truncateAttr(limit int, attr attribute.KeyValue) attribute.KeyValue {
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:373` — func truncate(limit int, s string) string {
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:389` — if c != utf8.RuneError {
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:397` — _, size := utf8.DecodeRuneInString(s[i:])
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:423` — _, size := utf8.DecodeRuneInString(s[i:])
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:425` — // We checked for all 1-byte runes above, this is a RuneError.

**Источники:** [источник 1](https://github.com/open-telemetry/opentelemetry-go/security/advisories/GHSA-p9f8-wvj8-2fg8), [источник 2](https://github.com/open-telemetry/opentelemetry-go/issues/5996), [источник 3](https://github.com/open-telemetry/opentelemetry-go/pull/5997), [источник 4](https://github.com/open-telemetry/opentelemetry-go/commit/e016a78c9f5b24a1c2beeaad47686c2f2213f49a), [источник 5](https://github.com/open-telemetry/opentelemetry-go/releases/tag/sdk/v1.33.0).

## CVE-2026-56864

**Вход:** infocves.txt, строки 133.

**Компонент:** golang.org/x/mod.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/mod v0.42.0`.

**Обоснование:** All8 vendored x/mod0.42.0 implementation files match upstream. Advisory ALSO covers build-time cmd/go; claimed fixed toolchain requires Koji evidence. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/mod", "version": "v0.42.0", "matching_files": 8, "source": "https://proxy.golang.org/golang.org/x/mod/@v/v0.42.0.zip"}

**Источники:** [источник 1](https://go.dev/issue/80745), [источник 2](https://groups.google.com/g/golang-announce/c/94pEornpRlI), [источник 3](https://go.dev/cl/815000), [источник 4](https://go.dev/cl/815020), [источник 5](https://pkg.go.dev/vuln/GO-2026-6180).

## CVE-2026-56865

**Вход:** infocves.txt, строки 134.

**Компонент:** golang.org/x/mod.

**Решение:** Исправление зависимости или требование к Go предусмотрено, но закрытие конечного RPM ожидает доказательств сборки. Статус матрицы: `fixed_vendor_pending_toolchain`.

**Патчи:** [grafana.spec.patch](../PATCH/grafana.spec.patch).

**Итоговые версии:** `golang.org/x/mod v0.42.0`.

**Обоснование:** All8 vendored x/mod0.42.0 implementation files match upstream. Advisory ALSO covers build-time cmd/go; claimed fixed toolchain requires Koji evidence. Revised spec explicitly requires golang >= 1.27.4; closure of the built RPM requires its Koji buildroot/toolchain evidence.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/mod", "version": "v0.42.0", "matching_files": 8, "source": "https://proxy.golang.org/golang.org/x/mod/@v/v0.42.0.zip"}

**Источники:** [источник 1](https://go.dev/issue/80744), [источник 2](https://groups.google.com/g/golang-announce/c/94pEornpRlI), [источник 3](https://go.dev/cl/814960), [источник 4](https://go.dev/cl/815020), [источник 5](https://pkg.go.dev/vuln/GO-2026-6179).

## CVE-2025-22868

**Вход:** infocves.txt, строки 135.

**Компонент:** golang.org/x/oauth2.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `golang.org/x/oauth2 v0.27.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "golang.org/x/oauth2", "version": "v0.27.0", "matching_files": 31, "source": "https://proxy.golang.org/golang.org/x/oauth2/@v/v0.27.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/652155), [источник 2](https://go.dev/issue/71490), [источник 3](https://pkg.go.dev/vuln/GO-2025-3488).

## CVE-2024-24786

**Вход:** infocves.txt, строки 136.

**Компонент:** google.golang.org/protobuf.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_vendor_verified`.

**Итоговые версии:** `google.golang.org/protobuf v1.33.0`.

**Обоснование:** Vendored implementation files match the fixed upstream module release byte-for-byte; authoritative affected ranges retained for review.

**Проверка содержимого из матрицы:** {"module": "google.golang.org/protobuf", "version": "v1.33.0", "matching_files": 151, "source": "https://proxy.golang.org/google.golang.org/protobuf/@v/v1.33.0.zip"}

**Источники:** [источник 1](https://go.dev/cl/569356), [источник 2](https://pkg.go.dev/vuln/GO-2024-2611), [источник 3](https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/JDMBHAVSDU2FBDZ45U3A2VLSM35OJ2HU/), [источник 4](http://www.openwall.com/lists/oss-security/2024/03/08/4), [источник 5](https://security.netapp.com/advisory/ntap-20240517-0002/).

## CVE-2026-106472

**Вход:** infocves.txt, строки 138.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1005-fix-CVE-2026-106472.patch.new](../PATCH/1005-fix-CVE-2026-106472.patch.new).

**Обоснование:** Prometheus resource path uses anchored API endpoint allowlist before proxying. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/tsdb/prometheus/resource/allowlist.go:8` — // allowedResourcePathPatterns are the resource paths callers may reach
- `pkg/tsdb/prometheus/resource/allowlist.go:9` — // through CallResource; anything else is rejected before being proxied.
- `pkg/tsdb/prometheus/resource/allowlist.go:10` — var allowedResourcePathPatterns = []*regexp.Regexp{
- `pkg/tsdb/prometheus/resource/allowlist.go:11` — regexp.MustCompile(`^api/v1/query$`),
- `pkg/tsdb/prometheus/resource/allowlist.go:12` — regexp.MustCompile(`^api/v1/query_range$`),
- `pkg/tsdb/prometheus/resource/allowlist.go:13` — regexp.MustCompile(`^api/v1/query_exemplars$`),
- `pkg/tsdb/prometheus/resource/allowlist.go:14` — regexp.MustCompile(`^api/v1/series$`),
- `pkg/tsdb/prometheus/resource/allowlist.go:15` — regexp.MustCompile(`^api/v1/labels$`),
- `pkg/tsdb/prometheus/resource/allowlist.go:16` — regexp.MustCompile(`^api/v1/label/[^/]+/values$`),
- `pkg/tsdb/prometheus/resource/allowlist.go:17` — regexp.MustCompile(`^api/v1/metadata$`),

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-106472).

## CVE-2026-106475

**Вход:** infocves.txt, строки 139.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1006-fix-CVE-2026-106475.patch.new](../PATCH/1006-fix-CVE-2026-106475.patch.new).

**Обоснование:** Elasticsearch resource path rejects dot segments and percent encodings; mapping/fieldcaps reads GET only, msearch POST only. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/tsdb/elasticsearch/elasticsearch.go:187` — func isFieldCaps(url string) bool {
- `pkg/tsdb/elasticsearch/elasticsearch.go:188` — return strings.HasSuffix(url, "/_field_caps") || url == "_field_caps"
- `pkg/tsdb/elasticsearch/elasticsearch.go:191` — func isMapping(url string) bool {
- `pkg/tsdb/elasticsearch/elasticsearch.go:192` — return strings.HasSuffix(url, "/_mapping") || url == "_mapping"
- `pkg/tsdb/elasticsearch/elasticsearch.go:195` — // stripQuery returns the path portion of reqPath (no query string, if any).
- `pkg/tsdb/elasticsearch/elasticsearch.go:196` — func stripQuery(reqPath string) string {
- `pkg/tsdb/elasticsearch/elasticsearch.go:197` — if i := strings.IndexByte(reqPath, '?'); i >= 0 {
- `pkg/tsdb/elasticsearch/elasticsearch.go:203` — // isAllowedResourcePath reports whether path is one of the resource calls
- `pkg/tsdb/elasticsearch/elasticsearch.go:204` — // this datasource actually issues:
- `pkg/tsdb/elasticsearch/elasticsearch.go:205` — //   - empty string for fetching db version

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-106475).

## CVE-2026-107365

**Вход:** infocves.txt, строки 140.

**Компонент:** github.com/grafana/grafana.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_reviewed`.

**Патчи:** [1007-fix-CVE-2026-107365.patch.new](../PATCH/1007-fix-CVE-2026-107365.patch.new).

**Обоснование:** Cloud Monitoring handlers validate target against operation-specific anchored project path patterns before forwarding. Static source review completed; RPM execution/build validation separate.

**Доказательства / участки кода:**

- `pkg/tsdb/cloud-monitoring/resource_handler.go:26` — // projectSegExp matches a single path segment (no embedded '/') so a target
- `pkg/tsdb/cloud-monitoring/resource_handler.go:27` — // can't smuggle in extra path segments to reach a different upstream API endpoint.
- `pkg/tsdb/cloud-monitoring/resource_handler.go:28` — const projectSegExp = `[^/]+`
- `pkg/tsdb/cloud-monitoring/resource_handler.go:31` — metricDescriptorsTargetExp = regexp.MustCompile(`^/v3/projects/` + projectSegExp + `/metricDescriptors$`)
- `pkg/tsdb/cloud-monitoring/resource_handler.go:32` — servicesTargetExp          = regexp.MustCompile(`^/v3/projects/` + projectSegExp + `/services$`)
- `pkg/tsdb/cloud-monitoring/resource_handler.go:33` — sloTargetExp               = regexp.MustCompile(`^/v3/projects/` + projectSegExp + `/services/` + projectSegExp + `/serviceLevelObjectives$`)
- `pkg/tsdb/cloud-monitoring/resource_handler.go:41` — mux.HandleFunc("/metricDescriptors/", s.handleResourceReq(cloudMonitor, processMetricDescriptors, metricDescriptorsTargetExp))
- `pkg/tsdb/cloud-monitoring/resource_handler.go:42` — mux.HandleFunc("/services/", s.handleResourceReq(cloudMonitor, processServices, servicesTargetExp))
- `pkg/tsdb/cloud-monitoring/resource_handler.go:43` — mux.HandleFunc("/slo-services/", s.handleResourceReq(cloudMonitor, processSLOs, sloTargetExp))
- `pkg/tsdb/cloud-monitoring/resource_handler.go:44` — mux.HandleFunc("/projects", s.handleResourceReq(resourceManager, processProjects, nil))

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-107365).

## CVE-2026-128085

**Вход:** infocves.txt, строки 141.

**Компонент:** go.opentelemetry.io/otel/sdk.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1043-fix-CVE-2026-128085-otel-attribute-limit.patch.new](../PATCH/1043-fix-CVE-2026-128085-otel-attribute-limit.patch.new).

**Итоговые версии:** `go.opentelemetry.io/otel/sdk v1.33.0`.

**Обоснование:** Valid U+FFFD code points count toward the attribute rune limit. Native regression and trace package tests pass.

**Доказательства / участки кода:**

- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:344` — func truncateAttr(limit int, attr attribute.KeyValue) attribute.KeyValue {
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:373` — func truncate(limit int, s string) string {
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:389` — if c != utf8.RuneError {
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:390` — count++
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:419` — count++
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:425` — // We checked for all 1-byte runes above, this is a RuneError.
- `vendor/go.opentelemetry.io/otel/sdk/trace/span.go:432` — count++

**Источники:** [источник 1](https://github.com/open-telemetry/opentelemetry-go/security/advisories/GHSA-q7gw-24fr-5p69), [источник 2](https://github.com/open-telemetry/opentelemetry-go/commit/017b08c7f1018b619991aaf6b2299d4beb9da1d3), [источник 3](https://github.com/open-telemetry/opentelemetry-go/releases/tag/sdk/log/v1.47.0), [источник 4](https://github.com/open-telemetry/opentelemetry-go/releases/tag/sdk/v1.47.0), [источник 5](https://github.com/open-telemetry/opentelemetry-go/releases/tag/trace/v1.47.0).

## CVE-2025-30204

**Вход:** infocves.txt, строки 145.

**Компонент:** github.com/golang-jwt/jwt/v5.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_source_verified`.

**Патчи:** [1041-fix-jwt-v5-CVE-2025-30204.patch.new](../PATCH/1041-fix-jwt-v5-CVE-2025-30204.patch.new).

**Итоговые версии:** `github.com/golang-jwt/jwt/v5 v5.2.1`.

**Обоснование:** Applicable to unpatched jwt/v5 v5.2.1, fixed by production backport Patch1041 (upstream 0951d184286dece21f73c85673fd308786ffe9c3). Final v4 v4.5.2 and patched v5 parser both call splitToken with a fixed three-element allocation and three strings.Cut calls; no unbounded strings.Split(tokenString). Legacy unversioned golang-jwt/jwt is absent from vendor/modules.txt. Backport closure, not version-based non-applicability; scanner may still flag v5.2.1 metadata. No new regression tests.

**Доказательства / участки кода:**

- vendor/github.com/golang-jwt/jwt/v4/parser.go
- vendor/github.com/golang-jwt/jwt/v5/parser.go
- vendor/modules.txt

**Источники:** [источник 1](https://github.com/golang-jwt/jwt/security/advisories/GHSA-mh63-6h87-95cp), [источник 2](https://github.com/golang-jwt/jwt/commit/0951d184286dece21f73c85673fd308786ffe9c3), [источник 3](https://github.com/golang-jwt/jwt/commit/bf316c48137a1212f8d0af9288cc9ce8e59f1afb), [источник 4](https://pkg.go.dev/vuln/GO-2025-3553).

## CVE-2026-10084

**Вход:** infocves.txt, строки 146.

**Компонент:** github.com/grafana/grafana.

**Решение:** Дополнительное исправление не требуется для текущего состава/версии/пути вызова; обоснование ниже. Статус матрицы: `not_applicable_verified`.

**Обоснование:** Enterprise SAML single-logout request processing is absent from this OSS source build.

**Доказательства / участки кода:**

- pkg/enterprise is absent; authn production source has only ClientSAML identifier, not the Enterprise SLO verifier/handler.
- SPECS/grafana.spec selects OSS10.2.6 upstream source. Primary advisory specifies Grafana Enterprise configured for SAML single logout.
- Source-tree decision is not evidence that an external Enterprise deployment or its SAML code is patched.

**Источники:** [источник 1](https://grafana.com/security/security-advisories/cve-2026-10084).

## CVE-2026-128086

**Вход:** infocves.txt, строки 147.

**Компонент:** go.opentelemetry.io/otel.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1045-fix-CVE-2026-128086-otel-lazy-baggage.patch.new](../PATCH/1045-fix-CVE-2026-128086-otel-lazy-baggage.patch.new).

**Итоговые версии:** `go.opentelemetry.io/otel v1.33.0`.

**Обоснование:** Lazy baggage property parsing backported without removing the existing API limits; baggage package tests pass.

**Доказательства / участки кода:**

- `vendor/modules.txt:1930` — {"path": "vendor/modules.txt", "version": "v1.33.0", "line": 1930, "module": "go.opentelemetry.io/otel"}
- `vendor/go.opentelemetry.io/otel/baggage/baggage.go:242` — props = append(props, s)
- `vendor/go.opentelemetry.io/otel/baggage/baggage.go:311` — func parseMember(member string) (Member, error) {
- `vendor/go.opentelemetry.io/otel/baggage/baggage.go:320` — for _, pStr := range strings.Split(properties, propertyDelimiter) {
- `vendor/go.opentelemetry.io/otel/baggage/baggage.go:325` — props = append(props, p)
- `pkg/infra/tracing/tracing.go:358` — propagators = append(propagators, propagation.TraceContext{}, propagation.Baggage{})
- `pkg/infra/tracing/tracing.go:370` — propagation.TraceContext{}, propagation.Baggage{},

**Источники:** [источник 1](https://github.com/open-telemetry/opentelemetry-go/security/advisories/GHSA-rrfc-gjm9-cgrj), [источник 2](https://github.com/open-telemetry/opentelemetry-go/pull/9024), [источник 3](https://github.com/open-telemetry/opentelemetry-go/commit/f09d1de32f4ac7e5ef16394533721106b1a57b89), [источник 4](https://github.com/open-telemetry/opentelemetry-go/releases/tag/v1.47.0).

## GO-2026-6278

**Вход:** дополнительный идентификатор, отсутствует в infocves.txt.

**Компонент:** github.com/gorilla/websocket.

**Решение:** Исправлено в текущих исходниках/зависимостях; статус не является подтверждением уже установленного RPM. Статус матрицы: `fixed_by_revised_bundle`.

**Патчи:** [1052-fix-GO-2026-6278-websocket-mask.patch.new](../PATCH/1052-fix-GO-2026-6278-websocket-mask.patch.new).

**Итоговые версии:** `github.com/gorilla/websocket v1.5.3`.

**Обоснование:** Vendored v1.5.3 is in affected range and newMaskKey used math/rand.Uint32. Patch1052 backports upstream production change d67f41855da42d7bccd9ef050c49f7e54e783b95: crypto/rand.Reader and io.ReadFull generate mask bytes. This is an applied source fix, not non-applicability. Module version remains v1.5.3; version-only scanners require backport evidence.

**Доказательства / участки кода:**

- vendor/github.com/gorilla/websocket/conn.go
- vendor/modules.txt

**Источники:** [источник 1](https://pkg.go.dev/vuln/GO-2026-6278), [источник 2](https://github.com/gorilla/websocket/commit/d67f41855da42d7bccd9ef050c49f7e54e783b95).

## Исходный infocves.txt целиком

Копия: [infocves.txt](infocves.txt). SHA256: `b983d4b0d5a87fe04c132453a9474bfa5665168b78d27d3a1403c2467bc1c970`.

```text
CVE-2026-78661	golang.org/x/net
CVE-2026-97045	golang.org/x/net
GO-2026-6629 / CVE-2026-56851	golang.org/x/text - v0.22.0
GO-2026-6603 / CVE-2026-78659	golang.org/x/net - v0.36.0
GO-2026-6610 / CVE-2026-78660	golang.org/x/net - v0.36.0
GO-2026-6611 / CVE-2026-78669	golang.org/x/net - v0.36.0
GO-2026-6612 / CVE-2026-78663	golang.org/x/net - v0.36.0
GO-2026-6617 / CVE-2026-97032	golang.org/x/net - v0.36.0
CVE-2026-56852	golang.org/x/text v0.22.0
CVE-2026-56851	golang.org/x/text v0.22.0
CVE-2026-97032	golang.org/x/net v0.36.0
GO-2026-5932	golang.org/x/crypto v0.35.0
CVE-2026-81870	"go.opentelemetry.io/otel/sdk v1.34.0
go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc v1.34.0
go.opentelemetry.io/otel/exporters/otlp/otlptrace v1.34.0"
CVE-2026-97394	github.com/getkin/kin-openapi v0.129.0
CVE-2026-100353	github.com/getkin/kin-openapi v0.129.0
CVE-2026-100352	github.com/getkin/kin-openapi v0.129.0
CVE-2026-100351	github.com/getkin/kin-openapi v0.129.0
CVE-2026-100350	github.com/getkin/kin-openapi v0.129.0
CVE-2026-100349	github.com/getkin/kin-openapi v0.129.0
CVE-2020-8911	github.com/aws/aws-sdk-go v1.55.6
CVE-2020-8912	github.com/aws/aws-sdk-go v1.55.6
CVE-2026-97033	stdlib
CVE-2026-97034	stdlib
CVE-2026-97035	stdlib
CVE-2026-97036	stdlib
CVE-2026-97037	stdlib
CVE-2026-97038	stdlib
CVE-2026-97039	stdlib
CVE-2026-97040	stdlib
CVE-2026-97042	stdlib
CVE-2026-97043	stdlib
CVE-2026-97054	stdlib
GHSA-32gq-x56h-299c	filippo.io/age
CVE-2024-35255	github.com/Azure/azure-sdk-for-go/sdk/azidentity
CVE-2026-32952	github.com/Azure/go-ntlmssp
CVE-2026-111497	github.com/andybalholm/brotli
CVE-2025-8556	github.com/cloudflare/circl
CVE-2026-1229	github.com/cloudflare/circl
CVE-2024-28180	github.com/go-jose/go-jose/v3
CVE-2025-27144	github.com/go-jose/go-jose/v3
CVE-2026-116585	github.com/go-jose/go-jose/v3
CVE-2026-116586	github.com/go-jose/go-jose/v3
CVE-2026-116587	github.com/go-jose/go-jose/v3
CVE-2026-34986	github.com/go-jose/go-jose/v3
CVE-2024-45339	github.com/golang/glog
GHSA-w67g-5rqw-f597	github.com/gorilla/websocket
CVE-2018-18624	github.com/grafana/grafana
CVE-2019-19499	github.com/grafana/grafana
CVE-2020-11110	github.com/grafana/grafana
CVE-2020-12245	github.com/grafana/grafana
CVE-2020-12458	github.com/grafana/grafana
CVE-2020-12459	github.com/grafana/grafana
CVE-2020-13430	github.com/grafana/grafana
CVE-2020-24303	github.com/grafana/grafana
CVE-2022-31097	github.com/grafana/grafana
CVE-2022-31107	github.com/grafana/grafana
CVE-2022-31123	github.com/grafana/grafana
CVE-2022-31130	github.com/grafana/grafana
CVE-2022-35957	github.com/grafana/grafana
CVE-2022-36062	github.com/grafana/grafana
CVE-2022-39201	github.com/grafana/grafana
CVE-2022-39229	github.com/grafana/grafana
CVE-2022-39306	github.com/grafana/grafana
CVE-2022-39307	github.com/grafana/grafana
CVE-2022-39324	github.com/grafana/grafana
CVE-2022-39328	github.com/grafana/grafana
CVE-2024-10452	github.com/grafana/grafana
CVE-2024-11741	github.com/grafana/grafana
CVE-2024-1313	github.com/grafana/grafana
CVE-2024-1442	github.com/grafana/grafana
CVE-2024-6322	github.com/grafana/grafana
CVE-2024-9264	github.com/grafana/grafana
CVE-2025-1088	github.com/grafana/grafana
CVE-2025-12141	github.com/grafana/grafana
CVE-2025-3260	github.com/grafana/grafana
CVE-2025-3415	github.com/grafana/grafana
CVE-2025-3454	github.com/grafana/grafana
CVE-2025-41115	github.com/grafana/grafana
CVE-2025-41117	github.com/grafana/grafana
CVE-2025-4123	github.com/grafana/grafana
CVE-2025-6023	github.com/grafana/grafana
CVE-2026-102589	github.com/grafana/grafana
CVE-2026-10601	github.com/grafana/grafana
CVE-2026-14199	github.com/grafana/grafana
CVE-2026-17033	github.com/grafana/grafana
CVE-2026-17183	github.com/grafana/grafana
CVE-2026-21720	github.com/grafana/grafana
CVE-2026-21721	github.com/grafana/grafana
CVE-2026-21722	github.com/grafana/grafana
CVE-2026-21723	github.com/grafana/grafana
CVE-2026-21724	github.com/grafana/grafana
CVE-2026-21727	github.com/grafana/grafana
CVE-2026-27876	github.com/grafana/grafana
CVE-2026-27877	github.com/grafana/grafana
CVE-2026-27880	github.com/grafana/grafana
CVE-2026-28374	github.com/grafana/grafana
CVE-2026-28376	github.com/grafana/grafana
CVE-2026-28379	github.com/grafana/grafana
CVE-2026-28380	github.com/grafana/grafana
CVE-2026-28383	github.com/grafana/grafana
CVE-2026-33376	github.com/grafana/grafana
CVE-2026-33377	github.com/grafana/grafana
CVE-2026-33378	github.com/grafana/grafana
CVE-2026-33380	github.com/grafana/grafana
CVE-2026-33381	github.com/grafana/grafana
CVE-2026-42127	github.com/grafana/grafana
CVE-2026-42129	github.com/grafana/grafana
CVE-2026-79656	github.com/grafana/grafana
CVE-2026-82014	github.com/grafana/grafana
CVE-2026-88858	github.com/grafana/grafana
CVE-2026-88967	github.com/grafana/grafana
CVE-2026-9029	github.com/grafana/grafana
CVE-2026-93294	github.com/grafana/grafana
CVE-2026-9703	github.com/grafana/grafana
CVE-2024-8986	github.com/grafana/grafana-plugin-sdk-go
CVE-2026-21728	github.com/grafana/tempo
CVE-2026-27878	github.com/grafana/tempo
CVE-2026-28377	github.com/grafana/tempo
CVE-2024-6104	github.com/hashicorp/go-retryablehttp
CVE-2019-3826	github.com/prometheus/prometheus
CVE-2026-119566	github.com/prometheus/prometheus
CVE-2026-40179	github.com/prometheus/prometheus
CVE-2026-42154	github.com/prometheus/prometheus
CVE-2026-44903	github.com/prometheus/prometheus
CVE-2025-29923	github.com/redis/go-redis/v9
CVE-2025-47908	github.com/rs/cors
CVE-2026-33487	github.com/russellhaering/goxmldsig
CVE-2026-73500	go.etcd.io/etcd/client/pkg/v3
CVE-2026-2303	go.mongodb.org/mongo-driver
CVE-2026-81869	go.opentelemetry.io/otel/sdk
CVE-2026-56864	golang.org/x/mod
CVE-2026-56865	golang.org/x/mod
CVE-2025-22868	golang.org/x/oauth2
CVE-2024-24786	google.golang.org/protobuf
CVE-2024-28180	gopkg.in/square/go-jose.v2
CVE-2026-106472	github.com/grafana/grafana
CVE-2026-106475	github.com/grafana/grafana
CVE-2026-107365	github.com/grafana/grafana
CVE-2026-128085	"go.opentelemetry.io/otel/sdk
go.opentelemetry.io/otel/trace"
CVE-2026-78661	golang.org/x/net
CVE-2026-97045	golang.org/x/net
CVE-2025-30204	github.com/golang-jwt/jwt/v5
CVE-2026-10084	github.com/grafana/grafana
CVE-2026-128086	go.opentelemetry.io/otel
```
