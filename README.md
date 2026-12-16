# SafeVR — sitio web v1.1 SEO

Sitio estático sin dependencias ni servidor de formularios. Subir el contenido de esta carpeta a la raíz de un repositorio público SafeVR y activar Settings > Pages > Deploy from a branch > main > /(root).

URL prevista: https://mpiccolidev.github.io/SafeVR/ (si se usa esa cuenta y nombre exacto).

- Privacy Policy: privacy.html
- External Support Link: support.html
- Terms of Service: terms.html
- English pages: index.en.html, privacy.en.html, support.en.html, terms.en.html.
- Downloadable Spanish PDFs: docs/SafeVR_Manual_de_usuario.pdf, docs/SafeVR_Ficha_instructor.pdf, docs/SafeVR_Guia_comercial.pdf.
- Downloadable English PDFs: docs/SafeVR_User_Manual.pdf, docs/SafeVR_Instructor_Form.pdf, docs/SafeVR_Sales_Guide.pdf.
- Complete development artbook: 124 pages, 31 MB, linked from the download card to the publicly accessible original in the project Drive folder. The card recommends a PC and Wi-Fi.
- New gallery images in `assets/gallery/` are extracted directly from `SafeVR_Artbook_actualizado.pdf` supplied in the project Drive folder. Source pages: `guia_actual` 80, `equipo_actual` 86, `acceso_actual` 101, `incendio` 106, `auto_elevador` 107, `dron_inspeccion` 109, `inspeccion_aerea` 110, `tanque_actual` 105, `resultado` 124. Converted to WebP for the site.

To update the English pages after editing Spanish copy, run `python3 tools/build_english.py` (requires `lxml`). The builder stops if new visible text lacks a translation. The theme and ES/EN selectors are shared by all four pages; the English support form also produces an English report.

Antes de publicar o presentar a Meta: confirmar responsable institucional, correos, derechos sobre imágenes y tratamiento real de datos de la build (SDK, tracking, reportes, almacenamiento, telemetría y servicios); aprobar textos legales. La política y términos se entregan como borradores. Soporte reutiliza vrlab.cys@gmail.com, privacidad info@cyssa.com.ar, sujetos a aprobación para SafeVR. El formulario no envía automáticamente: mailto, copiar y TXT. Probar las tres alternativas en PC, móvil y navegador Quest. No subir APK, keystore, secretos o fuentes privadas a este repositorio público.

## SEO y video
- Canonical, Open Graph, JSON-LD, favicon y sitemap.xml. El sitemap incluye la home en español e inglés. Páginas legales y soporte públicas con noindex,follow; no bloquear su rastreo. No se incluye robots.txt porque GitHub Pages sirve este sitio en un subdirectorio y robots.txt solo funciona en la raíz del host.
- Confirmar URL pública exacta (incluyendo mayúsculas) antes de publicar; si cambia, actualizar canonical, Open Graph, JSON-LD y sitemap.
- En Google Search Console, propiedad de prefijo https://mpiccolidev.github.io/SafeVR/, enviar sitemap.xml e inspeccionar la home y solicitar indexación. Conservar el archivo HTML de verificación existente en GitHub.
- El video de evaluación se aloja localmente en fragmentos dentro de assets/evaluacion y se carga a pedido.
- Los videos de YouTube "Safe VR - Visitas" y "Safe VR - Tareas" se cargan con `youtube-videos.js` solo al pulsar reproducir; cada uno incluye un enlace directo a YouTube. La política de privacidad informa sobre el reproductor externo.
