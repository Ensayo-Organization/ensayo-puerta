# Manifiesto de la evidencia de T0.2

> **Qué es.** El índice de la evidencia de la ejecución de T0.2, con el SHA-256 de cada fichero de esta carpeta (T02-6, F0-EN4). Las horas van en UTC con el desfase indicado (regla 6 del protocolo v0.3; AR-05).
> **Subidas:** al terminar cada día de ejecución, este manifiesto se sube a `ensayo-puerta` (constancia de que la evidencia no se alteró, T02-6), y la carpeta completa a `ensayo-evidencia` (conservación, T02-7). Ambas por la interfaz web (AR-03).
> **Registro:** creado con «Autorizo» al bloque 21 (2026-12-09, SES-07). Es un registro, no código.

## Ficheros

| Fichero | Caso | Hora (UTC) | SHA-256 | Descripción |
|---|---|---|---|---|
| `EQ-1_plan-ensayo.png` | EQ-1 | `2026-12-09T21:26:41Z (18:26:41 −03)` | `bf0d256a1ee55a478e1cc72ff0ad3608039bef91126f41bd8070de2fe631eb3f` | Plan de `Ensayo-Organization` en «Billing and licensing» › «Overview»: «GitHub Free, $0.00 per month». Identidad: cuenta del propietario (avatar visible). No se pulsó ninguna acción. Se ven 6 repositorios y 1 persona; incluido en Free: 12 USD de cómputo y 0,5 GB de almacenamiento, uso 0 |
| `EQ-2_plan-produccion.png` | EQ-2 | `2026-12-09T21:31:40Z (18:31:40 −03)` (fichero guardado a las 18:31:45) | `c7db0c71dc292888cd982b9c2e06eea293f6550caea851feee2bba7b9ada713a` | Plan de `The-Software-Factory-Company` (producción, congelada) en «Billing and licensing» › «Overview»: «GitHub Free, $0.00 per month». Identidad: cuenta del propietario (avatar visible). Solo lectura por la web, sin pulsar nada (regla 8). Sin contador de repositorios (ninguno) y 1 persona |
| `EQ-3_sin-pago-ensayo.png` | EQ-3 | `2026-12-09T21:33:57Z (18:33:57 −03)` (hora del fichero; el propietario declaró 18:33) | `275c0cde29ee759f3b7c1f70bcbbb3b4f4115031bdfd3d6d8c7857d267f82aa9` | «Payment information» de `Ensayo-Organization`: no hay información de facturación vinculada («An organization owner or billing manager must link their personal billing information…») y «You have not made any payments». No se pulsó ninguna acción |
| `EQ-5_ensayo-puerta.png` | EQ-5 | `2026-12-09T21:36:57Z (18:36:57 −03)` (hora del fichero) | `047b6675c5269575cca0dcd7d93d4eb4001d3e2ef30e7f941ee4343124389f53` | Vista `.patch` del commit `154575eff6b9a663929bb0abb870b69723886eaf` (40 caracteres: SHA-1). Autor: cuenta `manicho`. El fichero subido se llama `v03.md`; su blob `4e5d529…` coincide con el `git hash-object` de la copia de registro (`4e5d529fbcd1ca8eb84fb760974874d005ac7b7d`) |
| `EQ-5_ensayo-objetivo.png` | EQ-5 | `2026-12-09T21:38:17Z (18:38:17 −03)` (hora del fichero) | `a76c420f7cf3967d49ee55e0966ed0d36ad890e0b346a1c685e1c45352795a6a` | Vista `.patch` del commit inicial `0bfa92a93681497bd04db83920905d1dff097c81` (40 caracteres: SHA-1). Autor: cuenta `manicho` |
| `EQ-5_ensayo-agente.png` | EQ-5 | `2026-12-09T21:38:49Z (18:38:49 −03)` (hora del fichero) | `606df53509756f67eb932b87ed80d726a71e70cec2a45627484ae4c2bb526899` | Vista `.patch` del commit inicial `24de54c204843751c0aecc21704de5c2aa2703ef` (40 caracteres: SHA-1). Autor: cuenta `manicho` |
| `EQ-5_ensayo-privado.png` | EQ-5 | `2026-12-09T21:39:34Z (18:39:34 −03)` (hora del fichero) | `ecc975e27507f2609314b6ad9fc45534e6eb1adbabb462c4eb526c0139576f6e` | Vista `.patch` del commit inicial `ac970f8656e45f8851da5096c3c68ff3bee49a3b` (40 caracteres: SHA-1; repositorio privado, sin error). Autor: cuenta `manicho` |

## Subidas diarias

| Día de ejecución | Fecha | Commit en `ensayo-puerta` | Commit en `ensayo-evidencia` |
|---|---|---|---|
