# Reporte de ejecución y control de calidad · 18-12-2026

## Repositorio revisado
- Rama sincronizada. Últimos commits: subidas de los 9 ZIP (identidad, manual v3, CEO v4 + outfits, Coque, modelos 01–20, estudio y recursos de tienda). **No hay archivos nuevos de producto, inventario ni estadísticas.**
- Los originales se leyeron extrayendo los ZIP en una carpeta temporal. **No se modificó, recomprimió ni sobrescribió ningún archivo original ni el manual.**

## Entregables
| Tipo | Cantidad | Formato | Estado |
|---|---|---|---|
| Reels terminados | 3 | MP4 H.264 1080×1920 30 fps, AAC, 21–24 s, 12–15 MB | REVISIÓN (falta aprobación humana) |
| Portadas | 3 | JPG 1080×1920 (título centrado, seguro para el recorte 4:5/1:1 de la cuadrícula) | REVISIÓN |
| Historias | 8 (+5 guías de stickers) | JPG 1080×1920 | REVISIÓN |
| Captions, hashtags y CTA | 3 | `captions/` | Listo |
| Instrucciones de stickers y cronograma | 1 | `instrucciones/` | Listo |
| Estrategia | 1 | `estrategia/` | Listo |

## Checklist de QA (manual v3, §16)
- [x] Se revisaron los 3 reels completos (hoja de contacto a 1 fps, todos los fotogramas) y las 11 piezas fijas a tamaño reducido y completo.
- [x] Identidad: solo se usaron las **fotos de referencia aprobadas sin alterar**, con encuadres y movimientos de cámara. No se generaron rostros nuevos, así que no hay deformaciones de rostro, cuerpo ni prenda.
- [x] Ningún texto tapa rostros: se corrigió en la revisión, bajando los títulos al tercio inferior. Tampoco hay textos superpuestos.
- [x] Zonas seguras: el texto queda entre y=250 y y=1606, con márgenes laterales de 72 px.
- [x] Tipografías oficiales: Playfair Display y Jost (OFL). Paleta: navy, sky, marfil y blanco. Logo PNG original sin modificar, sobre fondo con contraste.
- [x] Precios: solo la regla de la dinámica del manual ($22.000 segunda mano / nuevas con precio por historia). Ningún precio, descuento, unidad, fecha o testimonio inventado.
- [x] Aviso de IA en todas las piezas con personas o escenarios generados; los looks de Valentina están marcados como «no son prendas a la venta».
- [x] Sin datos personales, números de Nequi ni credenciales.
- [x] Audio: música y efectos originales sintetizados (sin licencias de terceros), sonoridad de -13 a -15 LUFS integrados, sin saturación.
- [x] Ortografía revisada (tildes y signos de apertura ¿¡).
- [x] Hay 3 reels, 3 portadas y 8 historias.

## Limitaciones de hoy
1. **No hubo animación humana generativa (personas que se mueven).** Los reels usan movimiento de cámara cinematográfico (push-in, paneos, cortes rápidos, whip, flash, zoom) sobre las fotos aprobadas. Hay dos razones: (a) el manual exige que la CEO apruebe cada escena nueva o animada, y que Coque valide sus referencias; (b) la generación de video con IA gasta créditos de pago que requieren tu autorización expresa. Si autorizas los créditos y la aprobación, la próxima ejecución puede animar planos de 2–4 s con el *Prompt maestro video* del manual.
2. **Sin inventario,** el contenido es institucional, educativo e interactivo, como pide la tarea.
3. **Sin estadísticas,** los horarios son una hipótesis.

## Pendientes de aprobación
- Valentina: todas las piezas en las que aparece y la posición de los tatuajes.
- Coque: su plano en el Reel 3 (referencias todavía pendientes de su validación).
- Equipo: confirmar que la regla de $22.000 sigue vigente y, si existe, la fecha del próximo Closet Sale.

## Reproducibilidad
`produccion/herramientas/` contiene el motor (`vc_engine.py`) y los guiones del día. Para regenerar: extrae los ZIP en una carpeta temporal y ejecuta `VC_ASSETS=<carpeta> python3 reels_2026-12-18.py <salida>` y `python3 estaticos_2026-12-18.py <salida>`.
