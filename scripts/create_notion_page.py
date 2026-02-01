import requests
import json
import time
import os
from dotenv import load_dotenv

# Cargar credenciales desde .env
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))
TOKEN = os.getenv('NOTION_TOKEN')
DB_ID = os.getenv('NOTION_DB_ID')

HEADERS = {
    'Authorization': f'Bearer {TOKEN}',
    'Notion-Version': '2022-06-28',
    'Content-Type': 'application/json'
}

# Load image URLs
image_urls_path = os.path.join(os.path.dirname(__file__), 'image_urls.json')
with open(image_urls_path, 'r') as f:
    IMAGE_URLS = json.load(f)

def img_block(photo_num):
    key = str(photo_num)
    if key in IMAGE_URLS:
        return {
            "object": "block",
            "type": "image",
            "image": {
                "type": "external",
                "external": {"url": IMAGE_URLS[key]}
            }
        }
    else:
        return paragraph(f"[Insertar imagen: foto {photo_num}.jpg manualmente]", bold=True, color="red")

def heading1(text):
    return {
        "object": "block",
        "type": "heading_1",
        "heading_1": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }

def heading2(text):
    return {
        "object": "block",
        "type": "heading_2",
        "heading_2": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }

def heading3(text):
    return {
        "object": "block",
        "type": "heading_3",
        "heading_3": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }

def paragraph(text, bold=False, color="default"):
    annotations = {"bold": bold, "color": color} if bold or color != "default" else {}
    rt = {"type": "text", "text": {"content": text}}
    if annotations:
        rt["annotations"] = annotations
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {
            "rich_text": [rt],
            "color": "default"
        }
    }

def rich_paragraph(segments):
    """segments is a list of (text, bold, italic, color) tuples"""
    rich_text = []
    for seg in segments:
        text = seg[0]
        bold = seg[1] if len(seg) > 1 else False
        italic = seg[2] if len(seg) > 2 else False
        color = seg[3] if len(seg) > 3 else "default"
        rt = {
            "type": "text",
            "text": {"content": text},
            "annotations": {"bold": bold, "italic": italic, "color": color}
        }
        rich_text.append(rt)
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": rich_text}
    }

def bullet(text):
    return {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {
            "rich_text": [{"type": "text", "text": {"content": text}}]
        }
    }

def equation_block(expr):
    return {
        "object": "block",
        "type": "equation",
        "equation": {"expression": expr}
    }

def divider():
    return {"object": "block", "type": "divider", "divider": {}}

def callout(text, emoji="📝"):
    return {
        "object": "block",
        "type": "callout",
        "callout": {
            "rich_text": [{"type": "text", "text": {"content": text}}],
            "icon": {"type": "emoji", "emoji": emoji}
        }
    }

def caption_text(photo_num):
    return paragraph(f"Foto {photo_num}")

# Build all content blocks
blocks = []

# ===== FOTO 1: Metodos Matriciales =====
blocks.append(heading1("Metodos Matriciales"))
blocks.append(img_block(1))
blocks.append(heading2("Grados de Libertad"))
blocks.append(paragraph("Numeros de movimientos independientes en cada grado, nulo o desplazamientos."))
blocks.append(rich_paragraph([("Nudos y Elemento: ", True), ("Se numeran cada uno.", False)]))
blocks.append(heading2("Sistema de Coordenadas Globales y Locales"))
blocks.append(bullet("Global: asume toda la armadura."))
blocks.append(bullet("Local: rotadas de acuerdo a la configuracion de cada elemento."))
blocks.append(paragraph("Considerando su interpretacion: Coordenadas de los nodos de la armadura."))
blocks.append(paragraph("Armaduras: solo fuerzas axiales."))
blocks.append(heading2("Conectividad de Elementos"))
blocks.append(paragraph("Numero de elemento | Nodo inicial | Nodo final | Area m2 | Modulo de elasticidad"))
blocks.append(heading2("Indeterminacion Estatica y Cinematica"))
blocks.append(rich_paragraph([("Estatica: ", True), ("Grados de indeterminacion = numero de redundantes.", False)]))
blocks.append(bullet("Externa: mas apoyos"))
blocks.append(bullet("Interna: elementos redundantes"))
blocks.append(bullet("Mixto: combina ambos"))
blocks.append(rich_paragraph([("Cinematica: ", True), ("Relaciona a la estatica. Desplazamientos nodales constituyen la incognita para el analisis.", False)]))
blocks.append(paragraph("El numero de grados de libertad no restringidos o activos determina el grado de indeterminacion cinematica."))
blocks.append(divider())

