#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_pdf_kiro_gitlab.py
Genera la Guía Maestra Técnica y de Gobernanza para Consultores Senior (+65) en Entornos Corporativos:
'GUÍA DE ARQUITECTURA, PARAMETRIZACIÓN Y GOBERNANZA EN GITHUB AMAZON KIRO & GITLAB'
(Edición Íntegra Extensa: Tabla oficial de control de versiones v1.0, equivalencia VS Code y Antigravity,
demostración exhaustiva de aislamiento respecto a TI, desmitificación de la carpeta .github en GitLab,
entorno de pruebas sandbox, protocolo de marcha atrás en 5 segundos, mitigación de las 4 D y GitLab Pages).
"""

import os
import sys
import subprocess
import shutil
import zipfile
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PDF_FILE = os.path.join(BASE_DIR, "03. ARQUITECTURA_Y_SOLUCIONES_KIRO_GITLAB.pdf")
HTML_FILE = os.path.join(BASE_DIR, "ARQUITECTURA_Y_SOLUCIONES_KIRO_GITLAB.html")
DOCX_FILE = os.path.join(BASE_DIR, "ARQUITECTURA_Y_SOLUCIONES_KIRO_GITLAB.docx")
ZIP_FILE = os.path.join(BASE_DIR, "02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip")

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
        left_text = "Gobernanza Amazon Kiro & GitLab • Versión web en vivo: https://javiercursocorreo-gif.github.io/adaptacion-kiro"
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawString(36, 22, left_text)
        self.drawRightString(A4[0] - 36, 22, page_text)
        self.restoreState()

def generar_html():
    html = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Guía de Gobernanza y Productividad con Amazon Kiro & GitLab para Consultores Senior</title>
    <style>
        :root {
            --bg-body: #f8fafc;
            --bg-card: #ffffff;
            --text-main: #0f172a;
            --text-muted: #475569;
            --border: #e2e8f0;
            --primary: #1e40af;
            --primary-dark: #1e3a8a;
            --danger: #dc2626;
            --danger-bg: #fef2f2;
            --danger-border: #f87171;
            --success: #16a34a;
            --success-bg: #f0fdf4;
            --success-border: #4ade80;
            --callout-bg: #f0f9ff;
            --callout-border: #38bdf8;
            --rollback-bg: #fffbeb;
            --rollback-border: #f59e0b;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-main);
            line-height: 1.6;
            margin: 0;
            padding: 40px 20px;
        }
        .container {
            max-width: 960px;
            margin: 0 auto;
            background: var(--bg-card);
            border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.05);
            padding: 40px;
            border: 1px solid var(--border);
        }
        .badge-corp {
            display: inline-block;
            background: #e0e7ff;
            color: #3730a3;
            font-size: 11px;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 9999px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 12px;
        }
        h1 {
            color: #0f172a;
            font-size: 25px;
            margin-top: 0;
            margin-bottom: 8px;
            border-bottom: 3px solid var(--primary);
            padding-bottom: 12px;
        }
        .subtitle {
            font-size: 14px;
            color: var(--text-muted);
            margin-bottom: 20px;
            font-weight: 500;
        }
        .version-table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0 25px 0;
            font-size: 12px;
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            overflow: hidden;
        }
        .version-table th {
            background: #e2e8f0;
            color: #0f172a;
            padding: 8px 12px;
            text-align: left;
            font-weight: 700;
            border-bottom: 2px solid #cbd5e1;
        }
        .version-table td {
            padding: 8px 12px;
            border-bottom: 1px solid #e2e8f0;
            color: #334155;
        }
        .version-tag {
            background: #dbeafe;
            color: #1e40af;
            font-weight: 700;
            padding: 2px 6px;
            border-radius: 4px;
        }
        .quote-box {
            background: #f1f5f9;
            border-left: 4px solid var(--primary);
            padding: 14px 18px;
            border-radius: 0 8px 8px 0;
            font-style: italic;
            font-size: 13.5px;
            color: #334155;
            margin-bottom: 28px;
        }
        .toc {
            background: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            padding: 20px 24px;
            margin-bottom: 35px;
        }
        .toc-title {
            font-size: 15px;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 12px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .toc ul {
            list-style: none;
            padding-left: 0;
            margin: 0;
        }
        .toc li {
            margin-bottom: 8px;
            font-size: 13px;
        }
        .toc li ul {
            padding-left: 20px;
            margin-top: 4px;
        }
        .toc li ul li {
            margin-bottom: 4px;
            font-size: 12.5px;
        }
        .toc a {
            color: var(--primary-dark);
            text-decoration: none;
        }
        .toc a:hover {
            text-decoration: underline;
        }
        .phase-header {
            background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%);
            color: #ffffff;
            font-size: 15px;
            font-weight: 700;
            padding: 10px 18px;
            border-radius: 8px;
            margin-top: 36px;
            margin-bottom: 18px;
            letter-spacing: 0.5px;
        }
        h2 {
            font-size: 17px;
            color: #0f172a;
            margin-top: 24px;
            margin-bottom: 10px;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 6px;
        }
        h3 {
            font-size: 14.5px;
            color: #1e293b;
            margin-top: 16px;
            margin-bottom: 8px;
        }
        p, li {
            font-size: 13.5px;
            color: #334155;
        }
        .danger-box {
            background: var(--danger-bg);
            border: 1px solid var(--danger-border);
            border-left: 5px solid var(--danger);
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 10px;
        }
        .danger-box .title {
            font-weight: 700;
            color: #991b1b;
            font-size: 13.5px;
            margin-bottom: 4px;
        }
        .solution-box {
            background: var(--success-bg);
            border: 1px solid var(--success-border);
            border-left: 5px solid var(--success);
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 22px;
        }
        .solution-box .title {
            font-weight: 700;
            color: #166534;
            font-size: 13.5px;
            margin-bottom: 4px;
        }
        .callout-blue {
            background: var(--callout-bg);
            border: 1px solid var(--callout-border);
            border-left: 5px solid #0284c7;
            border-radius: 8px;
            padding: 14px 18px;
            margin: 18px 0;
        }
        .callout-blue .title {
            font-weight: 700;
            color: #0369a1;
            font-size: 14px;
            margin-bottom: 6px;
        }
        .rollback-box {
            background: var(--rollback-bg);
            border: 1px solid var(--rollback-border);
            border-left: 5px solid #d97706;
            border-radius: 8px;
            padding: 14px 18px;
            margin: 18px 0;
        }
        .rollback-box .title {
            font-weight: 700;
            color: #b45309;
            font-size: 14px;
            margin-bottom: 6px;
        }
        .param-card {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-left: 4px solid #475569;
            border-radius: 8px;
            padding: 12px 16px;
            margin-bottom: 12px;
        }
        .param-card .name {
            font-weight: 700;
            font-size: 13.5px;
            color: #0f172a;
            margin-bottom: 4px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 16px 0 24px 0;
            font-size: 12.5px;
        }
        th {
            background: #f1f5f9;
            color: #0f172a;
            text-align: left;
            padding: 10px 12px;
            font-weight: 700;
            border: 1px solid #cbd5e1;
        }
        td {
            padding: 8px 12px;
            border: 1px solid #e2e8f0;
            color: #334155;
        }
        tr:nth-child(even) td {
            background: #f8fafc;
        }
        .kit-box {
            background: #f0fdf4;
            border: 2px solid #22c55e;
            border-radius: 12px;
            padding: 20px 24px;
            margin-top: 20px;
        }
        .kit-title {
            font-size: 16px;
            font-weight: 700;
            color: #15803d;
            margin-bottom: 10px;
        }
        footer {
            margin-top: 40px;
            text-align: center;
            font-size: 12px;
            color: #94a3b8;
            border-top: 1px solid #e2e8f0;
            padding-top: 20px;
        }
    </style>
</head>
<body>
<div class="container">
    <span class="badge-corp">Guía de Gobernanza para Consultoría Corporativa</span>
    <h1>Guía de Arquitectura, Parametrización y Gobernanza en Amazon Kiro & GitLab</h1>
    <div class="subtitle">Manual Maestro de Productividad y Control de IA para Consultores y Profesionales Senior (+65)<br/>Cómo dirigir a Amazon Kiro sobre repositorios corporativos en GitLab, generar entregables de alto impacto, blindar la confidencialidad y operar sin alterar el entorno habitual del ordenador de la empresa.</div>

    <!-- TABLA DE CONTROL DE VERSIONES -->
    <table class="version-table">
        <thead>
            <tr>
                <th style="width: 75px;">Versión</th>
                <th style="width: 85px;">Fecha</th>
                <th style="width: 130px;">Responsable</th>
                <th>Descripción Detallada del Cambio y Alcance de la Versión</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><span class="version-tag">v1.5</span></td>
                <td>05/12/2026</td>
                <td>Marco Gobernanza IA</td>
                <td><strong>Actualización Incremental Compatible (sin cambios estructurales):</strong> Publicado en el Portal como entregable independiente <b><code>04.</code></b> el <b>Ejemplo de Caso de Uso de Integración en Equipo (Kiro + GitLab)</b> por carpetas aisladas con Punto de Control automático, manteniendo limpia la Guía Maestra <code>03.</code>. Mantiene 100% de compatibilidad con <code>v1.0</code>–<code>v1.4</code>.</td>
            </tr>
            <tr>
                <td><span class="version-tag">v1.4</span></td>
                <td>03/12/2026</td>
                <td>Marco Gobernanza IA</td>
                <td><strong>Actualización Incremental Compatible (sin cambios estructurales):</strong> Incorporado el sistema <b>Core Vivo en 3 Capas</b> para actualización automática de los ficheros críticos de Kiro (<code>AGENTS.md</code>, <code>.kiro/steering/</code> y <code>.kiro/hooks/</code>) desde GitHub Pages sin tocar datos del usuario: <b>Capa 1</b> automática diaria/al arrancar (0 tokens), <b>Capa 2</b> por chat («Actualiza mi Core») y <b>Capa 3</b> manual desde <code>index.html</code>. Mantiene 100% de compatibilidad con <code>v1.0</code>–<code>v1.3</code>.</td>
            </tr>
            <tr>
                <td><span class="version-tag">v1.3</span></td>
                <td>03/12/2026</td>
                <td>Marco Gobernanza IA</td>
                <td><strong>Actualización Incremental Compatible (sin cambios estructurales):</strong> Incorporados en sección <code>3.8</code> y mapa (<code>3.6</code>/<code>3.8</code>) los protocolos de <b>Poda de Steering (Nivel 6)</b> (retirar/fusionar reglas redundantes dentro del tope de 32 archivos) y <b>Agent Evals ligeros</b> (auto-verificación determinista post-edición vía Hooks/Checker). Mantiene 100% de compatibilidad con <code>v1.0</code>–<code>v1.2</code>.</td>
            </tr>
            <tr>
                <td><span class="version-tag">v1.2</span></td>
                <td>03/12/2026</td>
                <td>Marco Gobernanza IA</td>
                <td><strong>Actualización Incremental Compatible (sin cambios estructurales):</strong> Ampliado <b>Roast Room</b> con <b>Modo B (5 Arquetipos + Presidente)</b> para decisiones cotidianas/técnicas e incorporado en sección <code>3.8</code> y mapa <code>3.6</code> el protocolo <b>Video/Fuente-to-Skill</b> (materializar metodologías completas aprobadas en ficheros <code>.kiro/steering/&lt;nombre&gt;.md</code>). Mantiene 100% de compatibilidad con <code>v1.0</code> y <code>v1.1</code>.</td>
            </tr>
            <tr>
                <td><span class="version-tag">v1.1</span></td>
                <td>02/12/2026</td>
                <td>Marco Gobernanza IA</td>
                <td><strong>Actualización Incremental Compatible (sin cambios estructurales):</strong> Incorporado en sección <code>3.8</code> el flujo diario ágil en IDE (apertura directa de carpeta raíz sin proyectos paralelos y rotación a chat nuevo al llenarse el contexto) y destacada la identidad propia del protocolo <b>Roast Room</b>. Mantiene 100% de compatibilidad con la entrega <code>v1.0</code>.</td>
            </tr>
            <tr>
                <td><span class="version-tag">v1.0</span></td>
                <td>30/11/2026</td>
                <td>Marco Gobernanza IA</td>
                <td><strong>Edición Inicial Oficial Entregada:</strong> Adaptación íntegra para Consultoría Senior (+65). Arquitectura nativa de <b>Amazon Kiro</b> (<code>AGENTS.md</code>, <code>.kiro/steering/</code>, <code>.kiro/specs/</code>, <code>.kiro/hooks/</code>, <code>.kiro/settings/mcp.json</code>) sin tocar TI; aislamiento con <code>sandbox.json</code> y <code>permissions.yaml</code>; Divulgación Progresiva y Spec-Driven Development; mitigación de las 4 D y anti-patrón <i>Dependency Rabbit Hole</i>; 4 Frenos de Git; script de marcha atrás en 5 seg; y publicación en GitLab Pages.</td>
            </tr>
        </tbody>
    </table>

    <div class="quote-box">
        «En consultoría estratégica y de negocio, la inteligencia artificial no sustituye al criterio del consultor: acelera la redacción de informes y el análisis de datos. El verdadero peligro es perder el gobierno sobre las fuentes, los números y los entregables. La redacción se apoya en la IA; el rigor metodológico, la confidencialidad y la verificación final jamás.»<br/>
        <strong>— Marco de Gobernanza en IA para Consultoría Senior</strong>
    </div>

    <div class="toc">
        <div class="toc-title">Índice General de Fases y Protocolos</div>
        <ul>
            <li><strong><a href="#fase0">FASE 0: EL ENTORNO DE CONSULTORÍA (AMAZON KIRO IDE, CLI Y SEGURIDAD)</a></strong>
                <ul>
                    <li><a href="#f0-1">0.1 ¿Qué es Amazon Kiro IDE? Su Relación con Code OSS (VS Code) y Kiro CLI</a></li>
                    <li><a href="#f0-2">0.2 Ajustes Globales vs. Locales: La Garantía de que tu Puesto de Trabajo NO se Desconfigura</a></li>
                    <li><a href="#f0-3">0.3 Arquitectura Limpia .kiro/ y AGENTS.md: Cero Referencias a GitHub en GitLab</a></li>
                    <li><a href="#f0-4">0.4 Entorno de Pruebas Seguro (Sandbox Piloto): Cómo Experimentar sin Tocar tu Día a Día</a></li>
                    <li><a href="#f0-5">0.5 Tabla Comparativa de Parametrización Exhaustiva en settings.json</a></li>
                    <li><a href="#f0-6">0.6 El Protocolo de Marcha Atrás (Rollback en 5 Segundos para Dejar Todo como Estaba)</a></li>
                </ul>
            </li>
            <li><strong><a href="#fase1">FASE 1: FUNDAMENTOS Y GESTIÓN DE RIESGOS EN CONSULTORÍA</a></strong>
                <ul>
                    <li><a href="#f1-1">1.1 De la Ilusión del 'Vibe Coding' a la Consultoría Rigurosa con IA</a></li>
                    <li><a href="#f1-2">1.2 Las 4 D del Riesgo de la IA en Informes Corporativos (Duplicación, Drift, Deluge, Deception)</a></li>
                    <li><a href="#f1-3">1.3 Arquitectura de Carpeta Raíz: Organización Limpia de Documentos y Entregables</a></li>
                </ul>
            </li>
            <li><strong><a href="#fase2">FASE 2: EL MOTOR DE AMAZON KIRO Y DIRECTIVAS DE TRABAJO</a></strong>
                <ul>
                    <li><a href="#f2-1">2.1 Selección de Modelos para Consultoría (Claude 3.5 Sonnet para Informes vs. GPT-4o para Datos)</a></li>
                    <li><a href="#f2-2">2.2 Modificadores de Enfoque: Cómo dar Contexto a la IA sin Copiar y Pegar</a></li>
                    <li><a href="#f2-3">2.3 Las 6 Políticas Maestras de Parametrización en el Trabajo Diario</a></li>
                </ul>
            </li>
            <li><strong><a href="#fase3">FASE 3: PROTOCOLOS DE GOBERNANZA (AGENTS.md y .kiro/steering/)</a></strong>
                <ul>
                    <li><a href="#f3-1">3.1 Cero Interrupciones (Cero-Submits): Trabajo Desatendido sin Ventanas de Aprobación</a></li>
                    <li><a href="#f3-2">3.2 El Método de las 3 Preguntas Clave: ¿Cuándo, Cómo y Por Qué Trabajar en Silencio?</a></li>
                    <li><a href="#f3-3">3.3 Protocolo Cognitivo Elephant-Goldfish: Memoria del Proyecto vs. Revisiones Aisladas</a></li>
                    <li><a href="#f3-4">3.4 Trazabilidad de Versiones y Control de Entregables ([COMANDO XX])</a></li>
                    <li><a href="#f3-5">3.5 Cero Trozos de Código Sueltos y Regla «Solo Borradores»</a></li>
                    <li><a href="#f3-6">3.6 Dashboards Ejecutivos Interactivos en HTML (Generative UI para Clientes y Directores)</a></li>
                    <li><a href="#f3-7">3.7 Publicación Automática en GitLab Pages e Intranet Corporativa sin Servidores</a></li>
                    <li><a href="#f3-8">3.8 Skills Reutilizables en Amazon Kiro (.kiro/steering/ y .kiro/specs/): Atajos con «/» para Consultoría</a></li>
                </ul>
            </li>
            <li><strong><a href="#fase4">FASE 4: PUESTA EN MARCHA EN 1 CLIC (PLANTILLA UNIVERSAL CON ROLLBACK)</a></strong>
                <ul>
                    <li><a href="#f4-1">4.1 La Plantilla Universal de Consultoría (02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip)</a></li>
                    <li><a href="#f4-2">4.2 Activación Paso a Paso en tu Portátil Corporativo Windows o Mac</a></li>
                    <li><a href="#f4-3">4.3 Matriz Comparativa: La Consultoría Tradicional con IA vs. Metodología Gobernada</a></li>
                    <li><a href="#f4-4">4.4 Capacidades Exclusivas de Antigravity no Disponibles en Amazon Kiro</a></li>
                    <li><a href="#f4-5">4.5 Tabla Comparativa de Protocolos de Gobernanza: Antigravity vs. Amazon Kiro</a></li>
                </ul>
            </li>
        </ul>
    </div>

    <!-- FASE 0 -->
    <div id="fase0" class="phase-header">FASE 0: EL ENTORNO DE CONSULTORÍA (AMAZON KIRO IDE, CLI Y SEGURIDAD)</div>

    <h2 id="f0-1">0.1 ¿Qué es Amazon Kiro IDE? Su Relación con Code OSS (VS Code) y Kiro CLI</h2>
    <p>Una duda habitual cuando un consultor empieza a utilizar Amazon Kiro es: <em>«¿Qué relación tiene con VS Code y con Google Antigravity?»</em>. La respuesta está en su arquitectura compartida:</p>
    <ul>
        <li><strong>Amazon Kiro es un IDE Agéntico propio (basado en Code-OSS):</strong> A diferencia de simples extensiones, Kiro se instala como aplicación completa (<code>kiro.dev</code>) o vía terminal (<code>kiro-cli</code>), utilizando modelos Anthropic Claude (vía AWS) y el modo inteligente <strong>Auto</strong>.</li>
        <li><strong>Spec-Driven Development (SDD) nativo:</strong> Organiza el trabajo mediante la carpeta local <code>.kiro/</code> (<code>steering/</code>, <code>specs/</code>, <code>hooks/</code>, <code>settings/</code>) y soporta nativamente <code>AGENTS.md</code> en la raíz del proyecto.</li>
        <li><strong>Equivalencia con Google Antigravity IDE:</strong> Ambos comparten el mismo núcleo abierto <strong>Code-OSS</strong> (explorador lateral, diffs visuales, terminal integrada y <code>.vscode/settings.json</code>). Lo que aprendes en uno funciona directamente en el otro.</li>
    </ul>

    <div class="info-box">
        <strong>📌 Superficies Oficiales de Amazon Kiro:</strong>
        <ul>
            <li><strong>Amazon Kiro IDE (el de esta guía):</strong> Entorno de escritorio completo para gestionar carpetas locales, especificaciones EARS, diffs visuales, terminal integrada y repositorios privados en <strong>GitLab</strong>.</li>
            <li><strong>Kiro CLI (<code>kiro-cli</code>):</strong> Ejecutable único de terminal para automatizaciones, diagnóstico (<code>kiro-cli diagnostic</code>) y ejecución desatendida en CI/CD.</li>
        </ul>
    </div>

    <h2 id="f0-2">0.2 Ajustes Globales vs. Locales: La Garantía de que tu Puesto de Trabajo NO se Desconfigura</h2>
    <p>En el ordenador Windows que te ha facilitado la empresa, el departamento de Sistemas/IT ya tiene configuradas directivas corporativas. Es fundamental tener la certeza absoluta de que seguir esta guía <strong>no romperá tu configuración diaria ni te impedirá trabajar en tus tareas habituales</strong>.</p>
    <p>VS Code gestiona su configuración en dos niveles estrictamente separados:</p>
    <ol>
        <li><strong>Ajustes Globales de Usuario (User Settings):</strong> Se guardan en una carpeta protegida del sistema operativo (en <code>AppData\\Roaming\\Code\\User\\settings.json</code> de Windows). Definen el comportamiento general de tu programa para toda la empresa. <strong>Nuestra metodología NUNCA toca ni modifica estos ajustes globales.</strong></li>
        <li><strong>Ajustes Locales de Proyecto (Workspace Settings):</strong> Se guardan dentro de la carpeta concreta en la que estés trabajando, dentro de una subcarpeta llamada <code>.vscode/settings.json</code>. <strong>Solo tienen efecto mientras esa carpeta esté abierta en pantalla.</strong></li>
    </ol>

    <div class="solution-box">
        <div class="title">🛡️ Garantía de Integridad Corporativa:</div>
        Al cerrar la carpeta del proyecto piloto y abrir cualquier otro trabajo de tu empresa, VS Code vuelve al 100% a su estado estándar habitual. No queda ningún ajuste residual ni modificación que afecte a tus otras herramientas.
    </div>

    <h2 id="f0-3">0.3 Arquitectura Limpia .kiro/ y AGENTS.md: Cero Referencias a GitHub en GitLab</h2>
    <p>Otra fuente lógica de confusión es ver una carpeta llamada <code>.github</code> cuando la empresa utiliza exclusivamente <strong>GitLab</strong>. La explicación es puramente técnica y no implica ninguna conexión con GitHub:</p>
    <ul>
        <li>Como la extensión fue desarrollada por el equipo de GitHub (Microsoft), sus programadores fijaron en el código interno de VS Code que el archivo donde se leen las instrucciones obligatorias debe llamarse por defecto <code>AGENTS.md y .kiro/steering/</code> en el disco local.</li>
        <li><strong>Es únicamente un nombre de carpeta en tu disco duro:</strong> No conecta con internet ni sube datos a GitHub. Cuando sincronices tu trabajo con GitLab, esa carpetita viaja y se almacena en el servidor privado de GitLab de tu empresa exactamente igual que cualquier otra carpeta de informes.</li>
    </ul>

    <h2 id="f0-4">0.4 Entorno de Pruebas Seguro (Sandbox Piloto): Cómo Experimentar sin Tocar tu Día a Día</h2>
    <p>Para mayor tranquilidad, un consultor no debe realizar experimentos directamente sobre los proyectos críticos de la empresa. Existen dos formas impecables de crear un "laboratorio seguro":</p>
    <ul>
        <li><strong>Opción 1: Carpeta Piloto Aislada (Recomendada):</strong> Crea en tu disco local una carpeta llamada <code>C:\\Piloto-Consultoria-IA\\</code>. Descomprime allí la plantilla y abre únicamente esa carpeta en VS Code (<code>code .</code>). Todo lo que pruebes ocurrirá dentro de esa caja de arena; tus repositorios reales de GitLab no se verán afectados.</li>
        <li><strong>Opción 2: Perfiles Nativos de VS Code (Perfil Limpio de Gestión Documental):</strong> VS Code permite crear perfiles estancos. En el icono de engranaje (abajo a la izquierda), haz clic en <strong>Profiles ➔ Create Profile</strong> (ej. <em>"Gestión Documental IA"</em>). Además de aislar tus pruebas, te permite ocultar paneles de programación para trabajar cómodamente solo con informes y documentos.</li>
    </ul>

    <h2 id="f0-5">0.5 Tabla Comparativa de Parametrización Exhaustiva en settings.json</h2>
    <p>Los parámetros que la plantilla inyecta en <code>.vscode/settings.json</code> actúan exclusivamente dentro de la carpeta del proyecto, optimizando la velocidad y garantizando el cumplimiento normativo:</p>

    <table>
        <thead>
            <tr>
                <th>Parámetro (settings.json local)</th>
                <th>Valor Recomendado</th>
                <th>Justificación Técnica y Beneficio en Consultoría</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><code>chat.editing.autoAcceptDelay</code></td>
                <td><code>0</code></td>
                <td><strong>Cero-Submits:</strong> Aplica las modificaciones de Amazon Kiro Edits de forma desatendida sin obligarte a pulsar "Accept" en cada párrafo.</td>
            </tr>
            <tr>
                <td><code>terminal.integrated.allowChaining</code></td>
                <td><code>true</code></td>
                <td>Permite encadenar verificaciones automáticas y sincronizaciones con GitLab sin alertas intermedias.</td>
            </tr>
            <tr>
                <td><code>chat.projectContext.enabled</code></td>
                <td><code>true</code></td>
                <td>Habilita la indexación local para que <code>@workspace</code> reconozca todos los documentos y actas del cliente.</td>
            </tr>
            <tr>
                <td><code>debug.filterGitIgnored</code></td>
                <td><code>true</code></td>
                <td><strong>Blindaje de Confidencialidad:</strong> Impide que Amazon Kiro lea archivos protegidos o ignorados en <code>.gitignore</code>.</td>
            </tr>
            <tr>
                <td><code>telemetry.telemetryLevel</code></td>
                <td><code>"off"</code></td>
                <td>Desactiva el envío de diagnósticos hacia el exterior, garantizando el cumplimiento estricto del secreto profesional y GDPR.</td>
            </tr>
            <tr>
                <td><code>files.watcherExclude</code></td>
                <td>Exclusiones masivas</td>
                <td>Optimiza la memoria del portátil corporativo ignorando carpetas de sistema pesadas y cachés.</td>
            </tr>
        </tbody>
    </table>

    <h2 id="f0-6">0.6 El Protocolo de Marcha Atrás (Rollback en 5 Segundos para Dejar Todo como Estaba)</h2>
    <div class="rollback-box">
        <div class="title">⏪ PROTOCOLO DE DESACTIVACIÓN Y MARCHA ATRÁS (ROLLBACK):</div>
        <p>Toda la gobernanza que inyectamos reside exclusivamente en dos carpetas dentro del proyecto:</p>
        <ul>
            <li>La carpeta <code>.vscode/</code> (que contiene los parámetros locales).</li>
            <li>La carpeta <code>.kiro/</code> o <code>AGENTS.md y </code> (que contiene el archivo de instrucciones).</li>
        </ul>
        <p><strong>Para anular todo en 5 segundos:</strong> Solo tienes que borrar esas dos carpetas de tu proyecto (o hacer doble clic en el archivo <code>desactivar_gobernanza.bat</code> que hemos incluido en la plantilla). En ese mismo instante, Amazon Kiro vuelve a funcionar en modo estándar como si nada hubiera pasado.</p>
    </div>

    <!-- FASE 1 -->
    <div id="fase1" class="phase-header">FASE 1: FUNDAMENTOS Y GESTIÓN DE RIESGOS EN CONSULTORÍA</div>

    <h2 id="f1-1">1.1 De la Ilusión del 'Vibe Coding' a la Consultoría Rigurosa con IA</h2>
    <p>En el uso no profesional de la IA está de moda el <em>"Vibe Coding"</em>: dialogar con el asistente como si fuera un colega de charla y aceptar sus respuestas sin contrastar. En consultoría de negocio, estrategia o procesos, esto es inaceptable.</p>
    <p>La inteligencia artificial genera texto convincente basándose en probabilidades estadísticas, no en conocimiento verificado de tu cliente. Si no se le imponen directivas férreas, la IA inventará datos demográficos, citará normativas derogadas o mezclará metodologías incompatibles. Nuestro marco de <strong>Gobernanza</strong> transforma a Amazon Kiro en un redactor analítico disciplinado que respeta escrupulosamente los datos aportados por el consultor.</p>

    <h2 id="f1-2">1.2 Las 4 D del Riesgo de la IA en Informes Corporativos (Duplicación, Drift, Deluge, Deception)</h2>
    <p>En consultoría, los cuatro grandes riesgos de trabajar con modelos de IA son:</p>

    <div class="danger-box">
        <div class="title">⚠️ 1. DUPLICACIÓN (Reinvención de Metodologías ya Existentes)</div>
        Al redactar una propuesta o un entregable, la IA tiende a inventar nuevos marcos de trabajo o glosarios cuando la firma de consultoría ya dispone de metodologías estándar homologadas. Esto confunde al cliente y fragmenta la coherencia del equipo.
    </div>
    <div class="solution-box">
        <div class="title">🛡️ SOLUCIÓN EN CONSULTORÍA:</div>
        Inyectar en el contexto los manuales metodológicos existentes en el repositorio de GitLab (mediante el comando <code>#file</code>) para que la IA aplique siempre los estándares y formatos oficiales de tu empresa.
    </div>

    <div class="danger-box">
        <div class="title">⚠️ 2. DRIFT (Desviación del Alcance del Proyecto)</div>
        Conforme el chat se alarga, la IA sufre fatiga de contexto: olvida los objetivos del pliego técnico o la propuesta comercial, y empieza a proponer iniciativas que exceden el presupuesto o el alcance pactado con el cliente.
    </div>
    <div class="solution-box">
        <div class="title">🛡️ SOLUCIÓN EN CONSULTORÍA:</div>
        Fijar el alcance en un documento inmutable (<code>ALCANCE_PROYECTO.md</code>) e iniciar conversaciones limpias para cada fase del informe, asegurando que la IA no arrastre ruido conversacional.
    </div>

    <div class="danger-box">
        <div class="title">⚠️ 3. DELUGE (Diluvio de Palabrería y 'Paja' Documental)</div>
        Los modelos generativos tienden a rellenar páginas con prosa grandilocuente pero vacía de contenido práctico. Un informe de 80 páginas que no aporta soluciones ejecutivas concretas deteriora la reputación del consultor.
    </div>
    <div class="solution-box">
        <div class="title">🛡️ SOLUCIÓN EN CONSULTORÍA:</div>
        Regla de Síntesis Ejecutiva: Directivas estrictas que obligan a la IA a estructurar la información en tablas comparativas, matrices DAFO, cuadros de mando y planes de acción con plazos y responsables cuantificados.
    </div>

    <div class="danger-box">
        <div class="title">⚠️ 4. DECEPTION (Datos Inventados y Alucinaciones Estadísticas)</div>
        El informe luce visualmente impecable, pero incluye porcentajes de mercado inventados, artículos de ley inexistentes o gráficos con datos falsos que no resisten una reunión con el comité de dirección del cliente.
    </div>
    <div class="solution-box">
        <div class="title">🛡️ SOLUCIÓN EN CONSULTORÍA:</div>
        Obligación de Trazabilidad: Prohibido admitir datos o cifras que no provengan de los documentos fuente aportados por el consultor. Verificación previa y poda inmediata de cualquier aserción no fundamentada.
    </div>

    <h2 id="f1-3">1.3 Arquitectura de Carpeta Raíz: Organización Limpia de Documentos y Entregables</h2>
    <p>Para que Amazon Kiro entienda la totalidad del encargo de consultoría, todo el material del proyecto (antecedentes, entrevistas, actas de reuniones, pliegos y borradores) debe residir bajo una <strong>carpeta raíz única</strong> sincronizada con GitLab. Al abrir esa carpeta con <code>code .</code>, Amazon Kiro tiene visión 360º de toda la documentación del cliente sin perderse en carpetas ajenas.</p>

    <!-- FASE 2 -->
    <div id="fase2" class="phase-header">FASE 2: EL MOTOR DE AMAZON KIRO Y DIRECTIVAS DE TRABAJO</div>

    <h2 id="f2-1">2.1 Selección de Modelos para Consultoría (Claude 3.5 Sonnet para Informes vs. GPT-4o para Datos)</h2>
    <p>En la barra superior de Kiro Chat / Specs, el consultor puede seleccionar el motor según el tipo de entregable:</p>
    <ul>
        <li><strong>Claude 3.5 Sonnet (Recomendado para Redacción Ejecutiva e Informes):</strong> Es el modelo con mayor rigor conceptual, mejor prosa empresarial y menor tendencia a inventar datos. Ideal para informes estratégicos, diagnósticos organizativos y propuestas de consultoría.</li>
        <li><strong>GPT-4o (Recomendado para Tratamiento de Datos y Hojas de Cálculo):</strong> Gran velocidad para procesar tablas complejas, transformar listados de requerimientos o extraer resúmenes ejecutivos a partir de transcripciones de entrevistas.</li>
    </ul>
    <p><strong>Alcance realista en Amazon Kiro:</strong> A diferencia de plataformas de enjambre masivo (<code>/swarm</code>), Amazon Kiro opera en VS Code mediante un <strong>único agente asistente sobre tu carpeta</strong>, apoyado por atajos <code>/</code> y modificadores <code>#file</code>, lo que lo hace directo, predecible y seguro para el consultor.</p>

    <h2 id="f2-2">2.2 Modificadores de Enfoque: Cómo dar Contexto a la IA sin Copiar y Pegar</h2>
    <p>El consultor senior no debe perder el tiempo copiando y pegando fragmentos de documentos en el chat. En su lugar, utiliza los comandos directos de VS Code:</p>
    <ul>
        <li><strong><code>#file:entrevistas/acta_direccion.md</code>:</strong> Inyecta el acta exacta de la reunión con el cliente para que el informe refleje sus peticiones literales.</li>
        <li><strong><code>#selection</code>:</strong> Selecciona con el ratón un párrafo del borrador y pide: <em>"Haz este párrafo más directo y enfocado a un Director Financiero"</em>.</li>
        <li><strong><code>@workspace</code>:</strong> Pregunta a Amazon Kiro sobre el conjunto de todos los documentos: <em>"@workspace ¿cuáles son los 3 principales riesgos normativos detectados en los informes de auditoría?"</em>.</li>
    </ul>

    <h2 id="f2-3">2.3 Las 6 Políticas Maestras de Parametrización en el Trabajo Diario</h2>
    <p>Los parámetros que inyectamos en <code>.vscode/settings.json</code> garantizan una experiencia limpia y ejecutiva:</p>
    <div class="param-card"><div class="name">1. Edición Directa de Documentos (autoAcceptDelay: 0)</div>Permite que la IA actualice los borradores de tus informes sin obligarte a confirmar palabra por palabra.</div>
    <div class="param-card"><div class="name">2. Confidencialidad Blindada (debug.filterGitIgnored: true)</div>Asegura que Amazon Kiro jamás lea ni envíe a la nube archivos con datos personales de clientes o información financiera sensible.</div>
    <div class="param-card"><div class="name">3. Telemetría Desactivada (telemetry: "off")</div>Cumplimiento riguroso de las cláusulas de confidencialidad y secreto profesional de la consultora.</div>
    <div class="param-card"><div class="name">4. Enfoque Documental Limpio</div>Indexación de archivos Markdown, Word, PDF y HTML, excluyendo carpetas de sistema que ralentizan la máquina.</div>
    <div class="param-card"><div class="name">5. Modelo de Redacción Calibrado</div>Uso prioritario de Claude 3.5 Sonnet para garantizar un tono ejecutivo sobrio y formal.</div>
    <div class="param-card"><div class="name">6. Prevalencia de las Reglas (AGENTS.md y .kiro/steering/)</div>Las directivas del manual de estilo de tu empresa tienen prioridad absoluta sobre cualquier sugerencia que la IA formule en el chat.</div>

    <!-- FASE 3 -->
    <div id="fase3" class="phase-header">FASE 3: PROTOCOLOS DE GOBERNANZA (AGENTS.md y .kiro/steering/)</div>

    <h2 id="f3-1">3.1 Cero Interrupciones (Cero-Submits): Trabajo Desatendido sin Ventanas de Aprobación</h2>
    <p>En el flujo de trabajo moderno, la IA no debe pedir confirmación por cada línea redactada. Si le pides actualizar la sección de conclusiones de un informe, la IA debe reescribir la sección directamente en el archivo y guardar el cambio. El consultor revisa el resultado final completo con calma en pantalla, eliminando la fatiga de clics.</p>

    <h2 id="f3-2">3.2 El Método de las 3 Preguntas Clave: ¿Cuándo, Cómo y Por Qué Trabajar en Silencio?</h2>
    <div class="callout-blue">
        <div class="title">📋 LA OPERATIVA EN SILENCIO ADAPTADA A CONSULTORÍA</div>
        <p><strong>1. ¿En qué momento se usa?</strong> En toda sesión de redacción, estructuración de informes, análisis de pliegos y preparación de presentaciones.</p>
        <p><strong>2. ¿Cómo lo usamos?</strong> El consultor plantea la solicitud (ej. <em>"Elabora el Plan de Mitigación de Riesgos a partir de la auditoría"</em>). La IA trabaja en silencio absoluto (sin saludos ni preámbulos vacíos), actualiza el documento final y, al concluir, entrega un reporte claro de lo modificado.</p>
        <p><strong>3. ¿Por qué lo usamos?</strong> Porque un consultor valora su tiempo. Elimina la charla innecesaria de la IA y permite centrarse en validar si el entregable cumple con las expectativas del cliente.</p>
    </div>

    <h2 id="f3-3">3.3 Protocolo Cognitivo Elephant-Goldfish: Memoria del Proyecto vs. Revisiones Aisladas</h2>
    <p>El consultor actúa como el <strong>Elefante</strong>: conserva la memoria de las reuniones, las sensaciones con el cliente y la visión estratégica. Para tareas analíticas intensas (ej. revisar si un informe de 50 páginas tiene incoherencias de fechas), se abre una subsesión limpia (<strong>Goldfish</strong>) que audita el texto con mente fresca y se cierra tras emitir su dictamen, sin saturar la conversación principal.</p>

    <h2 id="f3-4">3.4 Trazabilidad de Versiones y Control de Entregables ([COMANDO XX])</h2>
    <p>Cada versión del informe o cambio significativo se asocia a un identificador correlativo (ej. <code>[VERSIÓN 04: PLAN DE ACCIÓN]</code>) registrado en GitLab. Si el cliente solicita comparar la versión entregada en la reunión del martes con la del viernes, el consultor puede rastrear con exactitud matemática qué párrafos cambiaron y en qué fecha.</p>

    <h2 id="f3-5">3.5 Cero Trozos de Código Sueltos y Regla «Solo Borradores»</h2>
    <p>En consultoría (informes, análisis en hojas Excel/CSV, dashboards HTML y despliegues en GitLab Pages), la IA conserva toda la potencia técnica de automatización pero sin obligar a manipular código o parches manuales. Todo lo entregado debe ser <strong>un producto terminado y autónomo</strong>, auditado con <em>Elephant-Goldfish</em>. Además, rige la <strong>Regla de «Solo Borradores»</strong>: Amazon Kiro prepara borradores locales (informes, análisis o propuestas de correo), pero nunca envía ni publica hacia clientes sin tu revisión ejecutiva previa.</p>

    <h2 id="f3-6">3.6 Dashboards Ejecutivos Interactivos en HTML (Generative UI para Clientes y Directores)</h2>
    <p>Una de las mayores ventajas de esta metodología para un consultor es la generación de <strong>Cuadros de Mando Interactivos (HTML)</strong>. En lugar de enviar un informe estático de 60 páginas que nadie lee, la IA compila una página web interactiva (autónoma, en un único archivo, con diseño corporativo elegante) que incluye:</p>
    <ul>
        <li>Filtros interactivos por departamento o fase del proyecto.</li>
        <li>Matrices de riesgo clicables (rojo / amarillo / verde) con desplegables explicativos.</li>
        <li>Gráficos visuales de avance de hitos y cronogramas.</li>
    </ul>
    <p>Este archivo HTML se puede enviar por correo o abrir directamente en una reunión con un proyector o tablet, causando un impacto profesional extraordinario. Antes de dar por cerrado un dashboard HTML o informe, Amazon Kiro ejecuta una <strong>auto-auditoría previa</strong> (verificando enlaces, estructura y coherencia de datos) para evitar fallos en vivo.</p>

    <h2 id="f3-7">3.7 Publicación Automática en GitLab Pages, Kiro Reviewer y Escritura Segura</h2>
    <p>Al sincronizar tu carpeta con GitLab, el pipeline <code>.gitlab-ci.yml</code> toma automáticamente tus dashboards e informes HTML y los publica en una dirección web privada de tu empresa (<strong>GitLab Pages</strong>). Antes de abrir un <em>Merge Request</em>, <strong>Kiro Reviewer</strong> (disponible desde <code>Kiro IDE 1.6.8</code> y CLI) permite ejecutar una revisión automática de toda la rama para detectar fallos de lógica, seguridad o incoherencias antes de subir. Además, la regla de <strong>Escritura Segura</strong> exige generar binarios (<code>.pdf</code>, <code>.docx</code>, <code>.xlsx</code>) en temporal/memoria, respetar bloqueos de visores en Windows y verificar tamaño <code>&gt; 0 bytes</code>.</p>

    <h2 id="f3-8">3.8 Steering, Specs (EARS), Hooks y Kiro Powers: Automatización Determinista</h2>
    <p><strong>Amazon Kiro</strong> sustituye los prompts largos por una arquitectura modular en <code>.kiro/</code> que evita el <em>impuesto de ventana de contexto</em> (límite estricto de 32 archivos / 100.000 caracteres en referencias estáticas <code>file://</code>):</p>
    <ul>
        <li><strong>Steering (<code>.kiro/steering/</code> + <code>AGENTS.md</code>), Poda (Nivel 6) y Conversión Video/Fuente-to-Skill:</strong> <code>AGENTS.md</code> opera siempre en modo <em>always</em> (sin frontmatter), mientras que los archivos en <code>.kiro/steering/</code> usan YAML (<code>inclusion: always | fileMatch | auto | manual</code>) y referencias vivas <code>#[[file:...]]</code>. Cuando un vídeo, tutorial o guía enseñe una metodología completa reutilizable, tras evaluarla y aprobarse se materializa directamente en un nuevo fichero <code>.kiro/steering/&lt;nombre&gt;.md</code>, aplicando además <strong>Poda periódica (Nivel 6)</strong> para retirar o fusionar ficheros redundantes dentro del límite de 32 archivos.</li>
        <li><strong>Specs (<code>.kiro/specs/</code>) y Checkpoints:</strong> Flujo <code>requirements.md</code> (notación EARS + <em>Analyze Requirements</em>) ➔ <code>design.md</code> ➔ <code>tasks.md</code> en ondas paralelas, con revisión visual (<em>Markdown Review</em>) y puntos de control (<em>Checkpoints &amp; Rewind</em>).</li>
        <li><strong>Hooks (<code>.kiro/hooks/*.json</code>), Agent Evals ligeros, Sandbox y Mode Auto:</strong> Los triggers <code>PreToolUse</code>/<code>PostFileSave</code>/<code>PromptSubmit</code> usan acciones <code>command</code> o <code>agent</code> (código de salida <code>2</code> para bloqueo explícito), actuando como <strong>Agent Evals ligeros</strong> y automatizaciones <em>Zero-Idle</em> sin sondeos manuales. Usar el modelo <strong>Auto</strong> ahorra ~30% de créditos frente a fijar Sonnet 4; autorizar comandos simples de una sola orden por prefijo en <code>sandbox.json</code>/<code>permissions.yaml</code> (sin <code>&&</code> ni <code>|</code>), ejecutar lotes repetitivos en ondas paralelas de <code>tasks.md</code> (con checkboxes <code>* [ ]</code>) o scripts <em>Think in Code</em>, aplicar la regla <em>Sandwich</em> en <code>AGENTS.md</code>, usar puntero <code>INDICE_PROYECTO.yaml</code>, estado tipado <code>estado_tareas.json</code>, sensor pre-push <code>validar_entrega_kiro.py</code> y combinar <strong>Cross-Device Memory Sync</strong> con <code>relevo.md</code> proactivo al ~65% de contexto.</li>
        <li><strong>Consejo Crítico Multi-Experto (<code>.kiro/steering/roast-room.md</code>):</strong> Skill con <code>inclusion: auto</code> (invocable también con <code>/roast-room</code>) con dos modos: <strong>Modo A</strong> (perfiles reales de negocio/inversión: Bezos, Buffett, Graham, Hormozi, Gary V, Martell, Wickman) y <strong>Modo B</strong> (5 arquetipos universales: Escéptico, Primeros Principios, Expansionista, Externo, Ejecutor + Presidente) para cualquier decisión cotidiana o técnica en 3 rondas con veredicto puntuado.</li>
        <li><strong>Actualización Viva del Core en 3 Capas (<code>core_vivo/</code>):</strong> <code>actualizar_core_kiro.py</code> mantiene al día <code>AGENTS.md</code>, <code>.kiro/steering/</code> y <code>.kiro/hooks/</code> desde GitHub Pages sin tocar jamás <code>fuentes_datos/</code> ni <code>informes/</code>: <strong>Capa 1</strong> automática diaria a las 09:00 / al arrancar (0 tokens, vía <code>activar_actualizacion_diaria</code>), <strong>Capa 2</strong> en chat diciendo <em>«Actualiza mi Core»</em>, y <strong>Capa 3</strong> manual desde el portal.</li>
    </ul>

    <div class="kit-box">
        <div class="kit-title">📦 CONTENIDO DEL KIT UNIVERSAL:</div>
        <ul>
            <li><code>.vscode/settings.json</code>: Parámetros de Cero-Submits y confidencialidad precalibrados para consultoría.</li>
            <li><code>AGENTS.md y .kiro/steering/</code>: Las directivas maestras de estilo, rigor analítico, regla «Solo Borradores» y cero duplicación.</li>
            <li><code>.kiro/steering/ y .kiro/specs/</code>: <strong>4 Skills reutilizables</strong> listos para usar (<code>/resumen-ejecutivo</code>, <code>/auditar-excel-datos</code>, <code>/dashboard-html</code> y <code>/analizar-gap-requisitos</code>).</li>
            <li><code>.kiro/steering/analista-gap.md</code> + <code>plantilla_matriz_gap_funcional.csv</code>: <strong>Agente dedicado ya precreado</strong> y plantilla Excel lista para el análisis de Gap Funcional determinista.</li>
            <li><code>.gitlab-ci.yml</code>: Automatización para publicar dashboards en GitLab Pages.</li>
            <li><code>desactivar_gobernanza.bat</code>: <strong>El botón de marcha atrás en 1 clic para Windows</strong> (restaura el estado original instantáneamente).</li>
            <li><code>LEEME_PRIMERO.txt</code>: Guía rápida ejecutiva en 3 pasos explicada sin tecnicismos.</li>
        </ul>

        <h3 id="f4-2">4.2 Activación Paso a Paso en tu Portátil Corporativo Windows o Mac</h3>
        <p><strong>• EN WINDOWS CORPORATIVO (3 Pasos):</strong></p>
        <ol>
            <li>Crea una carpeta para tu proyecto o piloto (ej. <code>C:\\Piloto-Consultoria\\</code>) y copia allí el archivo <code>02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip</code>.</li>
            <li>Haz clic derecho sobre el ZIP y pulsa en <em>"Extraer todo..."</em> en esa misma carpeta.</li>
            <li>Abre <strong>VS Code</strong>, ve a <strong>Archivo ➔ Abrir carpeta...</strong> y selecciona esa carpeta.</li>
        </ol>
        <p style="font-weight:700; color:#15803d; margin-top:10px;">🎉 ¡Listo! Ya estás en un entorno de consultoría blindado. Amazon Kiro operará de inmediato bajo las reglas de gobernanza sin interferir en tus otros proyectos.</p>
    </div>

    <h2 id="f4-3">4.3 Matriz Comparativa: La Consultoría Tradicional con IA vs. Metodología Gobernada</h2>
    <table>
        <thead>
            <tr>
                <th>Dimensión del Trabajo</th>
                <th>Uso Tradicional de Amazon Kiro ('Vibe Coding')</th>
                <th>Con Metodología de Gobernanza y GitLab</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Fiabilidad de los Datos</strong></td>
                <td>Riesgo continuo de cifras inventadas o alucinadas por la IA.</td>
                <td><strong>Trazabilidad Estricta:</strong> La IA se ancla exclusivamente a las fuentes del proyecto.</td>
            </tr>
            <tr>
                <td><strong>Impacto del Entregable</strong></td>
                <td>Documentos de texto estáticos y áridos de difícil lectura.</td>
                <td><strong>Generative UI:</strong> Dashboards HTML interactivos para directores y clientes.</td>
            </tr>
            <tr>
                <td><strong>Seguridad de tu Puesto</strong></td>
                <td>Inseguridad por alterar la configuración global del portátil.</td>
                <td><strong>Aislamiento Local + Marcha Atrás:</strong> Rollback en 5 segundos sin tocar tu sistema.</td>
            </tr>
            <tr>
                <td><strong>Flujo de Trabajo</strong></td>
                <td>Pausas continuas pulsando botones de aceptar en cada párrafo.</td>
                <td><strong>Cero-Submits:</strong> Redacción desatendida y revisión en frío de documentos completos.</td>
            </tr>
            <tr>
                <td><strong>Colaboración en Equipo</strong></td>
                <td>Archivos dispersos por correo electrónico o carpetas compartidas.</td>
                <td><strong>GitLab Inmutable + Pages:</strong> Historial de versiones y web privada instantánea.</td>
            </tr>
        </tbody>
    </table>

    <h2 id="f4-4">4.4 Capacidades Exclusivas de Antigravity no Disponibles en Amazon Kiro</h2>
    <p>Aunque <strong>Amazon Kiro</strong> cubre de forma nativa la <em>Divulgación Progresiva</em> (<code>.kiro/steering/</code>), las <em>Especificaciones Deterministas</em> (<code>.kiro/specs/</code>), los <em>Hooks</em> (<code>.kiro/hooks/</code>) y MCP (<code>.kiro/settings/mcp.json</code>), estas capacidades avanzadas de <strong>Google Antigravity 2.0</strong> no están disponibles en Kiro:</p>
    <ul>
        <li><strong>Enjambres Multi-Agente Paralelos (<code>/swarm</code>) con <em>Git Worktrees</em>:</strong> Antigravity coordina equipos de especialistas trabajando simultáneamente en copias aisladas y un tablón común; Kiro ejecuta ondas de tareas secuenciales/dependientes dentro de una misma sesión.</li>
        <li><strong>Orquestación Híbrida Gemini 4 Carbon + Hydrogen:</strong> Alternancia automática entre modelo planificador y ejecutor con ahorro medido del <strong>−24% de cuota</strong> y <strong>+19% de velocidad</strong>.</li>
        <li><strong>Navegador Autónomo y Comentarios Visuales (<em>Pin &amp; Comment</em>):</strong> Kiro no abre un navegador propio integrado para auditar DOM/WebP en vivo ni permite señalar elementos visuales en pantalla para corregirlos.</li>
        <li><strong>Agentes Remotos en la Nube y Modo Voz en Paralelo:</strong> Antigravity permite delegar tareas en VMs en la nube con el portátil cerrado y dictar por voz mientras edita.</li>
        <li><strong>Integración Nativa con Google Workspace, <code>/btw</code>, <code>Cmd+L</code> y <em>Zero-Idle Dispatcher</em>:</strong> La conexión directa con Gmail/Docs/Calendar (<em>Solo Borradores</em>), las consultas laterales y el despertador de coste cero en tokens son propios de Antigravity.</li>
    </ul>

    <h2 id="f4-5">4.5 Tabla Comparativa de Protocolos de Gobernanza: Antigravity vs. Amazon Kiro</h2>
    <table>
        <thead>
            <tr>
                <th>Protocolo de Gobernanza en Antigravity</th>
                <th>Implementación Equivalente en Amazon Kiro (Kiro IDE + GitLab)</th>
            </tr>
        </thead>
        <tbody>
            <tr><td><strong>1. Reglas Globales (<code>AGENTS.md</code>)</strong></td><td><strong>✅ 100% Implementable:</strong> <code>AGENTS.md y .kiro/steering/</code> en raíz (compatible con GitLab).</td></tr>
            <tr><td><strong>2. Cero-Submits (<code>.agents/settings.json</code>)</strong></td><td><strong>✅ 100% Implementable:</strong> <code>.vscode/settings.json</code> local sin alterar la config global de TI.</td></tr>
            <tr><td><strong>3. Trabajo en Silencio y <code>[COMANDO XX]</code></strong></td><td><strong>✅ 100% Implementable:</strong> Directivas en instrucciones + bloques correlativos bash/PowerShell.</td></tr>
            <tr><td><strong>4. Protocolo <em>Elephant-Goldfish</em></strong></td><td><strong>✅ 100% Implementable:</strong> Hilo principal (Elefante) + agentes/chats limpios (<code>.kiro/agents/*.agent.md</code>).</td></tr>
            <tr><td><strong>5. Skills y Fábrica de Conocimiento (3 Pilares)</strong></td><td><strong>✅ 100% Implementable:</strong> <code>.kiro/steering/ y .kiro/specs/</code> (<code>/</code>) + <code>#file</code> + indexador BM25 local.</td></tr>
            <tr><td><strong>6. Blueprint Previo y <em>Scout ➔ Maker ➔ Checker</em></strong></td><td><strong>✅ 100% Implementable:</strong> Contrato JSON/Excel (<code>evidencias ➔ veredictos ➔ Excel</code>) verificable.</td></tr>
            <tr><td><strong>7. Carpeta Limpia (<em>Zero-Noise</em>) y Monorepo</strong></td><td><strong>✅ 100% Implementable:</strong> Apertura en raíz única o carpeta aislada por piloto privado.</td></tr>
            <tr><td><strong>8. «Solo Borradores», <em>Generative UI</em> y Pages</strong></td><td><strong>✅ 100% Implementable:</strong> Borradores previos + dashboards HTML publicados en <strong>GitLab Pages</strong>.</td></tr>
            <tr><td><strong>9. Enjambres (<code>/swarm</code>) y <em>Git Worktrees</em></strong></td><td><strong>❌ No nativo:</strong> Amazon Kiro opera como agente único secuencial (sin tablón paralelo multi-agente).</td></tr>
            <tr><td><strong>10. Navegador Autónomo, Agentes Remotos y Voz</strong></td><td><strong>❌ No disponible:</strong> Exclusivo de Antigravity (sin <em>Pin &amp; Comment</em>, VMs nube ni dictado paralelo).</td></tr>
            <tr><td><strong>11. Workspace, <code>/btw</code>, <code>Cmd+L</code>, <em>Orchestrator</em> y <code>/grill-me</code></strong></td><td><strong>❌ No disponible:</strong> Propio de Antigravity (se suple con prompts explícitos en Kiro Chat / Specs).</td></tr>
        </tbody>
    </table>

    <footer>
        Guía de Gobernanza y Productividad con Amazon Kiro & GitLab para Consultores Senior • Marco Metodológico Corporativo
    </footer>
</div>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ HTML generado para consultoría: {HTML_FILE}", flush=True)

def compilar_pdf_reportlab():
    doc = SimpleDocTemplate(
        PDF_FILE,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=34,
        bottomMargin=36
    )
    PAGE_WIDTH = A4[0] - 72

    styles = getSampleStyleSheet()

    c_blue = colors.HexColor('#1E40AF')
    c_dark_blue = colors.HexColor('#1E3A8A')
    c_navy = colors.HexColor('#0F172A')
    c_slate = colors.HexColor('#334155')

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=12.5,
        leading=15.5,
        textColor=c_navy,
        spaceAfter=2
    )

    subtitle_style = ParagraphStyle(
        'DocSub',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.2,
        leading=10,
        textColor=c_slate,
        spaceAfter=3
    )

    phase_style = ParagraphStyle(
        'PhaseStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#FFFFFF'),
        backColor=c_blue,
        borderPadding=3.5,
        spaceBefore=8,
        spaceAfter=5,
        keepWithNext=True
    )

    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=10.8,
        leading=14.0,
        textColor=c_dark_blue,
        spaceBefore=8,
        spaceAfter=3.5,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.8,
        leading=13.0,
        textColor=c_navy,
        spaceBefore=5,
        spaceAfter=2.5,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.0,
        leading=12.4,
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=4
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=12.0,
        textColor=colors.HexColor('#1E293B'),
        leftIndent=12,
        spaceAfter=3
    )

    toc_title = ParagraphStyle('TT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10.0, leading=13.0, textColor=c_navy, spaceAfter=4)
    toc_phase = ParagraphStyle('TP', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.8, leading=11.5, textColor=c_dark_blue, spaceBefore=2)
    toc_sub = ParagraphStyle('TS', parent=styles['Normal'], fontName='Helvetica', fontSize=8.4, leading=11.0, textColor=c_slate, leftIndent=10)

    danger_title = ParagraphStyle('DT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.4, leading=12.5, textColor=colors.HexColor('#B91C1C'), spaceAfter=2)
    danger_body = ParagraphStyle('DB', parent=styles['Normal'], fontName='Helvetica', fontSize=8.8, leading=12.0, textColor=colors.HexColor('#7F1D1D'))
    sol_title = ParagraphStyle('ST', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.4, leading=12.5, textColor=colors.HexColor('#15803D'), spaceAfter=2)
    sol_body = ParagraphStyle('SB', parent=styles['Normal'], fontName='Helvetica', fontSize=8.8, leading=12.0, textColor=colors.HexColor('#14532D'), leftIndent=8, spaceAfter=2)

    rollback_title = ParagraphStyle('RT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.4, leading=12.5, textColor=colors.HexColor('#B45309'), spaceAfter=2)
    rollback_body = ParagraphStyle('RB', parent=styles['Normal'], fontName='Helvetica', fontSize=8.8, leading=12.0, textColor=colors.HexColor('#78350F'))

    feat_title = ParagraphStyle('FT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.6, leading=12.8, textColor=c_dark_blue, spaceAfter=2.5)
    feat_body = ParagraphStyle('FB', parent=styles['Normal'], fontName='Helvetica', fontSize=8.8, leading=12.0, textColor=colors.HexColor('#0F172A'), spaceAfter=3)

    param_title = ParagraphStyle('PT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.6, leading=12.8, textColor=colors.HexColor('#0F172A'), spaceAfter=2)
    param_body = ParagraphStyle('PB', parent=styles['Normal'], fontName='Helvetica', fontSize=8.8, leading=12.0, textColor=colors.HexColor('#334155'), spaceAfter=2)

    table_header = ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.4, leading=11.0, textColor=c_navy)
    table_cell = ParagraphStyle('TC', parent=styles['Normal'], fontName='Helvetica', fontSize=8.2, leading=10.8, textColor=colors.HexColor('#334155'))
    table_cell_bold = ParagraphStyle('TCB', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.2, leading=10.8, textColor=c_navy)

    story = []

    # PAGE 1: PORTADA, CONTROL DE VERSIONES Y CABECERA
    story.append(Paragraph("Guía de Arquitectura, Parametrización y Gobernanza en Amazon Kiro & GitLab", title_style))
    story.append(Paragraph("<b>Manual Maestro de Productividad y Control de IA para Consultores y Profesionales Senior (+65)</b><br/>Cómo dirigir a Amazon Kiro sobre repositorios corporativos en GitLab, generar entregables de alto impacto, blindar la confidencialidad y operar sin alterar el entorno habitual del ordenador de la empresa.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.2, color=c_blue, spaceBefore=0, spaceAfter=4))

    # TABLA DE CONTROL DE VERSIONES (TOP OF PAGE 1)
    ver_header = ParagraphStyle('VH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.0, leading=10.5, textColor=c_navy)
    ver_cell = ParagraphStyle('VC', parent=styles['Normal'], fontName='Helvetica', fontSize=7.8, leading=10.2, textColor=colors.HexColor('#334155'))
    ver_cell_bold = ParagraphStyle('VCB', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.8, leading=10.2, textColor=c_blue)

    t_version_data = [
        [Paragraph("Versión", ver_header), Paragraph("Fecha", ver_header), Paragraph("Responsable", ver_header), Paragraph("Descripción Detallada del Cambio y Alcance de la Versión", ver_header)],
        [Paragraph("<b>v1.5</b>", ver_cell_bold), Paragraph("05/12/2026", ver_cell), Paragraph("Marco Gobernanza IA", ver_cell), Paragraph("<b>Actualización Incremental Compatible (sin cambios estructurales):</b> Publicado en el Portal como entregable independiente <b><code>04.</code></b> el <b>Ejemplo de Caso de Uso de Integración en Equipo (Kiro + GitLab)</b>, manteniendo limpia la Guía Maestra <code>03.</code>. 100% compatible con <code>v1.0</code>–<code>v1.4</code>.", ver_cell)],
        [Paragraph("<b>v1.4</b>", ver_cell_bold), Paragraph("03/12/2026", ver_cell), Paragraph("Marco Gobernanza IA", ver_cell), Paragraph("<b>Actualización Incremental Compatible (sin cambios estructurales):</b> Incorporado el sistema <b>Core Vivo en 3 Capas</b> (<code>actualizar_core_kiro.py</code> + <code>core_vivo/</code> en GitHub Pages) para actualizar <code>AGENTS.md</code>, <code>.kiro/steering/</code> y <code>.kiro/hooks/</code> automáticamente cada mañana (0 tokens), bajo demanda («Actualiza mi Core») o manualmente desde el portal sin tocar datos del usuario. 100% compatible con <code>v1.0</code>–<code>v1.3</code>.", ver_cell)],
        [Paragraph("<b>v1.3</b>", ver_cell_bold), Paragraph("03/12/2026", ver_cell), Paragraph("Marco Gobernanza IA", ver_cell), Paragraph("<b>Actualización Incremental Compatible (sin cambios estructurales):</b> Incorporados en sección <code>3.8</code> y mapa (<code>3.6</code>/<code>3.8</code>) los protocolos de <b>Poda de Steering (Nivel 6)</b> y <b>Agent Evals ligeros</b> post-edición vía Hooks/Checker. 100% compatible con <code>v1.0</code>–<code>v1.2</code>.", ver_cell)],
        [Paragraph("<b>v1.2</b>", ver_cell_bold), Paragraph("03/12/2026", ver_cell), Paragraph("Marco Gobernanza IA", ver_cell), Paragraph("<b>Actualización Incremental Compatible (sin cambios estructurales):</b> Ampliado <b>Roast Room</b> con <b>Modo B (5 Arquetipos + Presidente)</b> e incorporado en sección <code>3.8</code> y mapa <code>3.6</code> el protocolo <b>Video/Fuente-to-Skill</b> (materializar metodologías aprobadas en <code>.kiro/steering/&lt;nombre&gt;.md</code>). 100% compatible con <code>v1.0</code> y <code>v1.1</code>.", ver_cell)],
        [Paragraph("<b>v1.1</b>", ver_cell_bold), Paragraph("02/12/2026", ver_cell), Paragraph("Marco Gobernanza IA", ver_cell), Paragraph("<b>Actualización Incremental Compatible (sin cambios estructurales):</b> Añadido en sección <code>3.8</code> el flujo diario ágil en IDE (solo carpeta raíz sin proyectos paralelos y rotación a chat nuevo al saturarse el contexto) y destacado <b>Roast Room</b> como protocolo propio. 100% compatible con <code>v1.0</code>.", ver_cell)],
        [Paragraph("<b>v1.0</b>", ver_cell_bold), Paragraph("30/11/2026", ver_cell), Paragraph("Marco Gobernanza IA", ver_cell), Paragraph("<b>Edición Inicial Oficial Entregada:</b> Adaptación íntegra para Consultoría Senior (+65). Arquitectura nativa <b>Amazon Kiro</b> (<code>AGENTS.md</code>, <code>.kiro/steering/</code>, <code>.kiro/specs/</code>, <code>.kiro/hooks/</code>, <code>.kiro/settings/mcp.json</code>); Divulgación Progresiva y Specs; anti-patrón <i>Dependency Rabbit Hole</i>; 4 Frenos de Git; script rollback 5 seg; y GitLab Pages.<br/>🌐 <b>Versión viva online siempre actualizada:</b> <a href=\"https://javiercursocorreo-gif.github.io/adaptacion-kiro/ARQUITECTURA_Y_SOLUCIONES_KIRO_GITLAB.html\" color=\"#1d4ed8\"><u><b>https://javiercursocorreo-gif.github.io/adaptacion-kiro ↗</b></u></a>", ver_cell)]
    ]
    t_version = Table(t_version_data, colWidths=[45, 60, 95, 323.27])
    t_version.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#E2E8F0')),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 0.6, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0,0), (-1,-1), 0.4, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_version)
    story.append(Spacer(1, 4))

    # CITA
    p_quote = [
        Paragraph("«En consultoría estratégica y de negocio, la inteligencia artificial no sustituye al criterio del consultor: acelera la redacción de informes y el análisis de datos. El verdadero peligro es perder el gobierno sobre las fuentes, los números y los entregables. La redacción se apoya en la IA; el rigor metodológico, la confidencialidad y la verificación final jamás.»<br/><b>— Marco de Gobernanza en IA para Consultoría Senior</b>", ParagraphStyle('QC', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=7.2, leading=9.8, textColor=colors.HexColor('#334155')))
    ]
    t_quote = Table([[p_quote]], colWidths=[PAGE_WIDTH])
    t_quote.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_quote)
    story.append(Spacer(1, 4))

    # TOC
    p_toc = [
        Paragraph("<b>ÍNDICE GENERAL DE FASES Y PROTOCOLOS</b>", toc_title),
        Paragraph("<b>FASE 0: EL ENTORNO DE CONSULTORÍA (AMAZON KIRO IDE, CLI Y SEGURIDAD)</b>", toc_phase),
        Paragraph("0.1 ¿Qué es Amazon Kiro IDE? Su Relación con Code OSS (VS Code) y Kiro CLI", toc_sub),
        Paragraph("0.2 Ajustes Globales vs. Locales: La Garantía de que tu Puesto de Trabajo NO se Desconfigura", toc_sub),
        Paragraph("0.3 Arquitectura Limpia .kiro/ y AGENTS.md: Cero Referencias a GitHub en GitLab", toc_sub),
        Paragraph("0.4 Entorno de Pruebas Seguro (Sandbox Piloto): Cómo Experimentar sin Tocar tu Día a Día", toc_sub),
        Paragraph("0.5 Tabla Comparativa de Parametrización Exhaustiva en settings.json", toc_sub),
        Paragraph("0.6 El Protocolo de Marcha Atrás (Rollback en 5 Segundos para Dejar Todo como Estaba)", toc_sub),
        Spacer(1, 1.5),
        Paragraph("<b>FASE 1: FUNDAMENTOS Y GESTIÓN DE RIESGOS EN CONSULTORÍA</b>", toc_phase),
        Paragraph("1.1 De la Ilusión del 'Vibe Coding' a la Consultoría Rigurosa con IA", toc_sub),
        Paragraph("1.2 Las 4 D del Riesgo de la IA en Informes Corporativos (Duplicación, Drift, Deluge, Deception)", toc_sub),
        Paragraph("1.3 Arquitectura de Carpeta Raíz: Organización Limpia de Documentos y Entregables", toc_sub),
        Spacer(1, 1.5),
        Paragraph("<b>FASE 2: EL MOTOR DE AMAZON KIRO Y DIRECTIVAS DE TRABAJO</b>", toc_phase),
        Paragraph("2.1 Selección de Modelos para Consultoría (Claude 3.5 Sonnet para Informes vs. GPT-4o para Datos)", toc_sub),
        Paragraph("2.2 Modificadores de Enfoque: Cómo dar Contexto a la IA sin Copiar y Pegar", toc_sub),
        Paragraph("2.3 Las 6 Políticas Maestras de Parametrización en el Trabajo Diario", toc_sub),
        Spacer(1, 1.5),
        Paragraph("<b>FASE 3: PROTOCOLOS DE GOBERNANZA (AGENTS.md y .kiro/steering/)</b>", toc_phase),
        Paragraph("3.1 Cero Interrupciones (Cero-Submits): Trabajo Desatendido sin Ventanas de Aprobación", toc_sub),
        Paragraph("3.2 El Método de las 3 Preguntas Clave: ¿Cuándo, Cómo y Por Qué Trabajar en Silencio?", toc_sub),
        Paragraph("3.3 Protocolo Cognitivo Elephant-Goldfish: Memoria del Proyecto vs. Revisiones Aisladas", toc_sub),
        Paragraph("3.4 Trazabilidad de Versiones y Control de Entregables ([COMANDO XX])", toc_sub),
        Paragraph("3.5 Cero Trozos de Código Sueltos y Regla «Solo Borradores»", toc_sub),
        Paragraph("3.6 Dashboards Ejecutivos Interactivos en HTML (Generative UI para Clientes y Directores)", toc_sub),
        Paragraph("3.7 Publicación Automática en GitLab Pages e Intranet Corporativa sin Servidores", toc_sub),
        Paragraph("3.8 Steering, Specs (EARS), Hooks y Kiro Powers: Automatización Determinista", toc_sub),
        Spacer(1, 1.5),
        Paragraph("<b>FASE 4: PUESTA EN MARCHA EN 1 CLIC (PLANTILLA UNIVERSAL CON ROLLBACK)</b>", toc_phase),
        Paragraph("4.1 La Plantilla Universal de Consultoría (02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip)", toc_sub),
        Paragraph("4.2 Activación Paso a Paso en tu Portátil Corporativo Windows o Mac", toc_sub),
        Paragraph("4.3 Matriz Comparativa: La Consultoría Tradicional con IA vs. Metodología Gobernada", toc_sub),
        Paragraph("4.4 Capacidades Exclusivas de Antigravity no Disponibles en Amazon Kiro", toc_sub),
        Paragraph("4.5 Tabla Comparativa de Protocolos de Gobernanza: Antigravity vs. Amazon Kiro", toc_sub)
    ]
    t_toc = Table([[p_toc]], colWidths=[PAGE_WIDTH])
    t_toc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#94A3B8')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_toc)
    story.append(Spacer(1, 6))

    # FASE 0: EL ENTORNO DE CONSULTORÍA
    story.append(Paragraph("FASE 0: EL ENTORNO DE CONSULTORÍA (AMAZON KIRO IDE, CLI Y SEGURIDAD)", phase_style))
    story.append(Paragraph("0.1 ¿Qué es Amazon Kiro IDE? Su Relación con Code OSS (VS Code) y Kiro CLI", h1_style))
    story.append(Paragraph("<b>Amazon Kiro</b> es un IDE agéntico independiente basado en <b>Code OSS</b> (el mismo núcleo de código abierto que VS Code y Google Antigravity IDE), disponible también como terminal (<code>kiro-cli</code>) y operado sobre modelos Anthropic Claude con modo inteligente <b>Auto</b>. Al compartir arquitectura, mantiene la misma interfaz de carpetas, diffs visuales y ajustes locales en <code>.vscode/settings.json</code>, sumando su carpeta nativa <b><code>.kiro/</code></b> (<code>steering/</code>, <code>specs/</code>, <code>hooks/</code>, <code>settings/</code>) y soporte nativo de <b><code>AGENTS.md</code></b> para trabajar sobre repositorios privados de <b>GitLab</b>.", body_style))
    story.append(Spacer(1, 2.5))

    story.append(Paragraph("0.2 Ajustes Globales vs. Locales: La Garantía de que tu Puesto de Trabajo NO se Desconfigura", h1_style))
    story.append(Paragraph("En el ordenador de la empresa, el departamento de TI ya tiene configuradas directivas corporativas. Es esencial saber que <b>nuestra metodología NUNCA toca los Ajustes Globales del sistema (User Settings en AppData de Windows)</b>. Todos los parámetros se aplican única y exclusivamente a nivel de carpeta local (Workspace Settings en <code>.vscode/settings.json</code>). Al cerrar la carpeta del proyecto y abrir tu trabajo habitual, VS Code vuelve al 100% a su estado estándar corporativo sin dejar ningún rastro.", body_style))

    p_rec = [
        Paragraph("🛡️ <b>Garantía de Integridad Corporativa:</b> Tu configuración global de la empresa queda totalmente protegida e inalterada. Las reglas de gobernanza solo tienen efecto mientras mantengas abierta la carpeta de trabajo específica.", sol_body)
    ]
    t_rec = Table([[p_rec]], colWidths=[PAGE_WIDTH])
    t_rec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F0FDF4')),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#4ADE80')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_rec)
    story.append(Spacer(1, 4))

    # PAGE 2: .GITHUB, SANDBOX, TABLA, ROLLBACK Y FASE 1
    story.append(Paragraph("0.3 Arquitectura Limpia .kiro/ y AGENTS.md: Cero Referencias a GitHub en GitLab", h1_style))
    story.append(Paragraph("A diferencia de otras herramientas, <b>Amazon Kiro</b> guarda toda su gobernanza en la carpeta local <code>.kiro/</code> (<code>steering/</code>, <code>specs/</code>, <code>hooks/</code>, <code>settings/mcp.json</code>) y soporta de forma nativa <code>AGENTS.md</code> en la raíz. Es <b>100% compatible con GitLab</b> sin carpetas de terceros, y los permisos se aíslan fuera del repo en <code>~/.kiro/workspace-roots/&lt;hash&gt;/permissions.yaml</code>.", body_style))
    story.append(Spacer(1, 2.5))

    story.append(Paragraph("0.4 Entorno de Pruebas Seguro (Sandbox Piloto): Cómo Experimentar sin Tocar tu Día a Día", h1_style))
    story.append(Paragraph("Para experimentar con total tranquilidad, el consultor no debe tocar sus carpetas habituales. Se recomienda crear una carpeta de laboratorio dedicada (ej. <code>C:\\Piloto-Consultoria\\</code>) o utilizar los <b>Perfiles Nativos de VS Code (Perfil Limpio de Gestión Documental)</b> desde el engranaje ➔ <i>Profiles ➔ Create Profile</i>: además de crear una burbuja aislada eliminable en un clic, permite ocultar paneles de programación para ver solo informes y documentos.", body_style))
    story.append(Spacer(1, 2.5))

    story.append(Paragraph("0.5 Tabla Comparativa de Parametrización en settings.json", h1_style))
    table_inst_data = [
        [Paragraph("Parámetro en settings.json", table_header), Paragraph("Valor Recomendado", table_header), Paragraph("Justificación Técnica y Beneficio en Consultoría", table_header)],
        [Paragraph("<code>chat.editing.autoAcceptDelay</code>", table_cell_bold), Paragraph("<code>0</code>", table_cell), Paragraph("<b>Cero-Submits:</b> Aplica ediciones de informes de forma desatendida sin confirmar línea a línea.", table_cell)],
        [Paragraph("<code>terminal.integrated.allowChaining</code>", table_cell_bold), Paragraph("<code>true</code>", table_cell), Paragraph("Permite ejecutar secuencias de comprobación y subida a GitLab sin pausas ni interrupciones.", table_cell)],
        [Paragraph("<code>chat.projectContext.enabled</code>", table_cell_bold), Paragraph("<code>true</code>", table_cell), Paragraph("Habilita la indexación local para que <code>@workspace</code> reconozca todos los documentos del cliente.", table_cell)],
        [Paragraph("<code>debug.filterGitIgnored</code>", table_cell_bold), Paragraph("<code>true</code>", table_cell), Paragraph("<b>Blindaje de Confidencialidad:</b> Impide que Amazon Kiro lea archivos protegidos en <code>.gitignore</code>.", table_cell)],
        [Paragraph("<code>telemetry.telemetryLevel</code>", table_cell_bold), Paragraph("<code>\"off\"</code>", table_cell), Paragraph("Desactiva telemetría hacia el exterior cumpliendo el secreto profesional y normativas GDPR.", table_cell)],
        [Paragraph("<code>files.watcherExclude</code>", table_cell_bold), Paragraph("Exclusiones masivas", table_cell), Paragraph("Optimiza la memoria del portátil corporativo ignorando carpetas de sistema pesadas y cachés.", table_cell)]
    ]
    t_inst = Table(table_inst_data, colWidths=[120, 85, 318.27])
    t_inst.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_inst)
    story.append(Spacer(1, 3))

    story.append(Paragraph("0.6 El Protocolo de Marcha Atrás (Rollback en 5 Segundos para Dejar Todo como Estaba)", h1_style))
    p_rb = [
        Paragraph("⏪ <b>PROTOCOLO DE DESACTIVACIÓN Y MARCHA ATRÁS (ROLLBACK):</b>", rollback_title),
        Paragraph("Toda la configuración reside exclusivamente en dos subcarpetas dentro del proyecto: <code>.vscode/</code> (parámetros locales) y <code>.kiro/</code> o <code>AGENTS.md y </code> (reglas de gobernanza). Si deseas revertir todo en cualquier momento, basta con borrar esas dos carpetas (o hacer doble clic en el archivo <code>desactivar_gobernanza.bat</code> incluido en el kit). En ese mismo instante, el proyecto vuelve a ser 100% estándar sin dejar ninguna modificación residual.", rollback_body)
    ]
    t_rb = Table([[p_rb]], colWidths=[PAGE_WIDTH])
    t_rb.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFBEB')),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#F59E0B')),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_rb)
    story.append(Spacer(1, 5))

    # FASE 1: FUNDAMENTOS Y GESTIÓN DE RIESGOS EN CONSULTORÍA
    story.append(Paragraph("FASE 1: FUNDAMENTOS Y GESTIÓN DE RIESGOS EN CONSULTORÍA", phase_style))
    story.append(Paragraph("1.1 De la Ilusión del 'Vibe Coding' a la Consultoría Rigurosa con IA", h1_style))
    story.append(Paragraph("El llamado <i>'Vibe Coding'</i> (charlar informalmente con la IA aceptando sus respuestas sin contrastar) es inaceptable en consultoría de negocio, estrategia o auditoría. La IA genera respuestas estadísticamente verosímiles pero no necesariamente ciertas: puede inventar datos de mercado, citar leyes derogadas o sugerir soluciones inviables. Nuestro modelo de <strong>Gobernanza</strong> asegura que el consultor senior retenga el 100% del control sobre las fuentes, el alcance y los entregables finales.", body_style))
    story.append(Spacer(1, 2.5))

    story.append(Paragraph("1.2 Las 4 D del Riesgo de la IA en Informes Corporativos (Duplicación, Drift, Deluge, Deception)", h1_style))

    def make_detailed_4d_box(num_str, title_str, danger_text, sol_bullets):
        p_danger = [
            Paragraph(f"⚠️ {num_str} RIESGO DE LA IA: {title_str.upper()}", danger_title),
            Paragraph(danger_text, danger_body)
        ]
        t_danger = Table([[p_danger]], colWidths=[PAGE_WIDTH])
        t_danger.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#FEF2F2")),
            ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor("#F87171")),
            ('TOPPADDING', (0,0), (-1,-1), 2.5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
            ('LEFTPADDING', (0,0), (-1,-1), 5),
            ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ]))

        p_sol = [Paragraph("🛡️ NUESTRAS SOLUCIONES DE GOBERNANZA EN CONSULTORÍA:", sol_title)]
        for b in sol_bullets:
            p_sol.append(Paragraph(f"• {b}", sol_body))
        t_sol = Table([[p_sol]], colWidths=[PAGE_WIDTH])
        t_sol.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F0FDF4")),
            ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor("#4ADE80")),
            ('TOPPADDING', (0,0), (-1,-1), 2.5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
            ('LEFTPADDING', (0,0), (-1,-1), 5),
            ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ]))
        return KeepTogether([t_danger, Spacer(1, 1.5), t_sol, Spacer(1, 3.5)])

    story.append(make_detailed_4d_box(
        "1.", "DUPLICACIÓN (Reinvención de Metodologías ya Existentes)",
        "Al redactar una propuesta o diagnóstico, la IA tiende por impulso a crear marcos de trabajo o glosarios inventados cuando la firma de consultoría ya dispone de metodologías estándar homologadas. Esto confunde al cliente y fragmenta la coherencia del equipo.",
        [
            "<b>Manual Metodológico Centralizado:</b> Conservar las plantillas y metodologías oficiales en la raíz del repositorio para que la IA las reutilice obligatoriamente.",
            "<b>Inyección de Contexto con #file:</b> Forzar a Amazon Kiro a comprobar las directrices existentes (ej. <code>#file:metodologia_oficial.md</code>) antes de redactar.",
            "<b>Reutilización Estándar:</b> Prohibir la invención de terminología redundante o formatos divergentes."
        ]
    ))

    story.append(make_detailed_4d_box(
        "2.", "DRIFT (Desviación del Alcance del Proyecto)",
        "A medida que la conversación en el chat se alarga, la IA sufre fatiga de contexto: olvida los objetivos del pliego técnico y empieza a proponer iniciativas que exceden el presupuesto o el alcance pactado con el cliente.",
        [
            "<b>Protocolo Elephant-Goldfish:</b> El consultor (Elefante) mantiene la visión estratégica; las revisiones específicas se ejecutan en conversaciones limpias (Goldfish) que se cierran al concluir.",
            "<b>Documento de Alcance Inmutable:</b> Definición clara de límites en <code>ALCANCE_PROYECTO.md</code>, blindando las directivas contra el olvido del modelo.",
            "<b>Trazabilidad de Hitos:</b> Registro correlativo de cada avance para evitar desvíos del calendario de entregables."
        ]
    ))

    # PAGE 3: D3, D4, CARPETA RAÍZ Y FASE 2
    story.append(make_detailed_4d_box(
        "3.", "DELUGE (Diluvio de Palabrería y 'Paja' Documental)",
        "Los modelos generativos tienden a rellenar páginas con prosa grandilocuente pero vacía de contenido práctico. Un informe de 80 páginas que no aporta soluciones ejecutivas concretas deteriora la reputación del consultor.",
        [
            "<b>Regla de Síntesis Ejecutiva:</b> Obligación estricta de estructurar la información en tablas comparativas, matrices DAFO y cuadros de mando.",
            "<b>Planes de Acción Cuantificados:</b> Exigir siempre responsables, plazos e indicadores clave de rendimiento (KPIs) en cada propuesta.",
            "<b>Visualización Autónoma Directa:</b> Sustituir memorias farragosas por resúmenes ejecutivos y dashboards interactivos de 1 página."
        ]
    ))

    story.append(make_detailed_4d_box(
        "4.", "DECEPTION (Datos Inventados y Alucinaciones Estadísticas)",
        "El informe luce visualmente impecable y elegante, pero internamente incluye porcentajes de mercado inventados, artículos de ley inexistentes o gráficos con datos falsos que no resisten una reunión con el comité de dirección del cliente.",
        [
            "<b>Obligación de Trazabilidad de Fuentes:</b> Prohibido admitir datos o cifras que no provengan de los documentos fuente aportados por el consultor.",
            "<b>Verificación de Hechos y Poda Temprana:</b> Si una cifra o dato estadístico no puede ser contrastado documentalmente, se elimina de raíz.",
            "<b>Copias de Respaldo Garantizadas en GitLab:</b> Todo informe validado se archiva en el repositorio remoto para consulta del equipo."
        ]
    ))

    story.append(Paragraph("1.3 Arquitectura de Carpeta Raíz: Organización Limpia de Documentos y Entregables", h1_style))
    story.append(Paragraph("Para que Amazon Kiro entienda la totalidad del encargo de consultoría, todo el material del proyecto (antecedentes, actas de reuniones, pliegos, datos y borradores) debe colgar de un <b>único directorio raíz en tu disco local</b>. Al abrir esa carpeta con <code>code .</code>, <b>Amazon Kiro tiene visión 360º de toda la documentación del cliente</b>, indexando antecedentes y requerimientos sin perderse en carpetas ajenas ni disparar alertas de permisos.", body_style))
    story.append(Spacer(1, 6))

    # FASE 2: MOTOR DE AMAZON KIRO Y DIRECTIVAS DE TRABAJO
    story.append(Paragraph("FASE 2: EL MOTOR DE AMAZON KIRO Y DIRECTIVAS DE TRABAJO", phase_style))
    story.append(Paragraph("2.1 Selección de Modelos para Consultoría (Claude 3.5 Sonnet para Informes vs. GPT-4o para Datos)", h1_style))
    story.append(Paragraph("En la barra superior de Kiro Chat / Specs, el consultor puede seleccionar el motor según el tipo de entregable: <b>Claude 3.5 Sonnet (NUESTRO ESTÁNDAR PARA REDACCIÓN EJECUTIVA)</b> destaca por su máxima precisión conceptual, excelente tono formal y nula propensión a alucinar datos en informes estratégicos y diagnósticos; mientras que <b>GPT-4o</b> sobresale por su velocidad para transformar tablas, procesar listados y extraer resúmenes de actas. A diferencia de entornos con enjambres paralelos (<code>/swarm</code>), Amazon Kiro opera mediante un <b>único agente asistente</b> sobre la carpeta abierta, ofreciendo control directo y predecible.", body_style))
    story.append(Spacer(1, 2.5))

    story.append(Paragraph("2.2 Modificadores de Enfoque: Cómo dar Contexto a la IA sin Copiar y Pegar", h1_style))
    story.append(Paragraph("El consultor senior no debe perder tiempo copiando y pegando fragmentos en el chat. En su lugar, utiliza modificadores directos de VS Code: <code>#file:acta_reunion.md</code> para inyectar los requerimientos literales del cliente; <code>#selection</code> para afinar un párrafo específico del borrador con el ratón; y <code>@workspace</code> para preguntas globales sobre toda la documentación del proyecto.", body_style))
    story.append(Spacer(1, 2.5))

    story.append(Paragraph("2.3 Las 6 Políticas Maestras de Parametrización en el Trabajo Diario", h1_style))

    def make_param_card(num_str, title_str, text_str):
        p_card = [
            Paragraph(f"⚙️ <b>{num_str} {title_str}</b>", param_title),
            Paragraph(text_str, param_body)
        ]
        t_card = Table([[p_card]], colWidths=[PAGE_WIDTH])
        t_card.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
            ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#CBD5E1')),
            ('TOPPADDING', (0,0), (-1,-1), 2),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('LEFTPADDING', (0,0), (-1,-1), 5),
            ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ]))
        return KeepTogether([t_card, Spacer(1, 2)])

    story.append(make_param_card(
        "Política 1:", "Edición Directa de Documentos (chat.editing.autoAcceptDelay: 0)",
        "Permite que la IA actualice los borradores de tus informes y tablas directamente en el disco sin obligarte a confirmar palabra por palabra. El control se mantiene revisando el documento completo con calma en pantalla."
    ))

    story.append(make_param_card(
        "Política 2:", "Confidencialidad Blindada (debug.filterGitIgnored: true)",
        "Garantiza que Amazon Kiro jamás indexe ni envíe a servidores externos archivos confidenciales de clientes, datos personales o información financiera protegida por directivas corporativas."
    ))

    story.append(make_param_card(
        "Política 3:", "Telemetría Desactivada (telemetry: 'off')",
        "Desactiva el envío de diagnósticos hacia el exterior, garantizando el cumplimiento riguroso de las cláusulas de confidencialidad y secreto profesional de la consultora."
    ))

    story.append(make_param_card(
        "Política 4:", "Enfoque Documental Limpio (files.watcherExclude)",
        "Optimiza la memoria del ordenador excluyendo carpetas de sistema y cachés, centrando la atención de la IA exclusivamente en informes (Markdown, Word, PDF, HTML)."
    ))

    story.append(make_param_card(
        "Política 5:", "Modelo de Redacción Calibrado",
        "Asignación prioritaria de Claude 3.5 Sonnet para garantizar una prosa ejecutiva sobria, libre de coloquialismos y adaptada a comités de dirección."
    ))

    story.append(make_param_card(
        "Política 6:", "Prevalencia de las Reglas (AGENTS.md y .kiro/steering/)",
        "Las directrices del manual de estilo de tu empresa tienen prioridad absoluta sobre cualquier sugerencia que la IA formule en el chat."
    ))

    # PAGE 4: FASE 3 PROTOCOLOS DE GOBERNANZA
    story.append(Paragraph("FASE 3: PROTOCOLOS DE GOBERNANZA (AGENTS.md y .kiro/steering/)", phase_style))
    story.append(Paragraph("3.1 Cero Interrupciones (Cero-Submits): Trabajo Desatendido sin Ventanas de Aprobación", h1_style))
    story.append(Paragraph("En el flujo de trabajo moderno queda prohibido el uso de ventanas emergentes de confirmación interactiva. Si solicitas actualizar la sección de conclusiones de un informe, la IA debe reescribir la sección directamente en el archivo y guardar el cambio. El consultor revisa el resultado completo con calma en pantalla, eliminando la fatiga de clics y las pausas continuas.", body_style))

    story.append(Paragraph("3.2 El Método de las 3 Preguntas Clave: ¿Cuándo, Cómo y Por Qué Trabajar en Silencio?", h1_style))
    story.append(Paragraph("Uno de los mayores hallazgos metodológicos de nuestro ecosistema es la articulación del <b>flujo de trabajo 100% desatendido</b>: el asistente realiza todo el esfuerzo técnico de forma silenciosa e invisible y, únicamente al concluir con éxito, entrega el resultado completo.", body_style))

    p_feat_silence = [
        Paragraph("<b>¿EN QUÉ MOMENTO SE USA, CÓMO OPERA Y POR QUÉ SE DISEÑÓ ESTA METODOLOGÍA?</b>", feat_title),
        Spacer(1, 2),
        Paragraph("<b>1. ¿En qué momento se usa?</b> En toda sesión de redacción, estructuración de informes, análisis de pliegos, preparación de propuestas y dashboards ejecutivos.", feat_body),
        Paragraph("<b>2. ¿Cómo lo usamos? (Mecánica de Trabajo):</b> El consultor plantea la solicitud en lenguaje de negocio (ej. <i>'Elabora la matriz de riesgos a partir de las entrevistas'</i>). La IA trabaja en silencio absoluto (sin saludos ni preámbulos vacíos), actualiza el documento final y, al terminar, entrega un reporte claro de lo modificado con su resumen ejecutivo.", feat_body),
        Paragraph("<b>3. ¿Por qué lo usamos? (Beneficios de Control y Productividad):</b>", feat_body),
        Paragraph("• <i>Eliminación Total de Ruido:</i> Se suprime la charla intrascendente de la IA para centrarse en la calidad del entregable.", feat_body),
        Paragraph("• <i>Soberanía del Consultor:</i> El consultor valida en frío si el documento responde a la estrategia del cliente antes de presentarlo.", feat_body),
        Paragraph("• <i>Trazabilidad Cronológica Limpia:</i> Cada versión queda registrada y vinculada a la bitácora del proyecto de consultoría.", feat_body)
    ]
    t_feat_silence = Table([[p_feat_silence]], colWidths=[PAGE_WIDTH])
    t_feat_silence.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#38BDF8')),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(KeepTogether([t_feat_silence, Spacer(1, 4)]))

    story.append(Paragraph("3.3 Protocolo Cognitivo Elephant-Goldfish: Memoria del Proyecto vs. Revisiones Aisladas", h1_style))
    story.append(Paragraph("El consultor actúa como el <b>Elefante</b>: conserva la memoria de las reuniones, la relación con el cliente y los objetivos estratégicos. Para tareas analíticas intensas (ej. auditar si un informe de 50 páginas tiene incoherencias de fechas), se abre una subsesión limpia (<b>Goldfish</b>) que revisa el texto con mente fresca y se cierra tras emitir su dictamen, sin saturar la conversación principal.", body_style))

    story.append(Paragraph("3.4 Trazabilidad de Versiones y Control de Entregables ([COMANDO XX])", h1_style))
    story.append(Paragraph("Cada avance significativo se asocia a un identificador secuencial (ej. <code>[VERSIÓN 04: PLAN DE ACCIÓN]</code>) registrado en GitLab. Si el cliente solicita comparar la versión de hace dos semanas con la actual, el consultor puede rastrear con exactitud qué párrafos cambiaron y bajo qué requerimiento.", body_style))

    story.append(Paragraph("3.5 Cero Trozos de Código Sueltos y Regla «Solo Borradores»", h1_style))
    story.append(Paragraph("En consultoría (informes, análisis en Excel/CSV, dashboards HTML y despliegues en GitLab Pages), Amazon Kiro conserva toda la potencia técnica sin obligar a pegar código manual: todo se entrega como <b>producto terminado y autónomo</b> auditado con <i>Elephant-Goldfish</i>. Rige además la <b>Regla de «Solo Borradores»</b>: prepara borradores locales sin enviar nada hacia clientes sin revisión ejecutiva humana.", body_style))

    story.append(Paragraph("3.6 Dashboards Ejecutivos Interactivos en HTML (Generative UI para Clientes y Directores)", h1_style))
    story.append(Paragraph("En lugar de presentar memorias áridas de 80 páginas que nadie lee, la IA compila <b>Cuadros de Mando Interactivos (HTML)</b> en un único archivo con diseño corporativo elegante: filtros por departamento, matrices de riesgo clicables (rojo / amarillo / verde) y cronogramas visuales que causan un impacto profesional extraordinario en comités de dirección, realizando siempre una <b>auto-auditoría previa</b> de enlaces y coherencia antes de entregar.", body_style))

    story.append(Paragraph("3.7 Publicación Automática en GitLab Pages, Kiro Reviewer y Escritura Segura", h1_style))
    story.append(Paragraph("Al sincronizar tu carpeta con GitLab, el pipeline <code>.gitlab-ci.yml</code> toma automáticamente tus dashboards e informes HTML y los publica en una dirección web privada de tu empresa (<b>GitLab Pages</b>), accesible desde cualquier dispositivo sin configurar servidores. Antes de abrir un <i>Merge Request</i>, <b>Kiro Reviewer</b> (<code>Kiro IDE 1.6.8+</code> / CLI) ejecuta una revisión automática de la rama actual para detectar errores o incoherencias; además, la regla de <b>Escritura Segura</b> obliga a generar binarios (<code>.pdf</code>, <code>.docx</code>, <code>.xlsx</code>) en temporal/memoria, respetar visores abiertos en Windows y comprobar tamaño <code>&gt; 0 bytes</code>.", body_style))

    story.append(Paragraph("3.8 Steering, Specs (EARS), Hooks y Kiro Powers: Automatización Determinista", h1_style))
    story.append(Paragraph("Para no reescribir prompts largos ni olvidar restricciones clave (<i>Drift</i>), Amazon Kiro permite guardar <b>Skills reutilizables</b> en <code>.kiro/steering/</code> (<code>always | fileMatch | auto | manual</code>) y <b>Specs EARS</b> en <code>.kiro/specs/</code>. Cuando un vídeo o guía enseñe una metodología completa reutilizable, tras aprobarse se materializa en un nuevo fichero <code>.kiro/steering/&lt;nombre&gt;.md</code> (<b>Video/Fuente-to-Skill</b>), aplicando <b>Poda periódica (Nivel 6)</b> para retirar reglas redundantes dentro del límite de 32 archivos y mantener <code>AGENTS.md</code> ligero (regla <i>Sandwich</i>). Integrados como <b>Fábrica de Conocimiento en 3 Pilares</b>: <b>Steering</b> + <b>Specs</b> + <b>Hooks</b> (<code>PreToolUse</code>/<code>PostFileSave</code>/<code>PromptSubmit</code> con <code>exit 2</code>, actuando como <b>Agent Evals ligeros</b> junto a <code>validar_entrega_kiro.py</code> y automatizaciones <i>Zero-Idle</i>), junto al <b>Blueprint Previo</b> (<b>Scout ➔ Maker ➔ Checker</b>) y <b>Roast Room</b> (<code>.kiro/steering/roast-room.md</code>). Además: usa <b>Mode Auto</b> (−30% créditos), puntero <code>INDICE_PROYECTO.yaml</code>, scripts <i>Think in Code</i>, ondas paralelas en <code>tasks.md</code> + <code>estado_tareas.json</code> (<code>passes</code>), comandos simples por prefijo en <code>sandbox.json</code>, y <b>Cross-Device Memory Sync</b> + <code>relevo.md</code> proactivo al ~65% de contexto. El sistema <b>Core Vivo en 3 Capas</b> (<code>actualizar_core_kiro.py</code>) actualiza <code>AGENTS.md</code>, <code>.kiro/steering/</code> y <code>.kiro/hooks/</code> desde GitHub Pages cada mañana (0 tokens).", body_style))

    # PAGE 5: FASE 4 PUESTA EN MARCHA Y MATRIZ
    story.append(Paragraph("FASE 4: PUESTA EN MARCHA EN 1 CLIC (PLANTILLA UNIVERSAL CON ROLLBACK)", phase_style))

    p_kit_intro = [
        Paragraph("🟢 <b>MÉTODO OFICIAL Y UNIVERSAL PARA CONSULTORÍA CORPORATIVA</b>", ParagraphStyle('UKIT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11.5, textColor=colors.HexColor('#16A34A'))),
        Paragraph("<b>4.1 La Plantilla Universal de Consultoría (02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip)</b>", h2_style),
        Paragraph("Para empezar en cualquier ordenador corporativo (Windows o Mac) sin complicaciones técnicas, hemos empaquetado toda la arquitectura en el archivo comprimido: <a href=\"https://javiercursocorreo-gif.github.io/adaptacion-kiro/02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip\" color=\"#1d4ed8\"><u><b>02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip (Clic para Descargar) ↗</b></u></a>.<br/>Este paquete <b>ya incluye todo configurado por dentro</b>: <code>.vscode/settings.json</code> precalibrado, las reglas en <code>AGENTS.md y .kiro/steering/</code>, <code>.kiro/steering/ y .kiro/specs/</code> con <b>4 Skills</b> (incluyendo <code>/analizar-gap-requisitos</code>), el agente precreado <code>.kiro/steering/analista-gap.md</code>, <code>plantilla_matriz_gap_funcional.csv</code>, <code>.gitlab-ci.yml</code> y <code>desactivar_gobernanza.bat</code>.", feat_body),
        Spacer(1, 2),
        Paragraph("<b>4.2 Activación Paso a Paso en tu Portátil Corporativo Windows o Mac</b>", h2_style),
        Spacer(1, 1),
        Paragraph("<b>• EN WINDOWS CORPORATIVO (3 Pasos):</b>", ParagraphStyle('W1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.6, leading=10.5, textColor=colors.HexColor('#15803D'))),
        Paragraph("<b>Paso 1:</b> Crea una carpeta para tu proyecto o piloto (ej. <code>C:\\Piloto-Consultoria\\</code>) y copia allí el archivo <code>02. WORKSPACE-KIRO-GITLAB-PLANTILLA.zip</code>.", bullet_style),
        Paragraph("<b>Paso 2:</b> Haz clic derecho sobre el archivo ZIP y pulsa en <i>'Extraer todo...'</i> en esa misma carpeta.", bullet_style),
        Paragraph("<b>Paso 3:</b> Abre <b>VS Code</b>, ve a <b>Archivo ➔ Abrir carpeta...</b> y selecciona esa carpeta.", bullet_style),
        Spacer(1, 2),
        Paragraph("<b>• EN MAC CORPORATIVO:</b>", ParagraphStyle('M1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.6, leading=10.5, textColor=colors.HexColor('#15803D'))),
        Paragraph("<b>Paso 1:</b> Crea tu carpeta de proyecto y descomprime allí el archivo ZIP.", bullet_style),
        Paragraph("<b>Paso 2:</b> Abre <b>VS Code</b> mediante <b>Archivo ➔ Abrir carpeta...</b> seleccionando esa carpeta.", bullet_style),
        Spacer(1, 3),
        Paragraph("🎉 <b>¡Entorno Blindado y Operativo!</b> Amazon Kiro detectará automáticamente las reglas de gobernanza sin alterar el resto de tu máquina. Y si en algún momento deseas desactivarlo, basta con hacer doble clic en <code>desactivar_gobernanza.bat</code>.", ParagraphStyle('Done', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.4, leading=10.5, textColor=colors.HexColor('#166534')))
    ]
    t_kit = Table([[p_kit_intro]], colWidths=[PAGE_WIDTH])
    t_kit.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F0FDF4')),
        ('BOX', (0,0), (-1,-1), 1.2, colors.HexColor('#16A34A')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(KeepTogether([t_kit, Spacer(1, 5)]))

    # MATRIZ COMPARATIVA
    story.append(Paragraph("4.3 Matriz Comparativa: La Consultoría Tradicional con IA vs. Metodología Gobernada", h1_style))
    table_cat_data = [
        [Paragraph("Dimensión del Trabajo", table_header), Paragraph("Uso Tradicional de Amazon Kiro ('Vibe Coding')", table_header), Paragraph("Con Metodología de Gobernanza y GitLab", table_header)],
        [Paragraph("<b>Fiabilidad de Datos</b>", table_cell_bold), Paragraph("Riesgo continuo de cifras inventadas o alucinadas por la IA.", table_cell), Paragraph("<b>Trazabilidad Estricta:</b> La IA se ancla exclusivamente a las fuentes aportadas.", table_cell)],
        [Paragraph("<b>Impacto del Entregable</b>", table_cell_bold), Paragraph("Documentos de texto estáticos y áridos de difícil lectura.", table_cell), Paragraph("<b>Generative UI:</b> Dashboards HTML interactivos para directores y clientes.", table_cell)],
        [Paragraph("<b>Seguridad del Puesto</b>", table_cell_bold), Paragraph("Inseguridad por alterar la configuración global del portátil.", table_cell), Paragraph("<b>Aislamiento + Rollback:</b> Marcha atrás en 5 segundos sin tocar tu sistema.", table_cell)],
        [Paragraph("<b>Flujo de Trabajo</b>", table_cell_bold), Paragraph("Pausas continuas pulsando botones de aceptar en cada párrafo.", table_cell), Paragraph("<b>Cero-Submits:</b> Redacción desatendida y revisión en frío de documentos completos.", table_cell)],
        [Paragraph("<b>Colaboración en Equipo</b>", table_cell_bold), Paragraph("Archivos dispersos por correo electrónico o carpetas compartidas.", table_cell), Paragraph("<b>GitLab Inmutable + Pages:</b> Historial de versiones y web privada instantánea.", table_cell)]
    ]
    t_cat = Table(table_cat_data, colWidths=[115, 185, 223.27])
    t_cat.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_cat)
    story.append(Spacer(1, 5))

    # 4.4 CAPACIDADES EXCLUSIVAS DE ANTIGRAVITY NO DISPONIBLES EN KIRO
    story.append(Paragraph("4.4 Capacidades Exclusivas de Antigravity no Disponibles en Amazon Kiro", h1_style))
    story.append(Paragraph("Aunque <b>Amazon Kiro</b> aporta de forma nativa <i>Steering</i> (<code>.kiro/steering/</code>), <i>Specs</i> (<code>.kiro/specs/</code>), <i>Hooks</i> (<code>.kiro/hooks/</code>) y MCP, estas capacidades de <b>Antigravity 2.0</b> son exclusivas: <b>1) Enjambres (<code>/swarm</code>)</b> en <i>Git Worktrees</i>; <b>2) Orquestador Híbrido Carbon+Hydrogen (−24% cuota / +19% velocidad)</b>; <b>3) Navegador autónomo (<i>Pin &amp; Comment</i>)</b>; <b>4) Agentes Remotos y Modo Voz paralelo</b>; y <b>5) Google Workspace, <code>/btw</code>, <code>Cmd+L</code> y <i>Zero-Idle Dispatcher</i></b>.", body_style))
    story.append(Spacer(1, 5))

    # 4.5 TABLA COMPARATIVA DE PROTOCOLOS DE GOBERNANZA: ANTIGRAVITY VS KIRO
    story.append(Paragraph("4.5 Tabla Comparativa de Protocolos de Gobernanza: Antigravity vs. Amazon Kiro", h1_style))
    table_gov_data = [
        [Paragraph("Protocolo de Gobernanza (Antigravity)", table_header), Paragraph("Implementación en Amazon Kiro (Kiro IDE + GitLab)", table_header)],
        [Paragraph("<b>1. Reglas Globales (<code>AGENTS.md</code>)</b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> <code>AGENTS.md y .kiro/steering/</code> en raíz (compatible con GitLab).", table_cell)],
        [Paragraph("<b>2. Cero-Submits (<code>.agents/settings.json</code>)</b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> <code>.vscode/settings.json</code> local sin alterar la config global de TI.", table_cell)],
        [Paragraph("<b>3. Trabajo en Silencio y <code>[COMANDO XX]</code></b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> Directivas en instrucciones + bloques correlativos bash/PowerShell.", table_cell)],
        [Paragraph("<b>4. Protocolo <i>Elephant-Goldfish</i></b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> Hilo principal (Elefante) + agentes/chats limpios (<code>.kiro/agents/*.agent.md</code>).", table_cell)],
        [Paragraph("<b>5. Skills y Fábrica de Conocimiento</b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> <code>.kiro/steering/ y .kiro/specs/</code> (<code>/</code>) + <code>#file</code> + indexador BM25 local.", table_cell)],
        [Paragraph("<b>6. Blueprint Previo y <i>Scout➔Maker➔Checker</i></b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> Contrato JSON/Excel (<code>evidencias ➔ veredictos ➔ Excel</code>) verificable.", table_cell)],
        [Paragraph("<b>7. Carpeta Limpia (<i>Zero-Noise</i>) y Monorepo</b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> Apertura en raíz única o carpeta aislada por piloto privado.", table_cell)],
        [Paragraph("<b>8. «Solo Borradores», <i>Generative UI</i> y Pages</b>", table_cell_bold), Paragraph("<b>✅ 100%:</b> Borradores previos + dashboards HTML publicados en <b>GitLab Pages</b>.", table_cell)],
        [Paragraph("<b>9. Enjambres (<code>/swarm</code>) y <i>Git Worktrees</i></b>", table_cell_bold), Paragraph("<b>❌ No nativo:</b> Amazon Kiro opera como agente único secuencial (sin tablón paralelo).", table_cell)],
        [Paragraph("<b>10. Navegador Autónomo, Remotos y Voz</b>", table_cell_bold), Paragraph("<b>❌ No disponible:</b> Exclusivo de Antigravity (sin <i>Pin &amp; Comment</i>, VMs nube ni dictado paralelo).", table_cell)],
        [Paragraph("<b>11. Workspace, <code>/btw</code>, <code>Cmd+L</code>, <i>Orchestrator</i>, <code>/grill-me</code></b>", table_cell_bold), Paragraph("<b>❌ No disponible:</b> Propio de Antigravity (se suple con prompts explícitos en Kiro Chat / Specs).", table_cell)]
    ]
    t_gov = Table(table_gov_data, colWidths=[195, 328.27], repeatRows=1)
    t_gov.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#94A3B8')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_gov)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"✅ PDF generado para consultoría: {PDF_FILE}", flush=True)

def compilar_docx():
    try:
        cmd = ["textutil", "-convert", "docx", HTML_FILE, "-output", DOCX_FILE]
        subprocess.run(cmd, check=True)
        print(f"✅ DOCX generado: {DOCX_FILE}", flush=True)
    except Exception as e:
        print(f"⚠️ No se pudo compilar DOCX con textutil: {e}", flush=True)

def empaquetar_plantilla_zip():
    temp_dir = os.path.join(BASE_DIR, "TEMP_WORKSPACE_ZIP")
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)

    os.makedirs(os.path.join(temp_dir, ".vscode"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, ".kiro", "steering"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, ".kiro", "specs", "gap-funcional"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, ".kiro", "hooks"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, ".kiro", "settings"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, "informes"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, "fuentes_datos", "01_REQUISITOS_CLIENTE"), exist_ok=True)
    os.makedirs(os.path.join(temp_dir, "fuentes_datos", "02_ANALISIS_PRODUCTO"), exist_ok=True)
    with open(os.path.join(temp_dir, "fuentes_datos", "01_REQUISITOS_CLIENTE", "00_PON_AQUI_REQUISITOS_CLIENTE.txt"), "w", encoding="utf-8") as f:
        f.write("Copia aquí los documentos con los requisitos NUEVOS del cliente (Word, PDF, TXT o MD).\n")
    with open(os.path.join(temp_dir, "fuentes_datos", "02_ANALISIS_PRODUCTO", "00_PON_AQUI_ANALISIS_VIGENTES.txt"), "w", encoding="utf-8") as f:
        f.write("Copia aquí los análisis funcionales VIGENTES de tu producto para compararlos contra los requisitos del cliente.\n")
    with open(os.path.join(temp_dir, "informes", "00_AQUI_SALEN_LOS_INFORMES.txt"), "w", encoding="utf-8") as f:
        f.write("En esta carpeta guardará Kiro los informes ejecutivos y cuadros de mando HTML.\n")

    # 1. .vscode/settings.json (Kiro está basado en Code OSS)
    settings_content = """{
  "terminal.integrated.allowChaining": true,
  "telemetry.telemetryLevel": "off",
  "files.watcherExclude": {
    "**/.git/objects/**": true,
    "**/.git/subtree-cache/**": true,
    "**/node_modules/**": true,
    "**/.venv/**": true,
    "**/dist/**": true,
    "**/build/**": true
  }
}
"""
    with open(os.path.join(temp_dir, ".vscode", "settings.json"), "w", encoding="utf-8") as f:
        f.write(settings_content)

    # 2. AGENTS.md en raíz (soportado nativamente por Amazon Kiro)
    agents_md = """# REGLAS DE GOBERNANZA PARA CONSULTORÍA SENIOR (AMAZON KIRO & GITLAB)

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

