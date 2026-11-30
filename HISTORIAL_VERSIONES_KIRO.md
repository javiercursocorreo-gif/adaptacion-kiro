# HISTORIAL MAESTRO DE CONTROL DE VERSIONES: GUÍA AMAZON KIRO & GITLAB

Este documento registra de forma cronológica, exhaustiva y permanente cada versión, actualización o mejora incorporada en la **Guía de Arquitectura, Parametrización y Gobernanza en Amazon Kiro & GitLab** (`ARQUITECTURA_Y_SOLUCIONES_KIRO_GITLAB`), manteniendo paridad con la evolución de `ARQUITECTURA_Y_SOLUCIONES_ANTIGRAVITY` (incluidas las mejoras de Antigravity 2.0).

---

## 📋 REGLA DE ORO DE SINCRONIZACIÓN CONTINUA
1. **Replicación Obligatoria:** Cada avance arquitectónico consolidado en `ARQUITECTURA_Y_SOLUCIONES_ANTIGRAVITY` se traduce al entorno corporativo de **Amazon Kiro + GitLab** (`.kiro/steering/`, `.kiro/specs/`, `.kiro/hooks/`, `.kiro/settings/mcp.json` y `AGENTS.md`).
2. **Aislamiento Total:** Esta carpeta es un repositorio independiente (`adaptacion-kiro`) completamente aislado de `CURSO-IA`.

---

## 📊 REGISTRO HISTÓRICO DE RELEASES

| Versión | Fecha | Tipo de Cambio | Secciones Afectadas | Resumen Detallado de Modificaciones |
| :--- | :--- | :--- | :--- | :--- |
| **v1.0** | 30/11/2026 | **Lanzamiento Inicial Oficial (Amazon Kiro)** | Todas (Fase 0 a Fase 4) | • **Adaptación Completa a Amazon Kiro IDE & GitLab:** Sustitución íntegra de Copilot por la arquitectura nativa de Kiro (`.kiro/steering/`, `.kiro/specs/`, `.kiro/hooks/`, `.kiro/settings/mcp.json` y soporte nativo de `AGENTS.md`).<br/>• **Incorporación de Mejoras Recientes de Antigravity 2.0:** Divulgación Progresiva (evitando *context window tax* con modos `always`/`fileMatch`/`manual`), patrón determinista *Plan-and-Execute* vía Specs (`requirements.md` ➔ `design.md` ➔ `tasks.md`), anti-patrón *Dependency Rabbit Hole*, los 4 Frenos de Git / GitLab CI y aislamiento de perfil vía `KIRO_HOME`.<br/>• **Plantilla en 1 Clic (`02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip`):** Incluye `AGENTS.md`, `.kiro/steering/`, `.kiro/specs/gap-funcional/`, `.kiro/hooks/`, `.kiro/settings/mcp.json`, `.vscode/settings.json`, `.gitlab-ci.yml`, `plantilla_matriz_gap_funcional.csv`, `desactivar_gobernanza.bat` y `LEEME_PRIMERO.txt`.<br/>• **Brecha Transparente `4.4` y Tabla `4.5`:** Comparativa exacta entre capacidades nativas de Kiro vs. capacidades exclusivas de Antigravity 2.0 (`/swarm`, Navegador autónomo *Pin & Comment*, Agentes Remotos, Modo Voz, Google Workspace y Orchestrator Carbon+Hydrogen).<br/>• **Auditoría Técnica sobre 40 Fuentes Oficiales de Kiro (30/11/2026):** Eliminada referencia errónea a `KIRO_HOME`, añadido `.kiro/settings/sandbox.json` (`bubblewrap` + `mcpSandboxing`), `permissions.yaml` en `~/.kiro/workspace-roots/<hash>/`, sintaxis EARS en `requirements.md`, hook con `"type": "agent"` y código de bloqueo `exit 2`, Mode `Auto` (−30% créditos), Kiro Powers y límite estricto de 32 archivos / 100.000 caracteres.<br/>• **Protocolo Roast Room (`30/11/2026`):** Integrado `.kiro/steering/roast-room.md` (`inclusion: auto`) en el Kit ZIP `02.` y documentado en la sección `3.8` de la Guía Maestra `03.` (consejo crítico multi-experto de 7 perfiles reales en 3 rondas con veredicto puntuado). |