# ===== FOTO 2: Introduccion MEF =====
blocks.append(heading1("Introduccion al Metodo de Elementos Finitos"))
blocks.append(img_block(2))
blocks.append(heading2("Grados de Libertad Cinematicos"))
blocks.append(paragraph("Por cada nodo. 2 grados de libertad: 1 estatico, 1 cinematico."))
blocks.append(rich_paragraph([("Ejemplo viga empotrada-libre: ", True), ("3 GDL, 3 GIC, 1 GIE", False)]))
blocks.append(rich_paragraph([("Ejemplo armadura triangular con apoyo: ", True), ("3 GDL, 3 GIC, 0 GIE", False)]))
blocks.append(divider())

# ===== FOTO 3: Principio de Superposicion =====
blocks.append(heading1("Principio de Superposicion"))
blocks.append(img_block(3))
blocks.append(paragraph("Material trabaja en rango lineal."))
blocks.append(heading2("Relacion entre Fuerza y Desplazamiento"))
blocks.append(paragraph("D = F . A"))
blocks.append(bullet("F = Flexibilidad (1/Fuerza)"))
blocks.append(bullet("D = Desplazamiento"))
blocks.append(paragraph("A = S . D"))
blocks.append(bullet("S = Rigidez del resorte (F/L)"))
blocks.append(bullet("A = Accion"))
blocks.append(rich_paragraph([("Rigidez: ", True), ("la accion necesaria para producir un desplazamiento unitario.", False)]))
blocks.append(rich_paragraph([("Flexibilidad: ", True), ("el desplazamiento producido por un valor unitario de carga.", False)]))
blocks.append(heading2("Trabajo Virtual"))
blocks.append(paragraph("d = integral(Nn/AE)dx + integral(Mn/EI)dx + integral(Vn/GA)dx + integral(Tn/GJ)dx"))
blocks.append(bullet("Nn = fuerzas axiales, Mn = momentos flectores"))
blocks.append(bullet("Vn = fuerzas cortantes, Tn = momentos torsionales"))
blocks.append(bullet("A = area, I = inercia a flexion, J = constante de torsion"))
blocks.append(divider())

# ===== FOTO 4: Ejercicios =====
blocks.append(heading1("Ejercicios - Armaduras"))
blocks.append(img_block(4))
blocks.append(heading2("Calculo de Reacciones"))
blocks.append(paragraph("Sum Fx = 0 -> Ax = 0"))
blocks.append(paragraph("Sum Fy = 0 -> Ay + By = 200 kN"))
blocks.append(paragraph("Sum MA = 0 -> By(1.20) - 200kN(2.70) = 0"))
blocks.append(paragraph("Ay = -250 kN, By = 450 kN"))
blocks.append(heading3("Nodo A"))
blocks.append(paragraph("ACy = 250, AC.Sen(50.71), AC = 319.50 kN"))
blocks.append(paragraph("AB = -187.50 kN"))
blocks.append(heading3("Nodo B"))
blocks.append(paragraph("BC = -487.50 kN"))
blocks.append(divider())

# ===== FOTO 5: Deflexion vertical =====
blocks.append(heading2("Encontrar la deflexion vertical en C"))
blocks.append(paragraph("EI = cte, E = 2000 GPa y I = 300x10^6 mm4"))
blocks.append(img_block(5))
blocks.append(paragraph("RBy(1.20) - 1(2.70) -> RBy = 2.25 kN"))
blocks.append(paragraph("Sum Fy = 0 -> -Ay + 2.25 - 1 = 0 -> Ay = 1.25 kN"))
blocks.append(heading3("Nodo A"))
blocks.append(paragraph("AC(3.60/4.50) - 1.25 = 0 -> AC = 1.5625 kN"))
blocks.append(paragraph("AB = -0.9375 kN"))
blocks.append(heading3("Nodo B"))
blocks.append(paragraph("BC(3.60/3.40) + 2.25 = 0 -> BC = -2.4375 kN"))
blocks.append(paragraph("delta = Sum(N.n.L / AE)"))
blocks.append(paragraph("delta = 2197.2630 / AE"))
blocks.append(divider())

