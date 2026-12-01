> **🇬🇧 Versión en inglés:** [README.md](README.md) — English version of this document.

# webpage-text-extractor

<p align="center">
  <img src="images/01-webpage-text-extractor.png" width="180" alt="Icono de Webpage Text Extractor">
</p>

**Extrae todo el texto de una carpeta — como una página web guardada con `Ctrl + S` en Chrome — y lo concatena en un único archivo `.txt` listo para enviar a un agente de IA.**

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue.svg)](https://www.python.org/)
[![Licencia: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](LICENSE)
[![Sin dependencias](https://img.shields.io/badge/dependencies-ninguna-orange.svg)](#requisitos)

---

## ¿Por qué existe este script?

Cuando le pides a un agente de IA (ChatGPT, Claude, un asistente local, etc.) que analice una página web, muchas veces lo más práctico no es pasarle la URL sino **el contenido real de la página**: su HTML, sus estilos, su estructura.

El flujo es este:

1. Abres la página en Google Chrome.
2. Presionas `Ctrl + S` (en macOS `⌘ + S`) y eliges **"Página web completa"**.
3. Chrome crea una carpeta con el HTML de la página **y** todos sus recursos (CSS, JS, imágenes).
4. Ejecutas este script sobre esa carpeta.
5. Obtienes **un solo archivo `.txt`** con el contenido legible de todos los archivos de texto, claramente separado por encabezados.

Ese archivo `.txt` es mucho más fácil de manejar: lo adjuntas a tu agente de IA, lo pegas en un chat, o lo procesas como quieras, sin tener que enviar decenas de archivos sueltos.

## Características

- **Recursivo**: recorre todos los subdirectorios con `os.walk`.
- **Detección de texto**: lee UTF-8 (con o sin BOM), UTF-16/UTF-32 con BOM y, si hace falta, ANSI/Windows-1252; los binarios (imágenes, fuentes, videos) se listan por nombre sin ensuciar la salida.
- **Separadores claros**: cada archivo de texto va precedido de un encabezado con su ruta completa. Los encabezados son datos, no interfaz, así que **no se traducen**:
  ```
  --- Text file content: Blog-ejemplo/pagina.html ---
  ```
- **Orden alfabético**: los archivos y carpetas se procesan ordenados, de modo que ejecutar dos veces el mismo comando produce informes idénticos byte a byte.
- **Formato idéntico en las tres versiones**: `extract_text.py`, `extract_text_simple.py` y la interfaz gráfica escriben exactamente los mismos separadores, incluso si la GUI está en español.
- **Cero dependencias**: solo biblioteca estándar de Python. No necesitas `pip install` nada.
- **Tres versiones + una interfaz gráfica**:
  - `extract_text.py` — versión con argumentos de línea de comandos (recomendada).
  - `extract_text_simple.py` — versión original mínima, editas dos variables y listo.
  - `extract_text_gui.py` — interfaz gráfica con PyQt6 (ver [Interfaz gráfica](#interfaz-gráfica-pyqt6)).

## Requisitos

- Python **3.6 o superior** (funciona en Windows, macOS y Linux).
- Ninguna dependencia externa.

Comprueba tu versión con:

```bash
python3 --version
```

## Instalación

```bash
git clone https://github.com/wachin/webpage-text-extractor.git
cd webpage-text-extractor
```

No hay nada más que instalar.

## Interfaz gráfica (PyQt6)

El proyecto también incluye una interfaz gráfica multiplataforma (Windows, Linux y macOS): [`extract_text_gui.py`](extract_text_gui.py). Es un **archivo único y autónomo** — no depende de `extract_text.py` —, así que puedes copiarlo a cualquier otro repositorio o carpeta y ejecutarlo allí (la carpeta `icons/` es opcional: solo aporta el icono del programa).

### Requisitos

- Python **3.8 o superior**.
- PyQt6:

  ```bash
  pip install PyQt6
  ```

- En **Linux**, instala las traducciones de Qt para que los diálogos estándar (*Abrir archivo / Guardar archivo*, etc.) aparezcan automáticamente en el idioma del sistema:

  ```bash
  sudo apt install qt6-translations-l10n
  ```

### Ejecutar la interfaz

```bash
python extract_text_gui.py
```

### Ejecutar la interfaz en otro idioma

La interfaz carga automáticamente la traducción que coincide con el idioma del
sistema. Para abrirla en inglés sin cambiar la configuración del sistema,
define `LANG` solo para esa sesión de terminal:

**PowerShell (Windows):**

```powershell
$env:LANG='en_US.UTF-8'; python .\extract_text_gui.py
```

**cmd.exe (Windows):**

```bat
set LANG=en_US.UTF-8 && python extract_text_gui.py
```

**Linux/macOS:**

```bash
LANG=en_US.UTF-8 python extract_text_gui.py
```

Solo afecta a la sesión de terminal actual. En PowerShell, ejecuta
`Remove-Item Env:LANG` para recuperar el idioma anterior. El mismo método
funciona con cualquier idioma disponible, por ejemplo `es_ES.UTF-8` para
español.

### Características

- **Pestaña Extracción**: selectores de carpeta de entrada, carpeta de salida y archivo de salida, con barra de progreso y registro de ejecución.
- **Pestaña Exclusiones**: 18 selectores para excluir directorios o archivos de la extracción (cada uno puede apuntar a un directorio o a un archivo). **Agregar varias carpetas…** permite seleccionar varias carpetas de una vez y rellena los selectores automáticamente, y marcar **Mostrar archivos y carpetas ocultos** revela elementos como `.git` que el sistema oculta por defecto (también se extraen, así que normalmente querrás excluirlos).
- **Pestaña Filtro por extensión**: reglas que se comparan por extensión (`.svg`, `.min.js`) o por nombre exacto de archivo (`package-lock.json`) con tres acciones:
  - **Extraer contenido** — la extracción de texto normal.
  - **Solo mencionar (ruta)** — se escribe la ruta en el informe pero no se lee el archivo, por ejemplo `/ruta/del/archivo/diseño.svg`.
  - **Ignorar por completo** — el archivo no aparece en el informe.

  Las reglas de nombre exacto tienen prioridad sobre las de extensión, y gana la extensión más larga (`.min.js` sobre `.js`); una regla posterior sustituye a otra anterior con el mismo patrón. Las reglas se guardan entre sesiones. Las reglas predeterminadas dejan como *Solo mencionar* `.svg`, `.map`, `.min.js`, `.min.css`, archivos de bloqueo, `package-lock.json`, `npm-shrinkwrap.json`, `pnpm-lock.yaml`, `go.sum` y las fuentes de traducción de Qt (`.ts`); **Agregar reglas comunes** las restaura y **Borrar todas las reglas** las elimina. Elegir *Extraer contenido* también anula la detección integrada de binarios, así que puedes incluir el código de un SVG si de verdad lo necesitas.

  ![Pestaña Filtro por extensión de la interfaz gráfica](images/03-Extension-filter.png)

- **Pestaña Archivos de desarrollo**: por defecto el informe deja fuera las
  carpetas y archivos que pertenecen a las herramientas de un repositorio y no
  al proyecto: `.git`, `.svn`, `.hg`, `.venv`, `venv`, `env`, `__pycache__`, las
  cachés de Python y JavaScript, `node_modules`, `.next`, `dist`, `build`,
  `.idea`, `.vscode`, `.DS_Store`, `Thumbs.db` y los archivos legales habituales
  (`LICENSE`, `COPYING`, `NOTICE`). Se identifican **por nombre**, así que una
  carpeta `.git` se omite donde aparezca y no hay que seleccionar nada a mano.
  Las entradas omitidas se anotan en el registro de ejecución pero no aparecen
  en el informe. La lista es editable (se pueden añadir o quitar nombres y cada
  entrada se marca como *Carpeta* o *Archivo*), **Restaurar lista predeterminada**
  recupera los valores iniciales, y **Omitir archivos y carpetas de desarrollo**
  desactiva todo el comportamiento: desmárcalo para volver a extraerlo todo.
  La lista y la casilla se guardan entre sesiones.

- **Ayuda → Acerca de**: diálogo de información para el desarrollador — icono del programa a la izquierda, texto a la derecha — con enlace de correo y enlace web clicables (abren el cliente de correo y el navegador predeterminados).
- **Temas claro y oscuro**: _Ver → Tema_.
- **Multiplataforma**: funciona en Windows, Linux y macOS; el estilo `Fusion` garantiza el mismo aspecto y temas funcionales en todos.
- **Internacionalización**: la interfaz está en inglés y todas las cadenas usan `tr()`, lista para traducir con [Qt Linguist](https://doc.qt.io/qt-6/linguist-index.html). Las traducciones están disponibles para 16 idiomas: `en_US` (idioma fuente), `es_ES`, `de_DE`, `fr_FR`, `fr_CA`, `id_ID`, `ja_JP`, `ko`, `pt_BR`, `pt_PT`, `th_TH`, `tr_TR`, `ru_RU`, `zh_CN`, `zh_TW` y `zh_HK` (ver [Traducir la interfaz](#traducir-la-interfaz)).
- **Configuración rápida**: cuando el programa se lanza desde una nueva ubicación (por ejemplo, tras copiar `extract_text_gui.py` a otro repositorio), un pequeño diálogo permite elegir la carpeta de entrada entre las carpetas de esa ubicación; el archivo de salida se llama `<carpeta>_src.txt` y la carpeta de salida es la propia ubicación.
- **Configuración que acompaña al programa**: ejecutado desde su propia carpeta, guarda los ajustes en la carpeta de configuración del sistema operativo; copiado a cualquier otra carpeta, crea un `.ini` portable junto al script (ver [Dónde se guarda la configuración](#dónde-se-guarda-la-configuración)).
- **Sección "Source and destination tree"**: debajo de *Source and destination*, cuatro selectores de carpeta de entrada (*Input folder*) con su botón *Browse…*; el contenido de esas carpetas se escribe al **principio del archivo `.txt` de salida** como el comando `tree` (solo nombres), y los archivos dentro de esas carpetas **no se extraen** — solo aparecen sus nombres en el listado.

El icono del programa es [`icons/webpage-text-extractor.svg`](icons/webpage-text-extractor.svg), un SVG sencillo (sin filtros ni efectos raster) que puedes editar con [Inkscape](https://inkscape.org/).

### Captura de pantalla

**Pestaña Exclusiones** — 18 selectores, *Mostrar archivos y carpetas ocultos* para revelar elementos como `.git`, y *Agregar varias carpetas…* para rellenar varios selectores de una vez:

![Pestaña Exclusiones de la interfaz gráfica](images/02-exclusions.png)

### Dónde se guarda la configuración

La interfaz recuerda el tamaño y la posición de la ventana, las últimas
carpetas, las exclusiones, las reglas del filtro de extensiones y la lista de
archivos de desarrollo. **Dónde los guarda depende de cómo se ejecute:**

| Cómo se ejecuta | Archivo de configuración |
|---|---|
| `python extract_text_gui.py` desde su propia carpeta del repositorio | Carpeta de configuración del sistema |
| `python extract_text_gui.py` copiado a otra carpeta (portable) | `webpage-text-extractor.ini` **junto al script** |
| `.exe` portable creado con Nuitka | `webpage-text-extractor.ini` **junto al .exe** |
| AppImage portable | `webpage-text-extractor.ini` **junto al .AppImage** |

La carpeta del sistema operativo es:

| Sistema | Ruta |
|---|---|
| Windows | `%LOCALAPPDATA%\wachin\webpage-text-extractor\webpage-text-extractor.ini` |
| Linux | `~/.config/wachin/webpage-text-extractor/webpage-text-extractor.ini` |
| macOS | `~/Library/Preferences/webpage-text-extractor.ini` |

Al ejecutar el script directamente, se considera que estás en el repositorio
original si junto al script existe alguno de estos marcadores:
`extract_text.py`, `README.md`, `translations/` o `LICENSE`. En cualquier otro
caso el programa supone que es una copia portable y guarda todo junto al
script.

**Los binarios compilados son siempre portables**: el `.exe` de Nuitka y el
AppImage escriben su `.ini` a su lado, esté donde esté. El AppImage se monta en
una carpeta temporal, así que el programa usa la variable de entorno `APPIMAGE`
para localizar el `.AppImage` real y escribir allí el `.ini`.

Borra el archivo `.ini` para restablecer la configuración.

### Compilaciones portables (ZIP en Windows, AppImage en Linux)

Solo se empaqueta la interfaz gráfica. `extract_text.py` y
`extract_text_simple.py` son herramientas de terminal que solo necesitan Python
y nunca se incluyen en un ejecutable.

**Windows — carpeta portable en ZIP (Nuitka)**

[Nuitka](https://nuitka.net/) compila el código Python a C y lo enlaza con la
biblioteca de C. El resultado es un programa nativo de verdad, no un archivo
autodescomprimible.

```bash
pip install -r requirements-build.txt
bash tools/build_windows.sh
```

El script produce `dist/webpage-text-extractor-portable.zip`. Descomprímelo
donde quieras y ejecuta el `webpage-text-extractor.exe` de dentro; crea su
`.ini` a su lado, en la carpeta donde lo hayas descomprimido.

**Linux — un AppImage único**

```bash
pip install -r requirements-build.txt
# appimagetool desde https://github.com/AppImage/appimagetool/releases
bash tools/build_appimage.sh
```

El resultado es `dist/webpage-text-extractor-x86_64.AppImage`: un solo archivo
que lleva dentro Python, PyQt6, el icono y las traducciones. Cópialo a
cualquier carpeta, dale permiso de ejecución (`chmod +x`) y ejecútalo. Crea su
`.ini` a su lado.

#### Por qué un ZIP en lugar de un único `.exe`

La primera compilación de Windows usaba el modo `--onefile` de Nuitka, que
empaqueta toda la aplicación en un `.exe` que se descomprime solo en `%TEMP%`
al ejecutarse. Ese archivo fue marcado por 4 de los 65 motores de VirusTotal
que lo analizaron:

```text
Blav Pro      W32.Malware.F318630D
Microsoft     Program:Win32/Wacapec.Cml
Elastic       Malicious (high confidence)
Symantec      ML.Attribute.HighConfidence
```

Son falsos positivos — el programa extrae texto de archivos de texto — pero
bastan para que un usuario dude antes de ejecutar algo recién descargado.

Las mediciones guardadas en `8vo/pyqt6-packaging-research/` apuntan en la
dirección contraria, y son el motivo del diseño actual:

| Compilación | Resultado |
|---|---|
| Payload Nuitka `--standalone` en un ZIP portable | **0 / 65** |
| Nuitka `--standalone` (TBO) | **0 / 71** |
| PyInstaller `onedir` | 3 / 73 |
| PyInstaller `onefile` | 3 / 73 |
| Nuitka `--onefile` en un `.exe` único (primera compilación de este proyecto) | 4 / 65 |

Las mediciones se hicieron con el mismo código, los mismos metadatos PE, sin
firma y con UPX desactivado, de modo que el empaquetador y el formato son las
únicas variables.

El patrón es coherente: los motores de aprendizaje automático que hay detrás
de la mayoría de esos veredictos puntúan un binario según lo *habitual* que
sea su forma entre el software publicado. Una carpeta con DLLs nativas junto a
un `.exe` nativo es una forma corriente. Un `.exe` autodescomprimible que
lleva dentro un runtime de Python es una forma rara.

Lo que esta compilación toma de las compilaciones limpias de esa investigación:

- **`--standalone`, nunca `--onefile`.** Lo que se descarga es el ZIP, que
  nunca se puntúa como ejecutable.
- **`windows-2025` con MSVC** (`--msvc=latest`), el runner y el compilador
  que usaron las compilaciones limpias.
- **Un recurso de versión PE completo** — compañía, producto, descripción,
  ambas versiones y copyright — para que el diálogo de Propiedades del
  binario diga qué es.
- **Sin UPX**, que Nuitka no usa aquí en ningún caso.

**Lo que esto no arregla.** Son falsos positivos, y la respuesta duradera
sigue siendo un certificado de firma de código: un binario sin firmar siempre
empieza sin reputación. Las mediciones anteriores son además *n = 1
aplicación*, con cifras declaradas por el propio proyecto, y los veredictos de
los antivirus cambian con el tiempo: vuelve a analizarlos antes de confiar en
ellos. Nada de esto implica empaquetar, ofuscar ni modificar el binario, y no
debería añadirse.

**Compilar con GitHub Actions (sin herramientas locales)**

La forma recomendada de obtener los binarios es dejar que los compile GitHub.
Entra en la pestaña **Actions**, elige **build** en la columna izquierda y
pulsa **Run workflow**. Los dos trabajos se ejecutan en paralelo en las
máquinas de GitHub y, al terminar, los archivos quedan disponibles en
**Artifacts** de esa ejecución:

| Artefacto | Archivos dentro |
|---|---|
| `webpage-text-extractor-windows` | `webpage-text-extractor-portable.zip`, `SHA256SUMS.txt` |
| `webpage-text-extractor-linux` | `webpage-text-extractor-x86_64.AppImage`, `SHA256SUMS.txt` |

El flujo de trabajo no solo compila: **prueba los artefactos**. El ZIP se
descomprime en una carpeta limpia y el programa se arranca desde allí para
comprobar que crea su `.ini` a su lado, y el AppImage se ejecuta de la misma
manera. Una compilación que produzca un paquete roto falla el trabajo en lugar
de publicarse.

`SHA256SUMS.txt` se escribe junto a los archivos que describe. VirusTotal
identifica un archivo por su huella, así que un resultado de análisis sin el
hash no se puede volver a comprobar más adelante.

El flujo de trabajo también se ejecuta automáticamente al subir una etiqueta
que empiece por `v` (por ejemplo `git tag v1.0.0 && git push origin v1.0.0`).
En ese caso además crea una release de GitHub con los archivos adjuntos.

Para publicar una release desde la interfaz web, rellena el campo **tag** al
ejecutar el flujo de trabajo (p. ej. `v1.0.0`) y déjalo vacío cuando solo
quieras los artefactos.

Las dos compilaciones guardan siempre sus preferencias a su lado: el `.ini`
se crea en la carpeta desde la que las ejecutes, así que copiar el programa a
otra carpeta te da un juego de configuraciones independiente. El archivo se
escribe al arrancar, de modo que sobrevive a un cierre forzado o a un fallo.
Para ver exactamente qué archivo se está usando, ejecuta el programa con
`WTE_DEBUG=1`:

```bash
WTE_DEBUG=1 ./webpage-text-extractor-x86_64.AppImage
```

```powershell
$env:WTE_DEBUG = "1"; .\webpage-text-extractor.exe
```

Muestra `frozen`, `app_dir` y la ruta de configuración, y luego sigue
funcionando con normalidad.

**Iconos**

El SVG de `icons/` es la fuente. El juego de PNG y el `.ico` multirresolución
que usan las compilaciones se generan a partir de él (y se versionan):

```bash
python tools/make_icons.py
```


### Traducir la interfaz

Las cadenas de la interfaz se extraen de `extract_text_gui.py` en el archivo base
`translations/webpage-text-extractor.ts` y se traducen para las 16 configuraciones
regionales admitidas:

`en_US` (idioma fuente), `es_ES`, `de_DE`, `fr_FR`, `fr_CA`, `id_ID`, `ja_JP`,
`ko`, `pt_BR`, `pt_PT`, `th_TH`, `tr_TR`, `ru_RU`, `zh_CN`, `zh_TW`, `zh_HK`.

Los archivos `.ts` por configuración regional viven en
`translations/<locale>/` y se generan (y opcionalmente se compilan a `.qm`
con `lrelease`) con:

```bash
python3 translations/generate_translations.py            # escribe los archivos .ts
python3 translations/generate_translations.py --compile  # escribe .ts y compila .qm
```

`lrelease` es una herramienta de Qt Linguist, no parte de PyQt6, y no hace falta
instalar Qt Creator: el script lo busca en PATH y después en los paquetes
`pyqt6-tools` / PySide6. `pip install pyqt6-tools` basta para tenerlo si falta;
también puedes añadir a PATH la carpeta que contiene `lrelease.exe`.

Cuando cambien las cadenas de la interfaz, actualiza primero el `.ts` base para
que los mensajes nuevos existan en todos los idiomas:

```bash
pylupdate6 --no-obsolete extract_text_gui.py --ts translations/webpage-text-extractor.ts
python3 translations/generate_translations.py --compile
```

Coloca (o regenera) el archivo `webpage-text-extractor_<locale>.qm` resultante
(por ejemplo `webpage-text-extractor_es.qm`) en la carpeta `translations/` y el
programa lo cargará automáticamente al iniciar. El cargador también recurre a la
variante solo-idioma (por ejemplo `es` para `es_EC`) y a cualquier variante
regional del mismo idioma.

## Uso

### Versión con argumentos de línea de comandos (recomendada)

```bash
python extract_text.py <DIRECTORIO> [-o ARCHIVO_SALIDA] [-v] [--version]
```

| Argumento | Descripción | Por defecto |
|---|---|---|
| `directorio` | Carpeta que contiene los archivos a analizar | `Promts` |
| `-o`, `--output` | Nombre del archivo de salida | `<directorio>_src.txt` |
| `-v`, `--verbose` | Muestra en consola cada archivo procesado | desactivado |
| `--version` | Muestra la versión y termina | — |

El archivo de salida debe estar **fuera** de la carpeta de entrada. El programa
se detiene con un error si está dentro, para no sobrescribir nunca los archivos
que se están analizando.

Los archivos y carpetas se procesan en orden alfabético, así que ejecutar dos
veces el mismo comando produce informes idénticos byte a byte (útil para
comparar con `diff` o para versionar la salida).

### Versión simple

Edita las dos variables del final de `extract_text_simple.py`:

```python
directorio_a_analizar = "Promts"
archivo_de_salida = "Promts_src.txt"
```

Y ejecuta:

```bash
python extract_text_simple.py
```

Esta versión reutiliza `extract_text.py`, así que debe estar en la misma
carpeta; a cambio produce exactamente el mismo informe (misma detección de
codificación, mismos encabezados) que la versión de línea de comandos.

## Ejemplos de uso

### Ejemplo 1 — Analizar una página web guardada con `Ctrl + S`

Guardaste `https://www.digitalocean.com/resources/articles/ai-blogs` con `Ctrl + S`. Chrome te creó esto:

```
Descargas/
└── 12 AI Blogs for Keeping Up With AI Trends in 2026 _ DigitalOcean.html
└── 12 AI Blogs for Keeping Up With AI Trends in 2026 _ DigitalOcean_files/
    ├── 6994b812b10824a2.css
    ├── main-app-9d77c18dd5f52d72.js
    ├── images(6)
    └── ...
```

Ejecuta:

```bash
python extract_text.py "Descargas/12 AI Blogs for Keeping Up With AI Trends in 2026 _ DigitalOcean" -o blog_ai.txt -v
```

Salida en consola:

```
  [text]   Descargas/.../12 AI Blogs ....html
  [text]   Descargas/..._files/6994b812b10824a2.css
  [skipped, not text] Descargas/..._files/images(6)
  ...
Extraction completed: 22 text files, 3 non-text/skipped.
Report saved to blog_ai.txt.
```

Y `blog_ai.txt` quedará con este formato:

```
--- Text file content: Descargas/.../12 AI Blogs ....html ---
<!DOCTYPE html>
<html lang="en" ...>
...

--- Text file content: Descargas/..._files/6994b812b10824a2.css
...

--- Non-text file: Descargas/..._files/images(6) ---
```

Ahora adjuntas **un solo archivo** a tu agente de IA y le pides lo que necesites:

> "Este .txt contiene la página completa de un blog tecnológico (HTML + CSS). Hazme un prompt para construir una página con este mismo estilo."

### Ejemplo 2 — Usar el nombre de carpeta por defecto

Si tu carpeta se llama `Promts` (como en el script original), no necesitas argumentos:

```bash
python extract_text.py
```

Genera `Promts_src.txt`.

### Ejemplo 3 — Extraer el texto de una documentación local

Tienes una carpeta con documentación en Markdown, HTML o código fuente y quieres resumirla con IA:

```bash
python extract_text.py ./mi-proyecto/docs -o documentacion.txt
python extract_text.py ./mi-proyecto/src  -o codigo_fuente.txt -v
```

### Ejemplo 4 — Automatizar el flujo completo para varias páginas

```bash
#!/bin/bash
for carpeta in paginas_guardadas/*/; do
  nombre=$(basename "$carpeta")
  python extract_text.py "$carpeta" -o "salidas/${nombre}_src.txt"
done
```

## ¿Qué archivos reconoce como texto?

El script intenta leer **todo** como texto. Primero prueba UTF-8 (con o sin BOM), después UTF-16/UTF-32 cuando tienen BOM y, por último, la codificación preferida del sistema (ANSI en Windows) y Windows-1252. Además, omite directamente las extensiones típicamente binarias para no perder tiempo:

```
.png .jpg .jpeg .gif .webp .ico .svg .bmp
.mp4 .webm .mp3 .wav .ogg .m4a
.woff .woff2 .ttf .otf .eot
.zip .gz .br .rar .7z .pdf .exe .dll .so
```

Cualquier otro archivo que no se pueda decodificar como texto, o que parezca binario (bytes NUL o demasiados caracteres de control), se marca como `--- Non-text file: ... ---` en la salida, solo con su nombre.

En la interfaz gráfica, el **Filtro por extensión** permite ajustar esto por extensión o por nombre de archivo. Con las reglas predeterminadas, un archivo SVG se escribe en el informe así, sin su código:

```text
--- Mention only: /ruta/del/archivo/diseño.svg ---
```

## Consejos

- **Los archivos `.js` y `.css` también se extraen**: eso es intencional. Para replicar el diseño de una página (colores, tipografías, layout), el CSS es justo lo que tu agente de IA necesita.
- **Salidas grandes**: un sitio completo guardado con `Ctrl + S` puede generar varios MB de texto. Si tu agente tiene límite de contexto, procesa primero el `.html` principal o divide la salida.
- **Codificación**: UTF-8, UTF-8 con BOM, UTF-16/UTF-32 con BOM, ANSI/Windows-1252 y la codificación del sistema se detectan automáticamente. Si un archivo usa otra codificación heredada, conviértelo antes.
- **Orden de los archivos**: `os.walk` recorre en el orden del sistema de archivos. Si necesitas un orden específico, ordena la lista `archivos` dentro del script.

## Limitaciones

- No interpreta HTML: extrae el **código fuente tal cual**, no el texto visible renderizado. Esto es una ventaja para tareas de análisis y replicación de diseño, pero si quieres solo el texto visible, necesitarás algo como `BeautifulSoup` o `html2text`.
- Archivos muy grandes se cargan en memoria completa (normal para este caso de uso).

## Contribuir

Las contribuciones son bienvenidas:

1. Haz un fork del repositorio.
2. Crea una rama para tu mejora: `git checkout -b mi-mejora`.
3. Haz commit: `git commit -m "Descripción de la mejora"`.
4. Push a la rama: `git push origin mi-mejora`.
5. Abre un Pull Request.

Ideas de mejora: extracción solo del texto visible del HTML, modo de salida por archivo.

## Licencia

Este proyecto está bajo la Licencia GPL 3 — ver el archivo [LICENSE](LICENSE) para más detalles.

---

**Si te resulta útil, deja una estrella al repositorio. ¡Gracias!**