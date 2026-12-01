# FICHA ADVA v1 — Registro de Análisis Asistido por IA y Evidencia Sintética

> **Alineado a:** IRAM-ISO-IEC 27037:2022 · ISO/IEC 27037:2012
> **Principios de admisibilidad aplicados:** registro auditable · validación por método independiente · auditoría de sesgo · *human-in-the-loop* · *first-party knowledge* (conocimiento directo del perito).
> **Advertencia:** plantilla de laboratorio / borrador. Requiere revisión de un profesional responsable y adecuación al marco procesal aplicable antes de uso en un caso real.

---

## A. METADATOS DEL REGISTRO
- **ID de caso:** `<ID-CASO>`
- **Fecha y hora de análisis (UTC):** `<AAAA-MM-DD HH:MM>`
- **Analista:** `<Nombre>` — Rol: DEFR / DES — Credenciales/formación: `<...>`
- **Autorización:** `<ref. de la orden/autorización>`
- **Herramienta de registro:** Génesis de Archivo v2 + Ficha ADVA v1

---

## 1. IDENTIFICACIÓN DEL ÍTEM DE EVIDENCIA
- **ID único de evidencia:** `<EV-001>`
- **Tipo / descripción:** `<imagen / video / documento / captura>`
- **Cómo llegó al análisis:** `<extracción / aporte de parte / captura propia>`
- **Hash de ingreso (SHA-256):** `<...>`

---

## 2. ORIGEN DEL ÍTEM (Génesis de Archivo)  ← pegar bloque `--adva`
> Ejecutar: `python3 genesis.py <ruta> --adva` y pegar la salida aquí.

< PEGAR BLOQUE GÉNESIS AQUÍ >

---

## 3. HERRAMIENTA / MODELO DE IA UTILIZADO
- **Nombre y versión:** `<p. ej. detector-X v2.1 / LLM modelo-z>`
- **Proveedor:** `<...>`
- **Modalidad:** [ ] Local / aislado  [ ] Nube
  - ⚠ Si es nube: ¿la IA analizó **solo** la evidencia aportada o también datos externos (web)? `<...>`
- **Fecha/hora de uso y entorno:** `<...>`

---

## 4. ENTRADA Y PROCEDIMIENTO
- **Instrucción / prompt exacto:** `<texto literal>`
- **Datos de entrada (ref. al ítem y hash):** `<EV-001 / SHA-256>`
- **Parámetros (si aplica):** temperatura `<>` · top_p `<>` · system prompt `<>`
- **Versión del modelo / pesos:** `<hash o ref.>`

---

## 5. SALIDA DEL MODELO
- **Hallazgo propuesto:** `<...>`
- **Nivel de confianza reportado por la herramienta:** `<% / categorical>`
- **Salida cruda adjunta (hash del archivo de salida):** `<...>`

---

## 6. VALIDACIÓN POR MÉTODO INDEPENDIENTE (obligatoria)
> La salida de IA **no** es conclusión pericial autónoma. Debe validarse.
- **Método tradicional / segunda herramienta:** `<...>`
- **Resultado:** [ ] Confirma  [ ] No confirma  [ ] Inconcluso
- **Referencia a artefactos / línea / hash:** `<...>`

---

## 7. AUDITORÍA DE SESGO Y LIMITACIONES
- **¿Se evaluó sesgo?** [ ] Sí  [ ] No  — detalle: `<...>`
- **Limitaciones conocidas de la herramienta:** `<...>`
- **Explicación alternativa considerada** (*contrastive explanation*): `<...>`

---

## 8. DECLARACIÓN DEL ANALISTA
- El suscrito declara tener **conocimiento directo** (*first-party knowledge*) de los hechos aquí asentados, adquiridos por su propio análisis.
- La IA fue utilizada como **asistencia**, no como sustituto del criterio pericial.
- **Firma:** ___________  **Aclaración:** ___________  **Fecha:** ___________

---

## 9. TRAZABILIDAD Y CUSTODIA
- **Cadena de custodia del ítem** (ref. ISO 27037): `<registro de accesos>`
- **Integridad verificada:** hash inicial `<>` = hash final `<>` → [ ] OK  [ ] Divergencia
- **Registro de accesos:** `<quién / cuándo / por qué>`

---
*Fin de la Ficha ADVA v1. Esta ficha se complementa con el reporte completo de Génesis de Archivo cuando se requiera la biografía detallada del ítem.*
