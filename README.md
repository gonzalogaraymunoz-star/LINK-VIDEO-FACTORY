# LINK Estudio de video · 22/12/2026

Publicación: https://link-estudio-video.gonzalogaraymunoz.workers.dev/

## Decisión vigente de Gonzalo
«No, cuando llegamos a esa etapa salta la notificación en Slack donde tú tomas el caso y lo realizas con toda la instrucción que llevamos hasta ahí».

- Etapa 8: **Preparar aviso** descarga `<nombre-video>-aviso-prod-audiovisual.zip`.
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
