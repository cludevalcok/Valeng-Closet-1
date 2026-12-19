# Reporte de ejecución y control de calidad · 19-12-2026

## Repositorio revisado
- `main` sincronizado: no hay commits nuevos desde las subidas del 16-12 (9 ZIP). **No hay producto, inventario ni estadísticas nuevas.**
- Se fusionó la producción del 18-12 (rama `claude/zealous-gates-oqf7nw`) en la rama de hoy, `claude/zealous-gates-ulcftv`.
- Se revisó la rama `ia-insumos-2026-12-17` (fotos `prenda_*`). No se usó; el motivo está en `estrategia/`.
- Los originales se leyeron extrayendo los ZIP en una carpeta temporal. **No se modificó ni sobrescribió ningún original ni el manual.**

## Entregables
| Tipo | Cantidad | Formato | Estado |
|---|---|---|---|
| Reels terminados | 3 | MP4 H.264 1080×1920, 30 fps, AAC 192 k · R1 21,6 s · R2 24,7 s · R3 18,1 s · 17–22 MB | REVISIÓN (falta aprobación humana) |
| Portadas | 3 | JPG 1080×1920 | REVISIÓN |
| Historias | 8 + 1 extra opcional (+7 guías de stickers) | JPG 1080×1920 | REVISIÓN |
| Captions, hashtags, CTA y respuestas de DM | 3 reels | `captions/` | Listo |
| Instrucciones de stickers y cronograma | 1 | `instrucciones/` | Listo |
| Estrategia | 1 | `estrategia/` | Listo |

## Checklist de QA
- [x] Se revisaron los 3 reels completos con hojas de contacto a 1,5 y 2 fps, más fotogramas clave a resolución completa. **Se corrigió en la revisión:** (1) los títulos del gancho de los 3 reels se cruzaban con el aviso de IA; se subieron. (2) En el quiz, el encuadre de las rondas cortaba la cara de Valentina; se reencuadró. (3) El contador del Reel 3 mostraba valores intermedios ($21.000, $65.000) que podían leerse como precios; ahora solo muestra sumas reales de $22.000. (4) Se quitó «envío aparte» y «según tu ciudad», porque la política de envío no está confirmada.
- [x] Identidad: solo se usaron las **fotos de referencia aprobadas, sin alterar**, con encuadres, recortes y movimientos de cámara. No se generaron rostros nuevos, así que no hay deformaciones de rostro, cuerpo ni prenda.
- [x] Ningún texto tapa rostros ni se superpone con otro texto. Los textos están dentro de la zona segura (márgenes de 72 px, entre y=250 y y≈1610).
- [x] Tipografías Playfair Display y Jost; paleta navy, sky, marfil y blanco; logo PNG original.
- [x] Precios: solo la regla del manual ($22.000 segunda mano; nuevas con precio por historia) y su multiplicación (3 × $22.000 = $66.000). Ningún descuento, unidad, fecha, testimonio ni política de envío inventados.
- [x] Aviso de IA en todas las piezas con personas o escenarios generados.
- [x] Sin datos personales, números de Nequi ni credenciales.
- [x] Audio: música y efectos originales sintetizados. Sonoridad integrada: R1 -14,4, R2 -13,7 y R3 -13,3 LUFS, con pico limitado a -1 dBFS.
- [x] Ortografía revisada (tildes y signos ¿¡).
- [x] Hay 3 reels, 3 portadas y 8 historias.

## Limitaciones de hoy
1. **No hubo animación humana generativa.** Los reels usan cámara cinematográfica (push-in, paneos, primeros planos de textura, pantalla dividida con parallax, cortes al ritmo, whip, flash, zoom) sobre fotos aprobadas. El manual exige que la CEO apruebe cada escena animada nueva, y la generación de video con IA gasta créditos de pago que requieren autorización expresa. Con ambas autorizaciones, la próxima ejecución puede animar planos de 2–4 s.
2. **Sin inventario,** el contenido es institucional, educativo e interactivo.
3. **Sin estadísticas,** los horarios siguen siendo una hipótesis.
4. Los MP4 (≈60 MB en total) están por debajo del límite de 100 MB por archivo de GitHub, así que se guardan en el repositorio.

## Pendientes de aprobación
- Valentina: todas las piezas con su imagen.
- Coque: Reel 3, paso 2 (sus referencias siguen pendientes de validación).
- Casting de modelos virtuales: está «aprobación pendiente» en `fichas_casting.json` y se usa en el Reel 1, la Portada 1 y H3.
- Equipo: vigencia de la regla de $22.000, fecha del próximo Closet Sale y política de envío.

## Reproducibilidad
`VC_ASSETS=<ZIP extraídos> python3 produccion/herramientas/reels_2026-12-19.py <salida>` y `python3 produccion/herramientas/estaticos_2026-12-19.py <salida>`.
