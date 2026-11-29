# Definición de Hecho (DoD) y PR obligatorio (TE-186)

Responde a los hallazgos **H01, H02 y H03** de la evaluación del Sprint 3: el estado «Listo» de Jira debe coincidir con la Definición de
Hecho, y la evidencia de cada historia debe poder reconstruirse sin ambigüedad. Según la Guía de Scrum (2020), un elemento que no cumple la
DoD no forma parte del incremento: vuelve al Product Backlog.

## La regla

**Una historia sin PR revisado no pasa a «Listo».** Una historia está hecha cuando cumple todo lo siguiente:

| # | Criterio | Evidencia |
|---|---|---|
| 1 | Los criterios de aceptación de Jira se cumplen | Descripción de la historia y su sección en [módulos](../modulos.md) |
| 2 | Tiene pruebas automáticas, incluidos casos negativos, y la suite pasa | Módulos de prueba en el [registro](registro-de-aceptacion.md); CI en verde |
| 3 | Entra por **PR propio** a `pruebas`, con la clave TE en el título | Número del PR |
| 4 | El PR está **revisado por alguien distinto del autor**, que lo aprueba en GitHub antes de fusionar | Aprobación en el PR |
| 5 | El CI pasa: backend (linter, migraciones, OpenAPI, cobertura, docs, PostgreSQL) y frontend (lint, pruebas, build, auditoría) | Checks del PR |
| 6 | Pasa a `main` por PR con título y descripción, y Render lo despliega | PR a `main` y despliegue |
| 7 | Se verifica en producción (URL públicas y base `texcore-prod`) | Nota de verificación |
| 8 | La documentación técnica y de usuario está al día (`mkdocs build --strict`) | Páginas actualizadas |
| 9 | No sube atajos de desarrollo: tokens o usuarios simulados, claves o datos simulados | Revisión del diff |
| 10 | El PO la acepta con fecha | Columna «Aceptación PO» del [registro](registro-de-aceptacion.md) |

El [registro de aceptación](registro-de-aceptacion.md) se genera con `python tools/dod/registro.py` y muestra, historia por historia, qué
criterio falta. Con `--check` el comando falla si alguna historia no cumple la DoD completa.

## Cómo se garantiza

- **Plantilla de PR** (`.github/pull_request_template.md` en los dos repositorios): cada PR trae la lista de la DoD para marcar.
- **Protección de ramas** en `main` y `pruebas` de los dos repositorios: regla «DoD main y pruebas», activa desde el 28/11/2026
  (la configuró el dueño de los repositorios). Exige:
    - PR obligatorio, sin push directo;
    - al menos una aprobación, que se descarta si llegan cambios nuevos;
    - CI en verde;
    - ninguna excepción para administradores.
- **Revisión por pares:** quien revisa no puede ser el autor (GitHub no permite aprobar el PR propio). La sincronización de `pruebas` con
  `main` también entra por PR.
- **Historias anteriores:** ningún PR fusionado tiene aprobación en GitHub y un PR ya fusionado no se puede aprobar. Por eso la revisión
  de las historias de los Sprints 3 y 4 se documenta en [revisión retroactiva](revision-retroactiva.md), siempre a cargo de alguien
  distinto del autor.
