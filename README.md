# 🧪 Proyecto de Testing Automatizado – SauceDemo

Este proyecto tiene como objetivo la automatización de pruebas funcionales sobre el sitio [https://www.saucedemo.com](https://www.saucedemo.com) utilizando **Selenium** y **Pytest**.  
El propósito principal es validar el correcto funcionamiento de distintas secciones de la aplicación web, como el login, el inventario y el carrito de compras.

--------------------------------------------------------------------------------------------------------------------

## 🚀 Descripción general

El proyecto está desarrollado en **Python** e implementa **pruebas automáticas de interfaz gráfica (UI)*.  
Cada archivo de prueba se enfoca en una funcionalidad específica del sitio.

El flujo básico que se prueba es el siguiente:

1. Acceder al sitio web.  
2. Iniciar sesión con credenciales válidas.  
3. Verificar el título de la página principal.  
4. Validar que el inventario se muestre correctamente.  
5. Agregar productos al carrito y confirmar la acción.

---------------------------------------------------------------------------------------------------------------------

## 🧩 Estructura del proyecto

📁 proyecto/
│
├── tests/
│   ├── test_login.py           # Prueba de inicio de sesión
│   ├── test_titulo.py          # Validación del título de la página
│   ├── test_inventory.py       # Verificación del inventario de productos
│   ├── test_carrito.py         # Prueba de agregado al carrito
│
├── utils/                      # Funciones auxiliares (login, setup, etc.)
│
├── report.html                 # Reporte HTML generado por pytest
│
└── main_tests.py               # Script principal para ejecutar todas las pruebas



-----------------------------------------------------------------------------------------------------------------------

## ⚙️ Tecnologías utilizadas

- **Python 3.10+**
- **Selenium WebDriver**
- **Pytest**
- **Pytest-HTML** (para generación del reporte visual)
- **Google Chrome** y **ChromeDriver**

---

## 🧰 Configuración inicial

Antes de ejecutar las pruebas, se deben instalar las dependencias necesarias:


pip install selenium pytest pytest-html
Asegurate también de tener instalado Google Chrome y el ChromeDriver compatible con tu versión.
Podés verificar la versión de ChromeDriver en:
👉 https://chromedriver.chromium.org/downloads

▶️ Ejecución de las pruebas
Para ejecutar todas las pruebas y generar un reporte HTML:
python main_tests.py

Este comando ejecutará los siguientes archivos:

-test_login.py

-test_titulo.py

-test_inventory.py

-test_carrito.py

Al finalizar, se generará un archivo report.html en la carpeta principal del proyecto.

📊 Reporte de resultados
El archivo report.html muestra un resumen visual con:

-Total de pruebas ejecutadas.

-Cantidad de pruebas exitosas y fallidas.

-Detalles de cada test con mensajes y capturas (si se implementan).

-Se puede abrir directamente en el navegador.

👨‍💻 Autor
Walter Czencz
Proyecto de automatización QA – Pruebas funcionales con Selenium y Pytest.