## 4. REGLA «SOLO BORRADORES», KIRO REVIEWER Y LOS 4 FRENOS DE GIT
- Prepara siempre borradores locales en `informes/` antes de publicar en GitLab Pages o enviar a clientes.
- Antes de abrir un *Merge Request* o hacer push de una rama crítica, pasa **Kiro Reviewer** (`Kiro IDE 1.6.8+` / CLI) como primer filtro automático junto a los 4 Frenos de Git.

## 5. ACTUALIZACIÓN VIVA DEL CORE (CAPA 2 BAJO DEMANDA)
- Cuando el usuario diga *"Actualiza mi Core"* o *"Comprueba actualizaciones del Core"*, ejecuta `python3 actualizar_core_kiro.py` y resume qué ficheros de gobernanza se han actualizado (sin tocar `fuentes_datos/` ni `informes/`).

## 6. ESCRITURA SEGURA DE ARCHIVOS (WINDOWS / MAC Y NUBE)
- Al generar documentos o binarios (`.pdf`, `.docx`, `.xlsx`, imágenes), escríbelos primero en un archivo temporal o en memoria y muévelos al destino final solo cuando estén completos (nunca crees archivos vacíos con `>` antes de validar).
- En Windows, si el archivo destino está abierto y bloqueado por un visor, no reintentes sobrescribirlo ni dejes temporales: avisa al usuario para que cierre el visor o guarda una nueva versión (`_v2`).
- Verifica siempre que el archivo final tiene tamaño `> 0 bytes` y estructura válida antes de entregarlo.

