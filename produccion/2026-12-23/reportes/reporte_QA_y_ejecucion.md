# Reporte de ejecución y control de calidad · 23-12-2026

**Estado: en revisión, pendiente de la aprobación de Valentina.** Rama `claude/zealous-gates-u35fpd`, que parte de la producción del 21-12. No se modificó ningún original.

| Tipo | Cant. | Detalle |
|---|---|---|
| Reels | 3 | 1080×1920, 30 fps, H.264/AAC · 14,2 s, 18,0 s y 20,8 s · 10 a 14 MB |
| Portadas | 3 | JPG 1080×1920 |
| Historias | 8 (+4 guías) | JPG 1080×1920, sin modelos |

## Revisión
- [x] Los tres MP4 finales se revisaron en muestras de 3 cuadros por segundo, más cuadros sueltos a mayor tamaño. No se reprodujeron en tiempo real.
- [x] **Corregido:** la cámara lenta cortaba la tela y las piernas. El cuerpo va ahora con cuadros originales a velocidad natural.
- [x] **Corregido:** el clip marca el busto a través del vestido. Hoy no aparece esa zona: solo rostro, vestido de la cintura hacia abajo y bolso. **Los reels del 17 al 21-12 sí tienen planos de cuerpo entero; revísalos antes de publicarlos.**
- [x] **Corregido:** textos que tapaban el rostro y el numeral, y el fondo del juego, que ahora es fijo para evitar destellos.
- [x] Precio y proceso de compra según el manual. Sin descuentos, unidades, plazos ni testimonios inventados. El chat lleva «Conversación de ejemplo».
- [x] Avisos de IA en los planos con la modelo, ortografía y logo original.
- [x] Audio medido: R1 -15,7 LUFS, R2 -15,5, R3 -14,3; picos bajo -0,9 dBTP. Música y efectos sintetizados por código. **No se pudo escuchar: conviene oírlo antes de publicar.**

## Lo que no cumple el encargo
1. No aparecen Valentina, Coque ni las modelos del banco: no hay video aprobado de ellos. La modelo es la del clip aprobado el 17-12.
2. No se muestran prendas a la venta: no hay inventario.
3. Es el quinto día de reels con el mismo clip de 5 s.
4. Créditos de ElevenLabs: 0 gastados hoy; la cuenta tiene el cupo agotado.

## Reproducir
Pasos en el reporte del 20-12; guiones `produccion/herramientas/reels_2026-12-23.py` y `estaticos_2026-12-23.py`.
