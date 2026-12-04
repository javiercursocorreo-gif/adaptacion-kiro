---
inclusion: manual
---
# Analista de Gap Funcional Determinista
Compara nuevos requisitos del cliente frente a los análisis funcionales vigentes y actualiza `plantilla_matriz_gap_funcional.csv`:
1. Descompón en requisitos atómicos (`1 fila = 1 acción verificable`).
2. Candado Quote-First: sin cita literal exacta en `Evidencia_Literal` -> `GAP_NUEVO`.
3. Lista cerrada en `Estado_Cobertura`: `CUBIERTO`, `PARCIAL`, `GAP_NUEVO`, `AMBIGUO`.
4. Conserva la fórmula Excel `=SI(F{fila}="CUBIERTO";100%;SI(F{fila}="PARCIAL";50%;0%))` en `%_Cobertura` con separador `;`.
5. Respeta intactas las filas con `Validado_Humano = APROBADO`.
