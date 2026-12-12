# NutriPlan DV v8

## Novedades de v8
1. Resumen nutricional en tiempo real por comida y total del plan, con objetivos diarios configurables.
2. Reemplazos de alimentos: calcula cantidades aproximadas usando los macros del alimento elegido y muestra alternativas disponibles en el catálogo.
3. Ficha ampliada del alumno: fecha de nacimiento, sexo opcional para estimación energética, altura, peso, medidas y observaciones. Historial de mediciones con gráfico de evolución del peso.
4. Plantillas reutilizables: guardar planes completos o comidas individuales y crear un plan nuevo desde una plantilla.
5. Calculadora de metabolismo basal y gasto energético estimado mediante Mifflin-St Jeor, con factor de actividad seleccionable y macros iniciales editables.
6. PDF mejorado: ficha del alumno, datos profesionales, objetivos, comidas, cantidades y resumen nutricional.

## Actualización desde v7
- Antes de actualizar, exportar un respaldo desde Ajustes > Copias de seguridad.
- Extraer el ZIP y subir el CONTENIDO de la carpeta `nutri_v7` a la raíz del repositorio GitHub Pages, reemplazando los archivos existentes. No subir la carpeta como subdirectorio.
- Conservar `icons` y los archivos del catálogo.
- Esperar a que GitHub Pages publique los cambios y abrir la PWA con conexión para que descargue la caché `nutriplan-dv-v8`.
- Los stores existentes `patients`, `foods` y `plans` se conservan. La actualización agrega `assessments` y `templates` mediante IndexedDB versión 2.
- Los respaldos v8 incluyen los cinco stores. Se admite restaurar respaldos v7; en ese caso el historial y las plantillas quedan vacíos.

## Consideraciones nutricionales
- Las equivalencias de alimentos son aproximaciones matemáticas basadas en los valores cargados en el catálogo. No son equivalencias clínicas exactas.
- La calculadora ofrece una estimación, no una prescripción. Revisar el factor de actividad y ajustar según evaluación profesional, evolución y contexto individual.
- Los datos permanecen en el dispositivo; no hay cuentas, backend ni sincronización. Exportar respaldos periódicos.
