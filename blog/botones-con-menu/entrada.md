# Botones con menú: una forma más clara de elegir opciones en una interfaz Qt

En [repo2txt](https://github.com/wachin/repo2txt) hay dos tablas donde cada fila permite elegir una opción:

- **Filtro de extensiones**: qué hacer con los archivos que coinciden con una regla (`Extraer contenido`, `Solo mencionar (ruta)`, `Ignorar por completo`).
- **Archivos de desarrollo**: si una entrada es una carpeta o un archivo.

Inicialmente usábamos un `QComboBox` en cada fila. Funcionaba, pero tenía un problema incómodo: al pasar el cursor por encima y girar la rueda del ratón, la opción cambiaba aunque el control no estuviera enfocado. El usuario podía modificar una regla sin darse cuenta.

La solución fue copiar el patrón que ya usábamos en la pestaña **Exclusiones**: un botón con un menú asociado.

## Cómo se ve

En cada fila, el botón muestra la opción actual. Un clic cambia ligeramente su color y abre un menú hacia abajo con todas las opciones.

![Botones con menú en la tabla de reglas](images/01-botones-de-reglas.png)

El menú marca la opción activa con una check, así que no hay que adivinar qué está seleccionado.

![Menú abierto con la opción activa marcada](images/02-menu-abierto.png)

Este es el mismo comportamiento que ya tenían los botones **Examinar…** de la pestaña **Exclusiones**:

![El mismo patrón en la pestaña Exclusiones](images/03-exclusiones-mismo-patron.png)

## Por qué un botón con menú y no un desplegable

Un `QComboBox` responde a la rueda del ratón por defecto. Eso es útil en muchos formularios, pero peligroso en una tabla de reglas: el puntero suele estar sobre alguna fila mientras se hace scroll por la ventana.

Con un `QPushButton` que tiene un `QMenu`:

- La rueda del ratón **nunca cambia la selección**; solo desplaza la vista.
- Todas las opciones se ven al abrir el menú, no hay que recorrerlas con la rueda.
- La opción elegida queda marcada.
- El botón reacciona visualmente al clic, igual que el resto de los botones de la interfaz.
- Funciona con teclado: `Espacio`/`Enter` abre el menú y las flechas permiten elegir.

## Cómo está implementado

La clase `MenuOptionButton` vive en `extract_text_gui.py` y hereda de `QPushButton`:

```python
class MenuOptionButton(QPushButton):
    """A push button with a menu, used instead of a row combo box."""

    def __init__(self, options, current, tooltip="", parent=None):
        super().__init__(parent)
        self._options = list(options)
        self._data = current
        self._actions = {}

        menu = QMenu(self)
        for label, data in self._options:
            action = menu.addAction(label)
            action.setCheckable(True)
            action.setChecked(data == current)
            action.setData(data)
            action.triggered.connect(
                lambda checked=False, action=action: self._choose(action)
            )
            self._actions[data] = action
        self.setMenu(menu)
        self._update_text()

    def _choose(self, action):
        self._data = action.data()
        for candidate in self._actions.values():
            candidate.setChecked(candidate is action)
        self._update_text()

    def currentData(self):
        return self._data
```

Cada fila se construye con una lista de pares `(etiqueta, valor)`:

```python
button = MenuOptionButton(
    [
        (self.tr("Extract content"), FILTER_EXTRACT),
        (self.tr("Mention only (path)"), FILTER_MENTION),
        (self.tr("Ignore completely"), FILTER_IGNORE),
    ],
    action,
    self.tr("What to do with matching files"),
)
```

El método `currentData()` mantiene la misma interfaz que tenía el `QComboBox`, así que el código que guarda la configuración no tuvo que cambiar. Las etiquetas siguen siendo cadenas literales dentro de `self.tr(...)`, por lo que `pylupdate6` las detecta y las traducciones siguen funcionando en los 15 idiomas.

## Qué se probó

- El menú contiene las tres opciones y la activa aparece marcada.
- Al elegir otra opción cambian el texto del botón, el valor devuelto por `currentData()` y la marca de check.
- Un `QWheelEvent` real sobre el botón termina rechazado (`isAccepted() == False`) y no modifica el valor.
- Ambos constructores de fila usan `MenuOptionButton`.

La suite completa quedó en 148 pruebas en verde.

## Cómo pedirle esto a un agente de IA

Si quieres que un agente de IA replique este comportamiento en otro proyecto, puedes copiar y pegar este prompt:

```text
En mi aplicación de PyQt6 tengo una tabla donde cada fila tiene un QComboBox
para elegir una opción. El problema es que, al pasar el cursor por encima y
girar la rueda del ratón, el valor cambia sin que yo haga clic.

Quiero que lo reemplaces por un botón con menú, igual al patrón que ya uso en
otra pestaña. Los requisitos son:

1. Crear una clase MenuOptionButton(QPushButton) que reciba una lista de
   pares (etiqueta, valor), el valor actual y un tooltip opcional.
2. El botón debe mostrar como texto la etiqueta del valor actual.
3. El botón debe tener un QMenu con una acción checkable por opción. La
   opción activa debe aparecer marcada.
4. Al elegir una acción, deben actualizarse el texto del botón, el valor
   interno y las marcas de check.
5. La clase debe exponer currentData() para que el código existente que leía
   combo.currentData() siga funcionando sin cambios.
6. Usar cadenas literales dentro de self.tr() para que pylupdate6 pueda
   extraerlas y traducirlas.
7. Asegurarte de que la rueda del ratón nunca cambie el valor; un botón con
   menú no debe responder a la rueda como lo hace un QComboBox.
8. Añadir una prueba que cree un QWheelEvent real, lo envíe al botón y
   compruebe que el evento queda rechazado y que currentData() no cambia.
9. Añadir una prueba que verifique las etiquetas del menú, la marca de la
   opción activa y el cambio de valor al disparar otra acción.

No cambies la lógica de guardado: solo sustituye el widget de cada fila.
```

Si el proyecto no usa PyQt6, sustituye `QPushButton`/`QMenu` por los equivalentes de tu toolkit, pero conserva la idea: **un botón que abre una lista visible, con la opción actual marcada y sin que la rueda del ratón altere nada**.