# ===== FOTOS 6-7: Viga con cargas =====
blocks.append(heading1("Ejemplo: Viga con cargas distribuidas y puntuales"))
blocks.append(img_block(6))
blocks.append(paragraph("Sum MA = 0: -60(12) + B(9) - (180)(4.5) = 0 -> By = 215 kN"))
blocks.append(paragraph("Sum Fy = 0: RA - 30(9) - 60 + 215 = 0 -> RA = 115 kN"))
blocks.append(heading3("Seccion 1-1"))
blocks.append(paragraph("M1 = 115x - 30x^2/2 = 115x - 15x^2"))
blocks.append(heading3("Seccion 2-2"))
blocks.append(paragraph("M2 = 115 - 30(9)(x-4.50) + 215(x-9)"))
blocks.append(paragraph("M2 = 60x - 720"))
blocks.append(img_block(7))
blocks.append(paragraph("Integracion del trabajo virtual:"))
blocks.append(paragraph("Ac = -573.75 / EI"))
blocks.append(divider())

# ===== FOTO 8: Matriz de Flexibilidad y Rigidez =====
blocks.append(heading1("Matriz de Flexibilidad y Rigidez"))
blocks.append(img_block(8))
blocks.append(divider())

# ===== FOTOS 9-10: Desarrollo Flexibilidad/Rigidez =====
blocks.append(heading2("Desarrollo de Coeficientes de Flexibilidad"))
blocks.append(img_block(9))
blocks.append(paragraph("GDL = 2"))
blocks.append(paragraph("D1 = D11 + D12, D2 = D21 + D22"))
blocks.append(paragraph("D11 = F11.A1, D12 = F12.A2"))
blocks.append(paragraph("A = S . D"))
blocks.append(paragraph("[D1; D2] = [F11 F12; F21 F22] x [A1; A2]"))
blocks.append(paragraph("[A1; A2] = [S11 S12; S21 S22] x [D1; D2]"))
blocks.append(img_block(10))
blocks.append(paragraph("D21 = -A1.L^2 / (2EI) -> Flexibilidad"))
blocks.append(paragraph("F21 = -L^2 / (2EI)"))
blocks.append(paragraph("F^(-1) = S -> rigideces"))
blocks.append(divider())

# ===== FOTOS 11-12: Ejemplo carga distribuida =====
blocks.append(heading1("Ejemplo: Viga con Carga Distribuida"))
blocks.append(img_block(11))
blocks.append(paragraph("G, D, E = 1"))
blocks.append(paragraph("Dw = Desplazamiento debido a la carga distribuida"))
blocks.append(paragraph("D = Dw + D1 (carga unitaria)"))
blocks.append(img_block(12))
blocks.append(paragraph("Dw = (1/EI) . (5wL^4/384)"))
blocks.append(heading3("Momento por carga unitaria"))
blocks.append(paragraph("M1 = -A1/2 . x"))
blocks.append(paragraph("M2 = -A1/2 . x + A1(x - L/2) = A1.x/2 - A1.L/2"))
blocks.append(divider())

# ===== FOTOS 13-14: Deflexion =====
blocks.append(heading2("Deflexion en B y en C"))
blocks.append(img_block(13))
blocks.append(paragraph("DqL1 + D11 + D12 = Dq1 -> Deflexion B"))
blocks.append(paragraph("DqL2 + D21 + D22 = Dq2 -> Deflexion en C"))
blocks.append(paragraph("DqL1 + D11 + D12 = 0"))
blocks.append(paragraph("DqL2 + D21 + D22 = 0"))
blocks.append(img_block(14))
blocks.append(paragraph("D11 = A1.F11"))
blocks.append(paragraph("[DqL1; DqL2] + [F11 F12; F21 F22] x [A1; A2] = [Dq1; Dq2]"))
blocks.append(paragraph("DqL1 = 13PL^3/(24EI), DqL2 = 9+PL^3/(48EI)"))
blocks.append(divider())

# ===== FOTOS 15-16: Calculo D11, D21 =====
blocks.append(heading2("Calculo de Coeficientes D11 y D21"))
blocks.append(img_block(15))
blocks.append(paragraph("FAy = -A1, MA = A1.L"))
blocks.append(heading3("Seccion 1-1"))
blocks.append(paragraph("M1 = -A1.x + A1.L"))
blocks.append(heading3("Seccion 2-2"))
blocks.append(paragraph("M = 0"))
blocks.append(paragraph("D11 = (1/EI) . (A1.L^3/3)"))
blocks.append(img_block(16))
blocks.append(paragraph("D21 = (1/EI) . (5.A1.L^3/6)"))
blocks.append(divider())

# ===== FOTO 17: D12 =====
blocks.append(heading2("Calculo de D12 y D22"))
blocks.append(img_block(17))
blocks.append(paragraph("D12 = (5/2) . A2.L^3 / EI"))
blocks.append(paragraph("D22 = (1/EI) . (8/3 . A2.L^3)"))
blocks.append(divider())

