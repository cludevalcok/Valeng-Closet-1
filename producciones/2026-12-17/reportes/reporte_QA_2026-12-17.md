# Reporte de producción y control de calidad · 17-dic-2026

## Entregables
| Tipo | Cantidad | Estado |
|---|---|---|
| Reels 1080×1920 (H.264/AAC, 30 fps) | 3 (22 s, 22 s, 24 s; 19,8 / 19,8 / 21,5 MB) | REVISIÓN: requiere aprobación humana |
| Portadas de reel 1080×1920 | 3 | REVISIÓN |
| Historias 1080×1920 + guías de stickers | 8 + 8 | REVISIÓN |
| Captions, hashtags, CTA y cronograma | Sí | Listo |

## QA realizado
- Revisé los tres videos completos a partir de hojas de contacto (1,5 fps) y de fotogramas en las transiciones. Corregí tres errores durante la revisión:
  1. Los primeros planos de «detalle» encuadraban la cadera; los cambié por planos medios (escote, rostro y prenda), según el manual §7 (no enfatizar el cuerpo).
  2. La tarjeta del paso 5 del reel 3 se superponía con la pantalla de precios; ajusté su tiempo.
  3. Las etiquetas tapaban el cabello y el rostro en los planos medios; ahora solo aparecen en los planos abiertos.
- Identidad: solo uso imágenes aprobadas sin modificar (encuadre y movimiento de cámara). No hay generación nueva de rostros, así que no hay deformación facial ni de prendas.
- Audio: −15,7 LUFS integrados, con techo de −1 dBFS. La música y los efectos de sonido son originales, sintetizados por código, de uso comercial libre.
- Textos: Playfair Display y Jost oficiales, paleta navy, sky e ivory, logo original sin rediseñar y zonas seguras respetadas. Revisé la ortografía.
- Precios: solo aparece la regla del manual ($22.000 segunda mano de la dinámica; nuevas con precio individual). No hay descuentos, fechas, unidades ni testimonios inventados.
- Aviso IA visible: «Looks de referencia · Visualización con IA».

## Limitaciones honestas
- **Animación humana hiperrealista (IA imagen→video):** no la realicé. Los documentos de los personajes exigen que la CEO apruebe cada escena antes de **animarla**, y que Coque apruebe su identidad. Por eso los reels usan movimiento cinematográfico de cámara (push-in, paneos, whip pans, flashes y cambios de plano cada 1–1,5 s) sobre las fotos aprobadas. Con la autorización de Valentina, en la próxima ejecución puedo generar clips animados de 3–4 s con el conector de video.
- No hay inventario, así que ninguna pieza vende una prenda concreta.
- No hay estadísticas, así que los horarios son propuestos.
- Los MP4 pesan menos de 25 MB y se guardan en GitHub sin almacenamiento externo.

## Recursos originales
No modifiqué ni sobrescribí ningún ZIP ni recurso original. Todo lo nuevo está en `producciones/2026-12-17/`. El código de edición reutilizable está en `producciones/_herramientas/`.