## 7. OPTIMIZACIÓN INTERNA DEL MOTOR KIRO Y CONTEXT ENGINEERING
1. **Higiene, Poda Continua y Regla *Sandwich*:** Mantén `AGENTS.md` compacto (`< 150` líneas activas) con el 20% de reglas críticas en los extremos, audita `.kiro/steering/` dentro del límite de 32 archivos y consulta `INDICE_PROYECTO.yaml` bajo demanda antes de explorar carpetas.
2. **Mode Auto y *Think in Code*:** Usa **Mode Auto** (−30% créditos) y ejecuta 1 script breve agregado (Python/grep) para auditorías o conteos en vez de leer decenas de archivos secuencialmente.
3. **Ondas Paralelas y Estado Tipado JSON:** Agrupa tareas masivas en ondas paralelas en `.kiro/specs/*/tasks.md` (checkboxes `* [ ]`) y registra hitos verificados en `estado_tareas.json` (`"passes": true/false`).
4. **Comandos Simples por Prefijo:** Prefiere órdenes únicas simples en terminal (sin `&&`, `;`, `|`, `>`) para aprovechar `sandbox.json` y `permissions.yaml`.
5. **Relevo Proactivo (~65%) + Cross-Device Sync:** Cuando el chat alcance ~65% de contexto, extrae hechos exactos a `relevo.md` y abre un chat limpio antes de la truncación automática.
6. **Hooks Zero-Idle + Sensor Pre-Push:** Automatiza validaciones en `.kiro/hooks/*.json` (`PreToolUse`, `PostFileSave`, `PromptSubmit`) y pasa `python3 validar_entrega_kiro.py` antes de hacer push.
"""
    with open(os.path.join(temp_dir, "AGENTS.md"), "w", encoding="utf-8") as f:
        f.write(agents_md)

    indice_yaml = """# INDICE_PROYECTO.yaml — Puntero estructural ligero (< 1.000 tokens)