# ===== FOTO 18: Resolucion sistema =====
blocks.append(heading2("Resolucion del Sistema de Ecuaciones"))
blocks.append(img_block(18))
blocks.append(paragraph("(13/24)PL^3 + A1.L^3/3 + (5/6)A2.L^3 = 0"))
blocks.append(paragraph("(9+/48)PL^3 + (5/6)A1.L^3 + (8/3)A2.L^3 = 0"))
blocks.append(paragraph("A1 = 69P/56"))
blocks.append(divider())

# ===== FOTO 19: Metodo de Flexibilidad =====
blocks.append(heading1("Metodo de Flexibilidad"))
blocks.append(img_block(19))
blocks.append(paragraph("Se implementa una rotula plastica para independizar los momentos de la viga."))
blocks.append(paragraph("Para que sea compatible como una carga ficticia."))
blocks.append(paragraph("theta_B izq + theta_B derecho = 0"))
blocks.append(paragraph("Dividiendo la viga: Dos vigas simplemente apoyadas."))
blocks.append(paragraph("theta_B + theta_B = 0"))
blocks.append(divider())

# ===== FOTOS 20-21: Flexibilidad coeficientes =====
blocks.append(heading2("Coeficientes de Flexibilidad"))
blocks.append(img_block(20))
blocks.append(img_block(21))
blocks.append(paragraph("F11 = 1/EI . integral((1/L . x)^2) dx"))
blocks.append(paragraph("F12 = L/(6EI)"))
blocks.append(paragraph("F21 = L/(6EI)"))
blocks.append(paragraph("F22 = L/(3EI)"))
blocks.append(paragraph("F = [L/(3EI), L/(6EI); L/(6EI), L/(3EI)]"))
blocks.append(divider())

# ===== FOTOS 22-24: Ejemplo viga continua =====
blocks.append(heading1("Ejemplo: Viga Continua"))
blocks.append(img_block(22))
blocks.append(paragraph("Tramo A-B-C con carga distribuida w y cargas puntuales P"))
blocks.append(paragraph("theta_izq = WoL^3/(24EI), DqL1 = WoL^3/(24EI) + PL^2/(16EI)"))
blocks.append(paragraph("theta_izq dcha = PL^2/(16EI)"))
blocks.append(paragraph("DqL2 = PL^2/(16EI) + PL^2/(16EI) = PL^2/(8EI)"))
blocks.append(img_block(23))
blocks.append(heading3("Unitario"))
blocks.append(paragraph("F11 izq = L/(3EI), F11 derecho = L/(3EI)"))
blocks.append(paragraph("F11 = 2L/(3EI)"))
blocks.append(paragraph("F21 = L/(6EI)"))
blocks.append(img_block(24))
blocks.append(paragraph("Superposicion de resultados"))
blocks.append(paragraph("[Q1; Q2] = [F]^(-1) x [DqL]"))
blocks.append(paragraph("F^(-1) = [8EI/(5L), -2EI/(5L); -2EI/(5L), 8EI/(5L)]"))
blocks.append(divider())

# ===== FOTO 25: Ejemplo numerico viga =====
blocks.append(heading1("Ejemplo Numerico: Viga con Cargas"))
blocks.append(img_block(25))
blocks.append(paragraph("8.75 kN/m, 1 kN/m, 12.50 kN.m"))
blocks.append(paragraph("F = [4/EI, 2/EI; 2/EI, 12/EI]"))
blocks.append(divider())

# ===== FOTO 26: Solucion =====
blocks.append(img_block(26))
blocks.append(paragraph("DqL1 = 54/EI, DqL2 = 256/EI"))
blocks.append(paragraph("Q = -F^(-1) x DqL"))
blocks.append(paragraph("Q1 = -3.09, Q2 = 20.818"))
blocks.append(paragraph("Resolver la viga: By = 8.15, Ay = 3.85"))
blocks.append(paragraph("Reacciones: 3.02 (arriba), 9.83 (arriba), 8.15 (arriba)"))
blocks.append(divider())

# ===== FOTO 27: Rigidez =====
blocks.append(heading1("Rigidez"))
blocks.append(img_block(27))
blocks.append(paragraph("Reducir los coeficientes de rigidez."))
blocks.append(paragraph("El valor de las acciones A1, A2, A3 y A4 para que produzcan desplazamientos o giros. Liberan la viga."))
blocks.append(paragraph("[Dq] = [Delta_y; 0]"))
blocks.append(paragraph("F11 = (1/EI) . integral(x^2 dx) = L^3/(3EI)"))
blocks.append(paragraph("F22 = L/EI"))
blocks.append(paragraph("F12 = F21 = L^2/(2EI)"))
blocks.append(divider())

