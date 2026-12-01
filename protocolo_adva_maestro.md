# PROTOCOLO ADVA — Auditoría, Documentación y Validación de Evidencia Asistida por IA y Sintética

> **Versión:** 1.0 (borrador de laboratorio) · **Fecha:** 2026-11-26
> **Owner:** Jeremías Marchetti — Laboratorio de Innovación en Ciberseguridad, Forense y Evidencia Digital
> **Estado:** En desarrollo · FASE 6 (consolidación)

---

## 1. Resumen ejecutivo
El Protocolo ADVA es un **conjunto de métodos y artefactos** para que un perito o analista documente y valide, de forma **defensible en juicio**, cualquier análisis que use Inteligencia Artificial y cualquier evidencia sospechada de ser **sintética** (deepfake, audio/imagen generada). No es un detector ni valida técnicamente la IA: es **proceso, trazabilidad y explicabilidad**.

Nace de un vacío real: un estudio de 28 expertos forenses (2025) mostró que **menos de la mitad de los laboratorios tiene política de IA** y que la barrera principal no es la tecnología, sino la **falta de métodos claros para presentar y explicar resultados de IA ante un tribunal** [1]. Los tribunales ya exigen *auditable decision log*, validación por método independiente y auditoría de sesgo [2].

## 2. Componentes del protocolo
| Documento | Rol en el protocolo | Estado |
|-----------|---------------------|--------|
| `genesis.py` + `ficha_adva_v1.md` | **Motor + registro**: Génesis reconstruye el *origen* del ítem; la Ficha lo captura | v2 / v1 |
| `adva_checklist_admisibilidad.md` | **Cierre**: verifica punto por punto la admisibilidad antes de presentar | v1 |
| `adva_guia_evidencia_sintetica.md` | **Criterio**: cómo manejar evidencia sintética sin romper su valor probatorio | v1 |
| `protocolo_adva_maestro.md` | **Este documento**: índice, flujo y alcance del protocolo | v1 |

## 3. Flujo de uso (paso a paso)
1. **Adquirir y preservar** el ítem con hash + timestamp (cadena de custodia IRAM-ISO-IEC 27037).
2. **Origen (Génesis):** `python3 genesis.py <archivo> --adva` → pegar el bloque en la Sección 2 de la Ficha ADVA.
3. **Registrar el uso de IA** en la Ficha (modelo, versión, prompt, entradas, salida, confianza).
4. **Validar por método independiente** (obligatorio) — Checklist C.
5. **Evaluar admisibilidad** con el Checklist completo (24 ítems, 6 bloques).
6. Si hay sospecha de sintético, consultar la **Guía** (brecha de generalización, dividendo del mentiroso, provenance).
7. **Cerrar** con declaración de *first-party knowledge*, firma, integridad verificada y divulgación.

## 4. Alineación con estándares y principios
| Referencia | Qué exige | Dónde se cubre |
|-----------|-----------|----------------|
| IRAM-ISO-IEC 27037:2022 / ISO 27037:2012 | Identificación, colección, adquisición, preservación, cadena de custodia | Génesis + Ficha §9 |
| Daubert / FRE 702 | Fiabilidad, validación, error rate, aceptación general | Checklist B–D |
| FRE 901 / 902 | Autenticación y admisibilidad de evidencias (incl. electrónicas) | Ficha §1–2, Checklist A |
| eIDAS | Sello de tiempo / firma cualificada para integridad | Guía §5 |
| EU AI Act (en trámite) | Transparencia y trazabilidad de sistemas de IA de alto riesgo | Checklist B, D |
| Literatura 2025–26 (28 expertos; "Safeguarding AI Evidence") | Decision log auditable, validación independiente, auditoría de sesgo | Checklist B–E |

## 5. Estado de madurez y limitaciones (honestas)
- **Es un borrador de laboratorio, no un estándar validado.** Requiere revisión de un profesional responsable y adecuación al fuero/marco procesal (Código Procesal / peritaje argentino).
- Génesis es **heurístico**: sus señales de re-codificación no son concluyentes; `birthtime` no se obtiene en Linux con `os.stat`.
- El protocolo **no sustituye** el criterio pericial ni la cadena de custodia formal.
- La validación independiente (Checklist C) es **innegociable**: la salida de IA nunca es conclusión autónoma.

## 6. Kit de archivos
```
genesis_lab/
├── protocolo_adva_maestro.md        # este índice unificador
├── genesis.py                       # motor de origen (v2, con --adva)
├── ficha_adva_v1.md                # registro de análisis asistido por IA
├── adva_checklist_admisibilidad.md # cierre de admisibilidad (24 ítems)
├── adva_guia_evidencia_sintetica.md# manejo de evidencia sintética
├── ejemplo_ficha_adva.md            # caso trabajado (demo, datos sintéticos)
├── genesis_especificacion.md        # spec de Génesis (FASES 1–3)
├── genesis_validacion.md            # informe de validación de Génesis
├── make_samples.py / make_media_samples.py  # datasets sintéticos
├── README.md / requirements.txt     # repo-ready
└── post_linkedin.md                 # borrador de visibilidad
```

## 7. Próximas evoluciones (hoja de ruta)
- [ ] Revisión por profesional responsable / abogado (validación del protocolo).
- [ ] Contador de ciclos de re-codificación en Génesis (hacer la señal más concluyente).
- [ ] Soporte de `birthtime` real en Linux (statx / parsers de filesystem).
- [ ] Módulo de video/audio completo donde haya `ffprobe`.
- [ ] Versión en inglés para comunidad internacional.
- [ ] Publicación: post LinkedIn + ponencia + repositorio.

## 8. Cómo versionar
Cada componente lleva su propia versión. Este maestro es **v1.0**. Cambios sustanciales en la Ficha o el Checklist incrementan la versión menor del protocolo. Mantener siempre la advertencia de "borrador de laboratorio" hasta validación profesional.

---
*El valor del Protocolo ADVA no es "usar IA", sino **demostrar por qué un hallazgo asistido por IA es defendible** en un procedimiento real.*

### Referencias
[1] Practitioner-driven framework for AI adoption in digital forensics (2025, 28 expertos).
[2] Safeguarding AI-Generated Evidence in Courts (2025/2026).
[3] 86% fake — 100% admissible? Rethinking evidence in the AI era (2026). Kennedys Law.
