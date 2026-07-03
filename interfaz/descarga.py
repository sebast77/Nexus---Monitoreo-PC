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
            "Descargar Aplicación"
        ).classes("titulo")

        ui.label(
            """
            Descarga la versión más reciente de NEXUS y comienza a supervisar los equipos de tu red de manera sencilla, rápida y segura.
            """
        ).classes("descripcion").style("""
            text-align:center;
            max-width:900px;
        """)

        # =====================================================
        # IMAGEN
        # =====================================================

        ui.image(
            "imagenes/logoPNG.png"
        ).style("""
            width:700px;
            border-radius:20px;
        """).classes("imagen")

        # =====================================================
        # INFORMACIÓN
        # =====================================================

        with ui.row().style("""
            gap:25px;
            flex-wrap:wrap;
            justify-content:center;
        """):

            datos = [

                ("Versión", "1.0.0"),

                ("Sistema", "Windows"),

                ("Tamaño", "Pendiente"),

                ("Licencia", "Privada")

            ]

            for titulo, valor in datos:

                with ui.card().classes("card").style("""
                    width:220px;
                    text-align:center;
                """):

                    ui.label(titulo).style("""
                        font-size:18px;
                        color:#BBBBBB;
                    """)

                    ui.label(valor).style("""
                        font-size:28px;
                        font-weight:bold;
                        margin-top:10px;
                        color:#5865F2;
                    """)

        # =====================================================
        # BOTÓN
        # =====================================================

        ui.button(
            "Descargar (.exe)"
        ).classes("btn-principal").style("""
            margin-top:20px;
            width:260px;
            height:55px;
            font-size:18px;
        """)

        # =====================================================
        # REQUISITOS
        # =====================================================

        ui.label(
            "Requisitos mínimos"
        ).classes("subtitulo")

        requisitos = [

            "Windows 10 o superior",

            "4 GB de memoria RAM",

            "100 MB de espacio libre",

            "Conexión a red",

            "Permisos de administrador"

        ]

        with ui.column().style("""
            width:700px;
            gap:15px;
        """):

            for requisito in requisitos:

                with ui.card().classes("card"):

                    ui.label(f"✔ {requisito}").style("""
                        font-size:18px;
                    """)

        # =====================================================
        # NOTA
        # =====================================================

        with ui.card().classes("card").style("""
            width:900px;
            text-align:center;
        """):

            ui.label(
                """
                Antes de instalar el sistema, asegúrate de que todos los equipos pertenezcan a la misma red y cuenten con los permisos 
                necesarios para establecer comunicación con el servidor. Una vez instalado, únicamente será necesario configurar la dirección IP del 
                servidor para comenzar el monitoreo.
                """
            ).classes("descripcion")