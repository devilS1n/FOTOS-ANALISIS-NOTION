import requests
import json
import time
import os
from dotenv import load_dotenv

# Cargar credenciales
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))
TOKEN = os.getenv('NOTION_TOKEN')
DB_ID = os.getenv('NOTION_DB_ID')

HEADERS = {
    'Authorization': f'Bearer {TOKEN}',
    'Notion-Version': '2022-06-28',
    'Content-Type': 'application/json'
}

# Cargar URLs
img_urls_path = os.path.join(os.path.dirname(__file__), 'image_urls.json')
crop_urls_path = os.path.join(os.path.dirname(__file__), 'crop_urls.json')

with open(img_urls_path, 'r') as f:
    IMG_URLS = json.load(f)

CROP_URLS = {}
if os.path.exists(crop_urls_path):
    with open(crop_urls_path, 'r') as f:
        CROP_URLS = json.load(f)

# ============ HELPER FUNCTIONS ============

def img(photo_num):
    """Imagen completa de una foto"""
    key = str(photo_num)
    if key in IMG_URLS:
        return {"object": "block", "type": "image", "image": {"type": "external", "external": {"url": IMG_URLS[key]}}}
    return paragraph(f"[Insertar imagen: foto {photo_num}.jpg]", bold=True)

def crop(filename):
    """Imagen recortada"""
    if filename in CROP_URLS:
        return {"object": "block", "type": "image", "image": {"type": "external", "external": {"url": CROP_URLS[filename]}}}
    return paragraph(f"[Insertar recorte: {filename}]", bold=True)

def h1(text):
    return {"object": "block", "type": "heading_1", "heading_1": {"rich_text": [{"type": "text", "text": {"content": text}}]}}

def h2(text):
    return {"object": "block", "type": "heading_2", "heading_2": {"rich_text": [{"type": "text", "text": {"content": text}}]}}

def h3(text):
    return {"object": "block", "type": "heading_3", "heading_3": {"rich_text": [{"type": "text", "text": {"content": text}}]}}

def paragraph(text, bold=False):
    rt = {"type": "text", "text": {"content": text}}
    if bold:
        rt["annotations"] = {"bold": True}
    return {"object": "block", "type": "paragraph", "paragraph": {"rich_text": [rt]}}

def rich_p(segments):
    """segments: list of (text, bold, italic) tuples"""
    rich_text = []
    for seg in segments:
        t, b, i = seg[0], seg[1] if len(seg) > 1 else False, seg[2] if len(seg) > 2 else False
        rt = {"type": "text", "text": {"content": t}, "annotations": {"bold": b, "italic": i}}
        rich_text.append(rt)
    return {"object": "block", "type": "paragraph", "paragraph": {"rich_text": rich_text}}

def bullet(text):
    return {"object": "block", "type": "bulleted_list_item", "bulleted_list_item": {"rich_text": [{"type": "text", "text": {"content": text}}]}}

def eq(expression):
    """Bloque de ecuacion KaTeX"""
    return {"object": "block", "type": "equation", "equation": {"expression": expression}}

def divider():
    return {"object": "block", "type": "divider", "divider": {}}

def callout(text, emoji="📌"):
    return {"object": "block", "type": "callout", "callout": {
        "rich_text": [{"type": "text", "text": {"content": text}}],
        "icon": {"type": "emoji", "emoji": emoji}
    }}

def table_row(cells):
    """cells: list of strings"""
    return {"type": "table_row", "table_row": {
        "cells": [[{"type": "text", "text": {"content": c}}] for c in cells]
    }}

def table(headers, rows, col_width=None):
    """Creates a table block"""
    n_cols = len(headers)
    children = [table_row(headers)] + [table_row(r) for r in rows]
    return {"object": "block", "type": "table", "table": {
        "table_width": n_cols,
        "has_column_header": True,
        "has_row_header": False,
        "children": children
    }}

# ============ CONTENT BLOCKS ============

blocks = []

# =====================================================
# FOTO 1: METODOS MATRICIALES
# =====================================================
blocks.append(h1("Metodos Matriciales"))

blocks.append(h2("Grados de Libertad"))
blocks.append(paragraph("Numeros de movimientos independientes en cada grado, nulo o desplazamientos."))
blocks.append(crop("1a_nodo_vectores.jpg"))
blocks.append(rich_p([("Nudos y Elemento: ", True), ("Se numeran cada uno.", False)]))

blocks.append(h2("Sistema de Coordenadas Globales y Locales"))
blocks.append(rich_p([("Global: ", True), ("asume toda la armadura.", False)]))
blocks.append(rich_p([("Local: ", True), ("rotadas de acuerdo a la configuracion de cada elemento.", False)]))
blocks.append(paragraph("Considerando su interpretacion:"))
blocks.append(bullet("Coordenadas de los nodos de la armadura"))

blocks.append(h3("Numero de nodo y Coordenada"))
blocks.append(table(
    ["Numero de nodo", "Coordenada"],
    [["1", "(x1, y1)"], ["2", "(x2, y2)"], ["3", "(x3, y3)"]]
))