# ===== FOTO 28: Resultados rigidez =====
blocks.append(img_block(28))
blocks.append(paragraph("A1 = 12.Ay.EI/L^3"))
blocks.append(paragraph("A2 = 6.Ay.EI/L^2"))
blocks.append(paragraph("A3 = 12.EI.Ay/L^3"))
blocks.append(paragraph("A4 = 6.EI/L^2"))
blocks.append(divider())

# ===== FOTOS 29-30: Sumatoria =====
blocks.append(img_block(29))
blocks.append(paragraph("Sumatoria de M y F"))
blocks.append(paragraph("A4 = 2a.theta_z/L, A6 = -6EI.theta_z/L^2"))
blocks.append(img_block(30))
blocks.append(paragraph("[A] = [F]^(-1) x [Dq]"))
blocks.append(paragraph("Dq = [Delta_y; 0]"))
blocks.append(paragraph("F11 = L^3/(3EI), F12 = L^2/(2EI), F21 = L^2/(2EI), F22 = L/EI"))
blocks.append(divider())

# ===== FOTO 31: Matriz de rigidez - esfuerzo-deformacion =====
blocks.append(heading1("Matriz de Rigidez"))
blocks.append(img_block(31))
blocks.append(paragraph("sigma = E . epsilon"))
blocks.append(paragraph("sigma = F/A, epsilon = Delta/Lo"))
blocks.append(paragraph("F/A = E . Delta/Lo"))
blocks.append(paragraph("Acciones: F = A.E.Delta/Lo"))
blocks.append(rich_paragraph([("Rigidez Axial: ", True), ("F = AE/L (cuando Delta = 1)", False)]))
blocks.append(paragraph("Cuando solo hay cargas axiales unitarias."))
blocks.append(divider())

# ===== FOTO 32: Matriz para una viga =====
blocks.append(heading2("Matriz de Rigidez para una Viga"))
blocks.append(img_block(32))
blocks.append(paragraph("Matriz 6x6 con coeficientes de rigidez:"))
blocks.append(paragraph("k = [AE/L, 0, 0, -AE/L, 0, 0;"))
blocks.append(paragraph("     0, 12EI/L^3, 6EI/L^2, 0, -12EI/L^3, 6EI/L^2;"))
blocks.append(paragraph("     0, 6EI/L^2, 4EI/L, 0, -6EI/L^2, 2EI/L;"))
blocks.append(paragraph("     -AE/L, 0, 0, AE/L, 0, 0;"))
blocks.append(paragraph("     0, -12EI/L^3, -6EI/L^2, 0, 12EI/L^3, -6EI/L^2;"))
blocks.append(paragraph("     0, 6EI/L^2, 2EI/L, 0, -6EI/L^2, 4EI/L]"))
blocks.append(divider())

# ===== FOTO 33: Metodo de Rigidez =====
blocks.append(heading1("Metodo de Rigidez"))
blocks.append(img_block(33))
blocks.append(paragraph("F = k . d"))
blocks.append(paragraph("Vector de acciones [A1..A6] = [k] x [D] (desplazamientos)"))
blocks.append(paragraph("D1,D4 -> Axial; D2,D5 -> Vertical; D3,D6 -> Giro"))
blocks.append(paragraph("Vamos a encontrar los desplazamientos."))
blocks.append(paragraph("Metodo de rigidez -> proponer dos estructuras."))
blocks.append(heading3("Ejercicio"))
blocks.append(paragraph("Estructura Primaria - Reacciones de empotramiento perfecto, solo donde hay GDL."))
blocks.append(paragraph("NEP: -wL^2/12"))
blocks.append(divider())

# ===== FOTO 34: Aplicacion matriz rigidez =====
blocks.append(img_block(34))
blocks.append(paragraph("E real = E primaria + E secundaria"))
blocks.append(paragraph("[A] = k . Delta"))
blocks.append(paragraph("A6 = (4EI/L).D6, theta_B = D6"))
blocks.append(paragraph("Aplicando la matriz de rigidez en E. primaria, solo nos quedamos con D6."))
blocks.append(paragraph("R = RA + OBIA (Superposicion)"))
blocks.append(divider())

