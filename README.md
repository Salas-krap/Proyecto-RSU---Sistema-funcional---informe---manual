# 🐾 Campaña de Vacunación de Mascotas

Aplicación de escritorio desarrollada en **Python** con **Tkinter** para registrar y controlar las vacunas de mascotas durante una campaña de vacunación. Permite guardar los datos del dueño, la mascota y la vacuna aplicada, así como la fecha de la próxima dosis, y mostrar recomendaciones según el tipo de mascota.

> Proyecto académico de Ingeniería de Sistemas.

---

## 📌 Tema

**Campaña de Vacunación de Mascotas.** El sistema permite llevar el control de las vacunas aplicadas a perros, gatos y otras mascotas durante una campaña: quién es el dueño, qué vacuna se aplicó, quién la aplicó, cuándo y cuál es la fecha de la próxima dosis.

## 👥 Integrantes

| N.° | Apellidos y nombres 
|---|---|---|
| 1 | Salas Pacheco, Aldair José Aníbal|
| 2 | Miriam Huaman kcente|

- **Curso:** *(ALGORITMICA Y LENGUAJE DE PROGRAMACION ORIENTADA A OBJETOS)*
- **Docente:** *(Delgado Sequeiros Redy Demetrio)*
- **Universidad:** Universidad Andina del Cusco, Filial Quillabamba (Perú)

---

## ✨ Características

- **Registro completo (CRUD):** guardar, actualizar, eliminar y limpiar registros desde una sola ventana.
- **Búsqueda por dueño:** filtra la tabla de registros escribiendo el nombre del dueño.
- **Recomendaciones automáticas** según el tipo de mascota:
  - 🐶 Perro: parvovirus y moquillo.
  - 🐱 Gato: triple felina.
  - Otro: consultar al veterinario.
- **Validación de datos:**
  - Todos los campos son obligatorios.
  - El dueño y la mascota no pueden ser solo números.
  - Las fechas deben ser reales y con formato `dd/mm/aaaa`.
  - La próxima fecha debe ser posterior a la fecha de vacunación.
- **Persistencia en JSON:** los datos se guardan en `mascotas.json` y se cargan al abrir la aplicación.
- **Protección ante archivos dañados:** si `mascotas.json` está corrupto, se respalda como `mascotas.json.bak` y la app inicia con una lista vacía.
- **Sin dependencias externas:** usa únicamente la biblioteca estándar de Python.

---

## 🧱 Estructura del proyecto

```
.
├── main.py          # Punto de entrada de la aplicación
├── vista.py         # Interfaz gráfica (Tkinter): clase App
├── modelo.py        # Lógica de negocio: clases, validación y persistencia
└── mascotas.json    # Base de datos de registros (se crea/actualiza automáticamente)
```

### Organización del código

El proyecto separa la interfaz de la lógica, siguiendo la idea del patrón **Modelo–Vista**:

| Archivo | Responsabilidad |
|---|---|
| `modelo.py` | Clases `Mascota`, `Perro` y `Gato`; funciones `crear`, `validar`, `guardar` y `cargar`. |
| `vista.py` | Clase `App`: formulario, botones, tabla de registros y mensajes al usuario. |
| `main.py` | Crea la ventana principal y ejecuta la aplicación. |

### Programación orientada a objetos

- **Herencia:** `Perro` y `Gato` heredan de `Mascota`.
- **Polimorfismo:** cada clase redefine el método `recomendacion()` para mostrar un mensaje distinto.
- **Encapsulamiento:** cada mascota gestiona sus propios datos mediante el método `datos()`.

---

## 📋 Datos que se registran

| Campo | Descripción |
|---|---|
| Nombre del dueño | Persona responsable de la mascota |
| Veterinario o municipio | Lugar o profesional que aplicó la vacuna |
| Nombre de la mascota | Nombre del animal |
| Tipo de mascota | Perro, Gato u Otro |
| Tipo de vacuna | Antirrábica, Parvovirus, Triple Felina, Moquillo o Leucemia Felina |
| Fecha de vacunación | Formato `dd/mm/aaaa` |
| Próxima fecha | Formato `dd/mm/aaaa` |

---

## ⚙️ Requisitos

- **Python 3.8 o superior**
- **Tkinter** (viene incluido con Python en Windows y macOS).

En algunas distribuciones de Linux hay que instalarlo aparte:

```bash
sudo apt install python3-tk
```

---

## 🚀 Cómo ejecutar el proyecto

1. Clona el repositorio:

   ```bash
   git clone https://github.com/<tu-usuario>/<nombre-del-repositorio>.git
   cd <nombre-del-repositorio>
   ```

2. Ejecuta la aplicación:

   ```bash
   python main.py
   ```

   En algunos sistemas el comando es `python3 main.py`.

---

## 🖱️ Cómo usar la aplicación

