"""Genera los diagramas UML de TexCore (casos de uso, secuencia del flujo crítico y despliegue) como SVG.

    python tools/uml/generar_uml.py                 # escribe docs/img/uml-*.svg
    python tools/uml/generar_uml.py <carpeta>       # escribe en otra carpeta (la CI compara con docs/img)

Los datos de cada diagrama están aquí, en estructuras de Python, y `apps/core/test_uml.py` los verifica contra el código:
los casos de uso contra la matriz de trazabilidad y los roles reales, los mensajes de la secuencia contra las rutas, los permisos y las
funciones que de verdad se ejecutan, y los nodos del despliegue contra la configuración. El SVG no se edita a mano.
"""
import sys
from html import escape
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
FONT = "Segoe UI, Arial, Helvetica, sans-serif"
INK = "#1f2937"
MUTED = "#6b7280"
LINE = "#374151"
ACCENT = "#b91c1c"  # rojo de TexCore

# ---------------------------------------------------------------------------------------------------------------------------------
# Casos de uso (CU de docs/matriz-trazabilidad.md; actores = roles base de apps/users y sistemas externos)
# ---------------------------------------------------------------------------------------------------------------------------------

# clave → (código del rol en apps/users, o None si es un sistema externo; nombre que se dibuja)
ACTORS = {
    "usuario": (None, "Usuario registrado"),
    "admin": ("ADMIN", "Administrador"),
    "almacenista": ("ALMACENISTA", "Almacenista"),
    "produccion": ("PRODUCCION", "Jefe de Producción"),
    "terminacion": ("TERMINACION", "Personal de Terminación"),
    "secretaria": ("SECRETARIA", "Secretaria"),
    "vendedor": ("VENDEDOR", "Vendedor"),
    "gerente": ("GERENTE", "Gerente"),
    "correo": (None, "Servicio de correo (Brevo)"),
    "track123": (None, "Track123 (rastreo)"),
}
EXTERNAL = {"correo", "track123"}
LEFT_ACTORS = ["usuario", "admin", "almacenista", "produccion"]
RIGHT_ACTORS = ["terminacion", "secretaria", "vendedor", "gerente", "correo", "track123"]

# CU → (nombre, columna, actores). Columna: L (solo actores de la izquierda), M (compartido), R (solo de la derecha).
USE_CASES = {
    "CU-01": ("Registrarse e iniciar sesión", "L", ["usuario"]),
    "CU-02": ("Recuperar la contraseña", "M", ["usuario", "correo"]),
    "CU-03": ("Gestionar usuarios, roles y permisos", "L", ["admin"]),
    "CU-04": ("Gestionar proveedores y catálogo", "L", ["almacenista"]),
    "CU-05": ("Registrar movimientos y alertas de stock", "L", ["almacenista"]),
    "CU-05b": ("Solicitar, aprobar y recibir compras", "M", ["produccion", "almacenista", "gerente"]),
    "CU-06": ("Gestionar referencias y ficha técnica", "L", ["produccion"]),
    "CU-07": ("Validar material para producir", "L", ["produccion"]),
    "CU-08": ("Generar órdenes y lotes", "L", ["produccion"]),
    "CU-09": ("Controlar tiempos por etapa", "L", ["produccion"]),
    "CU-10": ("Asignar operarios y máquinas", "L", ["produccion"]),
    "CU-11": ("Monitorear el estado de los lotes", "M", ["produccion", "gerente"]),
    "CU-12": ("Liquidar el costo de la orden", "L", ["produccion"]),
    "CU-13": ("Remitir lotes a lavandería", "L", ["produccion"]),
    "CU-14": ("Recibir y cotejar la lavandería", "L", ["produccion"]),
    "CU-15": ("Inspeccionar la calidad del lote", "R", ["terminacion"]),
    "CU-15b": ("Valorar, liquidar y reprocesar marras", "M", ["produccion", "terminacion", "secretaria"]),
    "CU-16": ("Ingresar y ajustar producto terminado", "R", ["secretaria"]),
    "CU-12b": ("Fijar precios con el costo de fábrica", "R", ["gerente"]),
    "CU-17": ("Facturar una venta (POS)", "R", ["vendedor", "gerente"]),
    "CU-18": ("Gestionar guías y despachos", "M", ["almacenista", "secretaria", "vendedor", "track123"]),
    "CU-19": ("Conciliar pagos contraentrega", "R", ["secretaria", "gerente"]),
    "CU-20": ("Consultar reportes gerenciales", "R", ["gerente"]),
    "CU-21": ("Consultar la trazabilidad", "R", ["gerente"]),
}
# Orden vertical dentro de cada columna (pensado para que las líneas casi no se crucen).
COLUMN_ORDER = {
    "L": ["CU-01", "CU-03", "CU-04", "CU-05", "CU-06", "CU-07", "CU-08", "CU-09", "CU-10", "CU-12", "CU-13", "CU-14"],
    "M": ["CU-02", "CU-05b", "CU-11", "CU-15b", "CU-18"],  # van a media fila, entre las elipses de L y R
    "R": ["CU-15", "CU-16", "CU-12b", "CU-17", "CU-19", "CU-20", "CU-21"],
}


