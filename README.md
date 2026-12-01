# Lineamientos de diseño SUAyED

Lineamientos editoriales y web, logotipos e íconos para los desarrollos SUAyED.
Cada versión publicada está en [Releases](https://github.com/rodrigoaiz/lineamientos-diseno-suayed/releases) y sus cambios en [CHANGELOG.md](CHANGELOG.md).

## Contenido

| Ruta | Qué es |
|---|---|
| `LINEAMIENTOS-*.pptx` | Lineamientos por tipo de curso (Educación Continua, Fundamentales, Obligatorias, Optativas, PLIIS, UAPA). **No están en el repositorio**: se adjuntan a cada [Release](https://github.com/rodrigoaiz/lineamientos-diseno-suayed/releases) |
| `Lineamientos generales para desarrollos.docx` | Lineamientos generales |
| `Acuerdos/` | Acuerdos de diseño |
| `Logotipos/` | Logotipos en `svg/`, `eps/` e `illustrator/` |
| `íconos/` | Íconos en eps |
| `texto/` | Texto de cada pptx y docx en Markdown (generado, no editar). Lo visual —paletas, ejemplos— está en imágenes y aparece como `[imagen]`: consúltalo en el pptx |

Las fuentes con licencia (p. ej. Arial) no se incluyen; instálalas por tu cuenta.

## Usar la última versión en un proyecto

### Texto de los lineamientos (para el equipo o para una IA)

Desde la raíz del proyecto; crea o reemplaza la carpeta `lineamientos/` (con `VERSION` y `CHANGELOG.md`):

```sh
curl -fsSL https://github.com/rodrigoaiz/lineamientos-diseno-suayed/releases/latest/download/lineamientos-texto.zip -o /tmp/lt.zip \
  && rm -rf lineamientos && unzip -q /tmp/lt.zip && rm /tmp/lt.zip && cat lineamientos/VERSION
```

Para actualizar, repite el comando. ¿Cuál es la última versión publicada? `curl -sI https://github.com/rodrigoaiz/lineamientos-diseno-suayed/releases/latest | grep -i '^location'`

### Archivos originales (pptx, logotipos, íconos)

Con [GitHub CLI](https://cli.github.com/):

```sh
# Todo lo de la última versión
gh release download -R rodrigoaiz/lineamientos-diseno-suayed -D lineamientos

# Solo un archivo, o una versión fija
gh release download -R rodrigoaiz/lineamientos-diseno-suayed -p 'LINEAMIENTOS-OPTATIVAS*'
gh release download v1.0.0 -R rodrigoaiz/lineamientos-diseno-suayed -p 'Logotipos.zip'
```

O desde el navegador: **Releases → Latest → Assets**.

¿Qué cambió desde la versión que usaste? Revisa [CHANGELOG.md](CHANGELOG.md).

## Publicar una nueva versión

Requiere [uv](https://docs.astral.sh/uv/) (`brew install uv`) para extraer el texto y [GitHub CLI](https://cli.github.com/) para publicar.

Los pptx no están en git, pero el Release lleva los 6: si clonaste el repo, primero baja los de la última versión en la raíz con `gh release download -R rodrigoaiz/lineamientos-diseno-suayed -p pptx-originales.zip && unzip -o pptx-originales.zip && rm pptx-originales.zip` (los pptx sueltos del Release tienen el nombre cambiado por GitHub).

1. Reemplaza los archivos (mismo nombre y ruta; no hagas copias "v2" ni "Anteriores": cada versión queda en su Release) y corre `uv run scripts/extraer.py`. `git diff texto/` te muestra qué texto cambió: úsalo para escribir el CHANGELOG.
2. Anota los cambios en `CHANGELOG.md`: renombra `## [Sin publicar]` a `## [X.Y.Z] - AAAA-MM-DD`, deja un `## [Sin publicar]` vacío arriba y agrega el enlace al final.
3. Haz commit: `git add -A && git commit -m "Lineamientos X.Y.Z: <resumen>"`.
4. Crea la versión: `scripts/release.sh X.Y.Z` (tag local) y luego `scripts/release.sh X.Y.Z --publish` (push + Release con los archivos adjuntos).

Qué número usar (MAYOR, MENOR o PARCHE) está explicado al inicio de [CHANGELOG.md](CHANGELOG.md).

## Ver versiones anteriores

- **pptx de una versión**: bájalo de su Release, p. ej. `gh release download v1.0.0 -R rodrigoaiz/lineamientos-diseno-suayed -p 'LINEAMIENTOS-OBLIGATORIAS*'`.
- **Qué cambió en el texto**: `git log -p -- "texto/LINEAMIENTOS-OBLIGATORIAS (Editorial _ Web).md"` o `git diff v1.0.0 v1.1.0 -- texto/`.
- **Logotipos, íconos y docx** sí están en git: `git restore --source v1.0.0 -- Logotipos/`.
