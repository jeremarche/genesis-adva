#!/usr/bin/env python3
"""
Genesis de Archivo - prototipo de laboratorio ADVA.
Analiza integridad, cronología disponible, firma de formato y metadatos básicos.
Las inferencias son heurísticas y NO prueban autenticidad, edición ni origen.
"""

import argparse
import hashlib
import json
import mimetypes
import os
import shutil
import struct
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    from PIL import Image, ExifTags
except ImportError:
    Image = None
    ExifTags = None


def iso_time(timestamp):
    try:
        return datetime.fromtimestamp(timestamp).astimezone().isoformat()
    except (OSError, OverflowError, ValueError):
        return None


def hashes(path):
    digests = {name: hashlib.new(name) for name in ("md5", "sha1", "sha256")}
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            for digest in digests.values():
                digest.update(chunk)
    return {name.upper(): digest.hexdigest() for name, digest in digests.items()}


def identify_signature(header):
    signatures = [
        (b"\x89PNG\r\n\x1a\n", "PNG"),
        (b"\xff\xd8\xff", "JPEG"),
        (b"GIF87a", "GIF"),
        (b"GIF89a", "GIF"),
        (b"%PDF-", "PDF"),
        (b"PK\x03\x04", "ZIP/ contenedor ZIP"),
        (b"RIFF", "RIFF (WAV/AVI/WebP; requiere inspección adicional)"),
        (b"\x1aE\xdf\xa3", "Matroska/WebM"),
        (b"OggS", "OGG"),
        (b"ID3", "MP3 (ID3)"),
    ]
    for marker, label in signatures:
        if header.startswith(marker):
            if marker == b"RIFF" and len(header) >= 12:
                kind = header[8:12]
                if kind == b"WAVE":
                    return "WAV"
                if kind == b"AVI ":
                    return "AVI"
                if kind == b"WEBP":
                    return "WEBP"
            return label
    if len(header) >= 12 and header[4:8] == b"ftyp":
        return "ISO Base Media (MP4/MOV; marca ftyp)"
    return "Desconocida/no identificada por esta lista"


def image_metadata(path):
    if Image is None:
        return {"estado": "Pillow no disponible; omitiendo EXIF"}
    try:
        with Image.open(path) as image:
            result = {
                "formato_detectado_por_Pillow": image.format,
                "modo": image.mode,
                "dimensiones_px": list(image.size),
            }
            exif = image.getexif()
            if exif:
                tags = {}
                for key, value in exif.items():
                    name = ExifTags.TAGS.get(key, str(key)) if ExifTags else str(key)
                    if isinstance(value, bytes):
                        value = f"<dato binario: {len(value)} bytes>"
                    else:
                        value = str(value)
                    tags[name] = value
                result["EXIF"] = tags
            else:
                result["EXIF"] = "No se encontraron datos EXIF legibles"
            return result
    except Exception:
        return None


def ffprobe_metadata(path):
    executable = shutil.which("ffprobe")
    if not executable:
        return {"estado": "ffprobe no instalado; análisis multimedia avanzado omitido"}
    command = [
        executable, "-v", "error", "-show_format", "-show_streams",
        "-of", "json", str(path)
    ]
    try:
        completed = subprocess.run(command, capture_output=True, text=True, timeout=30)
        if completed.returncode != 0:
            return {"error": completed.stderr.strip() or "ffprobe no pudo analizar el archivo"}
        return json.loads(completed.stdout)
    except (subprocess.SubprocessError, json.JSONDecodeError) as exc:
        return {"error": str(exc)}


