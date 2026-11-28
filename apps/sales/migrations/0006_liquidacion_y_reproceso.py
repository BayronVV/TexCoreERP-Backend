"""Venta de remate de marras (TE-169): marca `es_marra` en la línea de factura.

En SQLite, agregar una columna reconstruye la tabla y falla si una vista la usa (`reportes_mv_ventas_referencias`, que en SQLite es
una vista normal). Por eso, solo en SQLite, la vista se guarda, se quita antes del cambio y se vuelve a crear igual después. En
PostgreSQL es un `ADD COLUMN` que no toca la vista materializada.
"""
from django.db import migrations, models

VIEW = "reportes_mv_ventas_referencias"
_saved = {}


def drop_dependent_view(apps, schema_editor):
    if schema_editor.connection.vendor != "sqlite":
        return
    with schema_editor.connection.cursor() as cursor:
        cursor.execute("SELECT sql FROM sqlite_master WHERE type = 'view' AND name = %s", [VIEW])
        row = cursor.fetchone()
        if row:
            _saved[VIEW] = row[0]
            cursor.execute(f"DROP VIEW {VIEW}")


def restore_dependent_view(apps, schema_editor):
    if schema_editor.connection.vendor != "sqlite" or VIEW not in _saved:
        return
    with schema_editor.connection.cursor() as cursor:
        cursor.execute(_saved.pop(VIEW))


class Migration(migrations.Migration):

    dependencies = [
        ('sales', '0005_libros_solo_insercion'),
    ]

    operations = [
        migrations.RunPython(drop_dependent_view, restore_dependent_view),
        migrations.AddField(
            model_name='detalleventa',
            name='es_marra',
            field=models.BooleanField(default=False, help_text='Venta de remate: sale del stock de liquidación, sin piso de costo (TE-169)'),
        ),
        migrations.RunPython(restore_dependent_view, drop_dependent_view),
    ]
