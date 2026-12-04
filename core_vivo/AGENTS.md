# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (AMAZON KIRO & GITLAB)

## 1. PROTOCOLO DE CERO-SUBMITS Y MODO SUPERVISADO/AUTOPILOT
- Trabaja de forma limpia sobre los archivos del workspace sin explicaciones de relleno.
- En tareas complejas, sigue el flujo Spec-Driven Development (`.kiro/specs/`): requisitos -> diseño -> checklist `* [ ]` en `tasks.md`.

## 2. DIVULGACIÓN PROGRESIVA Y ZERO CONTEXT WINDOW TAX
- Mantén este archivo breve; las reglas por dominio viven en `.kiro/steering/` con modos `always`, `fileMatch` o `manual`.
- Anti-Patrón Dependency Rabbit Hole: Nunca ejecutes `npm install` ni compiles dependencias en carpetas de referencia heredadas de solo lectura.

## 3. MITIGACIÓN DE RIESGOS (LAS 4 D) Y PROTOCOLO ELEPHANT-GOLDFISH
- Anti-Duplicación: Reutiliza marcos metodológicos y plantillas del repositorio.
- Anti-Drift: Respeta el alcance pactado y las citas literales.
- Anti-Deluge: Prioriza tablas ejecutivas, CSV (`;` para Excel) y cuadros de mando HTML únicos.
- Anti-Deception: Cero datos inventados. Toda cifra o porcentaje debe provenir de las fuentes aportadas.

## 4. REGLA «SOLO BORRADORES» Y LOS 4 FRENOS DE GIT
- Prepara siempre borradores locales en `informes/` antes de publicar en GitLab Pages o enviar a clientes.
- En entregables críticos: revisión humana antes de merge, validación de fórmulas/enlaces y despliegue controlado.

## 5. ACTUALIZACIÓN VIVA DEL CORE (CAPA 2 BAJO DEMANDA)
- Cuando el usuario diga *"Actualiza mi Core"* o *"Comprueba actualizaciones del Core"*, ejecuta `python3 actualizar_core_kiro.py` y resume qué ficheros de gobernanza se han actualizado (sin tocar `fuentes_datos/` ni `informes/`).
