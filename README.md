# Proyecto de Inventario Universitario con Tryton

Este proyecto es un sistema básico de gestión de inventario de laboratorios, desarrollado con el framework Tryton 7.2 en Python.

---

## 📋 Requisitos Previos

Para correr este proyecto, necesitarás instalar:

- **Python 3.10**
- **PostgreSQL** (Servidor de Base de Datos)
- **Node.js** (Para el cliente web SAO)

---

## 🚀 Guía de Instalación (Nueva PC)

Sigue estos pasos para instalar y correr el proyecto en una nueva computadora.

### 1. Configurar la Base de Datos (PostgreSQL)

1.  Abre **pgAdmin** (la herramienta visual de PostgreSQL).
2.  Crea un nuevo **Rol (Usuario)**:
    - **Nombre:** `tryton_user`
    - **Contraseña:** `tryton_pass`
    - **Privilegios:** `Can log in?` (Sí)
3.  Crea una nueva **Base de Datos**:
    - **Nombre:** `tryton_project`
    - **Dueño (Owner):** `tryton_user`

### 2. Configurar el Entorno Virtual (Python)

1.  Abre una terminal (PowerShell) en la carpeta del proyecto.
2.  Crea el entorno virtual:
    ```bash
    py -3.10 -m venv venv
    ```
3.  Activa el entorno virtual:
    ```bash
    .\venv\Scripts\activate
    ```
4.  Instala las dependencias de Python:
    ```bash
    # (Asegúrate de que 'venv' esté activo)
    pip install trytond==7.2.9 psycopg2-binary tzdata
    ```

### 3. Configurar el Cliente Web (SAO)

1.  Navega a la carpeta `sao/`:
    ```bash
    cd sao
    ```
2.  Instala las dependencias de JavaScript:
    ```bash
    npm install --production --legacy-peer-deps
    ```
3.  Regresa a la carpeta raíz del proyecto:
    ```bash
    cd ..
    ```

### 4. Configurar Tryton

1.  **Crea el archivo `.conf`**:
    - Copia el archivo `trytond.conf.example` y renómbralo a `trytond.conf`.
    - **Edita `trytond.conf`** y reemplaza las rutas de `root` y `modules_path` con las **rutas absolutas** de tu nueva PC (Ej. `C:\Users\TuUsuario\Proyectos\Inventario Tryton\...`).
2.  **Inicializa la Base de Datos**:
    - (Asegúrate de que 'venv' esté activo)
    - Este comando crea las tablas base y te pedirá una contraseña para el usuario `admin`:
    ```bash
    python .\venv\Scripts\trytond-admin -c .\trytond.conf -d tryton_project --all
    ```

### 5. Instalar el Módulo Personalizado

1.  **Copia el módulo** a la carpeta `venv` (necesario para que `trytond-admin` lo detecte al registrarlo):
    ```bash
    Copy-Item -Path ".\modules\university_inventory" -Destination ".\venv\lib\site-packages\trytond\modules\" -Recurse -Force
    ```
2.  **Registra/Actualiza** el módulo en la base de datos:
    ```bash
    python .\venv\Scripts\trytond-admin -c .\trytond.conf -d tryton_project -u university_inventory
    ```

### 6. ¡Correr el Proyecto!

1.  Inicia el servidor de Tryton:
    ```bash
    python .\venv\Scripts\trytond -c .\trytond.conf
    ```
2.  Abre tu navegador en: **`http://localhost:8000`**
3.  Inicia sesión con:

    - **Usuario:** `admin`
    - **Contraseña:** (La que creaste en el paso 4).

4.  **Activa el módulo**:
    - Ve a `Administration > Modules > Modules`.
    - Filtra por `State: "Not Activated"`.
    - Busca `university_inventory`.
    - Haz clic en "MARK FOR ACTIVATION" y luego en "Perform Pending Activation/Upgrade" (en el menú de la izquierda).
    - Refresca (F5) y el menú "Inventario U" aparecerá.