# ===== FOTO 35: Demostracion =====
blocks.append(img_block(35))
blocks.append(paragraph("Aplicar la matriz de rigidez en lo secundario para demostrar."))
blocks.append(paragraph("A6 = MB = 4EI.D6/L"))
blocks.append(paragraph("Estructura R = ES + EP"))
blocks.append(paragraph("MB + MEP.B = 0"))
blocks.append(paragraph("4EI.D6/L - wL^3/12 = 0"))
blocks.append(paragraph("D6 = wL^3/(48EI)"))
blocks.append(paragraph("Aplicar en D6 para hallar las reacciones de la Estructura Secundaria."))
blocks.append(paragraph("R = wL/2 + (wL^3/48EI)(6EI/L^2) = 5wL/8"))
blocks.append(divider())

# ===== FOTO 36: Estructura con dos tramos =====
blocks.append(img_block(36))
blocks.append(paragraph("E. Primario y E. Secundaria"))
blocks.append(paragraph("AD = AOL + SD"))
blocks.append(paragraph("Valores secundaria: A2s = wL/8, A3s = wL^2/24, A5s = -wL/8, A6s = wL^2/12"))
blocks.append(divider())

# ===== FOTO 37: EP Reacciones =====
blocks.append(img_block(37))
blocks.append(paragraph("E.P. Reacciones - Superposicion"))
blocks.append(paragraph("ER = EP + ES"))
blocks.append(paragraph("R1 = 0, R2 = 5wL/2, R3 = wL^2/8, R4 = 0, R5 = 3wL/8, R6 = 0"))
blocks.append(divider())

# ===== FOTO 38: Ejercicio con viga =====
blocks.append(heading1("Ejercicio: Viga con Multiples Cargas"))
blocks.append(img_block(38))
blocks.append(paragraph("[k] x [D] + ADL = 0 -> Es porque en el GDL 6 no hay momento."))
blocks.append(paragraph("Solo en los grados no restringidos."))
blocks.append(paragraph("Le = wL^2/12 = Cap / GDL No Restringido"))
blocks.append(heading3("Ejercicio"))
blocks.append(paragraph("V.R. con cargas 3P, PL, P, P"))
blocks.append(paragraph("Restringidos y No restringidos"))
blocks.append(paragraph("Matriz de rigidez 1-6 y Matriz de rigidez 4-9"))
blocks.append(divider())

# ===== FOTO 39: Ensamblaje de la matriz =====
blocks.append(heading2("Ensamblaje de la Matriz"))
blocks.append(img_block(39))
blocks.append(paragraph("k = R = [8EI/L, 2EI/L; 2EI/L, 4EI/L]"))
blocks.append(paragraph("AO = [PL -> momento en el nodo 1 grado 6; 0 -> No tengo momento (grado 9)]"))
blocks.append(paragraph("ADL = J. Reacciones de empotramiento perfecto"))
blocks.append(paragraph("ADL = [-2PL/8 + PL/8; -PL/8 - PL/8] = [-PL/8; -PL/8]"))
blocks.append(paragraph("D = k^(-1) x (AD - AOL)"))
blocks.append(paragraph("D6 = 17PL^2/(112EI) -> theta giro 6"))
blocks.append(paragraph("D9 = -5PL^2/(112EI) -> theta giro 9"))
blocks.append(divider())

# ===== FOTO 40: Reacciones =====
blocks.append(img_block(40))
blocks.append(paragraph("As = [k] x [Ds]"))
blocks.append(paragraph("Reacciones de Secundaria"))
blocks.append(paragraph("R6 = 13PL^2/(112EI), R9 = -5PL^2/(112EI)"))
blocks.append(divider())

# ===== FOTO 41: Recuperacion - Armaduras hiperestaticas =====
blocks.append(heading1("Recuperacion: Armaduras Hiperestaticas"))
blocks.append(img_block(41))
blocks.append(paragraph("GIE = 2"))
blocks.append(paragraph("[DqL] + F.A = [Dq]"))
blocks.append(paragraph("D1 = F1.An"))
blocks.append(paragraph("Con la carga para DqL1"))
blocks.append(paragraph("Para DqL2: Sum(N.n.L / AE)"))
blocks.append(divider())

# ===== FOTO 42: Portico =====
blocks.append(heading1("Portico"))
blocks.append(img_block(42))
blocks.append(paragraph("Dq = [A1.L/AE; 0] -> 0 por el apoyo me restringe"))
blocks.append(paragraph("DqL1 = 0"))
blocks.append(paragraph("DqL2: M1 = -P(x - Lv/2) = -Px + PLv/2"))
blocks.append(paragraph("H1 = x"))
blocks.append(paragraph("DqL2 = -5PLv^3/(48EIv)"))
blocks.append(divider())