blocks.append(crop("1b_armadura_triangular.jpg"))
blocks.append(rich_p([("Armaduras: ", True), ("solo fuerzas axiales.", False)]))

blocks.append(h2("Conectividad de Elementos"))
blocks.append(table(
    ["N. de elemento", "Nodo inicial", "Nodo final", "Area m²", "Modulo de elasticidad"],
    [["1", "i", "j", "A", "E"], ["2", "j", "k", "A", "E"], ["3", "i", "k", "A", "E"]]
))

blocks.append(h2("Indeterminacion Estatica"))
blocks.append(paragraph("Grados de indeterminacion = numero de redundantes."))
blocks.append(bullet("Externa: mas apoyos"))
blocks.append(bullet("Interna: elementos redundantes"))
blocks.append(bullet("Mixto: combina ambos"))

blocks.append(h2("Indeterminacion Cinematica"))
blocks.append(paragraph("Relaciona a la estatica."))
blocks.append(paragraph("Desplazamientos nodales constituyen la incognita para el analisis."))
blocks.append(paragraph("El numero de grados de libertad no restringidos o activos determina el grado de indeterminacion cinematica."))

blocks.append(divider())

# =====================================================
# FOTO 2: INTRODUCCION AL MEF
# =====================================================
blocks.append(h1("Introduccion al Metodo de Elementos Finitos"))
blocks.append(callout("Quishpe Pancho"))

blocks.append(h2("Grados de Libertad Cinematicos"))
blocks.append(paragraph("Por cada nodo:"))
blocks.append(crop("2b_gdl_nodo.jpg"))

blocks.append(paragraph("2 grados de libertad: 1 estatico, 1 cinematico."))

blocks.append(h3("Ejemplo 1: Viga empotrada-libre"))
blocks.append(crop("2c_viga_empotrada_apoyo.jpg"))
blocks.append(bullet("3 GDL (grados de libertad)"))
blocks.append(bullet("3 GIC (grados de indeterminacion cinematica)"))
blocks.append(bullet("1 GIE (grado de indeterminacion estatica)"))

blocks.append(h3("Ejemplo 2: Armadura triangular con apoyos"))
blocks.append(crop("2d_armadura_apoyos.jpg"))
blocks.append(bullet("3 GDL"))
blocks.append(bullet("3 GIC"))
blocks.append(bullet("0 GIE"))

blocks.append(divider())

# =====================================================
# FOTO 3: PRINCIPIO DE SUPERPOSICION
# =====================================================
blocks.append(h1("Principio de Superposicion"))
blocks.append(crop("3a_superposicion_vigas.jpg"))
blocks.append(paragraph("Material trabaja en rango lineal."))

blocks.append(h2("Relacion entre Fuerza y Desplazamiento"))
blocks.append(crop("3b_resorte.jpg"))
blocks.append(eq("D = F \\cdot A"))
blocks.append(bullet("F = Flexibilidad (1/Fuerza)"))
blocks.append(bullet("D = Desplazamiento"))

blocks.append(eq("A = S \\cdot D"))
blocks.append(bullet("S = Rigidez del resorte (F/L = kg/m)"))
blocks.append(bullet("A = Accion"))

blocks.append(rich_p([("Rigidez: ", True), ("la accion necesaria para producir un desplazamiento unitario.", False)]))
blocks.append(rich_p([("Flexibilidad: ", True), ("el desplazamiento producido por un valor unitario de carga.", False)]))

blocks.append(h2("Trabajo Virtual"))
blocks.append(eq("d = \\int \\frac{N_n}{AE} dx + \\int \\frac{M_n}{EI} dx + \\int \\frac{V_n}{GA} dx + \\int \\frac{T_n}{GJ} dx"))
blocks.append(paragraph("Donde:"))
blocks.append(bullet("Nn = fuerzas axiales"))
blocks.append(bullet("Mn = momentos flectores"))
blocks.append(bullet("Vn = fuerzas cortantes"))
blocks.append(bullet("Tn = momentos torsionales"))
blocks.append(bullet("A = area"))
blocks.append(bullet("I = inercia a flexion"))
blocks.append(bullet("J = constante de torsion"))

blocks.append(divider())

# =====================================================
# FOTO 4: EJERCICIO - ARMADURAS
# =====================================================
blocks.append(h1("Ejercicio: Armaduras"))
blocks.append(crop("4a_armadura_completa.jpg"))

blocks.append(h2("Calculo de Reacciones"))
blocks.append(eq("\\sum F_x = 0 \\quad \\Rightarrow \\quad A_x = 0"))
blocks.append(eq("\\sum F_y = 0 \\quad \\Rightarrow \\quad A_y + B_y = 200 \\text{ kN}"))
blocks.append(eq("\\sum M_A = 0 \\quad \\circlearrowleft^+ \\quad B_y(1{,}20) - 200 \\text{ kN}(2{,}70) = 0"))
blocks.append(eq("A_y = -250 \\text{ kN}"))
blocks.append(eq("B_y = 450 \\text{ kN}"))