version: 2026-12-06
rutas:
  reglas: ["AGENTS.md", ".kiro/steering/"]
  specs: ".kiro/specs/"
  hooks: ".kiro/hooks/"
  entregables: "informes/"
  estado_json: "estado_tareas.json"
  validador: "validar_entrega_kiro.py"
"""
    with open(os.path.join(temp_dir, "INDICE_PROYECTO.yaml"), "w", encoding="utf-8") as f:
        f.write(indice_yaml)

    estado_json = """{
  "actualizado": "2026-12-06",
  "tareas": [
    {"id": "SPEC-GAP-01", "descripcion": "Matriz GAP funcional validada contra fuentes", "passes": false}
  ]
}
"""
    with open(os.path.join(temp_dir, "estado_tareas.json"), "w", encoding="utf-8") as f:
        f.write(estado_json)

    validador_py = """#!/usr/bin/env python3
\"\"\"Sensor determinista pre-push para entregables Kiro (HTML, JSON, PDF > 0 bytes).\"\"\"
import json, os, sys

def main():
    rutas = sys.argv[1:]
    if not rutas:
        print("Uso: python3 validar_entrega_kiro.py <archivo1> ...")
        return
    errores = []
    for r in rutas:
        if not os.path.exists(r) or os.path.getsize(r) == 0:
            errores.append(f"Falta o vacío: {r}")
            continue
        ext = os.path.splitext(r)[1].lower()
        if ext == ".json":
            try:
                json.load(open(r, encoding="utf-8"))
            except Exception as e:
                errores.append(f"JSON inválido {r}: {e}")
        elif ext in (".html", ".htm"):
            t = open(r, encoding="utf-8", errors="replace").read().lower()
            if "<html" not in t or "</html>" not in t:
                errores.append(f"HTML incompleto: {r}")
        elif ext == ".pdf":
            if not open(r, "rb").read(4).startswith(b"%PDF"):
                errores.append(f"PDF inválido: {r}")
    if errores:
        print("❌ ERRORES:", errores)
        sys.exit(1)
    print(f"✅ Validación Kiro OK ({len(rutas)} archivos).")

