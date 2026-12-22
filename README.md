# LINK Estudio de video — 22/12/2026

Publicación: https://link-estudio-video.gonzalogaraymunoz.workers.dev/

Worker: link-estudio-video. KV: LINK_ESTUDIO_VIDEO_ENVIOS (binding VIDEO_KV). Sin R2 ni Containers.

## Secretos (no guardar valores en GitHub)
- Cloudflare Worker: LINK_VIDEO_API_TOKEN (Bearer de navegador e Instinct); GITHUB_TOKEN (fine-grained PAT, repo LINK-VIDEO-FACTORY, Actions write); LINK_VIDEO_RENDER_TOKEN (clave de callback dedicada); SLACK_BOT_TOKEN (opcional, chat:write y acceso a C0CUS7U2P4Z).
- GitHub Actions: LINK_VIDEO_RENDER_TOKEN debe coincidir con el del Worker. No usar el token maestro en Actions.
- En el navegador: Conectar token; conserva el token en sessionStorage, no en proyecto.json. Para recuperar o compartir acceso, reemplazar secret en Cloudflare y configurar Instinct por canal seguro.

## API
Authorization: Bearer <token>
- POST /api/envios: proyecto, etapa (1–10), instruccion, parametros, archivos [{nombre,tipo,tamano,base64}]. Para etapa 8 o 9: proyecto_json y configs.
- GET /api/envios?proyecto=<id>&estado=pendiente (o analizado, omitir estado para todos). Pagina con cursor.
- POST /api/envios/<id>/respuesta: parametros, nota, autor.
- GET /api/envios/<id>/archivo/<id archivo>: recupera base64 y metadata.
- Render: GET /api/envios/<id>/proyecto; POST /api/envios/<id>/render; POST /api/envios/<id>/resultado. Token de callback dedicado para escrituras de render.

## Límites
18 MiB de archivos originales por envío y por archivo de salida; KV 25 MiB por valor (base64). KV Free: 1 GB compartido total, 1000 escrituras y 1000 listas/día, 100000 lecturas/día. Consistencia eventual. No almacenar archivos personales sensibles sin autorización.

## Estado
La aplicación mantiene 10 etapas y previa local. Se guarda primero el envío. Slack queda no_configurado si no hay credencial. Render en cola únicamente si GitHub acepta el dispatch. Sin GITHUB_TOKEN no se dispara: error visible. El workflow reutiliza la composición Canvas, produce MP4 con ffmpeg y devuelve los videos/portadas; si resultado supera 18 MiB, informa error y debe reducirse duración o resolución. No se ha verificado el workflow de punta a punta sin las credenciales.
