# Reporte de ejecución y control de calidad · 25-12-2026

**Estado: en revisión, pendiente de la aprobación de Valentina.** Rama `claude/zealous-gates-4wd1y6`, que incluye todo lo del 24-12. No se modificó ningún original.

| Tipo | Cant. | Detalle |
|---|---|---|
| Reels | 3 | 1080×1920, 30 fps, H.264/AAC · 17,2 s, 18,5 s y 18,4 s · 5 a 7 MB |
| Portadas | 3 | JPG 1080×1920 |
| Historias | 8 (+4 guías) | JPG 1080×1920 |

## Revisión
- [x] Los tres MP4 se decodificaron completos sin errores ni cuadros negros. Se miraron 2 cuadros por segundo, en miniatura; no se vieron en tiempo real.
- [x] Las prendas conservan forma, color y detalles de la foto. En las fotos oscuras (blusas y conjuntos amarillo y rojo) se subió la luz de toda la imagen.
- [x] Corregido: franja negra en H2, texto sobre los botones en H3 y zona del sticker sobre la mano en H5.
- [x] Los textos no tapan otros textos. En los conjuntos amarillo y rojo, y en el primer plano de la camisa, el texto va sobre la tela.
- [x] $22.000 aparece solo como segunda mano del Closet Sale. Sin descuentos, unidades, plazos de entrega ni testimonios inventados.
- [x] Volumen de unos -14 LUFS. «Deck the Halls» es melodía tradicional de dominio público; lo demás es original. La guitarra se sintetizó por código. **No se pudo escuchar: conviene oírla antes de publicar.**

## Lo que no cumple el encargo
1. No salen Valentina, Coque ni modelos: `FEEDBACK.md` pide no usar más a la modelo de IA y no gastar créditos, y no hay video real de ellos.
2. Es movimiento aplicado a fotos de la tienda, no video grabado. Son las mismas 8 prendas desde el 23-12.
3. No se verificó disponibilidad, talla ni precio de ninguna prenda: no hay inventario.
4. ElevenLabs está en 0 créditos (se renuevan el 15-01-2027). Créditos usados hoy: 0.

## Reproducir
Igual que el 24-12, con `produccion/herramientas/diaria_2026-12-25.py`.
