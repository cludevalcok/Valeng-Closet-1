# Motor de producción Valeng Closet
`motor.py` extrae los ZIP oficiales de la raíz a una caché temporal (`/tmp/valeng_recursos`, configurable con `VALENG_CACHE`) sin modificarlos. Ofrece:
- Planos con movimiento de cámara (`Photo`), tarjetas de marca (`Card`) y rejillas de votación (`Grid`).
- Transiciones `whip`, `flash`, `zoom` y `fade`, y textos animados (`up`, `pop`, `left`, `words`) con Playfair Display y Jost.
- Música original sintetizada y efectos de sonido (whoosh, pop, shimmer, click, hit), mezclados a −14 LUFS.
- Exportación MP4 de 1080×1920, 30 fps, H.264/AAC, con un tope de 7 Mbps para quedar en menos de 25 MB.

Cada día se crea `produccion/AAAA-MM-DD/_fuente/` con los guiones del día, tomando como base el día anterior.
