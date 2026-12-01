#!/usr/bin/env bash
# Uso:
#   scripts/release.sh 1.2.0            crea el tag v1.2.0 (solo local) con las notas del CHANGELOG
#   scripts/release.sh 1.2.0 --publish  además hace push y publica el Release en GitHub con los archivos adjuntos
set -euo pipefail
cd "$(dirname "$0")/.."

v="${1:-}"; publish="${2:-}"
[[ "$v" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "Versión inválida: '$v' (usa X.Y.Z)"; exit 1; }
tag="v$v"

notes=$(awk -v v="$v" '
  $0 ~ "^## \\[" v "\\]" {on=1; next}
  on && /^## \[/ {exit}
  on {print}' CHANGELOG.md)
[[ -n "${notes//[$'\n ']/}" ]] || { echo "CHANGELOG.md no tiene una sección '## [$v]' con contenido"; exit 1; }

if ! git rev-parse -q --verify "refs/tags/$tag" >/dev/null; then
  [[ -z "$(git status --porcelain)" ]] || { echo "Hay cambios sin commit. Haz commit antes de crear la versión."; exit 1; }
  uv run -q scripts/extraer.py >/dev/null
  [[ -z "$(git status --porcelain texto)" ]] || { echo "texto/ no coincidía con los archivos; ya lo regeneré. Haz commit y vuelve a correr."; exit 1; }
  git tag -a --cleanup=verbatim "$tag" -m "$tag" -m "$notes"
  echo "Tag $tag creado."
fi

[[ "$publish" == "--publish" ]] || { echo "Para publicar: scripts/release.sh $v --publish"; exit 0; }

# Los pptx solo viven aquí, como adjuntos del Release (no están en git)
out=$(mktemp -d)
zip -qr "$out/Logotipos.zip" Logotipos -x '*.DS_Store' '*/Fonts/*'
zip -qr "$out/iconos.zip" íconos -x '*.DS_Store'
# Texto para otros proyectos: carpeta lineamientos/ con los .md, el CHANGELOG y la versión
mkdir "$out/lineamientos" && cp texto/*.md CHANGELOG.md "$out/lineamientos/" && echo "$tag" > "$out/lineamientos/VERSION"
(cd "$out" && zip -qr lineamientos-texto.zip lineamientos)
# GitHub renombra los adjuntos (espacios → puntos); el zip conserva los nombres para quien vaya a publicar
zip -q0 "$out/pptx-originales.zip" ./*.pptx
git push origin main "$tag"
gh release create "$tag" --title "$tag" --notes-from-tag \
  ./*.pptx ./*.docx Acuerdos/*.docx "$out/Logotipos.zip" "$out/iconos.zip" "$out/lineamientos-texto.zip" "$out/pptx-originales.zip"
rm -rf "$out"
