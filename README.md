# NutriPlan DV — PWA offline v3

Actualizaciones de esta versión:
- La interfaz utiliza el término **alumnos** en lugar de pacientes, manteniendo la compatibilidad con los datos locales ya guardados.
- Al agregar una comida se puede elegir dónde insertarla dentro del plan.
- Cada comida tiene controles para moverla hacia arriba o hacia abajo; el orden se conserva al guardar y al exportar el PDF.
- Se mantienen las funciones de v2: unidades y referencias configurables, cálculos nutricionales, duplicación de planes, perfil profesional, PDF y respaldos.

## Actualización desde v2
Subí y reemplazá los archivos del repositorio GitHub por los de esta versión, conservando la carpeta `icons`. Los datos locales existentes se mantienen porque la base de datos conserva el mismo nombre y estructura. Al actualizar el Service Worker se descargan los recursos nuevos.

## Importante
Los datos permanecen en el almacenamiento local del navegador. Exportá respaldos periódicamente. La exportación PDF utiliza el diálogo de impresión de Chrome.