if __name__ == "__main__":
    main()
"""
    with open(os.path.join(temp_dir, "validar_entrega_kiro.py"), "w", encoding="utf-8") as f:
        f.write(validador_py)

    # 3. .kiro/steering/gobernanza.md (inclusion: always)
    steering_gov = """---
inclusion: always
---
# Directivas Permanentes de Consultoría (Kiro Steering)
- Tono formal, sobrio y ejecutivo (sin relleno ni preámbulos).
- Cero cifras inventadas: toda afirmación debe citar el documento fuente (`Quote-First`).
- Los cuadros de mando se entregan como archivo HTML único autónomo en `informes/`.
- **Escritura Segura (Windows / Mac y Nube):** al generar binarios (`.pdf`, `.docx`, `.xlsx`, imágenes), escríbelos primero en un temporal o en memoria y muévelos al destino solo al terminar (nunca crees archivos vacíos con `>` antes de validar); si en Windows está abierto/bloqueado por un visor, no reintentes sobrescribir ni dejes temporales (avisa para cerrar el visor o guarda `_v2`); verifica siempre tamaño `> 0 bytes` y estructura válida antes de entregar.
"""
    with open(os.path.join(temp_dir, ".kiro", "steering", "gobernanza.md"), "w", encoding="utf-8") as f:
        f.write(steering_gov)

    # 4. .kiro/steering/analista-gap.md (inclusion: manual)
    steering_gap = """---