# ===== FOTOS 43-44: Diagrama cortante y momento =====
blocks.append(img_block(43))
blocks.append(paragraph("DqL3: N1 = 0, N2 = -P(x-Lv)/2"))
blocks.append(paragraph("M1 = 1.0"))
blocks.append(paragraph("DqL3 = -PLv^2/(8EIv)"))
blocks.append(heading2("Diagrama cortante y Diagrama M"))
blocks.append(img_block(44))
blocks.append(paragraph("F32 = Lv/(EIv) + Lv/(EIc)"))
blocks.append(paragraph("Toca armar la integral en momentos y vigas."))
blocks.append(paragraph("Dq = DqL + F.A"))
blocks.append(paragraph("A = -F^(-1) x DqL"))
blocks.append(divider())

# ===== FOTO 45: Ejercicio en clase N3 =====
blocks.append(heading1("Ejercicio en Clase N3"))
blocks.append(img_block(45))
blocks.append(paragraph("Viga continua con multiples tramos"))
blocks.append(paragraph("k = [12EI/L^3, 6EI/L^2, 0, -12EI/L^3, 6EI/L^2;"))
blocks.append(paragraph("     6EI/L^2, 4EI/L, 0, -6EI/L^2, 2EI/L;"))
blocks.append(paragraph("     0, 0, 0, 0, 0;"))
blocks.append(paragraph("     -12EI/L^3, -6EI/L^2, 0, 12EI/L^3, -6EI/L^2;"))
blocks.append(paragraph("     6EI/L^2, 2EI/L, 0, -6EI/L^2, 4EI/L]"))
blocks.append(divider())

# ===== FOTO 46: Diagrama de fuerza cortante y momento flector =====
blocks.append(heading2("Diagrama de Fuerza Cortante y Momento Flector"))
blocks.append(img_block(46))
blocks.append(heading3("Diagrama de Fuerza Cortante"))
blocks.append(paragraph("Valores: 101P/56 (+), -5P/56 (-), 8P/7, 1P/7 (+), 8/4P"))
blocks.append(heading3("Diagrama de Momento Flector"))
blocks.append(paragraph("31PL/56, 9PL/14, 1PL/14 (-), 5PL/14 (+), 45PL/112"))
blocks.append(heading2("Acciones de Miembro"))
blocks.append(paragraph("Am = k.d + reacciones de empotramiento perfecto (osa las fuerzas del elemento)"))
blocks.append(paragraph("No se considera las acciones nodales en los no restringidos"))
blocks.append(paragraph("6x6 x 6x1 GDL. Solo de los no restringidos."))
blocks.append(paragraph("Se considera un paso antes de las reacciones. No son fuerzas internas."))
blocks.append(divider())

# ===== FOTO 47: Matriz incluyendo corte =====
blocks.append(heading2("Matriz de Rigidez Incluyendo Cortante"))
blocks.append(img_block(47))
blocks.append(paragraph("Considera: axiales + Momentos + Cortante"))
blocks.append(paragraph("alpha = 12EI/(GA.L^2) -> para coef. cortante"))
blocks.append(paragraph("k = 4/b; b = 1"))
blocks.append(divider())

# ===== FOTO 48: Kapa seccion rectangular =====
blocks.append(img_block(48))
blocks.append(paragraph("Kapa = 5/6 para seccion rectangulares, aprox. 1"))
blocks.append(paragraph("Ley: kapa - entre mas baja sea capa, mas efectos de corte."))
blocks.append(divider())

# ===== FOTO 49: Coordenadas locales y globales =====
blocks.append(heading1("Coordenadas Locales y Globales"))
blocks.append(img_block(49))
blocks.append(paragraph("x', y' -> local"))
blocks.append(paragraph("x, y -> Globales"))
blocks.append(paragraph("Normalmente en las barras ira el eje x' o x."))
blocks.append(paragraph("Sistema de coordenadas locales y globales con angulos de transformacion."))
blocks.append(divider())

# ===== FOTO 50: Transformacion de fuerzas =====
blocks.append(heading2("Transformacion de Fuerzas"))
blocks.append(img_block(50))
blocks.append(paragraph("F1 = P1.cos(theta) - P2.sen(theta)"))
blocks.append(paragraph("F2 = P1.sen(theta) + P2.cos(theta)"))
blocks.append(paragraph("F3 = P3"))
blocks.append(paragraph("F4 = P4.cos(theta) - P5.sen(theta)"))
blocks.append(paragraph("F5 = P4.sen(theta) + P5.cos(theta)"))
blocks.append(paragraph("F6 = P6"))
blocks.append(divider())

