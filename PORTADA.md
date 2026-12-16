# Portada SafeVR

Abrí index.html o index.en.html en el navegador. Recargá para repetir el escaneo de 8 segundos. Con movimiento reducido se muestra directamente la captura. La animación se pausa en pestañas ocultas y fuera de pantalla.

Los archivos scan.css y scan.js controlan el encuadre, el menú móvil y el efecto Canvas. El navegador elige una sola composición. Los pósteres tienen las dimensiones de las capturas originales. La sombra se aplica en CSS.

- Escritorio 640 × 360. wide.webp 60 994 bytes y wide-scan.webp 66 340 bytes.
- Móvil hasta 700 px, 360 × 450. mobile.webp 44 952 bytes y mobile-scan.webp 49 144 bytes.

Para volver a exportar los WebP instalá Pillow con python -m pip install Pillow y ejecutá desde la raíz python tools/scan.py "C:/ruta/a/capturas" con los PNG originales terminados en 10_37_09.png y 10_37_13.png. Para cambiar de encuadre revisá también guide, ground y axis en scan.js.

El ZIP contiene solo los cambios. Para integrarlos en la versión base 3a712d4 conservá la estructura de carpetas. Si la web cambió desde esa versión, combiná los cambios de ambos HTML antes de publicar.

La visualización simula LiDAR a partir de imágenes 2D y planos de profundidad aproximados. No contiene mediciones reales.