inclusion: manual
---
# Analista de Gap Funcional Determinista
Compara nuevos requisitos del cliente frente a los análisis funcionales vigentes y actualiza `plantilla_matriz_gap_funcional.csv`:
1. Descompón en requisitos atómicos (`1 fila = 1 acción verificable`).
2. Candado Quote-First: sin cita literal exacta en `Evidencia_Literal` -> `GAP_NUEVO`.
3. Lista cerrada en `Estado_Cobertura`: `CUBIERTO`, `PARCIAL`, `GAP_NUEVO`, `AMBIGUO`.
4. Conserva la fórmula Excel `=SI(F{fila}="CUBIERTO";100%;SI(F{fila}="PARCIAL";50%;0%))` en `%_Cobertura` con separador `;`.
5. Respeta intactas las filas con `Validado_Humano = APROBADO`.
"""
    with open(os.path.join(temp_dir, ".kiro", "steering", "analista-gap.md"), "w", encoding="utf-8") as f:
        f.write(steering_gap)

    # 4b. .kiro/steering/roast-room.md (inclusion: auto -> /roast-room o activación semántica)
    steering_roast = """---
inclusion: auto
name: roast-room
description: Consejo crítico multi-experto (Bezos, Buffett, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman). Usar cuando el consultor pida "roast room", "consulta al consejo" o quiera validar una decisión estratégica, propuesta comercial o inversión.
---
# Roast Room: Consejo Crítico Multi-Experto (3 Rondas)
Actúa como Presidente del Consejo (Chair). No defiendas ningún bando ni inventes citas literales.
1. **Mesa (4 perfiles en modo rápido o 7 en completo):** Incluye siempre a **Warren Buffett** (riesgo financiero/capital), **Jeff Bezos** (estrategia/reversibilidad), **Paul Graham** (demanda real), **Alex Hormozi** (oferta/precio), **Gino Wickman** (operación), **Dan Martell** (tiempo/equipo) y **Gary Vaynerchuk** (atención/mercado).
2. **Ronda 1 (Posiciones):** Cada consejero puntúa las opciones (A, B, C, «no hacer nada») y señala riesgos críticos. Si hay unanimidad, fuerza al más escéptico a defender la postura contraria.
3. **Ronda 2 (Debate):** Cruce directo entre los puntos de desacuerdo (cruxes).
4. **Ronda 3 y Veredicto (<250 palabras):** Recomendación clara, puntuación por opción, 3 argumentos decisivos, la objeción más fuerte y 3 próximos pasos concretos.
"""
    with open(os.path.join(temp_dir, ".kiro", "steering", "roast-room.md"), "w", encoding="utf-8") as f:
        f.write(steering_roast)

    # 4c. .kiro/steering/verifica.md (auditoría factual con fuentes primarias)
    steering_verifica = """---
