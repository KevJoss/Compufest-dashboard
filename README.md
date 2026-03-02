# Dashboard de Invitados CompuFest 📊

Este proyecto es una aplicación web interactiva construida con **Streamlit** en Python. Permite visualizar, analizar y filtrar en tiempo real los datos de los invitados registrados para el CompuFest, partiendo de un archivo Excel.

## 🚀 Características principales

- **Sincronización con Google Drive:** Permite descargar o "refrescar" la base de datos más reciente directamente desde la nube con un solo clic.
- **Filtros interactivos:** Filtra a los invitados por modalidad de asistencia ("Presencial" o "Virtual").
- **Gráficos en tiempo real:** Gráfico circular (pie chart) que actualiza el porcentaje de modalidades automáticamente.
- **Búsqueda rápida en Excel:** Las tablas generadas incluyen la columna **"ID Fila Excel"**, la cual te indica exactamente en qué fila del archivo físico puedes encontrar a la persona señalada.
- **Exportación de Datos (CSV):** Incluye un botón al final de la página para descargar todo el resultado del filtro actual en un archivo de texto `.csv` súper liviano y fácil de transportar.

---

## 🛠️ Requisitos previos

Para poder ejecutar esta aplicación en tu computadora, debes tener instalado **Python** y sus librerías correspondientes.

Abre tu terminal (Símbolo del sistema, PowerShell o VSCode) en la carpeta del proyecto y ejecuta el siguiente comando para instalar todo lo necesario:

```bash
pip install streamlit pandas openpyxl plotly gdown
```

---

## 🏃 ¿Cómo iniciar el Dashboard?

1. Abre tu terminal y asegúrate de ubicarte en la ruta raíz del proyecto (donde se encuentra la carpeta `app`).
2. Ingresa el comando para encender la aplicación:

```bash
streamlit run app/dashbpard_app.py
```

3. Se abrirá automáticamente una pestaña en tu navegador con la dirección `http://localhost:8501`.

---

## ⚠️ Sobre los Datos (Almacenamiento Local y Google Drive)

El dashboard está programado para conectarse automáticamente a Google Drive y decargar la última versión del registro de invitados. 

Sin embargo, por seguridad **(en caso de que falle la conexión a internet, Google Drive bloquee temporalmente las descargas o el archivo deje de existir en la nube)**, el sistema utiliza un archivo de respaldo o *caché local*.

### ¿Cómo configurarlo manualmente si no hay internet?
Debes asegurarte de tener el archivo Excel guardado localmente con el nombre correcto y en la carpeta adecuada:
1. Crea una carpeta llamada `data/` dentro de la carpeta `app/`.
2. Guarda o reemplaza tu Excel allí con el nombre exacto: **`CompuFest_invitados.xlsx`**
3. ¡Listo! El programa omitirá la descarga de Google Drive y leerá tus datos guardados en tu computadora.

*La estructura ideal de tus carpetas debería verse así:*
```text
/code
  └── /app
      ├── dashbpard_app.py
      └── /data
          └── CompuFest_invitados.xlsx
```

## 📝 Notas para el Administrador
- Si necesitas importar un Excel distinto desde Google Drive, puedes editar la variable `GDRIVE_FILE_ID` que se encuentra en las primeras líneas del archivo python `dashbpard_app.py`.
- Si alguien realiza un cambio al Excel mientras usas el dashboard, no necesitas reiniciar el programa, únicamente haz clic en el botón de la barra lateral **"Refrescar datos desde Google Drive"**.
