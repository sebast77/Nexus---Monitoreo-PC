from nicegui import ui


def mostrar():

    with ui.column().classes("w-full fade").style("""
        padding:60px;
        gap:50px;
        align-items:center;
    """):

        # =====================================================
        # TÍTULO
        # =====================================================

        ui.label(
            "Contacto"
        ).classes("titulo")


        # =====================================================
        # INFORMACIÓN
        # =====================================================

        with ui.row().style("""
            gap:25px;
            flex-wrap:wrap;
            justify-content:center;
        """):

            datos = [

                ("📧", "Correo", "correo@empresa.com"),

                ("🌐", "REDES", "www.miempresa.com"),

                ("📞", "Teléfono", "+57 300 000 0000"),

                ("📍", "Ubicación", "Colombia")

            ]

            for icono, titulo, valor in datos:

                with ui.card().classes("card").style("""
                    width:280px;
                    text-align:center;
                """):

                    ui.label(icono).style("""
                        font-size:45px;
                    """)

                    ui.label(titulo).style("""
                        font-size:22px;
                        font-weight:bold;
                        margin-top:15px;
                    """)

                    ui.label(valor).classes("descripcion")

        # =====================================================
        # PIE
        # =====================================================

        ui.label(
            "Gracias por visitar nuestro proyecto."
        ).style("""
            color:#888;
            margin-top:20px;
        """)