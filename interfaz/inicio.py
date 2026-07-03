from nicegui import ui


def mostrar():

    with ui.column().classes("w-full fade").style("padding:60px; gap:60px;"):

        # ======================================================
        # HERO
        # ======================================================

        with ui.row().classes("w-full items-center justify-between"):

            # ---------------- TEXTO ----------------

            with ui.column().style("width:45%;"):

                ui.label("NEXUS").classes("titulo")

                ui.label(
                    """
                    NEXUS es un sistema de monitoreo de equipos en red que permite supervisar múltiples computadores conectados a un servidor 
                    central en tiempo real. La aplicación facilita la visualización del estado de cada equipo, las aplicaciones en ejecución y 
                    la comunicación constante entre clientes y servidor, brindando un control eficiente y seguro de toda la red.
                    """
                ).classes("descripcion")

                with ui.row().style("margin-top:35px; gap:20px;"):

                    ui.button(
                        "Descargar"
                    ).classes("btn-principal")

                    ui.button(
                        "Ver más"
                    ).props("outline")

            # ---------------- IMAGEN ----------------

            ui.image(
                "imagenes/logoPNG.png"
            ).style("""
                width:650px;
                border-radius:20px;
            """).classes("imagen")

        # ======================================================
        # INFORMACIÓN
        # ======================================================

        ui.label(
            "¿Por qué elegir nuestra aplicación?"
        ).classes("subtitulo")

        with ui.row().classes("w-full justify-center").style(
            "gap:25px;"
        ):

            datos = [

                (
                    "imagenes/cpu.png",
                    "🖥 Monitoreo",
                    "Supervisa múltiples computadores desde un único panel de control. Visualiza en tiempo real el estado de conexión, las aplicaciones abiertas y la actividad de cada equipo conectado."
                ),

                (
                    "imagenes/red.png",
                    "🌐 Red",
                    "Nuestra arquitectura cliente-servidor permite mantener una comunicación estable entre todos los equipos, soportando múltiples conexiones simultáneas y reconexión automática cuando ocurre una pérdida de conexión."
                ),

                (
                    "imagenes/archivos.png",
                    "📁 Archivos",
                    "El sistema está diseñado para administrar la información recibida de cada cliente de forma organizada, permitiendo consultar fácilmente los datos de monitoreo y mantener un registro actualizado del estado de cada equipo."
                )

            ]

            for imagen, titulo, texto in datos:

                with ui.card().classes("card").style("""
                    width:360px;
                """):

                    ui.image(imagen).style("""
                        width:80px;
                        margin:auto;
                    """)

                    ui.label(
                        titulo
                    ).style("""
                        font-size:25px;
                        font-weight:bold;
                        margin-top:20px;
                    """)

                    ui.label(
                        texto
                    ).classes("descripcion")

        # ======================================================
        # VISTA PREVIA
        # ======================================================

        ui.label(
            "Vista previa del sistema"
        ).classes("subtitulo")

        with ui.row().classes(
            "w-full justify-center"
        ):

            ui.image(
                "imagenes/vista previa.jpeg"
            ).style("""
                width:1000px;
                border-radius:25px;
                box-shadow:0px 0px 30px rgba(88,101,242,.30);
            """).classes("imagen")

        # ======================================================
        # ESTADÍSTICAS
        # ======================================================

        ui.label(
            "Nuestro software en números"
        ).classes("subtitulo")

        with ui.row().classes(
            "w-full justify-center"
        ).style("gap:25px;"):

            estadisticas = [

                ("5+", "Equipos"),

                ("1s", "Tiempo de actualización"),

                ("24/7", "Monitoreo continuo"),

                ("100%", "Reconexión automática")

            ]

            for numero, texto in estadisticas:

                with ui.card().classes("card").style("""
                    width:230px;
                    text-align:center;
                """):

                    ui.label(numero).style("""
                        font-size:45px;
                        font-weight:800;
                        color:#5865F2;
                    """)

                    ui.label(texto).style("""
                        font-size:18px;
                        color:#BBBBBB;
                    """)

            # ======================================================
            # TECNOLOGÍAS
            # ======================================================

            ui.label(
                "Tecnologías Utilizadas"
            ).classes("subtitulo")

            tecnologias = [

                ("🐍", "Python"),

                ("🌐", "TCP Sockets"),

                ("🗄️", "MySQL"),

                ("🔒", "bcrypt"),

                ("💻", "psutil"),

                ("🖥️", "NiceGUI")

            ]

            with ui.row().classes("w-full justify-center").style("""
            gap:20px;
            flex-wrap:wrap;
            """):

                for icono, nombre in tecnologias:

                    with ui.card().classes("card").style("""
                    width:180px;
                    text-align:center;
                    """):

                        ui.label(icono).style("""
                        font-size:45px;
                        """)

                        ui.label(nombre).style("""
                        font-size:20px;
                        font-weight:bold;
                        margin-top:10px;
                        """)