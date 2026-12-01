# GÉNESIS DE ARCHIVO — Informe de Validación (FASE 5)

**Fecha:** 2026-11-26
**Entorno:** Python 3.13.18, Pillow 13.0.0, Linux (sandbox)
**Método:** dataset sintético con "ground truth" conocido + ejecución del extractor v1.

## Ground truth (lo que sabemos que hicimos)
1. `original.png` — PNG generado de cero, sin editor de imágenes comercial.
2. `recodificado_v1.jpg` — PNG → JPEG (calidad 90) **con** etiqueta EXIF `Software = Genesis-Lab/1.0`.
3. `recodificado_v2.jpg` — JPEG abierto y vuelto a guardar (calidad 85) **con** EXIF `Software`.
   => 2 ciclos de (re)codificación, marca de aplicación presente.

## Resultado del extractor sobre recodificado_v2.jpg
- Firma mágica: **JPEG** — coherente con extensión `.jpg`. ✅
- Hashes SHA-256 calculados y anclados. ✅
- EXIF `Software = Genesis-Lab/1.0` detectado. ✅
- Señal de (re)codificación emitida: "guardado/re-codificado por una aplicación". ✅ (parcial)
- `birth_creacion_real`: no disponible en Linux (limitación documentada). ⚠

## Evaluación
- **Acierto:** el extractor identifica correctamente que el archivo fue procesado por una aplicación (señal de re-codificación), y la integridad queda anclada por hash.
- **Brecha:** NO cuenta el número de ciclos de re-codificación (2 en el ground truth). La heurística actual solo detecta *presencia* de edición, no *cantidad*.
- **Limitación confirmada:** `birthtime` no se obtiene en Linux con `os.stat`; en un caso real habría que usar `debugfs` (ext4) o leer MFT (NTFS). Esto está documentado en el reporte y la spec.

## Mejoras priorizadas (FASE 5→6)
1. Conteo/heurística de ciclos: analizar tablas de cuantización DQT y consistencia de firmas de editor.
2. Soporte de `birthtime` real vía `statx` (Linux) o parsers de filesystem.
3. Módulo video/audio con `ffprobe` (fase 4 del plan).
4. Salida que alimente directamente la **Ficha ADVA (P-01)** (campo "origen del ítem").
