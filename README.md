# NutriPlan DV v5

## Novedades
- Catálogo ampliado a 120 alimentos de consumo habitual en Argentina.
- Medición opcional por unidad para alimentos con equivalencia comestible definida (por ejemplo, huevo mediano = 50 g sin cáscara, rodaja de pan = 25 g).
- En la carga de una comida se puede elegir la unidad nutricional base (g/ml) o la unidad de consumo (huevo, rodaja, pote, vaso, etc.).
- Los cálculos y el PDF convierten automáticamente unidades a su peso/volumen de referencia.
- Al importar el catálogo, los alimentos existentes no se reemplazan; solamente se completa la equivalencia por unidad cuando faltaba. Se agregan los alimentos nuevos.
- Se conserva IndexedDB y la estructura de datos de v4. No se borran alumnos, planes ni perfil.

## Actualización
1. Hacer una copia de seguridad desde NutriPlan DV antes de actualizar.
2. Reemplazar los archivos de GitHub Pages por los de este ZIP, conservando la carpeta `icons`.
3. Esperar a que GitHub Pages publique los cambios.
4. Abrir la aplicación con conexión y recargar. Si sigue apareciendo la versión anterior, cerrar la PWA y volver a abrirla; el service worker usa una caché nueva v5.
5. En Alimentos > Importar catálogo, seleccionar `catalogo-alimentos-v1.json`.
6. Confirmar que la lista llegue a 120 alimentos.

## Importante sobre los valores
Los valores son referencias genéricas por 100 g/100 ml de porción comestible. Las equivalencias de unidades son pesos medios aproximados; el peso real cambia por tamaño y marca. Para alimentos comerciales, priorizar el rótulo del producto específico.


## v6 - cantidades y unidades en planes
- Al agregar un alimento se puede elegir gramos/ml o unidad cuando existe equivalencia.
- La ventana muestra equivalencia de peso y macros en tiempo real.
- Los alimentos agregados se pueden editar para ajustar cantidades sin eliminarlos.
- El PDF muestra también la equivalencia de peso para porciones por unidad.
- Las equivalencias son estimaciones domésticas; validar productos comerciales con su etiqueta.


## v6 - cantidades y unidades en planes
- Elegir gramos/ml o unidad cuando el alimento tiene equivalencia.
- Mostrar peso equivalente y macros en tiempo real al modificar cantidad.
- Editar alimentos ya agregados sin eliminarlos.
- El PDF incluye equivalencia de peso para porciones por unidad.
- Pesos por unidad estimados; verificar etiquetas de productos comerciales.


## Versión 7
- El flujo “Agregar alimento” ahora tiene dos etapas: búsqueda dinámica por nombre y selección de cantidad/unidad.
- La segunda etapa incluye un botón para volver a la búsqueda sin perder el contexto de la comida.
- Se conservan IndexedDB, alumnos, planes, equivalencias y funciones de respaldo de la versión anterior.
