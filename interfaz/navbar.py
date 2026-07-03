from nicegui import ui


def crear_navbar(cambiar_pagina):

    with ui.header().classes(
        'w-full items-center justify-between px-8 py-3'
    ).style("""
        background: rgba(9,9,11,.85);
        backdrop-filter: blur(18px);
        border-bottom:1px solid rgba(255,255,255,.08);
    """):

        # ---------------- Logo ----------------

        with ui.row().classes('items-center'):

            ui.image("imagenes/logoPNG.png").style("""
                width:45px;
                height:45px;
                border-radius:10px;
            """)

            ui.label("NEXUS").style("""
                font-size:28px;
                font-weight:700;
                color:#5865F2;
                margin-left:12px;
            """)

        # ---------------- Menú ----------------

        with ui.row().classes('items-center').style("gap:10px;"):

            ui.button(
                "Inicio",
                on_click=lambda: cambiar_pagina("inicio")
            ).props("flat").classes("menu-btn")

            ui.button(
                "Características",
                on_click=lambda: cambiar_pagina("caracteristicas")
            ).props("flat").classes("menu-btn")

            ui.button(
                "Galería",
                on_click=lambda: cambiar_pagina("galeria")
            ).props("flat").classes("menu-btn")

            ui.button(
                "Descarga",
                on_click=lambda: cambiar_pagina("descarga")
            ).props("flat").classes("menu-btn")

            ui.button(
                "Contacto",
                on_click=lambda: cambiar_pagina("contacto")
            ).props("flat").classes("menu-btn")

        # ------------- Botón Principal -------------

        ui.button(
            "Descargar",
            on_click=lambda: cambiar_pagina("descarga")
        ).classes("btn-principal")