def analyze(file_path):
    path = file_path.expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"No existe el archivo: {path}")
    if not path.is_file():
        raise ValueError(f"La ruta no corresponde a un archivo: {path}")

    stat = path.stat()
    with path.open("rb") as stream:
        header = stream.read(32)

    extension = path.suffix.lower()
    detected = identify_signature(header)
    guessed_mime = mimetypes.guess_type(path.name)[0]

    result = {
        "herramienta": "Genesis de Archivo - prototipo de laboratorio ADVA",
        "archivo": path.name,
        "ruta_absoluta": str(path),
        "tamano_bytes": stat.st_size,
        "extension_declarada": extension or "(sin extensión)",
        "tipo_MIME_estimado_por_extension": guessed_mime,
        "firma_binaria_inicial": detected,
        "hashes": hashes(path),
        "cronologia_sistema": {
            "mtime_ultima_modificacion": iso_time(stat.st_mtime),
            "atime_ultimo_acceso": iso_time(stat.st_atime),
            "ctime_cambio_metadatos_o_estado": iso_time(stat.st_ctime),
            "birthtime": iso_time(stat.st_birthtime) if hasattr(stat, "st_birthtime") else None,
            "nota_ctime": (
                "En Windows ctime suele representar creación; en otros sistemas puede "
                "representar cambio de metadatos. Interpretar según sistema de archivos."
            ),
        },
        "metadatos_imagen": image_metadata(path),
        "metadatos_audio_video": ffprobe_metadata(path),
        "advertencias": [
            "Los hashes identifican el contenido examinado y permiten comparar copias; "
            "por sí solos no demuestran quién creó el archivo ni su autenticidad.",
            "Las fechas del sistema de archivos pueden cambiar al copiar, descargar, "
            "sincronizar o restaurar un archivo.",
            "La ausencia de EXIF no demuestra manipulación.",
            "La firma binaria identifica formatos comunes; no demuestra procedencia.",
            "Este prototipo no detecta ni cuenta de forma concluyente ciclos de edición o recodificación.",
            "No sustituye adquisición forense, cadena de custodia ni validación pericial.",
        ],
    }

    if isinstance(result["metadatos_imagen"], dict) and result["metadatos_imagen"].get("formato_detectado_por_Pillow"):
        pillow_format = result["metadatos_imagen"]["formato_detectado_por_Pillow"]
        result["coherencia_formato"] = {
            "firma_binaria": detected,
            "formato_Pillow": pillow_format,
            "extension": extension,
            "nota": "La comparación es orientativa; diferencias pueden tener explicaciones legítimas."
        }
    return result


def print_report(data):
    print("\n" + "=" * 68)
    print("GENESIS DE ARCHIVO | REPORTE DE LABORATORIO")
    print("=" * 68)
    print(f"Archivo: {data['archivo']}")
    print(f"Tamaño: {data['tamano_bytes']} bytes")
    print(f"Ruta: {data['ruta_absoluta']}")
    print(f"Extensión: {data['extension_declarada']}")
    print(f"Firma identificada: {data['firma_binaria_inicial']}")
    print("\nHASHES")
    for name, value in data["hashes"].items():
        print(f"  {name}: {value}")
    print("\nCRONOLOGÍA DISPONIBLE")
    for name, value in data["cronologia_sistema"].items():
        print(f"  {name}: {value}")
    print("\nMETADATOS DE IMAGEN")
    print(json.dumps(data["metadatos_imagen"], ensure_ascii=False, indent=2))
    print("\nAUDIO / VIDEO")
    print(json.dumps(data["metadatos_audio_video"], ensure_ascii=False, indent=2))
    print("\nADVERTENCIAS")
    for warning in data["advertencias"]:
        print(f"  - {warning}")
    print("=" * 68)


def main():
    parser = argparse.ArgumentParser(
        description="Analiza hashes, fechas disponibles, firma binaria y metadatos básicos."
    )
    parser.add_argument("archivo", help="Ruta de la foto, documento o archivo a analizar")
    parser.add_argument("--json", action="store_true", help="Guarda un reporte JSON junto al archivo")
    parser.add_argument("--adva", action="store_true", help="Muestra un bloque resumido para completar la Ficha ADVA")
    args = parser.parse_args()

    try:
        data = analyze(Path(args.archivo))
        print_report(data)
        if args.json:
            output = Path(args.archivo).expanduser().resolve().with_name(
                Path(args.archivo).stem + "_genesis_reporte.json"
            )
            output.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"\nReporte JSON guardado en: {output}")
        if args.adva:
            print("\nBLOQUE PARA FICHA ADVA (transcribir y verificar)")
            print(f"Nombre del ítem: {data['archivo']}")
            print(f"Tamaño: {data['tamano_bytes']} bytes")
            print(f"SHA-256: {data['hashes']['SHA256']}")
            print(f"Formato según firma inicial: {data['firma_binaria_inicial']}")
            print("Nota: completar procedencia, adquisición, custodio y contexto con datos documentados.")
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
