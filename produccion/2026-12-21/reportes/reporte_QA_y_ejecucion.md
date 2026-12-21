# Reporte de ejecución y control de calidad · 21-12-2026

## Repositorio revisado
- `main` no tiene cambios desde el 16-12. No hay inventario, fotos de producto, video nuevo, estadísticas ni fecha del Closet Sale.
- La rama `claude/zealous-gates-7u8xmt` se puso al día con `claude/zealous-gates-pmvkwt` (fast-forward), que reúne las producciones del 17 al 20-12 y `FEEDBACK.md`.
- Los originales se leyeron desde los ZIP extraídos en una carpeta temporal. No se modificó ningún original, ni el manual, ni `FEEDBACK.md`.

## Entregables
| Tipo | Cant. | Detalle | Estado |
|---|---|---|---|
| Reels | 3 | MP4 H.264 1080×1920, 30 fps, AAC · R1 17,0 s (11,8 MB) · R2 16,0 s (8,5 MB) · R3 21,7 s (15,7 MB) | REVISIÓN |
| Portadas | 3 | JPG 1080×1920 | REVISIÓN |
| Historias | 8 (+5 guías de stickers) | JPG 1080×1920 · 7 de 8 sin personas | REVISIÓN |
| Captions, hashtags, CTA y respuesta de DM | 3 | `captions/` | Listo |
| Stickers y cronograma | 1 | `instrucciones/` | Listo |
| Estrategia | 1 | `estrategia/` | Listo |

## QA
- [x] Revisé los 3 reels completos en hojas de contacto a 2 fps (R2 con la previsualización del mismo código).
- [x] **Corregido en la revisión:** la pregunta 4 del R3 recortaba el torso a lo ancho. Ahora muestra el cuerpo entero reducido sobre navy. Los planos del bajo del vestido (R1, plano 3, y R3, pregunta 1) se bajaron a la altura de la rodilla. La Portada 1 pasó de plano medio a cuerpo entero reducido.
- [x] Movimiento real: el clip aprobado interpolado a 72 fps. Técnicas nuevas: revelado de color, pantalla dividida en dos tiempos, congelado con marco y ventanas con marco por ocasión. No aparecen manos deformes, caras que cambien ni ropa que mute.
- [x] Identidad: hay una sola modelo, la del clip aprobado, y no se generó ningún rostro nuevo. **Valentina, Coque y las modelos del banco no aparecen**, porque no hay video aprobado de ellos y no se pueden gastar créditos.
- [x] Precios y condiciones: solo lo que confirma el manual ($22.000 por prenda de segunda mano, las nuevas con su precio, DM con código, reserva de 5 min, Nequi, Interrapidísimo). El costo y el tiempo de envío se remiten al DM. No hay descuentos, fechas, unidades ni testimonios inventados. La H7 es una encuesta de interés: no anuncia ninguna fecha.
- [x] No aparecen «lujo», «premium» ni «exclusivo». Todas las piezas con la modelo llevan «Visualización con IA».
- [x] Las fuentes son Playfair Display y Jost, con la paleta navy, cielo y marfil y el logo PNG original. Los textos no se superponen.
- [x] Audio: música y efectos originales sintetizados. R1 -13,7 LUFS / -1,0 dBFS · R2 -14,6 / -0,9 · R3 -13,5 / -0,9.
- [x] Ortografía revisada. No hay datos personales, número de Nequi ni credenciales.

## Limitaciones
1. **Es el cuarto día con el mismo clip de 5 s.** Con técnicas nuevas se evita repetir los cortes, pero la audiencia ve el mismo look. Hace falta video nuevo.
2. **0 créditos gastados**, como pide FEEDBACK.md.
3. Sin inventario, el contenido es de marca, educativo y de captación de demanda (DM «31»).
4. Sin estadísticas, los horarios son una hipótesis.

## Reproducibilidad
Igual que el 20-12, con `produccion/herramientas/reels_2026-12-21.py` y `estaticos_2026-12-21.py` (`VC_ASSETS`, `VC_CLIP`).
