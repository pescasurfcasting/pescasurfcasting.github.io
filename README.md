# Pesca Surfcasting

Web estática (HTML y CSS, sin dependencias) para GitHub Pages.

## Publicar
1. Sube TODO el contenido de esta carpeta a un repositorio de GitHub.
2. Settings, Pages, Deploy from a branch, rama main, carpeta / (root).
3. Dominio propio (recomendado): Settings, Pages, Custom domain.

## Antes de publicar: cambia TU-DOMINIO.com
En todos los archivos aparece `https://TU-DOMINIO.com` (enlaces canónicos, sitemap, imágenes para redes). Sustitúyelo por tu dirección real con buscar y reemplazar.
Si usas github.io, pon `https://USUARIO.github.io/NOMBRE-DEL-REPO`.

## Google
- Alta en Google Search Console y envía `https://TU-DOMINIO.com/sitemap.xml`.

## AdSense
- Cuando te aprueben, pega su script en el `<head>` de cada página y el código de anuncio dentro de los `<div class="ad-slot">` (están vacíos y ocultos hasta entonces).
- Sustituye la línea de `ads.txt` por la tuya.
- En la UE necesitas un banner de consentimiento de cookies antes de mostrar anuncios personalizados.
- Revisa `privacidad/index.html` y adáptala a tu caso.

## Artículos
Cada artículo es una carpeta con su `index.html`. Para añadir uno, duplica una carpeta, edita el texto y añádelo a `sitemap.xml`.
