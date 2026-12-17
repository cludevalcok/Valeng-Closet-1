# Reporte de ejecución y control de calidad · 17-12-2026

**Estado general: LISTO PARA APROBACIÓN HUMANA** (no se publicó nada: el manual v3 exige aprobación).

## Entregables
| Tipo | Cantidad | Detalle |
|---|---|---|
| Reels | 3/3 | R1 22,3 s · R2 20,5 s · R3 24,6 s, todos de 1080×1920, 30 fps, H.264 + AAC 48 kHz, −14 LUFS y menos de 25 MB |
| Historias | 8/8 | PNG de 1080×1920, más 6 guías con la zona de cada sticker |
| Portadas | 3/3 | JPG de 1080×1920 con el texto en la zona central 4:5 |
| Captions, hashtags y CTA | 3 | captions/ |
| Instrucciones de stickers y cronograma | ✔ | instrucciones_publicacion/ |
| Estrategia | ✔ | estrategia_comercial/ |

## Verificaciones hechas
- [x] Los tres MP4 se decodifican completos y sin errores (ffmpeg). Cada uno se revisó fotograma a fotograma (1 por segundo) y se corrigió en 2 rondas:
  - El texto del gancho tapaba el rostro: se movió al tercio inferior.
  - Algunos encuadres de detalle se centraban en la cadera: se cambiaron por planos con rostro visible.
  - La rejilla de votación salía de la zona segura: se reacomodó.
  - Los paneles de precios se superponían: se reacomodaron.
- [x] Identidad: se usaron solo referencias aprobadas de Valentina (CEO v4 y el banco de outfits) sin modificarlas. Hay movimiento de cámara sobre las fotos, sin regenerar rostros, así que no hay deformación.
- [x] Precios: la única cifra es $22.000 para segunda mano de la dinámica (manual v3 §1 y §12). No se atribuye precio a ropa nueva, ni hay descuentos, unidades, fechas ni testimonios inventados.
- [x] Aviso de IA en todas las piezas con imágenes generadas, y aclaración de que los looks no están a la venta.
- [x] Tipografías Playfair Display y Jost (OFL), paleta navy/sky/ivory, logo original sin modificar y textos que no se superponen.
- [x] La música y los efectos son composición original sintetizada, sin derechos de terceros.
- [x] Sin datos privados, número de Nequi, clientes ni credenciales.
- [x] Los ZIP originales quedan intactos: los recursos se extraen a una caché temporal.

## Limitaciones (para decidir)
1. **No hay inventario ni fotos reales de producto** en GitHub: hoy no se pudo mostrar ninguna prenda a la venta ni hacer un reel con oferta concreta.
2. **Animación humana con IA (imagen a video)**: no se hizo. El banco de outfits indica que «la CEO debe aprobar cada nueva escena antes de publicar o animar». Los reels usan movimientos de cámara cinematográficos (push-in, paneos, whip, zoom y flash) sobre las fotos aprobadas. Si Valentina autoriza la animación, se puede integrar en próximas ejecuciones.
3. **Coque y el casting 01–20** siguen pendientes de aprobación, así que no se usaron.
4. **Sin estadísticas**: el cronograma se basa en buenas prácticas, no en datos de la cuenta.
5. Pendientes del manual que bloquean contenido de venta: fecha y hora del Closet Sale, tarifa de envío y quién la paga, y política de cambios.

## Cómo regenerar
`python3 produccion/2026-12-17/_fuente/reels.py` y `python3 produccion/2026-12-17/_fuente/historias_portadas.py` (necesitan ffmpeg, Pillow y numpy).
