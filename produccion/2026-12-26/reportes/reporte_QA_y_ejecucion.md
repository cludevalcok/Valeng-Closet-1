# Reporte de ejecución y control de calidad · 26-12-2026

**Estado: en revisión, pendiente de la aprobación de Valentina.** Rama `claude/zealous-gates-dk8k00`, que incluye todo lo anterior. No se modificó ningún original.

| Tipo | Cant. | Detalle |
|---|---|---|
| Reels | 3 | 1080×1920, 30 fps, H.264/AAC · 17,2 s, 16,6 s y 19,8 s · 6 a 7 MB |
| Portadas | 3 | JPG 1080×1920 |
| Historias | 8 (+4 guías) | JPG 1080×1920 |

## Revisión
- [x] Los tres MP4 se decodificaron completos, sin cuadros negros. Se miraron 2 cuadros por segundo, en miniatura; no se vieron en tiempo real.
- [x] Las prendas conservan forma, color y detalles de la foto. En las fotos oscuras (blusas y conjuntos amarillo y rojo) se subió la luz de toda la imagen.
- [x] Corregido: la adivinanza de la H6 era muy obvia, el sticker de la H5 tapaba la prenda y los textos de las portadas 1 y 3 tocaban la mano.
- [x] Los textos no tapan otros textos. En los conjuntos amarillo y rojo, y en el primer plano de la blusa negra, el texto va sobre la tela.
- [x] $22.000 aparece solo como segunda mano del Closet Sale. En el reel 3 está como pregunta («¿es segunda mano?… ¿es nueva?…»), para no darle ese precio a una prenda sin ficha.
- [x] Sin descuentos, unidades, plazos de entrega ni testimonios inventados.
- [x] Volumen de -14 LUFS, picos bajo -1,9 dBFS. «Auld Lang Syne» es melodía tradicional de dominio público; lo demás es original. La guitarra se sintetizó por código. **No se pudo escuchar: conviene oírla antes de publicar.**

## Lo que no cumple el encargo
1. No salen Valentina, Coque ni modelos: `FEEDBACK.md` pide no usar más a la modelo de IA y no gastar créditos, y no hay video real de ellos.
2. Es movimiento aplicado a fotos de la tienda, no video grabado. Son las mismas 8 prendas desde el 23-12.
3. No se verificó disponibilidad, talla ni precio de ninguna prenda: no hay inventario.
4. Créditos usados hoy: 0. No se consultó el saldo.

## Reproducir
Igual que el 24-12, con `produccion/herramientas/diaria_2026-12-26.py`.
