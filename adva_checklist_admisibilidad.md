# Checklist de Admisibilidad ADVA — Evidencia Asistida por IA y Sintética

> **Propósito:** verificar, *antes* de incorporar un hallazgo de IA o sobre evidencia sintética a un expediente, que cumple los principios de admisibilidad que exigen los tribunales.
> **Base:** estándares emergentes (Daubert, FRE 901/902, eIDAS, EU AI Act) y literatura reciente — estudio de 28 expertos forenses (2025) cuyas barreras fueron validación insuficiente, falta de método claro de presentación/explicación y sesgo [1]; y "Safeguarding AI-Generated Evidence in Courts" (2025), que exige *auditable decision log*, validación independiente y auditoría de sesgo [2].
> **Advertencia:** borrador de laboratorio. **No es asesoramiento legal ni un estándar validado.** Requiere revisión de un profesional responsable y adecuación al fuero/marco procesal aplicable.

---

## A. Identificación y custodia
- [ ] ID único de evidencia asignado
- [ ] Hash de ingreso registrado (SHA-256)
- [ ] Cadena de custodia iniciada (IRAM-ISO-IEC 27037:2022)
- [ ] Origen del ítem documentado vía Génesis (`genesis.py <archivo> --adva`)

## B. Registro auditable del uso de IA (decision log)
- [ ] Nombre, versión y proveedor de la herramienta/modelo
- [ ] Modalidad (local / nube) y si la IA vio **solo** la evidencia o también web
- [ ] Prompt / instrucción exacta registrada
- [ ] Datos de entrada referenciados (con hash)
- [ ] Parámetros (temperatura, top_p, system prompt, versión de pesos)
- [ ] Salida cruda adjunta (con hash del archivo de salida)
- [ ] Nivel de confianza reportado por la herramienta

## C. Validación independiente (obligatoria)
- [ ] Método tradicional o segunda herramienta aplicado
- [ ] Resultado: confirma / no confirma / inconcluso
- [ ] Artefactos de validación referenciados (línea, ruta, hash)
- [ ] (Si aplica) segundo modelo de *familia distinta* converge en el mismo resultado

## D. Explicabilidad y sesgo
- [ ] Explicación en lenguaje claro del razonamiento (entendible por lego)
- [ ] Explicación *contrastiva* (por qué no se eligió la alternativa) [3]
- [ ] Explicación alternativa considerada (p. ej. compresión, iluminación, recorte)
- [ ] Auditoría de sesgo realizada (o justificada su no aplicación)
- [ ] Limitaciones de la herramienta declaradas expresamente

## E. Contexto de evidencia sintética
- [ ] Si es sintética: método de detección documentado
- [ ] Brecha de generalización considerada (¿fuera de distribución de entrenamiento?)
- [ ] "Dividendo del mentiroso": ¿se descartó evidencia **real** como falsa? [3]
- [ ] Provenance / C2PA consultado cuando aplica

## F. Cierre y trazabilidad
- [ ] Declaración de *first-party knowledge* del perito (conocimiento directo)
- [ ] Firma y fecha
- [ ] Integridad verificada (hash inicial = hash final)
- [ ] Obligaciones de divulgación (*disclosure*) cumplidas

---

## Resumen de admisibilidad
- Ítems cumplidos: ____ / 24
- Veredicto: [ ] Apto para presentar  [ ] Apto con salvedades  [ ] No apto (requiere más validación)
- Observaciones: _____________________________________________________

---

### Referencias
[1] Practitioner-driven framework for AI adoption in digital forensics (2025, 28 expertos). SciDirect.
[2] Safeguarding AI-Generated Evidence in Courts (2025/2026). airis2025.org.
[3] 86% fake — 100% admissible? Rethinking evidence in the AI era (2026). Kennedys Law.
