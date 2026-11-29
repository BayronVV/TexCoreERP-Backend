## Historia
<!-- Clave de Jira en el título del PR (p. ej. «TE-169: …»). Solo las claves de lo que se implementa. -->
TE-

## Qué cambia


## Cómo se probó


## Definición de Hecho
- [ ] Cumple los criterios de aceptación de la historia en Jira
- [ ] Pruebas automáticas nuevas o actualizadas, con casos negativos; la suite pasa en local
- [ ] CI en verde (linter, migraciones, OpenAPI, cobertura, `mkdocs --strict` y PostgreSQL)
- [ ] Migraciones revisadas y compatibles con la base desplegada (o «sin migraciones»)
- [ ] Documentación técnica y de usuario al día (`docs/`)
- [ ] Sin atajos de desarrollo: ni tokens o usuarios simulados, ni claves, ni datos simulados, ni URL locales
- [ ] Revisado y aprobado por alguien **distinto del autor**
- [ ] Tras pasar a `main`: verificado en producción y fila completa en `docs/gestion/registro-de-aceptacion.md`

## Al desplegar
<!-- Migraciones, variables de entorno nuevas u orden de despliegue (backend antes que frontend). -->