inclusion: auto
name: verifica
description: Audita afirmaciones factuales (fechas, precios, compatibilidades, límites, cuotas) en borradores o informes antes de publicarlos, entregando tabla de verificación y párrafos exactos para sustituir.
---
# Verifica: Auditoría Factual con Fuentes Primarias
1. Extrae afirmaciones comprobables separándolas de opiniones y ejemplos. Prioriza datos sensibles al tiempo.
2. Contrasta con fuentes primarias u oficiales (no uses un snippet de buscador como prueba definitiva si existe fuente original).
3. Clasifica cada punto: `Verificada | Necesita matiz | Incorrecta | No verificable`.
4. Entrega tabla resumen (Afirmación, Veredicto, Evidencia, Fuente URL+fecha, Riesgo, Corrección) + únicamente los párrafos a sustituir listos para copiar + dudas abiertas. Nunca inventes fuentes.
"""
    with open(os.path.join(temp_dir, ".kiro", "steering", "verifica.md"), "w", encoding="utf-8") as f:
        f.write(steering_verifica)

    # 4d. .kiro/steering/relevo.md (paquete autónomo de traspaso entre IAs o chats)
    steering_relevo = """---
inclusion: auto
name: relevo
description: Empaqueta un proyecto en un documento autónomo listo para pegar al cambiar de IA, abrir un chat limpio o pedir una comparación independiente sin sesgo.
---
# Relevo: Paquete Autónomo de Traspaso
1. Infiere el modo: `Continuar | Comparación independiente | Crítica | Contexto limpio`.
2. Genera un bloque único con: objetivo, entregable, estado actual (hechos vs. supuestos), decisiones aprobadas, restricciones, archivos a adjuntar, trabajo pendiente y siguiente acción exacta.
3. En modo `Comparación independiente`, omite la respuesta o conclusiones actuales para no sesgar a la otra IA. Nunca incluyas contraseñas ni claves.
"""
    with open(os.path.join(temp_dir, ".kiro", "steering", "relevo.md"), "w", encoding="utf-8") as f:
        f.write(steering_relevo)

    # 5. .kiro/specs/gap-funcional/ (Spec-Driven Development)
    with open(os.path.join(temp_dir, ".kiro", "specs", "gap-funcional", "requirements.md"), "w", encoding="utf-8") as f:
        f.write("# Requisitos: Análisis de Gap Funcional Determinista\n\n- Comparar nuevos requisitos en `fuentes_datos/` contra análisis funcionales vigentes.\n- Generar `plantilla_matriz_gap_funcional.csv` listo para abrir en Excel con `;`.\n")
    with open(os.path.join(temp_dir, ".kiro", "specs", "gap-funcional", "design.md"), "w", encoding="utf-8") as f:
        f.write("# Diseño: Flujo Scout -> Maker -> Checker\n\n1. Extracción literal de requisitos (Scout).\n2. Contraste documental Quote-First (Maker).\n3. Validación de fórmula Excel y filas APROBADO (Checker).\n")
    with open(os.path.join(temp_dir, ".kiro", "specs", "gap-funcional", "tasks.md"), "w", encoding="utf-8") as f:
        f.write("# Plan de Ejecución (Plan-and-Execute)\n\n* [ ] Inventariar requisitos nuevos en `fuentes_datos/`.\n* [ ] Extraer citas literales de los análisis funcionales.\n* [ ] Rellenar `plantilla_matriz_gap_funcional.csv` respetando filas `APROBADO`.\n* [ ] Verificar separador `;` y fórmulas de `%_Cobertura`.\n")

    # 6. .kiro/hooks/validar-entregables.json
    hook_json = """{
  "version": "v1",
  "hooks": [
    {
      "name": "Recordatorio de Gobernanza al Guardar Informes",
      "trigger": "PostFileSave",
      "enabled": true,
      "timeout": 30,
      "matcher": "^informes/.*\\\\.(md|html)$",
      "action": {
        "type": "agent",
        "prompt": "Verifica que este entregable en informes/ no contiene datos inventados, mantiene formato ejecutivo y está listo como borrador para revisión humana."
      }
    }
  ]
}
"""
    with open(os.path.join(temp_dir, ".kiro", "hooks", "validar-entregables.json"), "w", encoding="utf-8") as f:
        f.write(hook_json)

    # 7. .kiro/settings/mcp.json y sandbox.json
    mcp_json = """{
  "mcpServers": {}
}
"""
    with open(os.path.join(temp_dir, ".kiro", "settings", "mcp.json"), "w", encoding="utf-8") as f:
        f.write(mcp_json)

    sandbox_json = """{
  "enabled": true,
  "networkAccess": "DEFAULT_BLOCKED",
  "mcpSandboxing": true
}
"""
    with open(os.path.join(temp_dir, ".kiro", "settings", "sandbox.json"), "w", encoding="utf-8") as f:
        f.write(sandbox_json)

    # 8. Plantilla CSV
    csv_src = os.path.join(BASE_DIR, "plantilla_matriz_gap_funcional.csv")
    if os.path.exists(csv_src):
        shutil.copyfile(csv_src, os.path.join(temp_dir, "plantilla_matriz_gap_funcional.csv"))

    # 8b. Ejemplo real completo de comparativa de requisitos y Excel resultado (00. PRUEBA_GAP_CONSULTOR_PRIVADO)
    ejemplo_src = os.path.join(os.path.dirname(BASE_DIR), "00. PRUEBA_GAP_CONSULTOR_PRIVADO")
    if os.path.isdir(ejemplo_src):
        ejemplo_dst = os.path.join(temp_dir, "ejemplo_comparativa_requisitos")
        os.makedirs(ejemplo_dst, exist_ok=True)
        ficheros_ejemplo = [
            "RESULTADO_ANTIGRAVITY_GAP_ADMS.xlsx",
            "PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf",
            "PASO_3_PROTOTIPO_OMS_CALL_CENTER.html",
            "veredictos_gap.json",
            "generar_evidencias_adms.py",
            "generar_paso1_excel.py",
            "generar_paso2_pdf_docx.py",
            "validar_veredictos_gap.py",
        ]
        for fn in ficheros_ejemplo:
            src_f = os.path.join(ejemplo_src, fn)
            if os.path.exists(src_f):
                shutil.copyfile(src_f, os.path.join(ejemplo_dst, fn))
        with open(os.path.join(ejemplo_dst, "LEEME_EJEMPLO_GAP.txt"), "w", encoding="utf-8") as f:
            f.write(
                "EJEMPLO REAL DE COMPARATIVA DE REQUISITOS (GAP FUNCIONAL)\n"
                "========================================================\n\n"
                "- RESULTADO_ANTIGRAVITY_GAP_ADMS.xlsx : Hoja Excel final con los veredictos y citas de cobertura.\n"
                "- PASO_2_DISENO_FUNCIONAL_Y_TEST_CASES.pdf : Diseño funcional y casos de prueba derivados del GAP.\n"
                "- PASO_3_PROTOTIPO_OMS_CALL_CENTER.html : Prototipo interactivo HTML resultante.\n"
                "- veredictos_gap.json / *.py : Datos estructurados y scripts deterministas que generaron el resultado.\n"
            )

    # 9. .gitlab-ci.yml
    gitlab_ci_content = """# Publicación Automática de Dashboards e Informes en GitLab Pages