blocks.append(h3("Nodo A"))
blocks.append(crop("4b_nodo_A.jpg"))
blocks.append(eq("AC_y = 250"))
blocks.append(eq("AC \\cdot \\sin(50{,}71°) = 250"))
blocks.append(eq("AC = 319{,}50 \\text{ kN}"))
blocks.append(eq("AB = -187{,}50 \\text{ kN}"))

blocks.append(h3("Nodo B"))
blocks.append(crop("4c_nodo_B.jpg"))
blocks.append(eq("BC = -487{,}50 \\text{ kN}"))

blocks.append(h3("Diagrama de Fuerzas Normales (N)"))
blocks.append(crop("4d_diagrama_N.jpg"))

blocks.append(table(
    ["Miembro", "N", "Tipo"],
    [["AC", "319,50 kN", "Traccion"],
     ["AB", "-187,50 kN", "Compresion"],
     ["BC", "-487,50 kN", "Compresion"]]
))

blocks.append(divider())

# =====================================================
# FOTO 5: DEFLEXION VERTICAL EN C
# =====================================================
blocks.append(h1("Ejercicio: Deflexion Vertical en C"))
blocks.append(callout("EI = cte, E = 2000 GPa, I = 300 x 10⁶ mm⁴"))

blocks.append(crop("5a_armadura_deflexion.jpg"))

blocks.append(h2("Calculo de Reacciones (Estructura Real)"))
blocks.append(eq("R_{By}(1{,}20) - 1(2{,}70) = 0"))
blocks.append(eq("R_{By} = 2{,}25 \\text{ kN}"))
blocks.append(eq("\\sum F_y = 0 \\quad -A_y + 2{,}25 - 1 = 0"))
blocks.append(eq("A_y = +1{,}25 \\text{ kN}"))

blocks.append(h3("Nodo A (Estructura Virtual)"))
blocks.append(crop("5b_nodo_A.jpg"))
blocks.append(eq("\\sum F_y = 0 \\quad AC \\left(\\frac{3{,}60}{4{,}50}\\right) - 1{,}25 = 0"))
blocks.append(eq("AC = 1{,}5625 \\text{ kN}"))
blocks.append(eq("\\sum F_x = 0 \\quad AC \\left(\\frac{2{,}70}{4{,}50}\\right) + AB = 0"))
blocks.append(eq("AB = -0{,}9375 \\text{ kN}"))

blocks.append(h3("Nodo B (Estructura Virtual)"))
blocks.append(crop("5c_nodo_B.jpg"))
blocks.append(eq("\\sum F_y = 0 \\quad BC \\left(\\frac{3{,}60}{3{,}40}\\right) + 2{,}25 = 0"))
blocks.append(eq("BC = -2{,}4375 \\text{ kN}"))

blocks.append(h2("Tabla de Trabajo Virtual"))
blocks.append(table(
    ["M", "N", "n", "L", "N·n·L"],
    [["AB", "-187,50", "-0,9375", "1,2", "210,9375"],
     ["BC", "-487,50", "-2,4375", "3,40", "4634,2968"],
     ["AC", "319,50", "1,5625", "4,50", "2197,2630"]]
))

blocks.append(h3("Resultado"))
blocks.append(eq("\\Delta = \\sum \\frac{N \\cdot n \\cdot L}{AE}"))
blocks.append(eq("\\Delta = \\frac{2197{,}2630}{AE}"))

blocks.append(divider())

# ============ CREATE THE PAGE ============
print(f"Total blocks: {len(blocks)}")

page_data = {
    "parent": {"database_id": DB_ID},
    "properties": {
        "Nombre": {
            "title": [{"text": {"content": "Analisis Estructural II - Apuntes V2"}}]
        }
    },
    "children": blocks[:100]
}

r = requests.post('https://api.notion.com/v1/pages', headers=HEADERS, json=page_data)
print(f"Page creation: {r.status_code}")

if r.status_code == 200:
    page_id = r.json()['id']
    print(f"Page ID: {page_id}")

    # Save page ID to .env
    env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
    with open(env_path, 'r') as f:
        env_content = f.read()
    if 'NOTION_PAGE_V2_ID' not in env_content:
        with open(env_path, 'a') as f:
            f.write(f"NOTION_PAGE_V2_ID={page_id}\n")

    remaining = blocks[100:]
    batch_num = 1
    while remaining:
        batch = remaining[:100]
        remaining = remaining[100:]
        time.sleep(1)
        r2 = requests.patch(
            f'https://api.notion.com/v1/blocks/{page_id}/children',
            headers=HEADERS, json={"children": batch}
        )
        print(f"Batch {batch_num}: {r2.status_code} ({len(batch)} blocks)")
        if r2.status_code != 200:
            print(r2.text[:500])
        batch_num += 1

    print(f"\nPagina V2 creada exitosamente!")
    print(f"URL: https://www.notion.so/{page_id.replace('-', '')}")
else:
    print(r.text[:1000])