1. **Registrar:** completa el formulario y presiona **Guardar**. Se mostrará una recomendación según el tipo de mascota.
2. **Consultar:** todos los registros aparecen en la tabla *Registro de Vacunas*.
3. **Buscar:** escribe el nombre del dueño en el campo de búsqueda y presiona **Buscar**. Para ver todo de nuevo, deja el campo vacío y vuelve a buscar.
4. **Actualizar:** selecciona una fila de la tabla, modifica los datos en el formulario y presiona **Actualizar**.
5. **Eliminar:** selecciona una fila y presiona **Eliminar** (se pide confirmación).
6. **Limpiar:** vacía los campos del formulario.
7. **Salir:** cierra la aplicación.

---

## 🖼️ Capturas de pantalla

### Pantalla principal
Formulario de registro, botones de acción y tabla con los registros de vacunas.

![Pantalla principal](capturas/01-pantalla-principal.png)

### Registro guardado
Al guardar, la aplicación confirma el registro y muestra una recomendación según el tipo de mascota.

![Registro guardado](capturas/02-registro-guardado.png)

### Validación de datos
Si falta algún campo o los datos no son válidos, se muestra un aviso y no se guarda el registro.

![Validación de campos](capturas/03-validacion-campos.png)

### Selección de un registro
Al seleccionar una fila, sus datos se cargan en el formulario para poder actualizarlos o eliminarlos, y aparece la recomendación correspondiente.

![Selección de un registro](capturas/04-seleccionar-registro.png)

### Búsqueda por dueño
La tabla se filtra mientras se busca por el nombre del dueño.

![Búsqueda por dueño](capturas/05-busqueda-por-dueno.png)

### Confirmación al eliminar
Antes de borrar un registro, se pide confirmación al usuario.

![Confirmación de eliminación](capturas/06-confirmar-eliminacion.png)

---

## 🗂️ Ejemplo de `mascotas.json`

Cada registro es una lista con el siguiente orden:
`dueño`, `veterinario/municipio`, `mascota`, `tipo`, `vacuna`, `fecha`, `próxima fecha`.

```json
[
  [
    "Juan Quispe",
    "Posta Veterinaria Santa Ana",
    "Firulais",
    "Perro",
    "Antirrábica",
    "03/12/2026",
    "03/03/2027"
  ]
]
```

---

## ✅ Casos de prueba

### 4.1 Pruebas de validación (`modelo.validar`)

| N.º | Caso | Resultado esperado | Resultado |
|---|---|---|---|
| P1 | Todos los datos correctos | Sin error (`None`) | Aprobada |
| P2 | Un campo vacío | «Complete todos los campos» | Aprobada |
| P3 | Dueño solo con números (`12345`) | Mensaje: debe tener letras | Aprobada |
| P4 | Mascota solo con números (`777`) | Mensaje: debe tener letras | Aprobada |
| P5 | Fecha inexistente (`31/02/2026`) | Mensaje de fecha no válida | Aprobada |
| P6 | Formato incorrecto (`2026-12-03`) | Mensaje de fecha no válida | Aprobada |
| P7 | Próxima fecha igual a la de vacunación | «La próxima fecha debe ser posterior…» | Aprobada |
| P8 | Próxima fecha anterior a la de vacunación | «La próxima fecha debe ser posterior…» | Aprobada |

### 4.2 Pruebas de clases y almacenamiento

| N.º | Caso | Resultado esperado | Resultado |
|---|---|---|---|
| P9 | `crear` con tipo Perro, Gato y Otro | Devuelve `Perro`, `Gato` y `Mascota`, cada una con su recomendación | Aprobada |
| P10 | Guardar y volver a cargar un registro | Los datos cargados son idénticos a los guardados | Aprobada |
| P11 | Archivo JSON dañado (`{no es json`) | Lista vacía y copia en `mascotas.json.bak` | Aprobada |
| P12 | JSON con un tipo desconocido (`Ave`) | Lista vacía sin cerrar el programa | Aprobada |
| P13 | Archivo `mascotas.json` inexistente | Lista vacía | Aprobada |

### 4.3 Pruebas de la interfaz

| N.º | Acción en pantalla | Resultado observado |
|---|---|---|
| P14 | Abrir el programa | Se cargan los 3 registros de ejemplo en la tabla |
| P15 | Seleccionar una fila | El formulario se llena con sus datos y aparece la recomendación en azul |
| P16 | Buscar «maría» (sin importar mayúsculas) | La tabla muestra solo el registro de María Condori |
| P17 | Pulsar **Guardar** con el formulario vacío | Aviso «Complete todos los campos»; no se guarda nada |
| P18 | Guardar un registro válido | Aviso «Registro guardado» con la recomendación; la fila aparece en la tabla y el formulario se limpia |
| P19 | Pulsar **Eliminar** con una fila seleccionada | Pide confirmación; al cancelar, no se borra nada |

---

## 🔮 Posibles mejoras

- Alertas de vacunas próximas a vencer.
- Búsqueda por nombre de mascota o tipo de vacuna.
- Exportar los registros a Excel o PDF.
- Migrar el almacenamiento de JSON a una base de datos (por ejemplo, SQLite).

---


## 📄 Licencia

Proyecto con fines académicos. Puedes agregar aquí la licencia que prefieras (por ejemplo, MIT).
