# Reporte de ejecución y control de calidad · 20-12-2026

## Repositorio revisado
- `main` no tiene cambios desde el 16-12. No hay inventario, fotos de producto, estadísticas ni fecha del Closet Sale.
- Se fusionaron en `claude/zealous-gates-pmvkwt` las ramas del 17-12 (`glsd2m`, con **FEEDBACK.md de Valentina**), del 18-12 y del 19-12, para que todo el archivo quede en una sola rama.
- Los originales se leyeron desde los ZIP extraídos en una carpeta temporal. No se modificó ningún original, ni el manual, ni `FEEDBACK.md`.

## Entregables
| Tipo | Cant. | Detalle | Estado |
|---|---|---|---|
| Reels | 3 | MP4 H.264 1080×1920, 30 fps, AAC 192k · R1 17,0 s · R2 22,7 s · R3 18,0 s · 12–15 MB | REVISIÓN |
| Portadas | 3 | JPG 1080×1920 | REVISIÓN |
| Historias | 8 (+6 guías de stickers) | JPG 1080×1920 | REVISIÓN |
| Captions, hashtags, CTA y respuesta de DM | 3 | `captions/` | Listo |
| Stickers y cronograma | 1 | `instrucciones/` | Listo |
| Estrategia | 1 | `estrategia/` | Listo |

## QA
- [x] Revisé los 3 reels finales completos con hojas de contacto a 2 fps sacadas de los MP4.
- [x] **Corregido en la revisión:** varios planos cerrados (bolso, gancho, tríptico y fondo de «Así la apartas») dejaban ver el busto del vestido de satín. Los reencuadré: los planos cerrados ahora son solo de rostro (por encima del escote), del bajo del vestido y de las manos con el bolso. El tríptico vertical pasó a ser de tres bandas horizontales. Los planos generales de cuerpo entero son los del clip aprobado.
- [x] Movimiento real: el clip aprobado se interpoló a 72 fps (cámara lenta sin saltos). En la interpolación no aparecen manos deformes, caras que cambien ni ropa que mute.
- [x] Identidad: hay una sola modelo, la del clip aprobado, y no se generó ningún rostro nuevo. **Valentina, Coque y las modelos del banco no aparecen hoy.**
- [x] Precios: solo la regla del manual ($22.000 por prenda de segunda mano; las nuevas, con su precio en cada historia). No hay descuentos, unidades, fechas, plazos de envío, testimonios ni «desde» inventados. Los pasos de compra son los del flujo confirmado del manual (DM con código, reserva de 5 minutos, Nequi, envíos nacionales).
- [x] No aparecen las palabras «lujo», «premium» ni «exclusivo». Todas las piezas con el vestido llevan el aviso «Visualización con IA / look de referencia».
- [x] Las fuentes son Playfair Display y Jost, con la paleta navy, cielo y marfil y el logo PNG original. Los textos no se superponen y quedan dentro de la zona segura.
- [x] Audio: música y efectos originales sintetizados. R1 -13,5 LUFS / -1,1 dBTP · R2 -14,2 LUFS / -2,4 dBTP (normalizado) · R3 -14,4 LUFS / -1,1 dBTP.
- [x] En la historia H1 quité una flecha que la fuente no tenía. En la Portada 3 cambié «Regalos a $22.000» por «Regalos del Closet Sale · segunda mano · $22.000 por prenda» para no dar a entender que todo cuesta eso.
- [x] Están los 3 reels, las 3 portadas y las 8 historias. No hay datos personales, número de Nequi ni credenciales.

## Limitaciones
1. **Solo hay 5 s de video real** (el clip del 17-12). Los tres reels se armaron con él usando cortes distintos, pero repetirlo otro día sería monótono. **Hace falta video nuevo** (ver `estrategia/`).
2. **0 créditos gastados**, como pide FEEDBACK.md.
3. Sin inventario, el contenido es de marca, educativo y de captación de demanda (DM «REGALO»).
4. Sin estadísticas, los horarios son una hipótesis.

## Reproducibilidad
Extrae los ZIP y arma `assets/01_identidad/{fuentes,logotipos}`. Saca los cuadros del clip a 72 fps:
`ffmpeg -i producciones/2026-12-17/prueba_video_ia/prueba_kling_editorial_5s.mp4 -vf minterpolate=fps=72:mi_mode=mci:mc_mode=aobmc:vsbmc=1 -q:v 2 f72/%04d.jpg`
Luego ejecuta `VC_ASSETS=assets VC_CLIP=f72 python3 produccion/herramientas/reels_2026-12-20.py <salida>/reels` y `... estaticos_2026-12-20.py <salida>`.
