# LINK Estudio de video · 22/12/2026

Publicación: https://link-estudio-video.gonzalogaraymunoz.workers.dev/

## Decisión vigente de Gonzalo
«No, cuando llegamos a esa etapa salta la notificación en Slack donde tú tomas el caso y lo realizas con toda la instrucción que llevamos hasta ahí».

- Etapa 8: **Guardar etapa** descarga `<nombre-video>-aviso-prod-audiovisual.zip`.
- Contiene proyecto.json completo (las diez instrucciones, parámetros, archivos de entrada embebidos y análisis guardados), AVISO-SLACK.txt, archivos.json y archivos por etapa. Los textos derivados se marcan como tales.
- Usuario publica el texto y adjunta ZIP en #prod-audiovisual (C0CUS7U2P4Z), un hilo por video. Instinct realiza el render y devuelve los videos a ese hilo.
- El Worker no tiene credencial Slack ni publica el aviso. No hay webhook, dispatch, token GitHub ni render automático. El estado se registra manualmente tras confirmación: avisado, en curso, listo. Descargar ZIP no implica avisado.
- Etapas 9 y 10 contienen configuración de formatos y publicación; si todavía no están aplicadas, se incluyen los valores e instrucciones actuales señalando esa condición.

## Piezas disponibles, fuera del flujo
`motor.html`, `render.py` y `.github/workflows/render.yml` se conservan sin cambios como piezas históricas. El workflow anterior **ya no está integrado** con la aplicación y no debe ejecutarse como parte de este flujo. Sus endpoints de retorno de render están retirados.

## Archivo KV opcional
El Worker conserva LINK_ESTUDIO_VIDEO_ENVIOS y el token existente LINK_VIDEO_API_TOKEN solo para consultar y archivar etapas distintas de 8. El ZIP local funciona sin token. No se añadieron credenciales, servicios ni almacenamiento R2.

## Ajuste de Gonzalo · 22/12/2026
«La estética es horrible, acércate a link digital. Además de los textos en las experiencias también son horribles, en cada casilla debes dejar el espacio para que cuando tú tomes toda la información sea fácil generar todo.» (Fuente: encargo de Gonzalo en INSTINTO.)

- Identidad LINK Digital: papel #FBF9F9, tinta #1B1C1C, Space Grotesk e Inter, líneas finas y botones píldora.
- Diez etapas conservadas, con las descripciones de Gonzalo y paneles de salida Instinct: vacío, pendiente, analizado; parámetros, nota, correcciones editables sin volver a analizar. Los parámetros reconocidos actualizan el proyecto; el resto permanece en la respuesta exportada.
- La respuesta Instinct es independiente del estado operativo de render. No se declara aviso, análisis ni render realizado sin confirmación. No se modificaron motor, workflow, bindings ni credenciales.

## Flujo de entrada simplificado · 22/12/2026
Fuente: instrucción de Gonzalo en INSTINTO: subir archivos y links e introducir conceptos para que Instinct construya el esquema.

- Etapas 1–7, 9 y 10: Material (archivos múltiples), Links (URLs sin abrir ni verificar) y La idea. Guardar etapa persiste localmente, con archivo KV opcional ya existente; no interpreta ni recalcula el esquema.
- Parámetros técnicos anteriores en desplegable cerrado. Estado de esquema: sin material, listo para Instinct, con esquema. Las respuestas reales y las correcciones se conservan, los valores compatibles alimentan los campos técnicos; los demás se incluyen en el contrato.
- Etapa 8 hereda el caso. Guardar etapa descarga el mismo ZIP con proyecto.json, archivos.json, AVISO-SLACK.txt, originales por etapa y MATERIAL-POR-ETAPA.txt. Publicación manual en #prod-audiovisual, un hilo por video, sin credencial Slack.
- No se agregaron servicios, credenciales ni ejecución automática de render. El workflow y motor no se modificaron.

## Corrección · 22/12/2026
Fuente: encargo de Gonzalo en INSTINTO: «Guardar corrección» debe guardar en el proyecto local sin token ni servidor; el webhook queda descartado y el aviso lo pone Instinct cuando toma el caso.

- Guardar corrección persiste en IndexedDB el esquema y la nota de cada etapa, sin confirmación adicional, y admite campo = valor por línea o separado por barras. Los valores técnicos válidos se aplican; si el mapeo falla se conserva el esquema y se indica el error.
- Se retiran campo, botón, configuración y endpoints automáticos de webhook. Se mantiene la entrega manual con el ZIP y un hilo por video. Las diez etapas, la previa, el archivo KV opcional y el motor no se modifican.
- Verificado en producción: guardado de la etapa 1, persistencia al recargar, descarga ZIP y lectura de proyecto.json con estado analizado, cuatro valores y nota de prueba. No se publicó ningún aviso.
