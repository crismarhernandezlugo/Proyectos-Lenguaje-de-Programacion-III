# Sistema de Control de Gastos Personales

Este proyecto es una aplicación de consola desarrollada en Python para la gestión de ingresos y gastos personales. Permite registrar, listar, buscar, editar y eliminar movimientos, además de generar reportes básicos de balance y gastos por categoría.

## Integrantes
- Estudiante 1
- Estudiante 2
- Estudiante 3

## Descripción
El sistema facilita el control financiero mediante el registro de movimientos con detalles como ID, tipo (ingreso/gasto), descripción, monto, categoría y fecha. La información se guarda automáticamente en archivos JSON para asegurar la persistencia de los datos.

## Requisitos Técnicos
- Python 3.x
- No requiere dependencias externas adicionales.

## Instrucciones para ejecutar el programa
1. Clonar el repositorio.
2. Abrir una terminal en el directorio raíz del proyecto.
3. Ejecutar el siguiente comando:
   ```bash
   python main.py
   ```

## Estructura general del sistema
```
.
├── main.py              # Punto de entrada de la aplicación
├── README.md            # Documentación del proyecto
├── data/                # Carpeta de almacenamiento de datos
│   └── datos.json       # Archivo de persistencia de datos
└── modules/             # Módulos con la lógica del sistema
    ├── archivos.py      # Funciones para leer/escribir archivos JSON
    ├── menu.py          # Interfaz de usuario y navegación
    ├── operaciones.py   # Registro, consulta, edición y eliminación (CRUD)
    ├── reportes.py      # Generación de balances y resúmenes
    └── validaciones.py  # Validación de entradas de usuario
```

## Estándares del proyecto
Este proyecto cumple con los fundamentos de programación requeridos por la asignatura de Lenguaje de Programación III de la UNEFA:
- Variables, tipos de datos y operadores.
- Estructuras condicionales y ciclos.
- Uso de funciones con parámetros y retornos.
- Manejo de listas y diccionarios.
- Persistencia de datos mediante archivos JSON.
- Organización modular del código.
- Validaciones de entrada robustas.
