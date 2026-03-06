# Sistema de Registro de Aspirantes

## Descripción del Proyecto
Este proyecto consiste en una aplicación desarrollada en **Python** que permite gestionar el registro de aspirantes a una carrera universitaria mediante un menú interactivo en consola.

El sistema permite registrar aspirantes, visualizar la lista de registros y mantener un control básico del estado de cada aspirante dentro del proceso de admisión.

---

## Funcionalidades

El programa cuenta con las siguientes funcionalidades:

- Registro de nuevos aspirantes.
- Validación de documentos para evitar registros duplicados.
- Visualización de la lista de aspirantes registrados.
- Menú interactivo para navegar dentro del sistema.

---

## Estructura de Datos

El sistema utiliza una **lista de diccionarios** para almacenar la información de los aspirantes.

Cada aspirante contiene los siguientes campos:

- Documento
- Nombre
- Carrera
- Estado del proceso (pendiente)

Ejemplo de registro:

```python
{
 "documento": "12345678",
 "nombre": "Juan Pérez",
 "carrera": "Ingeniería de Sistemas",
 "estado": "pendiente"
}