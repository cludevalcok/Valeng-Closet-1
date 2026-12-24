# Reporte de ejecución y control de calidad · 24-12-2026

**Estado: en revisión, pendiente de la aprobación de Valentina.** Rama `claude/zealous-gates-ncohrq`, que parte de la del 23-12. No se modificó ningún original.

| Tipo | Cant. | Detalle |
|---|---|---|
| Reels | 3 | 1080×1920, 30 fps, H.264/AAC · 18,4 s, 18,1 s y 19,0 s · 6 a 7 MB |
| Portadas | 3 | JPG 1080×1920 |
| Historias | 8 (+4 guías) | JPG 1080×1920 |

## Revisión
- [x] Los tres MP4 se decodificaron completos sin errores ni cuadros negros. Se miraron 2 cuadros por segundo y algunos a mayor tamaño; no se vieron en tiempo real.
- [x] Las prendas conservan forma, color y detalles de la foto. En las fotos oscuras (blusas y conjuntos amarillo y rojo) se subió la luz de toda la imagen.
- [x] Corregido: franjas negras en H2 y H6, prendas cortadas en H6 y un texto sobre la mano en la portada 3.
- [x] Los textos no tapan otros textos. En los conjuntos amarillo y rojo, y en el primer plano del negro, el texto va sobre la tela porque la prenda ocupa todo el alto.
- [x] $22.000 aparece solo como segunda mano del Closet Sale. Sin descuentos, unidades, plazos ni testimonios inventados.
- [x] Volumen ajustado a unos -14 LUFS. «Noche de paz» (1818) y «Jingle Bells» (1857) son de dominio público; la guitarra se sintetizó por código. **No se pudo escuchar: conviene oírla antes de publicar.**

## Lo que no cumple el encargo
1. No salen Valentina, Coque ni modelos: `FEEDBACK.md` pide no usar más a la modelo de IA, y no hay video real ni autorización para animarlos.
2. Es movimiento aplicado a fotos de la tienda, no video grabado. Son las mismas 8 prendas del 23-12.
3. No se verificó disponibilidad, talla ni precio de ninguna prenda: no hay inventario.
4. Créditos usados: 0.

## Reproducir
Fotos: rama `ia-insumos-2026-12-17`. Máscaras: `produccion/herramientas/mascaras_prendas/`. `VC_ASSETS` es la carpeta con `01_identidad/fuentes`.
`VC_ASSETS=… VC_PRENDAS=…/ia-insumos VC_MASK=… python3 produccion/herramientas/diaria_2026-12-24.py <salida> 1 2 3 fijas`
