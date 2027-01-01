# Reporte de ejecución y control de calidad · 01-01-2027

**Estado: en revisión, pendiente de la aprobación de Valentina.** Rama `claude/zealous-gates-ti8xdx`, que incluye todo lo anterior. No se modificó ningún original.

| Tipo | Cant. | Detalle |
|---|---|---|
| Reels | 3 | 1080×1920, 30 fps, H.264/AAC · 16,4 s, 19,6 s y 18,7 s · 6 a 7 MB |
| Portadas | 3 | JPG 1080×1920 |
| Historias | 8 (+4 guías) | JPG 1080×1920 |

## Revisión
- [x] Los tres MP4 se decodificaron completos, sin errores ni cuadros negros. Se miraron 2 cuadros por segundo, en miniatura; no se vieron en tiempo real.
- [x] Las prendas conservan forma, color y detalles de la foto. En las fotos oscuras (blusas y conjuntos amarillo y rojo) se subió la luz de toda la imagen.
- [x] Corregido: la H2 tenía una franja negra bajo las fotos y en la H5 el texto tapaba el conjunto.
- [x] Los textos no tapan otros textos. En los conjuntos amarillo y rojo, y en el primer plano de la blusa negra, el texto va sobre la tela porque la prenda ocupa casi todo el cuadro. En la H4 el deslizador también queda sobre el leggings.
- [x] $22.000 aparece solo como segunda mano, junto a «la ropa nueva tiene su precio».
- [x] Sin descuentos, unidades, plazos de entrega ni testimonios inventados.
- [x] Volumen de -14 LUFS, picos bajo -3,8 dBFS. Música original, guitarra sintetizada por código. **No se pudo escuchar: conviene oírla antes de publicar.**

## Lo que no cumple el encargo
1. No salen Valentina, Coque ni modelos: `FEEDBACK.md` pide no usar más a la modelo de IA y no gastar créditos, y no hay video real de ellos.
2. Es movimiento aplicado a fotos de la tienda, no video grabado. Son las mismas 8 prendas desde el 23-12.
3. No se verificó disponibilidad, talla, precio ni si cada prenda es nueva o de segunda mano: no hay inventario.
4. Sin efectos de sonido: solo guitarra, por el estilo casual que pidió Valentina.
5. Créditos usados hoy: 0. No se consultó el saldo.

## Reproducir
Igual que el 24-12, con `produccion/herramientas/diaria_2027-01-01.py`. Requiere `opencv-python-headless`.
