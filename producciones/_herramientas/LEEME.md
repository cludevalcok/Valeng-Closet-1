# Herramientas de edición Valeng Closet
Motor en Python (Pillow + NumPy + ffmpeg) para reels e historias con la tipografía, la paleta y el logo oficiales.
1. Descomprime cada ZIP de la raíz en `src/<nombre_del_zip>/`, junto a esta carpeta (`../src` relativo al script).
2. `python3 reels.py <carpeta_salida> 1 2 3` genera los reels. Con `PREVIEW=1.0,3.5,...` genera solo una hoja de contacto.
3. `python3 stills.py <carpeta_fecha>` genera las historias, las guías de stickers y las portadas.
La música y los efectos de sonido se sintetizan en `engine.py` (composición original).
