#!/usr/bin/env python3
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
    "00_FECHA_ULTIMA_ACTUALIZACION.txt",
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
        f.write(remota + "\n")

    print(f"[LISTO] {actualizados} ficheros del Core actualizados sin tocar tus datos.")


if __name__ == "__main__":
    main()