def _text(x, y, content, size=13, weight="normal", anchor="middle", color=INK, italic=False):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{color}"{style}>{escape(content)}</text>')


def _wrap(text, width_chars):
    words, lines, line = text.split(), [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if len(candidate) > width_chars and line:
            lines.append(line)
            line = word
        else:
            line = candidate
    lines.append(line)
    return lines


def _svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n'
            f'<title>{escape(title)}</title>\n<rect width="{width}" height="{height}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def _stick(x, y, name, external=False):
    """Actor UML (monigote) o, para un sistema externo, un rectángulo «system»."""
    if external:
        lines = _wrap(name, 16)
        h = 26 + 16 * len(lines)
        out = [f'<rect x="{x - 72:.1f}" y="{y - h / 2:.1f}" width="144" height="{h:.1f}" rx="4" fill="#f3f4f6" stroke="{LINE}"/>',
               _text(x, y - h / 2 + 16, "«sistema externo»", 10, color=MUTED)]
        out += [_text(x, y - h / 2 + 34 + 16 * i, line, 12, "600") for i, line in enumerate(lines)]
        return out
    head_y = y - 30
    out = [f'<circle cx="{x}" cy="{head_y}" r="9" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>',
           f'<line x1="{x}" y1="{head_y + 9}" x2="{x}" y2="{y + 8}" stroke="{INK}" stroke-width="1.6"/>',
           f'<line x1="{x - 15}" y1="{y - 12}" x2="{x + 15}" y2="{y - 12}" stroke="{INK}" stroke-width="1.6"/>',
           f'<line x1="{x}" y1="{y + 8}" x2="{x - 12}" y2="{y + 26}" stroke="{INK}" stroke-width="1.6"/>',
           f'<line x1="{x}" y1="{y + 8}" x2="{x + 12}" y2="{y + 26}" stroke="{INK}" stroke-width="1.6"/>']
    out += [_text(x, y + 42 + 15 * i, line, 12, "600") for i, line in enumerate(_wrap(name, 16))]
    return out


def use_case_svg():
    """Tres columnas: L (solo actores de la izquierda), M (compartidos) y R (solo de la derecha).

    L y R van alineadas y M va desplazada media fila, así que una línea horizontal a la altura de un caso de M pasa por el hueco entre dos
    elipses de L o de R. Las líneas hacia M bajan en diagonal hasta el borde de la columna vecina y cruzan por ese hueco.
    """
    width, top, row, ew, eh = 1500, 100, 72, 252, 54
    cols = {"L": 500, "M": 760, "R": 1020}
    first = top + 56
    pos = {}
    for col, order in COLUMN_ORDER.items():
        offset = row / 2 if col == "M" else 0
        start = first + offset + (2 * row if col == "M" else 0)
        for i, key in enumerate(order):
            pos[key] = (cols[col], start + i * row)
    bottom = max(y for _, y in pos.values()) + eh / 2 + 24
    height = int(bottom + 64)

    def actor_y(names, spacing):
        spots = {}
        for actor in names:
            ys = [pos[k][1] for k, (_, _, actors) in USE_CASES.items() if actor in actors]
            spots[actor] = sum(ys) / len(ys)
        ordered = sorted(spots, key=spots.get)
        for a, b in zip(ordered, ordered[1:]):
            spots[b] = max(spots[b], spots[a] + spacing)
        return spots

    left_y, right_y = actor_y(LEFT_ACTORS, 150), actor_y(RIGHT_ACTORS, 130)
    left_x, right_x = 110, width - 120
    l_edge, r_edge = cols["L"] - ew / 2 - 14, cols["R"] + ew / 2 + 14
    body = [_text(width / 2, 34, "Diagrama de casos de uso · TexCore ERP", 20, "700"),
            _text(width / 2, 56, "Casos de uso CU-01 a CU-21 de la matriz de trazabilidad · actores: roles base del sistema y servicios externos",
                  12, color=MUTED),
            f'<rect x="{l_edge - 20}" y="{top}" width="{r_edge - l_edge + 40}" height="{bottom - top}" rx="10" fill="#fafafa" '
            f'stroke="{INK}" stroke-width="1.6"/>',
            _text(cols["M"], top + 24, "Sistema TexCore ERP", 15, "700", color=ACCENT)]
    for key, (_, col, actors) in USE_CASES.items():
        cx, cy = pos[key]
        for actor in actors:
            external = actor in EXTERNAL
            dash = ' stroke-dasharray="5 4"' if external else ""
            if actor in left_y:
                ax, ay = left_x + 26, left_y[actor] - 8
                points = [(ax, ay), (cx - ew / 2, cy)] if col == "L" else [(ax, ay), (l_edge - 8, cy), (cx - ew / 2, cy)]
            else:
                ax, ay = (right_x - 74, right_y[actor]) if external else (right_x - 26, right_y[actor] - 8)
                points = [(ax, ay), (cx + ew / 2, cy)] if col == "R" else [(ax, ay), (r_edge + 8, cy), (cx + ew / 2, cy)]
            path = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
            body.append(f'<polyline points="{path}" fill="none" stroke="{LINE}" stroke-width="1.1"{dash}/>')
    for key, (name, _, _) in USE_CASES.items():
        cx, cy = pos[key]
        body.append(f'<ellipse cx="{cx}" cy="{cy:.1f}" rx="{ew / 2}" ry="{eh / 2}" fill="#ffffff" stroke="{INK}" stroke-width="1.3"/>')
        lines = _wrap(name, 32)
        body.append(_text(cx, cy - 10 if len(lines) > 1 else cy - 6, key, 10, "700", color=ACCENT))
        body += [_text(cx, (cy + 5 if len(lines) > 1 else cy + 10) + 14 * i, line, 12) for i, line in enumerate(lines)]
    for actor in LEFT_ACTORS:
        body += _stick(left_x, left_y[actor], ACTORS[actor][1])
    for actor in RIGHT_ACTORS:
        body += _stick(right_x, right_y[actor], ACTORS[actor][1], external=actor in EXTERNAL)
    body.append(_text(width / 2, height - 24, "Líneas continuas: actor que usa el caso de uso (rol con el permiso que lo habilita). Líneas punteadas: "
                      "sistema externo que participa. El Administrador tiene todos los permisos; solo se dibuja en su caso de uso propio.",
                      11, color=MUTED))
    return _svg(width, height, body, "Casos de uso de TexCore ERP")


# ---------------------------------------------------------------------------------------------------------------------------------
# Secuencia del flujo crítico: facturar una venta POS (CU-17, HU 7.1, TE-62)
# ---------------------------------------------------------------------------------------------------------------------------------

LIFELINES = [
    ("vendedor", "Vendedor", "actor"),
    ("ui", "SalePage.jsx\n(React)", "boundary"),
    ("api", "FacturaListCreateView\n(DRF · JWT + HasPermission)", "control"),
    ("srv", "invoicing.issue_invoice\n(servicio de ventas)", "control"),
    ("db", "PostgreSQL\n(Supabase)", "entity"),
]
# Pasos: ("msg", origen, destino, texto) · ("ret", origen, destino, texto) · ("self", línea, texto)
#        ("frag", tipo, guarda, [pasos]) para alt/opt · ("note", línea, texto)
SEQUENCE = [
    ("msg", "vendedor", "ui", "elige cliente, tallas × colores, cantidades y descuentos"),
    ("self", "ui", "valida y calcula subtotal, IVA y total (sales.js)"),
    ("msg", "ui", "api", "POST /api/ventas/facturas/ {cliente, lineas, token} · Bearer JWT"),
    ("self", "api", "JWTAuthentication + HasPermission(ventas.gestionar)"),
    ("frag", "alt", "sin sesión o sin permiso", [("ret", "api", "ui", "401 / 403")]),
    ("self", "api", "FacturaInputSerializer.is_valid()"),
    ("msg", "api", "srv", "issue_invoice(user, cliente, lineas, token)"),
    ("msg", "srv", "db", "SELECT factura WHERE token (idempotencia)"),
    ("frag", "alt", "el token ya se usó (doble envío)", [("ret", "srv", "api", "409 con la factura ya emitida")]),
    ("msg", "srv", "db", "BEGIN · transaction.atomic"),
    ("msg", "srv", "db", "SELECT … FOR UPDATE del stock (lock_stock, por id)"),
    ("frag", "alt", "stock insuficiente · descuento sobre el tope · precio bajo el costo de fábrica",
     [("msg", "srv", "db", "ROLLBACK"), ("ret", "srv", "api", "400 con el detalle por línea")]),
    ("msg", "srv", "db", "INSERT factura y detalle · UPDATE stock · INSERT movimiento (libro de solo inserción)"),
    ("frag", "opt", "se anotó la guía", [("msg", "srv", "db", "assign_guide_to: INSERT guía")]),
    ("msg", "srv", "db", "COMMIT"),
    ("ret", "srv", "api", "FacturaVenta"),
    ("msg", "api", "db", "AuditMiddleware: INSERT auditoría «factura.emitir»"),
    ("ret", "api", "ui", "201 Created · FacturaSerializer"),
    ("ret", "ui", "vendedor", "muestra la factura y su PDF"),
]


def _flatten(steps):
    for step in steps:
        yield step
        if step[0] == "frag":
            yield from _flatten(step[3])


def sequence_svg():
    width, top, gap = 1460, 120, 34
    xs = {key: 110 + i * 300 for i, (key, *_rest) in enumerate(LIFELINES)}
    body = [_text(width / 2, 34, "Diagrama de secuencia · Facturar una venta POS (CU-17, HU 7.1, TE-62)", 20, "700"),
            _text(width / 2, 56, "Flujo crítico: descuenta el inventario con bloqueo de filas en una sola transacción; "
                  "nombres tomados del código (apps/sales, apps/finished, apps/users)", 12, color=MUTED)]
    y = top
    for key, label, kind in LIFELINES:
        x = xs[key]
        if kind == "actor":
            body += _stick(x, y - 20, "")
            body.append(_text(x, y + 30, label, 13, "700"))
        else:
            lines = label.split("\n")
            body.append(f'<rect x="{x - 128}" y="{y - 38}" width="256" height="{22 + 16 * len(lines)}" rx="4" fill="#f9fafb" stroke="{INK}"/>')
            body.append(_text(x, y - 24, f"«{kind}»", 10, color=MUTED))
            body += [_text(x, y - 8 + 16 * i, line, 12, "700" if i == 0 else "normal") for i, line in enumerate(lines)]
    y += 62
    content, active = [], []

    def arrow(x1, x2, yy, label, dashed=False):
        d = ' stroke-dasharray="6 4"' if dashed else ""
        head = 9 if x2 > x1 else -9
        out = [f'<line x1="{x1}" y1="{yy}" x2="{x2}" y2="{yy}" stroke="{INK}" stroke-width="1.3"{d}/>',
               f'<polyline points="{x2 - head},{yy - 5} {x2},{yy} {x2 - head},{yy + 5}" fill="none" stroke="{INK}" stroke-width="1.3"/>']
        out.append(f'<rect x="{(x1 + x2) / 2 - 3.1 * len(label) - 4:.1f}" y="{yy - 19}" width="{6.2 * len(label) + 8:.1f}" height="16" '
                   f'fill="#ffffff" fill-opacity="0.9"/>')
        out.append(_text((x1 + x2) / 2, yy - 6, label, 11.5))
        return out

    def render(steps, depth):
        nonlocal y
        for step in steps:
            kind = step[0]
            if kind in ("msg", "ret"):
                if "srv" in step[1:3]:
                    active.append(y)
                content.extend(arrow(xs[step[1]], xs[step[2]], y, step[3], dashed=kind == "ret"))
                y += gap
            elif kind == "self":
                x = xs[step[1]]
                content.append(f'<path d="M {x} {y - 6} h 34 v 16 h -34" fill="none" stroke="{INK}" stroke-width="1.3"/>')
                content.append(f'<polyline points="{x + 8},{y + 5} {x},{y + 10} {x + 8},{y + 15}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
                content.append(_text(x + 42, y + 6, step[2], 11.5, anchor="start"))
                y += gap + 8
            elif kind == "frag":
                _, op, guard, inner = step
                participants = [p for s in _flatten(inner) for p in (s[1:3] if s[0] in ("msg", "ret") else s[1:2])]
                x1 = max(min(xs[p] for p in participants) - 150 + depth * 8, 16)
                x2 = min(max(xs[p] for p in participants) + 150 - depth * 8, width - 16)
                y0 = y - 18
                y += 16
                render(inner, depth + 1)
                y1 = y - 14
                content.append(f'<rect x="{x1}" y="{y0}" width="{x2 - x1}" height="{y1 - y0}" fill="none" stroke="{ACCENT}" stroke-width="1.2"/>')
                content.append(f'<path d="M {x1} {y0} h 44 v 12 l -8 8 h -36 z" fill="#fee2e2" stroke="{ACCENT}" stroke-width="1.2"/>')
                content.append(_text(x1 + 20, y0 + 14, op, 11, "700", color=ACCENT))
                content.append(_text(x1 + 52, y0 + 14, f"[{guard}]", 11, anchor="start", color=ACCENT, italic=True))
                y += 8

    render(SEQUENCE, 0)
    height = y + 40
    for key, *_rest in LIFELINES:
        body.append(f'<line x1="{xs[key]}" y1="{top + 40}" x2="{xs[key]}" y2="{height - 30}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="4 4"/>')
    body.append(f'<rect x="{xs["srv"] - 6}" y="{min(active) - 4}" width="12" height="{max(active) - min(active) + 8}" fill="#e5e7eb" stroke="{INK}"/>')
    body += content
    return _svg(width, height, body, "Secuencia de facturación de TexCore ERP")


# ---------------------------------------------------------------------------------------------------------------------------------
# Despliegue (infraestructura real: Render, Supabase, Brevo, Track123 y GitHub)
# ---------------------------------------------------------------------------------------------------------------------------------

# clave → (estereotipo, nombre, [artefactos o detalles], x, y, ancho, alto)
NODES = {
    "browser": ("device", "Navegador del usuario", ["SPA React 19 + React Router 7", "(descargada de texcore-web)"], 30, 250, 280, 110),
    "web": ("Render · static site", "texcore-web", ["Vite build → dist/ (index.html, JS, CSS)", "https://texcore-web.onrender.com",
                                                   "auto-deploy desde main del frontend"], 520, 100, 370, 130),
    "api": ("Render · web service", "texcore-api", ["Python 3.13 · gunicorn (2 workers)", "Django 5.2 + DRF + SimpleJWT",
                                                   "migrate al arrancar · auto-deploy desde main", "https://texcore-api.onrender.com"],
            520, 350, 370, 150),
    "db": ("Supabase · database", "PostgreSQL texcore-prod", ["session pooler :5432 (TLS)", "triggers de libros de solo inserción",
                                                              "vistas materializadas de reportes", "(texcore-dev: desarrollo)"],
           1110, 350, 340, 150),
    "smtp": ("servicio externo", "Brevo SMTP", ["puerto 2525 con TLS", "recuperación de contraseña"], 1110, 620, 340, 90),
    "track": ("servicio externo", "Track123 API", ["HTTPS · estado real de las guías", "de Interrapidísimo"], 520, 620, 370, 90),
    "github": ("GitHub", "Repositorios y GitHub Actions", ["CI: Ruff, pruebas, PostgreSQL 16, bpmnlint", "protección de ramas main y pruebas",
                                                          "GitHub Pages (MkDocs) · despliegues en Jira"], 1110, 100, 340, 130),
}
# (origen, destino, protocolo)
LINKS = [
    ("browser", "web", "HTTPS (descarga de la SPA)"),
    ("browser", "api", "HTTPS · JSON + JWT Bearer"),
    ("api", "db", "psycopg 3 · TCP 5432 TLS"),
    ("api", "smtp", "SMTP 2525 TLS"),
    ("api", "track", "HTTPS REST"),
    ("github", "web", "push a main → build"),
    ("github", "api", "push a main → deploy"),
]


def _node(stereotype, name, details, x, y, w, h):
    depth = 12
    out = [f'<path d="M {x} {y} l {depth} {-depth} h {w} v {h} l {-depth} {depth} z" fill="#e5e7eb" stroke="{INK}" stroke-width="1.3"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="1.3"/>',
           f'<line x1="{x + w}" y1="{y}" x2="{x + w + depth}" y2="{y - depth}" stroke="{INK}" stroke-width="1.3"/>',
           _text(x + w / 2, y + 18, f"«{stereotype}»", 10.5, color=MUTED),
           _text(x + w / 2, y + 36, name, 14, "700")]
    out += [_text(x + w / 2, y + 58 + 17 * i, line, 11.5) for i, line in enumerate(details)]
    return out


def _anchor(node, toward):
    _, _, _, x, y, w, h = NODES[node]
    cx, cy = x + w / 2, y + h / 2
    tx, ty = toward
    dx, dy = tx - cx, ty - cy
    if abs(dx) * h > abs(dy) * w:
        return (x + w if dx > 0 else x), cy + dy * (w / 2) / abs(dx)
    return cx + dx * (h / 2) / abs(dy), (y + h if dy > 0 else y)


def deployment_svg():
    width, height = 1490, 760
    body = [_text(width / 2, 34, "Diagrama de despliegue · TexCore ERP (producción)", 20, "700"),
            _text(width / 2, 56, "Infraestructura real: Render (frontend y API), Supabase (PostgreSQL), Brevo, Track123 y GitHub", 12, color=MUTED)]
    for a, b, label in LINKS:
        ca = (NODES[a][3] + NODES[a][5] / 2, NODES[a][4] + NODES[a][6] / 2)
        cb = (NODES[b][3] + NODES[b][5] / 2, NODES[b][4] + NODES[b][6] / 2)
        (x1, y1), (x2, y2) = _anchor(a, cb), _anchor(b, ca)
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{LINE}" stroke-width="1.4"/>')
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        lines = _wrap(label, 22)
        longest = max(len(line) for line in lines)
        body.append(f'<rect x="{mx - 3.4 * longest - 6:.1f}" y="{my - 11 - 7 * (len(lines) - 1):.1f}" width="{6.8 * longest + 12:.1f}" '
                    f'height="{16 * len(lines) + 4}" fill="#ffffff"/>')
        body += [_text(mx, my + 3 - 7 * (len(lines) - 1) + 15 * i, line, 11, color=ACCENT) for i, line in enumerate(lines)]
    for node in NODES.values():
        body += _node(*node)
    return _svg(width, height, body, "Despliegue de TexCore ERP")


DIAGRAMS = {"uml-casos-de-uso.svg": use_case_svg, "uml-secuencia-facturar.svg": sequence_svg, "uml-despliegue.svg": deployment_svg}


def main(out_dir=None):
    out = Path(out_dir) if out_dir else BASE / "docs" / "img"
    out.mkdir(parents=True, exist_ok=True)
    for name, build in DIAGRAMS.items():
        (out / name).write_text(build(), encoding="utf-8", newline="\n")
        print(out / name)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
