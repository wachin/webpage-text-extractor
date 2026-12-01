# Actualizar los archivos `.ts` de PyQt6 en Windows 10/11 también se puede

Cuando un proyecto PyQt6 tiene varios idiomas, tarde o temprano aparece la misma duda: *«¿se pueden regenerar los archivos `.ts` desde Windows o hace falta Linux?»*. La respuesta es **sí, se puede en Windows 10/11**, y no hace falta instalar Qt Creator.

En [repo2txt](https://github.com/wachin/repo2txt) mantenemos 15 idiomas. Toda la cadena —extraer cadenas, generar un `.ts` por idioma y compilar los `.qm`— funciona en Windows con tres herramientas muy concretas. Este artículo resume el proceso y los tropiezos más comunes.

## Las tres piezas

| Herramienta | Para qué sirve | Dónde está |
| --- | --- | --- |
| `pylupdate6` | Lee el código Python y actualiza el `.ts` base con las cadenas traducibles | `Scripts\` del intérprete donde está PyQt6 |
| `TRANSLATIONS` en `generate_translations.py` | Diccionario con las traducciones de cada idioma | `translations/generate_translations.py` |
| `lrelease.exe` | Compila cada `.ts` a `.qm` binario | Viene con las herramientas de Qt Linguist, **no** con PyQt6 |

El matiz importante es el de `lrelease.exe`: pertenece a Qt Linguist, no está incluido en PyQt6 y suele estar fuera del `PATH`. Se puede obtener con el paquete `pyqt6-tools`, sin instalar el Qt Creator completo.

## Instalación única

Desde la raíz del repositorio, en **PowerShell o cmd**:

```bat
py -m pip install -r requirements-build.txt
py -m pip install pyqt6-tools
```

Para saber dónde quedó `lrelease.exe` en tu instalación:

```bat
py -c "import sysconfig, pathlib; p = pathlib.Path(sysconfig.get_paths()['purelib']); print(p / 'qt6_applications' / 'Qt' / 'bin' / 'lrelease.exe'); print(p / 'PySide6' / 'lrelease.exe')"
```

Las ubicaciones habituales son, sustituyendo `Python311` por tu versión:

```text
%LOCALAPPDATA%\Programs\Python\Python311\Lib\site-packages\qt6_applications\Qt\bin\lrelease.exe
%LOCALAPPDATA%\Programs\Python\Python311\Lib\site-packages\PySide6\lrelease.exe
%APPDATA%\Python\Python311\site-packages\qt6_applications\Qt\bin\lrelease.exe
```

Si `where lrelease` no devuelve nada, **no pasa nada**: `generate_translations.py` busca `lrelease` en el `PATH` y también en esas carpetas (`PyQt6/Qt6/bin`, `qt6_applications/Qt/bin`, `PySide6` y `PyQt6_tools`). Solo hace falta añadir la carpeta al `PATH` si quieres ejecutar la herramienta a mano.

## El proceso completo

```bat
REM 1. Refrescar el .ts base con las cadenas que realmente usa la GUI.
REM    pylupdate6 es un ejecutable en Scripts\: "py -m pylupdate6" no funciona.
pylupdate6 --no-obsolete extract_text_gui.py --ts translations\repo2txt.ts

REM 2. Añadir las traducciones nuevas en el diccionario TRANSLATIONS
REM    de translations\generate_translations.py.
REM    NO editar translations\<locale>\repo2txt.ts a mano: el generador
REM    sobrescribe esos archivos desde el .ts base en cada ejecución.

REM 3. Regenerar los .ts por idioma y compilar los .qm.
py translations\generate_translations.py --compile
```

El resultado son archivos `translations/repo2txt_<locale>.qm`, por ejemplo `repo2txt_es_ES.qm`. El programa los carga automáticamente al iniciar. El cargador además prueba la variante solo por idioma (`es` para `es_EC`) y cualquier variante regional del mismo idioma.

## Trampa 1: usar el intérprete equivocado

Esta es la que más tiempo hizo perder. En una máquina con varias versiones de Python, `python` puede apuntar a una instalación sin `pyqt6-tools`. El síntoma es un error como:

```text
lrelease not found. Install 'pyqt6-tools' or the Qt Linguist tools,
or add the folder containing lrelease.exe to PATH.
```

Aunque el paquete esté instalado en otro intérprete. La solución es elegir explícitamente el mismo Python para instalar y para generar:

```bat
py -3.11 -m pip install pyqt6-tools
py -3.11 translations\generate_translations.py --compile
```

O llamar directamente al ejecutable completo de ese intérprete. **Los cuatro comandos del proceso deben usar el mismo Python.** En nuestro caso `python` era 3.13 y las herramientas Qt estaban en 3.11; con `py -3.11` todo funcionó a la primera.

## Trampa 2: las cadenas dinámicas no se extraen

`pylupdate6` analiza el código fuente, no ejecuta el programa. Por eso esto **no** genera entradas traducibles:

```python
FILTER_ACTIONS = [
    ("Extract content", FILTER_EXTRACT),
    ("Mention only (path)", FILTER_MENTION),
    ("Ignore completely", FILTER_IGNORE),
]

for label, action in FILTER_ACTIONS:
    combo.addItem(self.tr(label), action)   # label es una variable
```

El resultado es que esas tres etiquetas aparecen en inglés en todos los idiomas. La corrección es escribir llamadas literales para que el extractor las vea:

```python
combo.addItem(self.tr("Extract content"), FILTER_EXTRACT)
combo.addItem(self.tr("Mention only (path)"), FILTER_MENTION)
combo.addItem(self.tr("Ignore completely"), FILTER_IGNORE)
```

Cuando además las etiquetas se usan en un bucle para construir botones, conviene centralizar las cadenas en una lista de pares ya traducidos y conservar las llamadas `self.tr("...")` literales en el punto de construcción.

## Trampa 3: editar el `.ts` equivocado

El archivo base `translations/repo2txt.ts` lo regenera `pylupdate6`. Los archivos `translations/<locale>/repo2txt.ts` los regenera `generate_translations.py`. Editar a mano cualquiera de los dos es trabajo perdido en la siguiente ejecución.

Las traducciones se mantienen en el diccionario `TRANSLATIONS` del generador:

```python
TRANSLATIONS["es_ES"] = {
    "Browse…": "Examinar…",
    "Extract content": "Extraer contenido",
    "[excluded] {path}": "[excluido] {path}",
}
```

Los marcadores como `{path}` o `{count}` deben copiarse exactamente igual en la traducción. Si una cadena cambia en el código, actualiza también la clave en el diccionario; si falta, ese mensaje queda sin traducir.

Qt Linguist sirve para revisar el resultado, pero ten en cuenta que una regeneración posterior sobrescribe el `.ts` por idioma. Si quieres que un cambio sobreviva, va en `TRANSLATIONS`.

## Verificación

Antes de dar por terminado el trabajo conviene comprobar dos cosas:

1. Que no queden mensajes pendientes en los catálogos generados (`unfinished` en los `.ts` por idioma).
2. Que la aplicación carga la traducción, no solo que el `.qm` existe.

En repo2txt hay pruebas automáticas para ambas: recorren los 15 locales y comprueban que las etiquetas clave están traducidas y que ningún catálogo tiene mensajes sin terminar. Se ejecutan con el mismo intérprete que tiene las dependencias:

```bat
py -3.11 -m pytest tests\ -q
```

Cuando se cambió la descripción del diálogo *Acerca de*, apareció otro detalle: el source contenía un guion largo (—) y `QTranslator.translate()` fallaba con `UnicodeEncodeError` en la prueba. La GUI usa `QCoreApplication.translate()`, que sí lo maneja, así que la prueba se adaptó a usar la misma vía real que la aplicación.

## Linux y macOS

El flujo es idéntico, con `python3` en lugar de `py`, `pylupdate6` sin `.exe` y `lrelease` normalmente procedente del paquete Qt del sistema en vez de `pyqt6-tools`:

```bash
pylupdate6 --no-obsolete extract_text_gui.py --ts translations/repo2txt.ts
python3 translations/generate_translations.py --compile
```

## Cómo pedirle esto a un agente de IA

Si quieres que un agente de IA compruebe o repita este flujo en otro proyecto PyQt6, puedes copiar y pegar este prompt:

```text
En mi proyecto PyQt6 quiero actualizar las traducciones desde Windows 10/11.
No quiero instalar Qt Creator. Ayúdame a dejar el flujo funcionando con estos
requisitos:

1. Instalar las dependencias de build y pyqt6-tools con el mismo intérprete
   de Python que se usará después para generar los archivos.
2. Explicar que lrelease.exe viene de Qt Linguist, no de PyQt6, y que puede
   no estar en PATH; localizarlo con sysconfig.get_paths()["purelib"].
3. Actualizar el .ts base con:
   pylupdate6 --no-obsolete extract_text_gui.py --ts translations/<app>.ts
   Ten en cuenta que pylupdate6 es un ejecutable en Scripts\ y que
   "py -m pylupdate6" no funciona.
4. Mantener las traducciones en un diccionario TRANSLATIONS dentro del
   script generador, no editando a mano los .ts por idioma, porque el
   generador los sobrescribe.
5. Compilar con --compile y comprobar que se crean los .qm con el nombre
   que la aplicación carga.
6. Revisar que todas las cadenas traducibles sean llamadas literales
   self.tr("texto"). Avisar de cualquier self.tr(variable), porque
   pylupdate6 no puede extraerlo.
7. Añadir una prueba que verifique que no quedan mensajes unfinished en los
   catálogos generados y que las etiquetas clave están traducidas.
8. Usar siempre el mismo intérprete; si hay varias versiones de Python,
   invocarlo de forma explícita, por ejemplo py -3.11.

No cambies la lógica de la interfaz: solo quiero el flujo de traducciones
y las comprobaciones.
```

La idea que conviene recordar es esta: **en Windows se puede; el truco está en tener `lrelease.exe` a mano, usar siempre el mismo intérprete y escribir las cadenas de forma que el extractor pueda verlas**.
