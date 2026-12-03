# Changelog

Todos los cambios de los lineamientos de diseño SUAyED se documentan aquí.
Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [versionado semántico](https://semver.org/lang/es/):

- **MAYOR** (2.0.0): cambio que obliga a rehacer material existente (nueva paleta, nueva tipografía, nueva estructura).
- **MENOR** (1.1.0): algo nuevo que no rompe lo anterior (nuevo lineamiento, nuevo logotipo, nueva sección).
- **PARCHE** (1.0.1): correcciones (erratas, ajustes menores, archivos mal exportados).

Secciones por versión: `Agregado`, `Cambiado`, `Eliminado`, `Corregido`.

## [Sin publicar]

## [1.1.0] - 2026-12-03

### Cambiado
- **Fuentes de información en la introducción del Encuadre o Unidad** (Obligatorias diap. 49, PLIIS diap. 48, Educación Continua diap. 40): ya no van "debajo"; se colocan en un bloque **antes de la pleca de Panorama o Secuencia de estudio**. En PLIIS se agrega la nota de que los enlaces de esta sección se mantienen activos.
- Educación Continua: la jerarquía de fuentes pasa de puntos a píxeles: Título 1 en Bold 20 px #1a374d (antes Arial Bold 15 pts) y Título 4 en 18.4 px con viñeta #356eb5 (antes Arial 13 pts).
- Obligatorias: los documentos de evaluación (visualización) **ya no llevan portada ni contraportada**; el título de la actividad va en la primera página (diap. 28).
- Obligatorias y Optativas: la carta descriptiva usa una plantilla propia, `Plantilla_carta_descriptiva_03DIC26`, en vez de activar una capa (Obligatorias diap. 30, Optativas diap. 31).

### Agregado
- Educación Continua: fuentes de información en el recurso Documento Página HTML; van al final del contenido con la misma jerarquía (80 diapositivas, antes 79).
- Obligatorias: configuración por defecto de las evaluaciones Moodle y las cuatro opciones de retroalimentación (respuesta correcta con mensaje, símbolo con mensaje, solo símbolo, solo respuesta), en las diap. 59–61 (104 diapositivas, antes 102).

## [1.0.0] - 2026-11-30

Primera versión bajo control de versiones.

### Agregado
- Lineamientos (pptx): Educación Continua, Fundamentales, Obligatorias, Optativas, PLIIS y UAPA.
- Lineamientos generales para desarrollos (docx).
- Acuerdos de diseño 2024 (docx).
- Logotipos en svg, eps e Illustrator (UNAM, FACMED, SUAyED, CUAED, DEP, Educación Continua, ComPreMed, SECISS, LTM, MOLIMOD, Río Arronte, Ponte en Línea, Microbiología).
- Íconos en eps.
- `texto/`: el texto de cada pptx y docx en Markdown, para comparar versiones y para que una IA pueda leer los lineamientos.

### Cambiado

Respecto a las versiones de septiembre (Educación Continua) y octubre de 2026 (Obligatorias). Su texto está en el historial de git; los pptx viejos no se publicaron.

**Educación Continua** (69 → 79 diapositivas)
- Fuentes de información: un esquema de niveles con los estilos Título 1–5 (tipografía y color) reemplaza las carpetas de estilos FUENTES-PT, FUENTES-UNIDAD y FUENTES-BYC.
- Nuevo: revisión de ligas antes de exportar a PDF.
- Nuevo: características de los documentos PowerPoint.
- Nuevo: pasos en plataforma (carpeta de asesor, rúbricas) y ajustes de documentos en la secuencia de estudio.
- Nuevo: actividades de Moodle (parámetros de calificación, Número ID) y configuración de autoevaluaciones.
- Videos de YouTube: se agrega la producción en paralelo y la línea de incrustación va en su propia diapositiva.

**Obligatorias** (85 → 102 diapositivas)
- Portada de lectura: Montserrat para textos y título, glifo "|" entre autores y orden de logotipos.
- Contraportada: desde los cursos de 2026 el nombre es "Secretaría del Sistema Universidad Abierta y Educación a Distancia"; se documentan las cornisas.
- Títulos en el guion: `(T2)` pasa a `(Título 2)`.
- Nuevo lineamiento de viñetas y listas.
- Fuentes de información: una sola jerarquía para PDF y HTML, reemplaza las carpetas FUENTES-UNIDAD, FUENTES-BYC y FUENTES-PT.
- Ligas en PDF: revisión antes de exportar, crear y modificar ligas en Acrobat Pro, pie de imagen en PDF.
- Tablas: regla para tablas que abarcan más de una página.
- Nuevo: documentos de visualización (PDF), carta descriptiva y portada de documentos de evaluación.
- Word: colores de encabezado de tabla ajustados porque Word no permite bajar el matiz.
- PowerPoint: título Arial 40 pts #1a374d, autores Montserrat 16 pts #126e82, cómo poner el logo de otro departamento en la portada.
- Moodle: "Objetivo particular" pasa a "Resultado de aprendizaje"; se agregan actividades H5P, ventanas emergentes de 1200 × 800, configuración de evaluaciones, lección Moodle, excepciones de título principal, recursos CRM permitidos en Documento Página HTML y máximo cuatro tonos para cuadros de texto.

### Eliminado
- Obligatorias: organización de archivos en el drive (Repositorio Editorial) y la sección Plataforma.

[Sin publicar]: https://github.com/rodrigoaiz/lineamientos-diseno-suayed/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/rodrigoaiz/lineamientos-diseno-suayed/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/rodrigoaiz/lineamientos-diseno-suayed/releases/tag/v1.0.0
