from interfaz import (
    inicio,
    caracteristicas,
    galeria,
    descarga,
    contacto
)


class Navegacion:

    def __init__(self, contenedor):

        self.contenedor = contenedor

    def cambiar(self, pagina):

        self.contenedor.clear()

        with self.contenedor:

            if pagina == "inicio":
                inicio.mostrar()

            elif pagina == "caracteristicas":
                caracteristicas.mostrar()

            elif pagina == "galeria":
                galeria.mostrar()

            elif pagina == "descarga":
                descarga.mostrar()

            elif pagina == "contacto":
                contacto.mostrar()

            else:
                inicio.mostrar()