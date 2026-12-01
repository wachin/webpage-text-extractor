# Un único `SHA256SUMS.txt` para todos los builds: el patrón de GitHub Actions que usa VectorCraft

Cuando una release publica más de un ejecutable —por ejemplo, un ZIP portable para Windows y un AppImage para Linux— verificar las descargas deja de ser trivial. Cada build genera su propio hash, cada artefacto viaja en su propia carpeta y, si no se tiene cuidado, aparecen varios archivos llamados `SHA256SUMS.txt` con contenidos distintos.

En [repo2txt](https://github.com/wachin/repo2txt) tuvimos ese problema exacto. La solución fue copiar el patrón que usa [VectorCraft](https://github.com/storytold/vectorcraft): **aplanar todos los artefactos en una sola carpeta, calcular un único archivo de checksums con nombres de archivo simples y subir todo desde esa misma carpeta**.

Este artículo explica el problema, el patrón y cómo reutilizarlo en otros proyectos PyQt6.

## El problema

### 1. Un checksum por plataforma no sirve para la release

Si el job de Windows calcula el hash de su ZIP y el job de Linux calcula el de su AppImage, cada artefacto termina con un `SHA256SUMS.txt` distinto:

```text
# artefacto de Windows
eabd6f6c... *repo2txt-portable.zip

# artefacto de Linux
d132551f...  repo2txt-x86_64.AppImage
```

Ambos son correctos, pero ninguno describe la release completa. Subir los dos a la misma release es imposible sin renombrarlos, y obliga al usuario a descargar dos archivos con el mismo nombre desde carpetas distintas.

> El `*` frente a los dos espacios no es un error: es el marcador de modo binario de `sha256sum`. En modo texto se usa doble espacio. `sha256sum -c` acepta ambos.

### 2. Un checksum combinado con rutas relativas tampoco ayuda

La primera versión de nuestro workflow juntó los hashes con `find`, pero manteniendo la estructura de carpetas de los artefactos:

```text
d391824c...  ./repo2txt-windows/repo2txt-portable.zip
62c57d31...  ./repo2txt-linux/repo2txt-x86_64.AppImage
```

Ese archivo se ve bien en la web, pero falla en cuanto el usuario descarga los dos ejecutables a la misma carpeta:

```console
$ sha256sum -c SHA256SUMS.txt
sha256sum: ./repo2txt-windows/repo2txt-portable.zip: No such file or directory
sha256sum: ./repo2txt-linux/repo2txt-x86_64.AppImage: No such file or directory
```

Lo que queremos son **nombres simples**, que coincidan con lo que el usuario tiene en su disco:

```text
d391824cd0beec323e8ef8b5f6b05c1afebc0e66be3095065c9207c00ccf2b16  repo2txt-portable.zip
62c57d314159f0f9d4463f2bdb0bb01885fab4b89402f626a0b36a2b9294109e  repo2txt-x86_64.AppImage
```

### 3. Los nombres repetidos chocan al aplanar

`merge-multiple: true` de `actions/download-artifact` copia el contenido de todos los artefactos en una sola carpeta. Si cada artefacto trae un `SHA256SUMS.txt`, los archivos se sobrescriben entre sí. Por eso hay que **dejar de subir checksums desde los jobs de build** y crearlos solo en el job de release.

## Cómo lo hace VectorCraft

El repositorio de VectorCraft delega su release en un workflow reutilizable:

```yaml
uses: storytold/craft-common-actions/.github/workflows/release.yml@main
```

Ese workflow llama a la action compuesta `actions/draft-release`, cuyos pasos clave son:

```yaml
- name: Download all release artifacts
  uses: actions/download-artifact@...
  with:
    pattern: release-*
    path: artifacts
    merge-multiple: true

- name: Compute checksums
  shell: bash
  working-directory: artifacts
  run: |
    sha256sum -- * | tee SHA256SUMS.txt
```

Y al final sube todo con un solo comando:

```bash
gh release upload "$tag" --clobber -- *
```

La magia está en tres decisiones:

1. **`merge-multiple: true`**: elimina las carpetas `repo2txt-windows/`, `repo2txt-linux/`, etc. Los archivos quedan hermanos.
2. **`working-directory: artifacts`**: `sha256sum` ve solo nombres de archivo, no rutas.
3. **`sha256sum -- *`**: el glob se expande antes de que `tee` cree `SHA256SUMS.txt`, así que el archivo no se incluye a sí mismo. El `--` protege si algún archivo empieza con guion.

El flujo completo:

```mermaid
flowchart LR
    W["Job Windows<br/>repo2txt-portable.zip"] --> D["download-artifact<br/>merge-multiple: true"]
    L["Job Linux<br/>repo2txt-x86_64.AppImage"] --> D
    D --> A["artifacts/<br/>zip + AppImage"]
    A --> S["sha256sum -- * | tee SHA256SUMS.txt"]
    S --> R["Publicar release<br/>files: artifacts/*"]
```

## Cómo quedó en repo2txt

### Los jobs de build solo informan del hash

Se eliminó la escritura y subida del `SHA256SUMS.txt` por plataforma. El hash se imprime en el log para poder identificar el archivo en VirusTotal, pero no se publica como artefacto:

```yaml
- name: Show the checksum
  shell: bash
  run: |
    cd dist
    sha256sum repo2txt-portable.zip

- name: Upload the artifacts
  uses: actions/upload-artifact@v5
  with:
    name: repo2txt-windows
    path: dist/repo2txt-portable.zip
    if-no-files-found: error
    retention-days: 30
```

El job de Linux hace lo mismo con `sha256sum *.AppImage` y sube solo `dist/*.AppImage`.

### El job de release crea el único checksum

```yaml
release:
  name: Publish the release
  needs: [windows, linux]
  runs-on: ubuntu-latest
  if: ${{ github.event.inputs.tag != '' || startsWith(github.ref, 'refs/tags/v') }}
  steps:
    - uses: actions/download-artifact@v4
      with:
        path: artifacts
        merge-multiple: true

    - name: Show the artifacts
      run: find artifacts -type f -printf '%p  %s bytes\n'

    - name: Write the checksums of the release
      shell: bash
      working-directory: artifacts
      run: |
        sha256sum -- * | tee SHA256SUMS.txt

    - uses: softprops/action-gh-release@v2
      with:
        tag_name: ${{ github.event.inputs.tag || github.ref_name }}
        name: repo2txt ${{ github.event.inputs.tag || github.ref_name }}
        draft: false
        prerelease: false
        files: artifacts/*
        body: |
          Portable builds of repo2txt.
          ...
```

Con `files: artifacts/*` no hay que enumerar cada ejecutable: todo lo que haya en la carpeta plana se publica, incluido el `SHA256SUMS.txt` recién creado.

Si prefieres `gh release upload` como VectorCraft, el equivalente sería:

```bash
cd artifacts
sha256sum -- * | tee SHA256SUMS.txt
gh release upload "$tag" --clobber -- *
```

## Verificación de extremo a extremo

Publicamos `v1.0.1` con este workflow. La release tiene exactamente tres archivos y el `SHA256SUMS.txt` contiene solo nombres base:

```text
d391824cd0beec323e8ef8b5f6b05c1afebc0e66be3095065c9207c00ccf2b16  repo2txt-portable.zip
62c57d314159f0f9d4463f2bdb0bb01885fab4b89402f626a0b36a2b9294109e  repo2txt-x86_64.AppImage
```

Descargando los tres archivos a una carpeta vacía:

```console
$ sha256sum -c SHA256SUMS.txt
repo2txt-portable.zip: OK
repo2txt-x86_64.AppImage: OK
```

Además añadimos una prueba de regresión para que nadie reintroduzca el formato anterior:

```python
def test_ci_publishes_a_single_flat_checksum_file() -> None:
    workflow = (REPO_ROOT / ".github" / "workflows" / "build.yml").read_text(
        encoding="utf-8"
    )
    assert "merge-multiple: true" in workflow
    assert "working-directory: artifacts" in workflow
    assert "sha256sum -- * | tee SHA256SUMS.txt" in workflow
    assert "dist/SHA256SUMS.txt" not in workflow
    assert "files: artifacts/*" in workflow
```

## Plantilla para otros proyectos PyQt6

Si vas a repetir este esquema en varios repositorios, esta es la estructura mínima. Sustituye `mi-app`, los scripts de build y los nombres de los ejecutables:

```yaml
name: build

on:
  push:
    tags: ["v*"]
  workflow_dispatch:
    inputs:
      tag:
        description: "Tag a publicar (p. ej. v1.0.0). Vacío = solo compilar."
        required: false
        default: ""

permissions:
  contents: write

env:
  APP: mi-app
  PYTHON_VERSION: "3.12"

jobs:
  windows:
    name: Windows portable ZIP
    runs-on: windows-2025
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          architecture: x64
      - name: Build
        shell: bash
        run: |
          python -m pip install -r requirements-build.txt
          bash tools/build_windows.sh       # genera dist/mi-app-portable.zip
      - uses: actions/upload-artifact@v5
        with:
          name: ${{ env.APP }}-windows
          path: dist/${{ env.APP }}-portable.zip
          if-no-files-found: error

  linux:
    name: Linux AppImage
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: ${{ env.PYTHON_VERSION }}
      - name: Build
        shell: bash
        run: |
          python -m pip install -r requirements-build.txt
          bash tools/build_appimage.sh     # genera dist/mi-app-x86_64.AppImage
      - uses: actions/upload-artifact@v5
        with:
          name: ${{ env.APP }}-linux
          path: dist/*.AppImage
          if-no-files-found: error

  release:
    name: Publish the release
    needs: [windows, linux]
    runs-on: ubuntu-latest
    if: ${{ github.event.inputs.tag != '' || startsWith(github.ref, 'refs/tags/v') }}
    steps:
      - uses: actions/download-artifact@v4
        with:
          path: artifacts
          merge-multiple: true

      - name: Compute checksums
        shell: bash
        working-directory: artifacts
        run: sha256sum -- * | tee SHA256SUMS.txt

      - uses: softprops/action-gh-release@v2
        with:
          tag_name: ${{ github.event.inputs.tag || github.ref_name }}
          name: ${{ env.APP }} ${{ github.event.inputs.tag || github.ref_name }}
          files: artifacts/*
```

Lista rápida antes de publicar:

- [ ] Cada job de build sube **solo** su ejecutable, nunca un `SHA256SUMS.txt`.
- [ ] Los nombres de los ejecutables son distintos entre plataformas (si no, `merge-multiple` los sobrescribe).
- [ ] El job de release usa `merge-multiple: true`.
- [ ] El checksum se calcula con `working-directory: artifacts` y `sha256sum -- * | tee SHA256SUMS.txt`.
- [ ] La release publica `artifacts/*`, no rutas con nombres de artefacto.
- [ ] Una prueba verifica esas cuatro cadenas en el workflow.

Si quieres firmar el archivo como VectorCraft, añade después del checksum:

```bash
gpg --batch --yes --detach-sign --armor SHA256SUMS.txt
```

y publica también `SHA256SUMS.txt.asc`. Eso exige importar la clave privada en el job con un secret; es un paso opcional.

## VirusTotal y el enlace en la descripción

VirusTotal identifica los archivos por hash, por eso conviene dejar el SHA-256 en el log de cada job y en `SHA256SUMS.txt`. Cuando el ZIP no tiene detecciones, puedes pegar el enlace del reporte en la descripción de la release:

```text
VirusTotal report for `mi-app-portable.zip` (SHA-256 `d391824c...`):
https://www.virustotal.com/gui/file/d391824cd0beec323e8ef8b5f6b05c1afebc0e66be3095065c9207c00ccf2b16
```

Ese enlace es específico de **ese build**: si recompilas y el ZIP cambia, habrá un hash nuevo y habrá que actualizarlo. Por eso no lo pusimos en el workflow, sino solo en la descripción de `v1.0.1`.

## Cómo pedirle esto a un agente de IA

Si quieres que un agente de IA aplique este patrón en otro repositorio, puedes copiar y pegar este prompt:

```text
En mi repositorio tengo un workflow de GitHub Actions con un job por plataforma
(Windows y Linux). Cada job genera un ejecutable y sube un artefacto. Quiero
publicar los dos en una release junto con un único SHA256SUMS.txt.

Requisitos:

1. Los jobs de build deben subir solo sus ejecutables. No deben crear ni
   subir un SHA256SUMS.txt propio, para evitar colisiones de nombres.
2. El job de release debe depender de todos los jobs de build y descargar
   los artefactos con actions/download-artifact usando path: artifacts y
   merge-multiple: true, para que todos los archivos queden en una carpeta
   plana sin subdirectorios por plataforma.
3. Debe calcular el checksum con working-directory: artifacts y el comando
   exacto: sha256sum -- * | tee SHA256SUMS.txt
   No usar find con rutas relativas, porque añadiría prefijos como
   ./mi-app-windows/ y entonces sha256sum -c fallaría.
4. Debe publicar la release con files: artifacts/* para que los ejecutables
   y el SHA256SUMS.txt salgan de esa misma carpeta plana.
5. Añadir una prueba que lea el workflow y compruebe que contiene
   "merge-multiple: true", "sha256sum -- * | tee SHA256SUMS.txt" y
   "files: artifacts/*", y que ya no aparece un SHA256SUMS.txt por job.
6. Verificar localmente con un directorio temporal que el comando
   sha256sum produzca solo nombres de archivo y no se incluya a sí mismo.

No cambies la lógica de compilación ni los nombres de los ejecutables: solo
reorganiza la subida de artefactos, el cálculo del checksum y la publicación
de la release.
```

La idea que debe conservar, aunque el proyecto use otra herramienta de build, es esta: **un solo directorio plano, un solo checksum, nombres que coincidan con lo que descarga el usuario**.
