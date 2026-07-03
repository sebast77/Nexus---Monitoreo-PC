from nicegui import ui


def mostrar():

    with ui.column().classes("w-full fade").style("""
        padding:60px;
        gap:60px;
    """):

        # =====================================================
        # TÍTULO
        # =====================================================

        ui.label(
            "Características del Sistema"
        ).classes("titulo")

        ui.label(
            """
            NEXUS incorpora un conjunto de funciones diseñadas para facilitar el monitoreo y la administración de equipos en red. Cada 
            característica contribuye a ofrecer una supervisión eficiente, segura y en tiempo real.
            """
        ).classes("descripcion")

        # =====================================================
        # MÓDULOS
        # =====================================================

        caracteristicas = [

            (
                "imagenes/cpu.png",
                "🔐 Inicio de sesión seguro",
                "Acceso mediante autenticación de usuarios para garantizar que únicamente el personal autorizado pueda utilizar el sistema de monitoreo."
            ),

            (
                "imagenes/red.png",
                "🖥 Monitoreo en tiempo real",
                "Visualización constante del estado de todos los equipos conectados sin necesidad de actualizar manualmente."
            ),

            (
                "imagenes/archivos.png",
                "🔄 Reconexión automática",
                "Los clientes recuperan la comunicación con el servidor automáticamente cuando la conexión se restablece."
            ),

            (
                "imagenes/cpu.png",
                "📊 Administración de múltiples equipos",
                "El monitor puede gestionar simultáneamente numerosos computadores, cada uno identificado mediante un nombre o código único."
            ),

            (
                "imagenes/red.png",
                "📋 Detección de aplicaciones",
                "Cada cliente identifica las aplicaciones que tiene abiertas y envía esta información periódicamente al servidor."
            ),

            (
                "imagenes/archivos.png",
                "⚡ Actualización automática",
                "Toda la información del sistema se actualiza continuamente para mostrar siempre el estado más reciente de cada computador."
            )

        ]

        with ui.row().classes("w-full justify-center").style("""
            gap:25px;
            flex-wrap:wrap;
        """):

            for imagen, titulo, descripcion in caracteristicas:

                with ui.card().classes("card").style("""
                    width:360px;
                """):

                    ui.image(imagen).style("""
                        width:90px;
                        margin:auto;
                    """)

                    ui.label(titulo).style("""
                        font-size:24px;
                        font-weight:bold;
                        margin-top:20px;
                    """)

                    ui.label(descripcion).classes("descripcion")

        # =====================================================
        # CAPTURA GRANDE
        # =====================================================

        ui.label(
            "Interfaz del Programa"
        ).classes("subtitulo")

        ui.image(
            "imagenes/tercera y ultima terminada.jpeg"
        ).style("""
            width:100%;
            border-radius:20px;
        """).classes("imagen")

        # =====================================================
        # VENTAJAS
        # =====================================================

        ui.label(
            "Ventajas"
        ).classes("subtitulo")

        ventajas = [

            "⏱️ Evita revisar cada computador de forma individual gracias al monitoreo centralizado.",

            "📈 Automatiza el envío y la actualización de información, reduciendo tareas manuales.",

            "💡 La información se presenta de forma clara y organizada, facilitando su interpretación.",

            "🌐 Puede adaptarse al crecimiento de la red incorporando nuevos equipos sin afectar el funcionamiento.",

        ]

        with ui.row().classes("w-full").style("""
            gap:20px;
            flex-wrap:wrap;
        """):

            for ventaja in ventajas:

                with ui.card().classes("card").style("""
                    width:280px;
                    text-align:center;
                """):

                    ui.label(ventaja).style("""
                        font-size:18px;
                        margin-top:15px;
                    """)