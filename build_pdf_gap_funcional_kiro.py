#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_gap_funcional.py
Documento operativo independiente (Trabajo de Campo):
'PROCEDIMIENTO DE ANÁLISIS DE GAP FUNCIONAL DETERMINISTA CON AMAZON KIRO'
"""

import os
import subprocess
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_FILE = os.path.join(BASE_DIR, "01. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA_KIRO.pdf")
HTML_FILE = "/tmp/PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA_KIRO.html"
DOCX_FILE = os.path.join(BASE_DIR, "PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA_KIRO.docx")


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 32, A4[0] - 36, 32)
        self.drawString(36, 22, "Trabajo de Campo · Procedimiento de Gap Funcional Determinista (Amazon Kiro & Excel)")
        self.drawRightString(A4[0] - 36, 22, f"Página {self._pageNumber} de {page_count}")
        self.restoreState()


def generar_html():
    html = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Procedimiento de Gap Funcional Determinista con Amazon Kiro</title>
  <style>
    body { font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background:#f8fafc; color:#0f172a; margin:0; padding:32px 16px; line-height:1.6; }
    .container { max-width:960px; margin:0 auto; background:#fff; padding:40px 48px; border-radius:12px; box-shadow:0 4px 16px rgba(15,23,42,0.06); }
    .badge { display:inline-block; background:#eff6ff; color:#1e40af; border:1px solid #bfdbfe; font-size:11px; font-weight:700; padding:4px 10px; border-radius:999px; text-transform:uppercase; margin-bottom:10px; }
    h1 { font-size:24px; color:#0f172a; margin:0 0 8px 0; }
    .subtitle { font-size:14px; color:#475569; border-bottom:2px solid #1e40af; padding-bottom:14px; margin-bottom:20px; }
    h2 { font-size:17px; color:#1e3a8a; margin:24px 0 10px 0; border-left:4px solid #2563eb; padding-left:10px; }
    .box-warn { background:#fef2f2; border-left:4px solid #dc2626; padding:12px 16px; border-radius:6px; margin:14px 0; font-size:13.5px; }
    .box-ok { background:#f0fdf4; border-left:4px solid #16a34a; padding:12px 16px; border-radius:6px; margin:14px 0; font-size:13.5px; }
    .box-info { background:#f0f9ff; border-left:4px solid #0284c7; padding:12px 16px; border-radius:6px; margin:14px 0; font-size:13.5px; }
    table { width:100%; border-collapse:collapse; margin:14px 0; font-size:12.5px; }
    th, td { border:1px solid #cbd5e1; padding:8px 10px; text-align:left; vertical-align:top; }
    th { background:#f1f5f9; color:#0f172a; font-weight:700; }
    code { background:#f1f5f9; padding:2px 5px; border-radius:4px; font-size:12px; color:#0f172a; }
    ul, ol { padding-left:20px; }
    li { margin-bottom:6px; font-size:13.5px; }
  </style>
</head>
<body>
<div class="container">
  <span class="badge">Trabajo de Campo · Ingeniería de Requisitos (Amazon Kiro &amp; Excel)</span>
  <h1>Procedimiento de Análisis de Gap Funcional Determinista</h1>
  <div class="subtitle">Cómo comparar nuevos requisitos de clientes frente a los análisis funcionales del producto, controlar el porcentaje cubierto en Excel y garantizar resultados repetibles sin deriva probabilística.</div>

  <table>
    <thead><tr><th>Versión</th><th>Fecha</th><th>Estado</th><th>Alcance</th></tr></thead>
    <tbody><tr><td><b>v1.0</b></td><td>27/11/2026</td><td>Borrador de Campo Inicial</td><td>Definición de matriz Excel/CSV (9 columnas), las 5 reglas de determinismo, modelo de porcentajes y combinación Agente + Skill en Amazon Kiro.</td></tr></tbody>
  </table>

  <h2>1. El Problema: Por qué la IA cambia porcentajes y detecta diferencias distintas en cada ejecución</h2>
  <div class="box-warn">
    <strong>⚠️ El fallo clásico (Deriva Numérica e Interpretativa):</strong> Si pides a Amazon Kiro <em>«compara estos requisitos nuevos con mis análisis funcionales y dime qué porcentaje cubren»</em>, cada vez que lances la consulta no solo dará un porcentaje distinto (hoy 62%, mañana 71%), sino que <strong>puede interpretar y detectar diferencias distintas cada vez</strong> (hoy dar por <code>CUBIERTO</code> un requisito por una frase genérica y mañana marcarlo como <code>PARCIAL</code> al fijarse en otro matiz). Esto ocurre porque el motor es <strong>probabilístico</strong> y en Kiro Chat / Spec (VS Code) no se puede fijar <code>temperature=0</code>. Por ello, <strong>la fiabilidad y el determinismo deben imponerse mediante evidencia literal, descomposición atómica y fórmula matemática, nunca confiando en la interpretación libre de la IA</strong>.
  </div>

  <h2>2. Estructura de la Tabla Tipo Excel / CSV (<code>plantilla_matriz_gap_funcional.csv</code>)</h2>
  <table>
    <thead><tr><th>Columna</th><th>Contenido y Regla Estricta</th><th>Objetivo de Control</th></tr></thead>
    <tbody>
      <tr><td><strong>1. ID_Req</strong></td><td><code>REQ-001</code>, <code>REQ-002</code>...</td><td>Identificador único e inmutable por requisito atómico.</td></tr>
      <tr><td><strong>2. Requisito_Cliente</strong></td><td>Texto breve literal del cliente (1 sola acción).</td><td>Evita mezclar varias funcionalidades en una misma fila.</td></tr>
      <tr><td><strong>3. Modulo</strong></td><td>Área funcional (ej. <em>Facturación</em>, <em>Permisos</em>).</td><td>Permite filtrar y repartir el encargo entre analistas funcionales.</td></tr>
      <tr><td><strong>4. Doc_Producto_Ref</strong></td><td>Archivo y apartado exacto (o <code>NINGUNO</code>).</td><td>Trazabilidad directa al análisis funcional vigente.</td></tr>
      <tr><td><strong>5. Evidencia_Literal</strong></td><td>Cita textual exacta encontrada (o <code>NO EXISTE</code>).</td><td><strong>Candado anti-alucinación:</strong> sin cita literal no está cubierto.</td></tr>
      <tr><td><strong>6. Estado_Cobertura</strong></td><td>Lista cerrada de 4 valores: <code>CUBIERTO</code> | <code>PARCIAL</code> | <code>GAP_NUEVO</code> | <code>AMBIGUO</code></td><td>Elimina descripciones ambiguas o porcentajes inventados.</td></tr>
      <tr><td><strong>7. %_Cobertura</strong></td><td><strong>Fórmula Excel:</strong> <code>=SI(F2="CUBIERTO";100%;SI(F2="PARCIAL";50%;0%))</code></td><td><strong>100% determinista:</strong> el porcentaje lo calcula Excel, no la IA.</td></tr>
      <tr><td><strong>8. Gap_Para_Analistas</strong></td><td>Qué parte exacta falta implementar (vacío si <code>CUBIERTO</code>).</td><td>Encargo directo y accionable para los analistas funcionales.</td></tr>
      <tr><td><strong>9. Validado_Humano</strong></td><td><code>PENDIENTE</code> | <code>APROBADO</code></td><td>Congela las filas revisadas para no reevaluarlas en el futuro.</td></tr>
    </tbody>
  </table>

  <h2>3. Las 5 Reglas de Oro para Asegurar el Determinismo</h2>
  <ol>
    <li><strong>Descomposición Atómica Previa:</strong> Antes de comparar nada, trocea el pliego del cliente en requisitos de 1 sola acción verificable (<code>1 fila = 1 requisito</code>) y congela esa lista en GitLab. Si un párrafo pide «exportar a PDF y enviar por email», se divide en dos filas independientes.</li>
    <li><strong>Prohibido que la IA calcule porcentajes:</strong> Amazon Kiro solo elige una de las 4 etiquetas cerradas (<code>CUBIERTO</code>, <code>PARCIAL</code>, <code>GAP_NUEVO</code>, <code>AMBIGUO</code>). Excel calcula el porcentaje por fila y el promedio total del proyecto (<code>=PROMEDIO(...)</code>).</li>
    <li><strong>Regla <em>Quote-First</em> (Sin evidencia literal = <code>GAP_NUEVO</code>):</strong> Prohibido marcar <code>CUBIERTO</code> o <code>PARCIAL</code> si Amazon Kiro no copia en <code>Evidencia_Literal</code> la frase exacta del análisis funcional vigente.</li>
    <li><strong>Ejecución Incremental sobre GitLab:</strong> Las filas marcadas como <code>APROBADO</code> por el consultor quedan bloqueadas. Al llegar cambios futuros, Amazon Kiro solo analiza filas nuevas o en estado <code>PENDIENTE</code>.</li>
    <li><strong>Doble Pase <em>Elephant-Goldfish</em>:</strong> Una segunda pasada en un chat limpio revisa únicamente si las citas de <code>Evidencia_Literal</code> coinciden de verdad con el análisis funcional.</li>
  </ol>

  <h2>4. Cómo se miden los requisitos a medias (<code>PARCIAL</code>): 50% fijo vs. Subcriterios</h2>
  <div class="box-info">
    <strong>📊 Dos niveles de precisión según lo que necesite el consultor:</strong><br/>
    • <strong>Estándar Base (Simple — <code>0% / 50% / 100%</code>):</strong> Todo requisito <code>CUBIERTO</code> suma 100%, todo <code>GAP_NUEVO</code> suma 0% y todo requisito que existe solo a medias (<code>PARCIAL</code>) suma fijo un <strong>50%</strong> mediante fórmula de Excel.<br/>
    • <strong>Modo Alta Precisión (Descomposición en Sub-piezas):</strong> Si un requisito grande está a medias (ej. <em>pantalla hecha, cálculo hecho, pero falta el informe</em>), se divide en 3 filas atómicas (<code>REQ-010a</code>, <code>REQ-010b</code>, <code>REQ-010c</code>). Así dos filas suman 100% y una 0%, dando exactamente <strong>66,7%</strong> matemático sin subjetividad.
  </div>

  <h2>5. ¿Skill o Agente dedicado en Amazon Kiro? (Trabajan juntos)</h2>
  <div class="box-ok">
    <strong>🧩 No son excluyentes, trabajan juntos (y ya vienen precreados en el ZIP):</strong><br/>
    • El <strong>Agente</strong> (<code>.kiro/steering/analista-gap.md</code>) es el <strong>trabajador autónomo</strong> que aparece automáticamente en tu desplegable de Amazon Kiro al descomprimir el ZIP, sin tener que configurarlo a mano.<br/>
    • El <strong>Skill</strong> (<code>.github/promptsSpec: analizar-gap-requisitos.prompt.md</code>) es la <strong>receta obligatoria</strong> con las 9 columnas y las 5 reglas de determinismo que ese Agente obedece paso a paso.
  </div>

  <h2>6. Cómo arrancarlo en Amazon Kiro en 2 clics (y por qué usamos <code>.csv</code> para Excel)</h2>
  <div class="box-info">
    <strong>⚡ Arranque Práctico en tu PC de Empresa:</strong><br/>
    1. <strong>¿Por qué <code>.csv</code> y no <code>.xlsx</code>?</strong> Amazon Kiro edita directamente archivos <code>.csv</code> sin errores (mientras que un <code>.xlsx</code> cerrado es binario). Nuestro archivo <code>plantilla_matriz_gap_funcional.csv</code> usa separador <code>;</code> para que <strong>Microsoft Excel lo abra en columnas con un doble clic</strong> ejecutando automáticamente todas las fórmulas.<br/>
    2. <strong>Paso 1:</strong> Abre Kiro Chat / Spec y selecciona en el desplegable de agentes a <strong>«Analista Gap»</strong> (o escribe <code>Spec: analizar-gap-requisitos</code>).<br/>
    3. <strong>Paso 2:</strong> Adjunta con <code>#file</code> el documento de nuevos requisitos del cliente y envíalo. Amazon Kiro rellenará las filas nuevas en <code>plantilla_matriz_gap_funcional.csv</code> respetando intactas las ya marcadas como <code>APROBADO</code>.
  </div>
</div>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)
    print("✅ HTML generado:", HTML_FILE)


def generar_pdf():
    doc = SimpleDocTemplate(
        PDF_FILE, pagesize=A4,
        leftMargin=38, rightMargin=38, topMargin=32, bottomMargin=38
    )
    styles = getSampleStyleSheet()
    PAGE_WIDTH = A4[0] - 76

    c_navy = colors.HexColor("#0F172A")
    c_blue = colors.HexColor("#1E40AF")

    title_style = ParagraphStyle("T", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=15, leading=18.5, textColor=c_navy, spaceAfter=3)
    sub_style = ParagraphStyle("S", parent=styles["Normal"], fontName="Helvetica", fontSize=9.2, leading=12.5, textColor=colors.HexColor("#475569"), spaceAfter=5)
    h1_style = ParagraphStyle("H1", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=c_blue, spaceBefore=7, spaceAfter=3, keepWithNext=True)
    body_style = ParagraphStyle("B", parent=styles["Normal"], fontName="Helvetica", fontSize=9.2, leading=12.5, textColor=colors.HexColor("#1E293B"), spaceAfter=3)
    bullet_style = ParagraphStyle("BL", parent=styles["Normal"], fontName="Helvetica", fontSize=9.0, leading=12.2, textColor=colors.HexColor("#1E293B"), leftIndent=12, spaceAfter=2.5)
    th_style = ParagraphStyle("TH", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.4, leading=11.0, textColor=c_navy)
    td_style = ParagraphStyle("TD", parent=styles["Normal"], fontName="Helvetica", fontSize=8.2, leading=10.8, textColor=colors.HexColor("#334155"))
    td_bold = ParagraphStyle("TDB", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.2, leading=10.8, textColor=c_navy)

    story = []
    story.append(Paragraph("Procedimiento de Análisis de Gap Funcional Determinista (Amazon Kiro & Excel)", title_style))
    story.append(Paragraph("<b>Trabajo de Campo · Ingeniería de Requisitos:</b> Comparación controlada de nuevos requisitos de cliente frente al análisis funcional vigente del producto.<br/>🌐 <b>Portal oficial siempre actualizado:</b> <a href=\"https://javiercursocorreo-gif.github.io/adaptacion-kiro/\" color=\"#1D4ED8\"><u><b>https://javiercursocorreo-gif.github.io/adaptacion-kiro/ ↗</b></u></a>", sub_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=0, spaceAfter=6))

    # Introducción de los 3 documentos de la entrega
    p_intro = Table([[Paragraph(
        "<b>📦 Qué incluye esta entrega (3 archivos oficiales):</b><br/>"
        "• <b>01. PROCEDIMIENTO_GAP_FUNCIONAL_DETERMINISTA_KIRO.pdf</b> (este documento): Manual paso a paso para ejecutar tu comparativa en Excel.<br/>"
        "• <b>02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip:</b> Carpeta lista para descomprimir y abrir en Amazon Kiro con toda la configuración ya montada.<br/>"
        "• <b>03. ARQUITECTURA_Y_SOLUCIONES_KIRO_GITLAB.pdf:</b> Guía Maestra técnica de gobernanza, seguridad, Steering, Hooks y GitLab.",
        body_style
    )]], colWidths=[PAGE_WIDTH])
    p_intro.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ("BOX", (0,0), (-1,-1), 0.8, colors.HexColor("#94A3B8")),
        ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 8), ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ]))
    story.append(p_intro)
    story.append(Spacer(1, 4))

    # Version box
    t_ver = Table([
        [Paragraph("Versión", th_style), Paragraph("Fecha", th_style), Paragraph("Estado", th_style), Paragraph("Alcance del Documento de Campo", th_style)],
        [Paragraph("<b>v1.0</b>", td_bold), Paragraph("27/11/2026", td_style), Paragraph("Inicial (Campo)", td_style), Paragraph("Matriz Excel/CSV (9 columnas), 5 reglas de determinismo, porcentajes (0%/50%/100% vs. sub-piezas) y arquitectura Skill + Agente.", td_style)]
    ], colWidths=[45, 58, 72, 348.27])
    t_ver.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#E2E8F0")),
        ("BACKGROUND", (0,1), (-1,1), colors.HexColor("#F8FAFC")),
        ("BOX", (0,0), (-1,-1), 0.6, colors.HexColor("#94A3B8")),
        ("INNERGRID", (0,0), (-1,-1), 0.4, colors.HexColor("#CBD5E1")),
        ("TOPPADDING", (0,0), (-1,-1), 2.5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 2.5),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
    ]))
    story.append(t_ver)
    story.append(Spacer(1, 5))

    # 1. INSTRUCCIONES COMPLETAS PASO A PASO PARA EL CONSULTOR (8 PASOS)
    story.append(Paragraph("1. Guía Paso a Paso para el Consultor: Qué hacer desde el minuto 1 (8 Pasos)", h1_style))
    p_run = Table([[Paragraph(
        "<b>⚡ Paso 1 — Descomprimir y abrir en Kiro:</b> Extrae <code>02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip</code> en una carpeta nueva (ej. <code>C:\\Proyectos\\Gap-Cliente\\</code>), abre <b>Amazon Kiro IDE</b>, pulsa <i>File &gt; Open Folder...</i> y selecciona esa carpeta. En el selector de modelo elige <b>Auto</b> (ahorra ~30% de créditos) y empieza en modo <b>Supervised</b> (para aprobar cada cambio con un clic) o <b>Autopilot</b>.<br/>"
        "<b>⚡ Paso 2 — Colocar cada documento en su subcarpeta:</b> Dentro de <code>fuentes_datos/</code> verás dos carpetas ya creadas para no mezclar nada con la configuración:<br/>"
        "&nbsp;&nbsp;• <code>fuentes_datos/01_REQUISITOS_CLIENTE/</code> ➔ Copia aquí los requisitos nuevos del cliente.<br/>"
        "&nbsp;&nbsp;• <code>fuentes_datos/02_ANALISIS_PRODUCTO/</code> ➔ Copia aquí los análisis funcionales vigentes de tu producto.<br/>"
        "<b>⚡ Paso 3 — Convertir Word/PDF largos (solo si aplica):</b> Kiro limita la lectura directa a 32 archivos / 100.000 caracteres. Si tus documentos son Word (<code>.docx</code>) o PDF pesados, pídele primero en el chat: <i>«Convierte los .docx y .pdf de fuentes_datos/ a archivos .txt limpios antes de analizar»</i>.<br/>"
        "<b>⚡ Paso 4 — Lanzar el análisis determinista:</b> En Kiro Chat escribe exactamente:<br/>"
        "<i>«Aplica #analista-gap y el Spec .kiro/specs/gap-funcional/ sobre fuentes_datos/ para actualizar plantilla_matriz_gap_funcional.csv»</i>. (Si algo no te convence durante la ejecución, usa el botón <b>Rewind</b> de Kiro para volver atrás al instante).<br/>"
        "<b>⚡ Paso 5 — Doble chequeo en chat limpio (Recomendado):</b> Abre un <b>chat nuevo</b> (mente limpia) y pídele: <i>«Audita las filas PENDIENTE de plantilla_matriz_gap_funcional.csv y verifica que cada Evidencia_Literal existe de verdad en fuentes_datos/02_ANALISIS_PRODUCTO/»</i>.<br/>"
        "<b>⚡ Paso 6 — Abrir en Excel y validar (<code>Validado_Humano</code>):</b> Abre <code>plantilla_matriz_gap_funcional.csv</code> en Excel (separador <code>;</code>, fórmula <code>=SI(...)</code>). Todas las filas salen como <code>PENDIENTE</code>. Revisa cada fila: si estás conforme, cambia <code>PENDIENTE</code> por <b><code>APROBADO</code></b> (nada más; si corriges el estado o texto, el <code>%</code> se recalcula solo). Deja en <code>PENDIENTE</code> las que tengan dudas. <b>Guarda manteniendo el formato CSV</b>. Si quieres un Excel bonito con colores para dirección, pídele a Kiro: <i>«Genera un .xlsx formateado a partir de plantilla_matriz_gap_funcional.csv»</i>.<br/>"
        "<b>⚡ Paso 7 — Cuando lleguen nuevos requisitos del cliente (2ª ronda):</b> Copia el nuevo documento en <code>fuentes_datos/01_REQUISITOS_CLIENTE/</code> y vuelve a lanzar el comando del Paso 4. <b>¿Para qué sirvió marcar <code>APROBADO</code>?</b> Las filas <code>APROBADO</code> quedan <b>congeladas</b>: Kiro tiene prohibido tocarlas, así que solo evaluará lo nuevo y lo <code>PENDIENTE</code>.<br/>"
        "<b>⚡ Paso 8 — (Opcional) Modo Alta Precisión y Marcha Atrás:</b> Para desdoblar filas <code>PARCIAL</code> en sub-piezas exactas (<code>REQ-XXXa/b/c</code>), pide: <i>«Convierte las filas PARCIAL en PENDIENTE a Modo Alta Precisión»</i>. Y si en cualquier momento quieres quitar toda la configuración de Kiro de la carpeta, haz doble clic en <code>desactivar_gobernanza.bat</code>.",
        ParagraphStyle("BSteps", parent=body_style, fontSize=9.2, leading=12.6)
    )]], colWidths=[PAGE_WIDTH])
    p_run.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#EFF6FF")),
        ("BOX", (0,0), (-1,-1), 1.2, colors.HexColor("#1D4ED8")),
        ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 8), ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ]))
    story.append(p_run)
    story.append(Spacer(1, 6))

    # 2. Qué viene ya automatizado en el Kit ZIP
    story.append(Paragraph("2. Todo es automático: Qué viene ya preconfigurado en el Kit ZIP (No tienes que hacer nada)", h1_style))
    p_ok = Table([[Paragraph("<b>🧩 Cero configuración manual:</b> No tienes que programar ni montar las reglas que se explican en los puntos 3 a 6 de la página siguiente. La guía <code>.kiro/steering/analista-gap.md</code>, los requisitos en EARS (<code>.kiro/specs/gap-funcional/</code>), el hook de control en <code>.kiro/hooks/</code> y la plantilla <code>plantilla_matriz_gap_funcional.csv</code> cargan automáticamente al abrir la carpeta en Amazon Kiro.", ParagraphStyle("BAuto", parent=body_style, fontSize=9.2, leading=12.6))]], colWidths=[PAGE_WIDTH])
    p_ok.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#F0FDF4")),
        ("BOX", (0,0), (-1,-1), 0.8, colors.HexColor("#16A34A")),
        ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 8), ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ]))
    story.append(KeepTogether([p_ok]))
    story.append(PageBreak())

    # 3. El Problema (Explicación técnica)
    story.append(Paragraph("3. Por qué este método: El problema de la deriva numérica e interpretativa", h1_style))
    p_warn = Table([[Paragraph("<b>⚠️ Causa raíz:</b> Si se pide a Amazon Kiro <i>«compara estos requisitos nuevos con mis documentos»</i> sin estructura, en cada ejecución no solo baila el porcentaje (62% vs. 71%), sino que <b>puede detectar diferencias distintas cada vez</b> (hoy marcar <code>CUBIERTO</code> por una frase genérica y mañana <code>PARCIAL</code> por un matiz). La <i>Evidencia Literal</i> + <i>Descomposición Atómica</i> + <i>Congelación</i> + <i>Fórmula Excel</i> eliminan esa subjetividad.", body_style)]], colWidths=[PAGE_WIDTH])
    p_warn.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#FEF2F2")),
        ("BOX", (0,0), (-1,-1), 0.8, colors.HexColor("#DC2626")),
        ("TOPPADDING", (0,0), (-1,-1), 3.5), ("BOTTOMPADDING", (0,0), (-1,-1), 3.5),
        ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(p_warn)

    # 4. Tabla Excel
    story.append(Paragraph("4. Estructura de la Matriz Excel / CSV (plantilla_matriz_gap_funcional.csv)", h1_style))
    cols_data = [
        [Paragraph("Columna", th_style), Paragraph("Contenido y Regla Estricta", th_style), Paragraph("Objetivo de Control", th_style)],
        [Paragraph("<b>1. ID_Req</b>", td_bold), Paragraph("<code>REQ-001</code>, <code>REQ-002</code>...", td_style), Paragraph("Identificador único e inmutable por requisito atómico.", td_style)],
        [Paragraph("<b>2. Requisito_Cliente</b>", td_bold), Paragraph("Texto breve literal del cliente (1 sola acción).", td_style), Paragraph("Evita mezclar varias funcionalidades en una misma fila.", td_style)],
        [Paragraph("<b>3. Modulo</b>", td_bold), Paragraph("Área funcional (ej. Facturación, Permisos).", td_style), Paragraph("Permite filtrar y repartir trabajo entre analistas.", td_style)],
        [Paragraph("<b>4. Doc_Producto_Ref</b>", td_bold), Paragraph("Archivo y apartado exacto (o <code>NINGUNO</code>).", td_style), Paragraph("Trazabilidad directa al análisis funcional vigente.", td_style)],
        [Paragraph("<b>5. Evidencia_Literal</b>", td_bold), Paragraph("Cita textual exacta encontrada (o <code>NO EXISTE</code>).", td_style), Paragraph("<b>Candado anti-alucinación:</b> sin cita literal no está cubierto.", td_style)],
        [Paragraph("<b>6. Estado_Cobertura</b>", td_bold), Paragraph("Lista cerrada: <code>CUBIERTO</code> | <code>PARCIAL</code> | <code>GAP_NUEVO</code> | <code>AMBIGUO</code>", td_style), Paragraph("Elimina descripciones ambiguas o porcentajes inventados.", td_style)],
        [Paragraph("<b>7. %_Cobertura</b>", td_bold), Paragraph("<b>Fórmula Excel:</b> <code>=SI(F2=\"CUBIERTO\";100%;SI(F2=\"PARCIAL\";50%;0%))</code>", td_style), Paragraph("<b>100% determinista:</b> lo calcula Excel, nunca la IA.", td_style)],
        [Paragraph("<b>8. Gap_Para_Analistas</b>", td_bold), Paragraph("Qué parte exacta falta implementar (vacío si <code>CUBIERTO</code>).", td_style), Paragraph("Encargo directo y accionable para analistas funcionales.", td_style)],
        [Paragraph("<b>9. Validado_Humano</b>", td_bold), Paragraph("<code>PENDIENTE</code> | <code>APROBADO</code>", td_style), Paragraph("Congela filas revisadas para no reevaluarlas en el futuro.", td_style)],
    ]
    t_cols = Table(cols_data, colWidths=[100, 215, 208.27])
    t_cols.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#F1F5F9")),
        ("BOX", (0,0), (-1,-1), 0.8, colors.HexColor("#94A3B8")),
        ("INNERGRID", (0,0), (-1,-1), 0.4, colors.HexColor("#CBD5E1")),
        ("TOPPADDING", (0,0), (-1,-1), 1.6), ("BOTTOMPADDING", (0,0), (-1,-1), 1.6),
        ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
    ]))
    story.append(t_cols)

    # 5. Las 5 Reglas de Determinismo
    story.append(Paragraph("5. Las 5 Reglas de Oro que Aseguran el Determinismo", h1_style))
    story.append(Paragraph("• <b>1. Descomposición Atómica Previa:</b> Trocear primero el documento del cliente en requisitos de 1 sola acción verificable (<code>1 fila = 1 requisito</code>) y congelar esa lista base en GitLab.", bullet_style))
    story.append(Paragraph("• <b>2. Prohibido que la IA estime porcentajes:</b> Amazon Kiro solo clasifica en una de las 4 etiquetas cerradas. Excel calcula cada fila y el porcentaje total del proyecto (<code>=PROMEDIO(...)</code>).", bullet_style))
    story.append(Paragraph("• <b>3. Regla Quote-First (Sin cita literal = GAP_NUEVO):</b> Prohibido marcar <code>CUBIERTO</code> o <code>PARCIAL</code> si no copia la frase exacta del análisis funcional vigente.", bullet_style))
    story.append(Paragraph("• <b>4. Ejecución Incremental sobre GitLab:</b> Las filas <code>APROBADO</code> quedan congeladas; en futuras rondas Amazon Kiro solo evalúa filas nuevas o en estado <code>PENDIENTE</code>.", bullet_style))
    story.append(Paragraph("• <b>5. Doble Pase Elephant-Goldfish:</b> Una segunda revisión en chat limpio audita exclusivamente que las citas en <code>Evidencia_Literal</code> existan de verdad.", bullet_style))

    # 6. Porcentajes
    story.append(Paragraph("6. Cómo se miden los requisitos a medias (PARCIAL): 50% fijo vs. Sub-piezas", h1_style))
    story.append(Paragraph("• <b>Estándar Base (Simple — 0% / 50% / 100%):</b> <code>CUBIERTO</code> suma 100%, <code>GAP_NUEVO</code> suma 0% y cualquier requisito a medias (<code>PARCIAL</code>) suma fijo un <b>50%</b> por fórmula de Excel.<br/>• <b>Modo Alta Precisión (Descomposición en Sub-piezas):</b> Si un requisito complejo está a medias (ej. pantalla y cálculo hechos, pero falta el informe), se parte en 3 filas atómicas (<code>REQ-010a/b/c</code>): dos dan 100% y una 0%, obteniendo un <b>66,7%</b> matemático exacto sin subjetividad.", body_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print("✅ PDF generado:", PDF_FILE)


def compilar_docx():
    try:
        subprocess.run(["textutil", "-convert", "docx", HTML_FILE, "-output", DOCX_FILE], check=True)
        print("✅ DOCX generado:", DOCX_FILE)
    except Exception as e:
        print("⚠️ No se pudo generar DOCX:", e)


if __name__ == "__main__":
    generar_html()
    generar_pdf()
    compilar_docx()
