# 📝 Gestor de Notas

Aplicación de consola desarrollada en **Python** para gestionar notas de forma sencilla mediante un menú interactivo.

## ✨ Características

- ➕ Crear notas
- 📋 Mostrar notas
- 🔎 Buscar notas
- ✏️ Actualizar notas
- 🗑️ Eliminar notas
- ⭐ Marcar notas como favoritas
- ❌ Desmarcar notas favoritas
- ✅ Marcar notas como completadas
- ✅ Marcar notas como pendientes
- 📦 Archivar notas
- 📦❌ Desarchivar notas
- ⭐ Consultar notas favoritas
- 📦 Consultar notas archivadas
- 🗂️ Organización por categorías
- 📊 Estadísticas
- 📤 Exportar notas
- 💾 Crear copias de seguridad
- ⚙️ Configuración

## 🛠️ Tecnologías

- **Python**
- **SQLite**
- **Git / GitHub**

El programa utiliza una estructura modular, separando la lógica de la base de datos y las diferentes funcionalidades en módulos independientes.

## 📁 Estructura del proyecto

```text
NotasDB/
│
├── database/
│   ├── database.db
│   └── db.py
│
├── funciones_notas/
│   ├── f_actualizar_nota.py
│   ├── f_archivar_nota.py
│   ├── f_buscar_notas.py
│   ├── f_crear_copia.py
│   ├── f_crear_nota.py
│   ├── f_desarchivar_nota.py
│   ├── f_desmarcar_favorita.py
│   ├── f_eliminar_nota.py
│   ├── f_exportar_notas.py
│   ├── f_marcar_completada.py
│   ├── f_marcar_favorita.py
│   ├── f_marcar_pendiente.py
│   ├── f_mostrar_archivadas.py
│   ├── f_mostrar_categorias.py
│   ├── f_mostrar_estadisticas.py
│   ├── f_mostrar_favoritas.py
│   ├── f_mostrar_informacion.py
│   ├── f_mostrar_notas.py
│   └── limpiar.py
│
├── funciones_papelera/
│   ├── f_eliminar_nota.py
│   ├── f_restaurar_nota.py
│   ├── f_vaciar_papelera.py
│   ├── f_ver_notas.py
│   └── papelera.py
│
├── funciones_recordatorios/
│   ├── papelera_recordatorios/
│   │   ├── f_eliminar_recordatorio.py
│   │   ├── f_restaurar_recordatorio.py
│   │   ├── f_vaciar_papelera.py
│   │   ├── f_ver_recordatorios.py
│   │   └── papelera_recordatorios.py
│   ├── crear.py
│   ├── editar.py
│   ├── eliminar.py
│   └── ver.py
│
├── venv/
│
├── .gitignore
├── main.py
├── menu.png
└── README.md
└── requirements.txt