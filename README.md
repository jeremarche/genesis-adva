<p align="center">
  <img src="assets/logo.png" width="180" alt="Logo de Génesis de Archivo">
</p>

# Génesis de Archivo + Protocolo ADVA

> Reconstrucción de la *biografía completa* de un archivo digital,
> y protocolo para documentar y validar evidencia asistida por IA de forma defendible.

Un hash criptográfico solo prueba que un archivo "no cambió desde el último sellado".
**Génesis de Archivo** va un paso más allá: reconstruye la *vida* del archivo —
cuándo y dónde nació, si fue editado, si fue re-codificado (p. ej. PNG→JPEG→JPEG),
si viajó por la nube o fue copiado — combinando:

- **Hashes** (MD5 / SHA-1 / SHA-256) como ancla de integridad.
- **Cronología del sistema** (ctime / mtime / atime / birthtime).
- **Firma mágica real** vs. extensión declarada (coherencia de contenedor).
- **Metadatos embebidos** (EXIF/XMP en imágenes).
- **Metadatos de audio/video** vía `ffprobe` (codecs, duración, bitrate, tags).
- **Señales heurísticas de (re)codificación** y **biografía inferida** ordenada.

El **Protocolo ADVA** (Auditoría, Documentación y Validación de Evidencia Asistida
por IA y Sintética) complementa al motor con los artefactos de proceso: ficha de
registro, checklist de admisibilidad y guía de evidencia sintética.

## Estado
Prototipo v2 / Protocolo v1.0 — **borrador de laboratorio**, en desarrollo.
Alineado a IRAM-ISO-IEC 27037:2022 e ISO/IEC 27037:2012.
**No aplicar a evidencia real sin validación y supervisión de un profesional responsable.**

## Contenido del repositorio
| Archivo | Rol |
|---|---|
| `genesis.py` | Motor de origen (v2, con `--json` y `--adva`) |
| `requirements.txt` | Dependencias (Pillow; ffprobe externo opcional) |
| `protocolo_adva_maestro.md` | Índice unificador del protocolo (leer primero) |
| `ficha_adva_v1.md` | Registro de análisis asistido por IA y evidencia sintética |
| `adva_checklist_admisibilidad.md` | Cierre de admisibilidad punto por punto (24 ítems) |
| `adva_guia_evidencia_sintetica.md` | Manejo de evidencia sintética sin romper su valor probatorio |
| `genesis_validacion.md` | Informe de validación del motor (ground truth sintético) |

## Instalación
```bash
pip install -r requirements.txt
# Para audio/video, instalar ffmpeg (ffprobe):
#   sudo apt install ffmpeg   # Debian/Ubuntu
#   brew install ffmpeg       # macOS
```

## Uso
```bash
python3 genesis.py ruta/al/archivo
python3 genesis.py ruta/al/archivo --json    # reporte JSON junto al archivo
python3 genesis.py ruta/al/archivo --adva    # bloque "Origen del ítem" para la Ficha ADVA
```
Probá siempre primero con **archivos sintéticos propios**, nunca con evidencia real
sin cadena de custodia ni supervisión profesional.

## Integración con ADVA (flujo)
1. Adquirir y preservar el ítem con hash + timestamp (cadena de custodia ISO 27037).
2. `python3 genesis.py <archivo> --adva` → pegar el bloque en la Sección 2 de la Ficha.
3. Registrar el uso de IA en la Ficha (modelo, prompt, entradas, salida, confianza).
4. Validar por método independiente (obligatorio, Checklist C).
5. Cerrar admisibilidad con el Checklist (24 ítems) y declaración de *first-party knowledge*.

## Limitaciones (documentadas, no ocultas)
- `birthtime` no se obtiene en Linux con `os.stat` (usar `crtime`/MFT en caso real).
- La re-codificación se detecta como *presencia* de edición, no se cuenta el nº de ciclos.
- Las señales son heurísticas, no concluyentes.
- No sustituye adquisición forense, cadena de custodia ni validación pericial.
- El protocolo es un borrador: requiere revisión de un profesional responsable y
  adecuación al fuero/marco procesal aplicable.

## Transparencia de desarrollo
Este proyecto fue desarrollado con **asistencia de inteligencia artificial**.
Las decisiones de diseño, la verificación y la responsabilidad total del contenido
son del autor. Los documentos del protocolo declaran el mismo principio para su uso:
la IA asiste, el profesional responde.

## Licencia
MIT — ver archivo `LICENSE`. Uso educacional / laboratorio. Sin garantía.
