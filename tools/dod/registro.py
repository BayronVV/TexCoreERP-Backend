#!/usr/bin/env python3
"""Registro de aceptación por historia y cierre de la Definición de Hecho (TE-186).

Cruza `historias.json` (lo que GitHub no sabe: criterios, pruebas, commits sin PR propio, revisión retroactiva y aceptación del PO)
con los PR fusionados de los dos repositorios (`gh pr list`) y escribe `docs/gestion/registro-de-aceptacion.md` con una fila por
historia y el indicador de DoD por sprint. Solo lee: no toca GitHub ni Jira.

Uso (desde backend/):
    python tools/dod/registro.py                    # regenera la página
    python tools/dod/registro.py --check            # además falla si alguna historia no cumple la DoD completa
    python tools/dod/registro.py --frontend ../frontend

Una historia cumple la DoD completa cuando tiene: criterios y pruebas registrados, PR propio a `pruebas` **revisado por alguien
distinto del autor** (o, para las del Sprint 3 integradas sin PR, revisión retroactiva aprobada), integración en `main` (Render
despliega `main` solo) y la aceptación del PO con fecha.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
BACKEND = HERE.parents[1]
OWNER = "BayronVV"
REPOS = {"backend": "TexCoreERP-Backend", "frontend": "TexCoreERP-Frontend"}
KEY = re.compile(r"\bTE-\d+\b", re.IGNORECASE)
REVIEW_MARK = re.compile(r"Revisi[oó]n posterior", re.IGNORECASE)
REVIEW_RESULT = re.compile(r"Resultado:\s*\**\s*([A-ZÁÉÍÓÚ]+)", re.IGNORECASE)
# Nombre del revisor en historias.json → usuario de GitHub (para no contar como revisión la del propio autor).
LOGINS = {"Adrián Ortiz": "AdrianOrtizUFPS", "Bayron Vargas": "BayronVV"}


def colombia_day(timestamp):
    """Día en hora de Colombia (UTC-5) de una marca de tiempo ISO de GitHub."""
    from datetime import datetime, timedelta

    return (datetime.fromisoformat(timestamp.replace("Z", "+00:00")) - timedelta(hours=5)).date().isoformat()


def review_comments(pr):
    """Revisiones posteriores al merge dejadas como comentario del PR por alguien distinto del autor: [(usuario, fecha, resultado)]."""
    author = pr["author"]["login"]
    found = []
    for comment in pr.get("comments", []):
        body, login = comment.get("body") or "", comment["author"]["login"]
        if login == author or not REVIEW_MARK.search(body):
            continue
        result = REVIEW_RESULT.search(body)
        found.append((login, colombia_day(comment["createdAt"]), (result.group(1) if result else "").upper()))
    return found


def merged_prs(repo):
    raw = subprocess.run(
        ["gh", "pr", "list", "-R", f"{OWNER}/{repo}", "--state", "merged", "--limit", "500",
         "--json", "number,title,headRefName,baseRefName,mergedAt,author,reviews,comments,url"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    prs = json.loads(raw)
    for pr in prs:
        pr["claves"] = {k.upper() for k in KEY.findall(f"{pr['title']} {pr['headRefName']}")}
        author = pr["author"]["login"]
        pr["aprobado_por"] = sorted({r["author"]["login"] for r in pr["reviews"] if r["state"] == "APPROVED" and r["author"]["login"] != author})
        pr["revision_posterior"] = review_comments(pr)
    return prs


def in_main(repo_dir, sha):
    if not repo_dir or not Path(repo_dir).exists():
        return False
    result = subprocess.run(["git", "-C", str(repo_dir), "merge-base", "--is-ancestor", sha, "origin/main"], capture_output=True)
    return result.returncode == 0


def evaluate(story, prs_by_repo, dirs):
    keys = {story["clave"], *story.get("subtareas", [])}
    review = story.get("revision") or {}
    review_ok = (review.get("resultado") or "").upper() in ("APROBADA", "APROBADO")
    json_login = LOGINS.get(review.get("revisor"))
    own, main, reviewers, unreviewed = [], [], set(), []
    approved_dates, observed = [], []  # PR aprobados (fecha de merge) y PR con observaciones pendientes de su corrección
    for repo, prs in prs_by_repo.items():
        for pr in prs:
            if not keys & pr["claves"]:
                continue
            if pr["baseRefName"] == "pruebas" and pr["headRefName"] not in ("main", "pruebas"):
                label = f"{repo[0].upper()}#{pr['number']}"
                own.append(label)
                by_comment = {f"{login} ({day})" for login, day, result in pr["revision_posterior"] if result.startswith("APROBAD")}
                by_json = review_ok and json_login and json_login != pr["author"]["login"]
                if pr["aprobado_por"] or by_comment or by_json:
                    reviewers.update(pr["aprobado_por"] or by_comment or {f"{review['revisor']} ({review.get('fecha') or 's. f.'})"})
                    approved_dates.append(colombia_day(pr["mergedAt"]) if pr.get("mergedAt") else "")
                elif any(result.startswith("OBSERVACI") for _login, _day, result in pr["revision_posterior"]):
                    # la corrección es un PR fusionado después del comentario con las observaciones
                    noted = max(day for _login, day, result in pr["revision_posterior"] if result.startswith("OBSERVACI"))
                    observed.append((label, noted))
                else:
                    unreviewed.append(label)
            elif pr["baseRefName"] == "main":
                main.append(f"{repo[0].upper()}#{pr['number']}")
    commits = story.get("commits") or {}
    merged_without_pr = bool(commits) and all(in_main(dirs[repo], sha) for repo, shas in commits.items() for sha in shas)
    # Un PR con observaciones queda cerrado cuando un PR posterior de la misma historia (su corrección) quedó aprobado.
    corrected = [label for label, noted in observed if any(day >= noted for day in approved_dates)]
    unreviewed += [f"{label} (observaciones sin corregir)" for label, _merged in observed if label not in corrected]
    reviewed = (bool(own) and not unreviewed) or (not own and review_ok)
    integrated = bool(main) or merged_without_pr
    accepted = bool(story.get("aceptacion_po"))
    missing = []
    if not story.get("criterios"):
        missing.append("criterios")
    if not story.get("pruebas"):
        missing.append("pruebas")
    if not own and not merged_without_pr:
        missing.append("PR propio")
    if not reviewed:
        missing.append("revisión")
    if not integrated:
        missing.append("integración en main")
    if not accepted:
        missing.append("aceptación del PO")
    return {
        "pr_propio": ", ".join(own) or ("sin PR propio (merge directo)" if merged_without_pr else "—"),
        "revision": (f"{review.get('tipo', 'documentada')}: {', '.join(sorted(reviewers)) or review.get('revisor', 'por asignar')}"
                     + (f" · observaciones corregidas en un PR posterior: {', '.join(corrected)}" if corrected else "")
                     + (f" · sin revisar: {', '.join(unreviewed)}" if unreviewed else "")
                     + ("" if reviewed or unreviewed else " · pendiente")),
        "main": ", ".join(main) or ("dentro de otro PR" if merged_without_pr else "—"),
        "desplegado": "Sí (Render despliega main)" if integrated else "No",
        "aceptacion": story.get("aceptacion_po") or "Pendiente",
        "integrado_con_pr": bool(own) and integrated,
        "completa": not missing,
        "faltante": missing,
    }


def render(stories, rows):
    out = [
        "# Registro de aceptación por historia (TE-186)",
        "",
        f"> Generado con `python tools/dod/registro.py` el {date.today().isoformat()} a partir de los PR fusionados de GitHub y de "
        "`tools/dod/historias.json`. No se edita a mano: se actualiza el JSON y se vuelve a generar.",
        "",
        "Una historia solo pasa a **«Listo»** con su fila completa: criterios y pruebas, PR propio a `pruebas` **revisado por alguien "
        "distinto del autor** (o revisión retroactiva aprobada si entró sin PR), integración en `main` (que Render despliega solo) y la "
        "aceptación del PO con fecha. Ver la [Definición de Hecho](definicion-de-hecho.md).",
        "",
        "## Indicador por sprint",
        "",
        "| Sprint | Historias | Con PR propio e integración en `main` | DoD completa (con revisión y aceptación del PO) |",
        "|---|---|---|---|",
    ]
    for sprint in sorted({s["sprint"] for s in stories}):
        mine = [(s, r) for s, r in zip(stories, rows) if s["sprint"] == sprint]
        out.append(f"| Sprint {sprint} | {len(mine)} | {sum(r['integrado_con_pr'] for _, r in mine)}/{len(mine)} | "
                   f"{sum(r['completa'] for _, r in mine)}/{len(mine)} |")
    out += [
        "",
        "## Detalle",
        "",
        "| Clave | Historia | Pts | Criterios | Pruebas | PR a `pruebas` | Revisión | PR a `main` | Desplegado | Aceptación PO | DoD |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for story, row in zip(stories, rows):
        dod = "Completa" if row["completa"] else "Falta: " + ", ".join(row["faltante"])
        tests = ", ".join(f"`{Path(t).name}`" for t in story["pruebas"][:3])
        out.append(
            f"| `{story['clave']}` | {story['hu']} · {story['titulo']} | {story['puntos']} | {story['criterios']} | {tests} | {row['pr_propio']} | "
            f"{row['revision']} | {row['main']} | {row['desplegado']} | {row['aceptacion']} | {dod} |"
        )
    out += [
        "",
        "`B#` y `F#` son PR del backend y del frontend. «Dentro de otro PR» significa que los commits de la historia están en `main` "
        "pero llegaron sin PR propio (TE-57, TE-58, TE-64 y TE-65). Ningún PR fusionado tiene aprobación en GitHub, así que la "
        "revisión de cada historia se documenta por alguien distinto del autor ([revisiones](revision-retroactiva.md)).",
        "",
    ]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--frontend", default=str(BACKEND.parent / "frontend"), help="Clon local del frontend (para ver commits en main)")
    parser.add_argument("--salida", default=str(BACKEND / "docs" / "gestion" / "registro-de-aceptacion.md"))
    parser.add_argument("--check", action="store_true", help="Falla si alguna historia no cumple la DoD completa")
    args = parser.parse_args()
    stories = json.loads((HERE / "historias.json").read_text(encoding="utf-8"))["historias"]
    prs = {repo: merged_prs(name) for repo, name in REPOS.items()}
    dirs = {"backend": BACKEND, "frontend": Path(args.frontend)}
    rows = [evaluate(story, prs, dirs) for story in stories]
    Path(args.salida).parent.mkdir(parents=True, exist_ok=True)
    Path(args.salida).write_text(render(stories, rows), encoding="utf-8", newline="\n")
    pending = [s["clave"] for s, r in zip(stories, rows) if not r["completa"]]
    print(f"Registro escrito en {args.salida}: {len(stories) - len(pending)}/{len(stories)} con la DoD completa.")
    if args.check and pending:
        print("Sin DoD completa: " + ", ".join(pending))
        sys.exit(1)


if __name__ == "__main__":
    main()
