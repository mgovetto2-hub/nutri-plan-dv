# NutriPlan DV — PWA offline v2

Incluye lo de v1 y agrega:
- Unidad de medida por alimento: gramos, mililitros o unidades.
- Cantidad de referencia configurable; macros calculados proporcionalmente a esa referencia.
- Edición del nombre y paciente asociado a un plan.
- Duplicación de planes para reutilizarlos como plantilla.
- Datos del profesional configurables e impresos en el PDF.
- Respaldo JSON que incluye datos del profesional.

## Probar localmente
En la carpeta del proyecto ejecutar `python -m http.server 8080` y abrir `http://localhost:8080` en Chrome.

## Instalar en Android
Se necesita servir los archivos desde HTTPS. Abrir la URL en Chrome Android, elegir Instalar aplicación y abrirla una vez con Internet para cachear los recursos. Luego se puede probar el modo avión.

## Importante
Los datos permanecen en el almacenamiento local del navegador. Exportá respaldos regularmente. La exportación PDF utiliza el diálogo de impresión de Chrome (Guardar como PDF). Esta versión debe probarse en el dispositivo real antes de uso profesional habitual.