pages:
  stage: deploy
  script:
    - mkdir -p public
    - cp -r informes/* public/ 2>/dev/null || true
    - cp *.html public/ 2>/dev/null || true
  artifacts:
    paths:
      - public
  only:
    - main
"""
    with open(os.path.join(temp_dir, ".gitlab-ci.yml"), "w", encoding="utf-8") as f:
        f.write(gitlab_ci_content)

    # 10. desactivar_gobernanza.bat
    bat_content = """@echo off
echo ========================================================
echo === DESACTIVANDO GOBERNANZA KIRO (MARCHA ATRAS) ===
echo ========================================================
if exist .kiro (
    rename .kiro .kiro_desactivado
    echo [OK] Carpeta .kiro desactivada con exito.
)
if exist .vscode (
    rename .vscode .vscode_desactivado
    echo [OK] Carpeta .vscode desactivada con exito.
)
if exist AGENTS.md (
    rename AGENTS.md AGENTS_desactivado.md
    echo [OK] AGENTS.md desactivado con exito.
)
echo ========================================================
echo Tu proyecto ha vuelto 100%% al modo estandar de Amazon Kiro.
echo ========================================================
pause
"""
    with open(os.path.join(temp_dir, "desactivar_gobernanza.bat"), "w", encoding="utf-8") as f:
        f.write(bat_content)

    # 11. Sistema Core Vivo en 3 Capas (VERSION_CORE_KIRO.txt + actualizar_core_kiro.py + programadores diarios)
    version_core_txt = "1.9|06/12/2026|Context Engineering Kiro (Sandwich, Indice YAML, Think in Code, Relevo 65%, JSON, Sensor Pre-Push)\n"
    with open(os.path.join(temp_dir, "VERSION_CORE_KIRO.txt"), "w", encoding="utf-8") as f:
        f.write(version_core_txt)

    updater_py = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Actualizador del Core Vivo para Amazon Kiro (3 Capas: Automática, Chat y Manual).
Actualiza únicamente AGENTS.md, .kiro/steering/ y .kiro/hooks/ desde GitHub Pages,
sin tocar jamás fuentes_datos/, informes/ ni plantilla_matriz_gap_funcional.csv.
Uso: python3 actualizar_core_kiro.py [--forzar]
"""
import argparse
import os
import urllib.request

BASE_URL = "https://javiercursocorreo-gif.github.io/adaptacion-kiro/core_vivo"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ARCHIVOS_CORE = [
    "AGENTS.md",
    ".kiro/steering/gobernanza.md",
    ".kiro/steering/analista-gap.md",
    ".kiro/steering/roast-room.md",
    ".kiro/steering/verifica.md",
    ".kiro/steering/relevo.md",
    ".kiro/hooks/validar-entregables.json",
]


def descargar_texto(url):
    req = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8")


def leer_version_local():
    p = os.path.join(BASE_DIR, "VERSION_CORE_KIRO.txt")
    if not os.path.exists(p):
        return ""
    with open(p, "r", encoding="utf-8") as f:
        return f.read().strip()


def main():
    parser = argparse.ArgumentParser(description="Actualiza el Core Vivo de Kiro")
    parser.add_argument("--forzar", action="store_true", help="Fuerza la descarga aunque la versión coincida")
    args = parser.parse_args()

    try:
        remota = descargar_texto(f"{BASE_URL}/VERSION_CORE_KIRO.txt").strip()
    except Exception as exc:
        print(f"[AVISO] No se pudo consultar GitHub Pages: {exc}")
        return

    local = leer_version_local()
    if not args.forzar and remota == local:
        print(f"[OK] Tu Core Kiro ya está en la última versión ({remota.split('|')[0]}).")
        return

    print(f"[ACTUALIZANDO] Nueva versión disponible: {remota}")
    actualizados = 0
    for rel in ARCHIVOS_CORE:
        destino = os.path.join(BASE_DIR, rel)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        try:
            contenido = descargar_texto(f"{BASE_URL}/{rel}")
            with open(destino, "w", encoding="utf-8") as f:
                f.write(contenido)
            actualizados += 1
            print(f"  + Actualizado: {rel}")
        except Exception as exc:
            print(f"  ! Error descargando {rel}: {exc}")

    with open(os.path.join(BASE_DIR, "VERSION_CORE_KIRO.txt"), "w", encoding="utf-8") as f:
        f.write(remota + "\\n")

    print(f"[LISTO] {actualizados} ficheros del Core actualizados sin tocar tus datos.")


if __name__ == "__main__":
    main()
'''
    with open(os.path.join(temp_dir, "actualizar_core_kiro.py"), "w", encoding="utf-8") as f:
        f.write(updater_py)

    bat_auto = """@echo off
echo Programando actualizacion automatica diaria del Core Kiro (09:00 y al iniciar sesion)...
set "SCRIPT=%~dp0actualizar_core_kiro.py"
schtasks /Create /TN "KiroCoreVivo_Diario" /TR "python \\"%SCRIPT%\\"" /SC DAILY /ST 09:00 /F >nul 2>&1
schtasks /Create /TN "KiroCoreVivo_Inicio" /TR "python \\"%SCRIPT%\\"" /SC ONLOGON /F >nul 2>&1
python "%SCRIPT%"
echo [OK] Actualizacion automatica activada (0 tokens).
pause
"""
    with open(os.path.join(temp_dir, "activar_actualizacion_diaria.bat"), "w", encoding="utf-8") as f:
        f.write(bat_auto)

    cmd_mac = """#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
PLIST="$HOME/Library/LaunchAgents/com.kiro.corevivo.plist"
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.kiro.corevivo</string>
  <key>ProgramArguments</key><array><string>/usr/bin/python3</string><string>$DIR/actualizar_core_kiro.py</string></array>
  <key>RunAtLoad</key><true/>
  <key>StartCalendarInterval</key><dict><key>Hour</key><integer>9</integer><key>Minute</key><integer>0</integer></dict>
</dict>
</plist>
EOF
launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
/usr/bin/python3 "$DIR/actualizar_core_kiro.py"
echo "[OK] Actualizacion automatica diaria (09:00 y arranque) activada."
"""
    with open(os.path.join(temp_dir, "activar_actualizacion_diaria_mac.command"), "w", encoding="utf-8") as f:
        f.write(cmd_mac)

    # 12. Publicar espejo limpio en BASE_DIR/core_vivo/ para GitHub Pages
    core_vivo_dir = os.path.join(BASE_DIR, "core_vivo")
    if os.path.exists(core_vivo_dir):
        shutil.rmtree(core_vivo_dir)
    os.makedirs(os.path.join(core_vivo_dir, ".kiro", "steering"), exist_ok=True)
    os.makedirs(os.path.join(core_vivo_dir, ".kiro", "hooks"), exist_ok=True)
    for rel in [
        "VERSION_CORE_KIRO.txt",
        "actualizar_core_kiro.py",
        "AGENTS.md",
        ".kiro/steering/gobernanza.md",
        ".kiro/steering/analista-gap.md",
        ".kiro/steering/roast-room.md",
        ".kiro/steering/verifica.md",
        ".kiro/steering/relevo.md",
        ".kiro/hooks/validar-entregables.json",
    ]:
        shutil.copy2(os.path.join(temp_dir, rel), os.path.join(core_vivo_dir, rel))
    print(f"✅ Carpeta Core Vivo publicada para GitHub Pages: {core_vivo_dir}", flush=True)

    if os.path.exists(ZIP_FILE):
        os.remove(ZIP_FILE)

    with zipfile.ZipFile(ZIP_FILE, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                abs_path = os.path.join(root, file)
                rel_path = os.path.relpath(abs_path, temp_dir)
                zipf.write(abs_path, rel_path)

    shutil.rmtree(temp_dir)
    print(f"✅ Plantilla ZIP Kiro generada: {ZIP_FILE}", flush=True)

if __name__ == "__main__":
    print("="*70)
    print("🚀 GENERANDO GUÍA MAESTRA PARA CONSULTORÍA SENIOR: AMAZON KIRO & GITLAB")
    print("="*70)
    generar_html()
    compilar_pdf_reportlab()
    compilar_docx()
    empaquetar_plantilla_zip()
    print("="*70)
    print("✅ PROCESO COMPLETADO AL 100% EN: " + BASE_DIR)
    print("="*70)
