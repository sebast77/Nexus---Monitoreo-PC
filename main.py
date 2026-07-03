from nicegui import ui
import os
# ========= INTERFAZ ==========
from interfaz.estilos import aplicar_estilos
from interfaz.navbar import crear_navbar

# ========= FUNCIONES =========
from funciones.navegacion import Navegacion


# -------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# -------------------------------

aplicar_estilos()


# -------------------------------
# CONTENEDOR PRINCIPAL
# -------------------------------

with ui.column().classes('w-full'):

    # Contenedor donde cambiarán las páginas
    contenedor = ui.column().classes('w-full')


# -------------------------------
# NAVEGACIÓN
# -------------------------------

navegador = Navegacion(contenedor)

# -------------------------------
# NAVBAR
# -------------------------------

crear_navbar(navegador.cambiar)

# -------------------------------
# PÁGINA INICIAL
# -------------------------------

navegador.cambiar("inicio")


# -------------------------------
# FOOTER
# -------------------------------

with ui.footer().style("""
background:#0b0f19;
border-top:1px solid rgba(255,255,255,.08);
padding:20px;
"""):

    ui.label("© 2026 Nexus - Sistema de Monitoreo de Equipos").style(
        "color:#888;margin:auto;"
    )


ui.run(
    title="Nexus - Sistema de Monitoreo de Equipos",
    favicon="imagenes/logo.png",
    reload=False,
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8080))
)