# ===== FOTO 51: Principio de contra gradiente =====
blocks.append(heading1("Principio de Contra Gradiente"))
blocks.append(img_block(51))
blocks.append(paragraph("[F] = [T]^t x [P] (locales)"))
blocks.append(paragraph("[D] = [T] x [d] (desplazamientos globales)"))
blocks.append(paragraph("T x T^t = T^t x T = I"))
blocks.append(paragraph("P = T^t x F, d = T^t x D"))
blocks.append(paragraph("load: f = k.d -> F = k x (T^t x D)"))
blocks.append(paragraph("F = T x P -> F = T . (k . d) -> F = T x k x T^t x D"))
blocks.append(heading3("Caso Especial 1"))
blocks.append(paragraph("Carga distribuida inclinada: qh = q.Sen(theta), qv = q.Cos(theta)"))
blocks.append(heading3("Caso Especial 2"))
blocks.append(paragraph("q' = q.Cos(theta) (no es lo mismo)"))
blocks.append(paragraph("Cos(theta) = Lx/L -> q.Lx/L = q"))
blocks.append(paragraph("qv = q'.Cos(theta), qh = q'.Sen(theta)"))
blocks.append(divider())

# ===== FOTO 52: Ejercicio N1 =====
blocks.append(heading1("Ejercicio N1"))
blocks.append(img_block(52))
blocks.append(paragraph("Seccion 1: 25x30, Seccion 2: 25x40, Seccion 3: 25x30"))
blocks.append(paragraph("Cargas: 200 kg/cm, 10 kg/cm, angulo 30 grados"))
blocks.append(paragraph("Longitudes: 100 cm, 600 cm, 100 cm"))
blocks.append(heading3("Caso Especial 3"))
blocks.append(paragraph("Sen(theta) = Ly/L, Ly = Sen(theta).L"))
blocks.append(paragraph("q' = q.Ly/L"))
blocks.append(paragraph("q' = q.Sen(theta)"))
blocks.append(divider())

# ===== FOTO 53: Cargas Sismica =====
blocks.append(heading1("Cargas Sismica"))
blocks.append(img_block(53))
blocks.append(paragraph("Espectros de diseno."))
blocks.append(paragraph("Factor R o de modificacion de respuesta: es el que responde a una estructura ante cargas sismicas reales."))
blocks.append(paragraph("Con analisis pushover se calcula el verdadero R."))
blocks.append(heading2("Cortante Basal"))
blocks.append(paragraph("V = C . w"))
blocks.append(paragraph("C = I.Sa(r) / (R . phi_p . phi_e)"))
blocks.append(paragraph("w = peso sismico de la estructura."))
blocks.append(bullet("En caso de bodega y almacenamiento: D + 0.25L"))
blocks.append(bullet("Para otras estructuras: w = D -> carga muerta"))
blocks.append(paragraph("Sa(r) = Sale del espectro (1.19 Iborra) en la meseta."))
blocks.append(paragraph("phi_p = factor de irregularidad en planta"))
blocks.append(paragraph("phi_e = factor de irregularidad en elevacion"))
blocks.append(rich_paragraph([("Irregularidad torsional.", True, False, "red")]))

# ===== Create the page =====
print(f"Total blocks to create: {len(blocks)}")

# Create the page in the database
page_data = {
    "parent": {"database_id": DB_ID},
    "properties": {
        "Nombre": {
            "title": [{"text": {"content": "Analisis Estructural II - Apuntes Completos"}}]
        }
    },
    "children": blocks[:100]  # Notion API limit: 100 blocks per request
}

r = requests.post('https://api.notion.com/v1/pages', headers=HEADERS, json=page_data)
print(f"Page creation: {r.status_code}")

if r.status_code == 200:
    page_id = r.json()['id']
    print(f"Page ID: {page_id}")

    # Append remaining blocks in batches of 100
    remaining = blocks[100:]
    batch_num = 1
    while remaining:
        batch = remaining[:100]
        remaining = remaining[100:]

        time.sleep(1)
        append_data = {"children": batch}
        r2 = requests.patch(
            f'https://api.notion.com/v1/blocks/{page_id}/children',
            headers=HEADERS,
            json=append_data
        )
        print(f"Batch {batch_num}: {r2.status_code} ({len(batch)} blocks)")
        if r2.status_code != 200:
            print(r2.text[:500])
        batch_num += 1

    print(f"\nPagina creada exitosamente!")
    print(f"URL: https://www.notion.so/{page_id.replace('-', '')}")
else:
    print(r.text[:1000])
