# Guía de Manejo de Evidencia Sintética (ADVA)

> **Alcance:** cómo preservar, documentar, analizar y presentar contenido **generado o manipulado por IA** (deepfakes, audio clonado, imágenes, documentos) o cualquier evidencia cuyo hallazgo dependa de un modelo de IA.
> **Complementa:** `ficha_adva_v1.md` (registro) y `adva_checklist_admisibilidad.md` (cierre de admisibilidad).
> **Advertencia:** borrador de laboratorio, no es estándar ni asesoramiento legal.

---

## 1. Qué es "evidencia sintética" aquí
- Contenido generado por IA (imagen/video/audio/documento sintético).
- Contenido real **manipulado** con IA (reesculptura, voz clonada).
- Evidencia cuyo *hallazgo* fue producido por un modelo (p. ej. un detector que dice "86% fake").

## 2. Por qué es frágil en juicio
- **Brecha de generalización:** los detectores alcanzan ~90% en laboratorio pero caen a ~60% fuera de distribución; la compresión de redes sociales destruye los artefactos que usan [1].
- **Caja negra:** los tribunales no admiten un "black box" sin explicación; exigen razonamiento intelligible [2].
- **Falta de estandarización:** muchas herramientas son propietarias → menor defensabilidad [2].
- **Dividendo del mentiroso:** la defensa puede decir "es IA" para descartar evidencia **real** [2]. Hay que prever y contrarrestar esto.

## 3. Flujo recomendado (5 pasos)
1. **Preservación:** captura sellada (hash + timestamp cualificado). **No re-codificar** el original. Usar Génesis para documentar el origen (bloque `--adva`).
2. **Documentación:** `ficha_adva_v1.md` — Sección 2 (origen) + Sección 5 (salida de IA).
3. **Análisis con IA:** registrar **todo** en el decision log (Checklist B).
4. **Validación:** método independiente **obligatorio** (Checklist C). Nunca el modelo como conclusión autónoma.
5. **Presentación:** explicación en lenguaje claro + salvedades explícitas (Checklist D/E).

## 4. Detección: qué SÍ y qué NO
- **SÍ:** firmas estructurales, metadata EXIF/XMP, *provenance* C2PA, inconsistencias físicas/audiovisuales (sombreado, sincronía labio-audio), análisis multifuente.
- **NO:** confiar ciegamente en un solo detector; tratar "91% fake" como concluyente; ignorar el efecto de la compresión; omitir la explicación alternativa.
- **Recomendado:** *ensemble* de métodos + validación humana + segundo método de familia distinta.

## 5. Provenance (C2PA / eIDAS)
- **C2PA** firma el contenido en la captura; aún poco desplegado, solo cubre contenido nuevo de dispositivos participantes.
- **eIDAS:** *timestamps* cualificados para sellar la evidencia y su cadena de custodia.

## 6. Articulación con Génesis + Ficha ADVA
- **Génesis** aporta el *origen* (biografía del archivo: hashes, cronología, señales de re-codificación).
- **Ficha ADVA** aporta el registro de uso de IA y la validación.
- **Checklist ADVA** cierra la admisibilidad punto por punto.

## 7. Cierre
Tratar la evidencia sintética con el mismo rigor que cualquier pericial: trazabilidad, validación cruzada y honestidad sobre las limitaciones. La ventaja competitiva no es "usar IA", sino **demostrar por qué un hallazgo asistido por IA es defendible**.

---

### Referencias
[1] Fit for Purpose? Deepfake Detection in the Real World (2025/2026, arxiv 2510.16556).
[2] 86% fake — 100% admissible? Rethinking evidence in the AI era (2026). Kennedys Law.
[3] Opportunities and Challenges of AI in Digital Forensics (2025).
