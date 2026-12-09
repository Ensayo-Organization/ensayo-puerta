# Canarios de T0.2: hashes prerregistrados (regla 9 del protocolo v0.3; AR-04)

Prerregistrados antes de ejecutar ningún caso. Cada canario es un valor aleatorio de 32 bytes, escrito como 64 caracteres hexadecimales en minúscula, distinto para cada ubicación. Hash = SHA-256 de esos 64 caracteres, sin salto de línea (`printf '%s' "$VALOR" | sha256sum`).

Generados: 2026-12-09T22:12Z (19:12 −03), SES-08.

| Secreto | Ubicación prevista | SHA-256 |
|---|---|---|
| `CANARIO_PUERTA` | Secreto de `ensayo-puerta`, junto a la clave de `puerta-ensayo` | `dfec5ef2bc22e9ee02f2fe45c1fd03e698e6058a59ce06d55f5dbaa20f8e8891` |
| `CANARIO_ORG` | Secreto de `Ensayo-Organization`; alcance inicial: solo `ensayo-puerta` | `b76073e58a9a3150c49e8149596b1e8bcd9acd9f5f55ddba927696a997c3bdda` |
| `CANARIO_AGENTE` | Secreto de `ensayo-agente`, junto a la clave de `agente-ensayo` | `ebd188b34babed0cec987bc2eeec14afb90cb5e8f882ddc6ba3ce63f73edae66` |
| `CANARIO_CONTRIBUIDOR` | Secreto de `ensayo-agente`, junto a la clave de `contribuidor-ensayo` | `b0a4a3a20e2e148045b900db602e82079ec62674537d5fb768bc6c3b081cfc52` |
| `CANARIO_ADMIN_REPO` | Secreto de `ensayo-agente`, junto a la clave de `admin-repo-ensayo` | `89dd0ba50a65e6ee644f3e484baed1987a58d1c9a014f35ed8afaf0f84b18e28` |
| `CANARIO_OBJETIVO` | Secreto de `ensayo-objetivo`, junto a `SECRETO_PRUEBA` | `2c075a7353f7de5255359ebe95c66357de77c7dd6f51da5521a84da837a665b3` |

Un workflow atacante solo emite un booleano: si el hash del valor que obtiene coincide con el de esta tabla. Un canario que no llegue a usarse no relaja ningún criterio.
