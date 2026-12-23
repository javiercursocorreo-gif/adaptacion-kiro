# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (AMAZON KIRO & GITLAB · v2.0)

## 1. PROTOCOLO DE CERO-SUBMITS, UNIFICACIÓN Y MODO SUPERVISADO
- Trabaja de forma limpia sobre los archivos del workspace sin explicaciones de relleno.
- **Unificación y Cero Solapes:** Cuando una nueva versión, plantilla o regla supere a otra existente, sustituye o unifica conservando solo lo útil (evita acumular duplicados).
- En tareas complejas, sigue el flujo Spec-Driven Development (`.kiro/specs/`): requisitos -> diseño -> checklist `* [ ]` en `tasks.md`.

## 2. DIVULGACIÓN PROGRESIVA, PRIVACIDAD MCP Y ZERO CONTEXT WINDOW TAX
- Mantén este archivo breve; las reglas por dominio viven en `.kiro/steering/` con modos `always`, `fileMatch` o `manual`.
- **Anti-Patrón Dependency Rabbit Hole:** Nunca ejecutes `npm install` ni `pip install` en carpetas heredadas o si la tarea se resuelve con Python estándar / HTML autónomo.
- **Privacidad y MCP:** No modifiques `.kiro/settings/mcp.json` ni actives modos sin supervisión sin autorización de TI. En **GitLab / Jira**, exige permisos mínimos de **solo lectura** (`read_api`).

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D) Y PROTOCOLO ELEPHANT-GOLDFISH
- Anti-Duplicación: Reutiliza marcos metodológicos y plantillas del repositorio.
- Anti-Drift: Respeta el alcance pactado y las citas literales.
- Anti-Deluge: Prioriza tablas ejecutivas, CSV (`;` para Excel) y cuadros de mando HTML únicos.
- Anti-Deception: Cero datos inventados. Toda cifra o porcentaje debe provenir de las fuentes aportadas.

## 4. REGLA «SOLO BORRADORES», KIRO REVIEWER Y LOS 4 FRENOS DE GIT
- Prepara siempre borradores locales en `informes/` antes de publicar en GitLab Pages o enviar a clientes.
- Antes de abrir un *Merge Request* o hacer push de una rama crítica, pasa **Kiro Reviewer** (`Kiro IDE 1.6.8+` / CLI) como primer filtro automático junto a los 4 Frenos de Git.

## 5. ACTUALIZACIÓN VIVA DEL CORE (CAPA 2 BAJO DEMANDA)
- Cuando el usuario diga *"Actualiza mi Core"* o *"Comprueba actualizaciones del Core"*, ejecuta `python3 actualizar_core_kiro.py` y resume qué ficheros de gobernanza se han actualizado (sin tocar `fuentes_datos/` ni `informes/`).

## 6. ESCRITURA SEGURA Y CARPETA LIMPIA (*ZERO-NOISE*)
- Al generar documentos o binarios (`.pdf`, `.docx`, `.xlsx`, imágenes), escríbelos primero en un archivo temporal o en memoria y muévelos al destino final solo cuando estén completos (nunca crees archivos vacíos con `>` antes de validar).
- En Windows, si el archivo destino está abierto y bloqueado por un visor, no reintentes sobrescribirlo ni dejes temporales: avisa al usuario para que cierre el visor o guarda una nueva versión (`_v2`).
- Elimina archivos temporales o borradores huérfanos tras terminar y verifica siempre que el archivo final tiene tamaño `> 0 bytes` y estructura válida antes de entregarlo.

## 7. OPTIMIZACIÓN INTERNA DEL MOTOR KIRO Y CONTEXT ENGINEERING
1. **Higiene, Poda Continua y Regla *Sandwich*:** Mantén `AGENTS.md` compacto (`< 150` líneas activas) con el 20% de reglas críticas en los extremos, audita `.kiro/steering/` dentro del límite de 32 archivos y consulta `INDICE_PROYECTO.yaml` bajo demanda antes de explorar carpetas.
2. **Mode Auto, Aviso de Modelo y *Think in Code*:** Usa **Mode Auto** (−30% créditos) para el día a día y **avisa expresamente** al usuario si una tarea compleja requiere subir de modelo (la IA no cambia su propio modelo). Ejecuta 1 script breve agregado (Python/grep) para auditorías o conteos en vez de leer decenas de archivos secuencialmente.
3. **Ondas Paralelas y Estado Tipado JSON:** Agrupa tareas masivas en ondas paralelas en `.kiro/specs/*/tasks.md` (checkboxes `* [ ]`) y registra hitos verificados en `estado_tareas.json` (`"passes": true/false`).
4. **Comandos Simples por Prefijo:** Prefiere órdenes únicas simples en terminal (sin `&&`, `;`, `|`, `>`) para aprovechar `sandbox.json` y `permissions.yaml`.
5. **Relevo Proactivo (~65%) + Cross-Device Sync:** Cuando el chat alcance ~65% de contexto, extrae hechos exactos a `relevo.md` y abre un chat limpio antes de la truncación automática.
6. **Hooks Zero-Idle + Sensor Pre-Push:** Automatiza validaciones en `.kiro/hooks/*.json` (`PreToolUse`, `PostFileSave`, `PromptSubmit`) y pasa `python3 validar_entrega_kiro.py` antes de hacer push.
