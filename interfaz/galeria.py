from nicegui import ui


def mostrar():

    with ui.column().classes("w-full fade").style("""
        padding:60px;
        gap:50px;
    """):

        # =====================================================
        # TÍTULO
        # =====================================================

        ui.label(
            "Galería"
        ).classes("titulo")

        ui.label(
            """
            Aquí podrás mostrar capturas del funcionamiento de la aplicación.
            Solamente reemplaza las imágenes por las reales cuando el proyecto
            esté terminado.
            """
        ).classes("descripcion")

        # =====================================================
        # IMAGEN DESTACADA
        # =====================================================

        ui.image(
            "imagenes/tercera y ultima terminada.jpeg"
        ).style("""
            width:100%;
            border-radius:20px;
        """).classes("imagen")

        # =====================================================
        # GALERÍA
        # =====================================================

        imagenes = [

            "imagenes/logoPNG.png",
            "imagenes/equipos.jpeg",
            "imagenes/primera integracion.jpeg",
            "imagenes/temp.jpeg",
            "imagenes/aplicaciones.jpeg",
            "imagenes/mensajes.jpeg",
        ]

        with ui.row().classes("w-full").style("""
            gap:20px;
            flex-wrap:wrap;
            justify-content:center;
        """):

            for imagen in imagenes:

                with ui.card().classes("card").style("""
                    width:360px;
                """):

                    ui.image(imagen).style("""
                        width:100%;
                        border-radius:15px;
                    """).classes("imagen")