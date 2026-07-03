from nicegui import ui


def aplicar_estilos():

    ui.add_head_html("""

<style>

/* ==========================
   IMPORTAR FUENTE
========================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700;800&display=swap');


/* ==========================
   VARIABLES
========================== */

:root{

--fondo:#09090B;

--panel:#111827;

--panel2:#18181B;

--azul:#5865F2;

--morado:#7C3AED;

--texto:#FFFFFF;

--gris:#A1A1AA;

}


/* ==========================
   GENERAL
========================== */

*{

margin:0;

padding:0;

box-sizing:border-box;

font-family:'Inter',sans-serif;

scroll-behavior:smooth;

}

body{

background:linear-gradient(
180deg,
#09090B,
#0D1117,
#09090B
);

color:white;

overflow-x:hidden;

}


/* ==========================
   SCROLL
========================== */

::-webkit-scrollbar{

width:10px;

}

::-webkit-scrollbar-thumb{

background:#5865F2;

border-radius:50px;

}

::-webkit-scrollbar-track{

background:#09090B;

}


/* ==========================
   NAVBAR
========================== */

.navbar{

background:rgba(9,9,11,.82);

backdrop-filter:blur(18px);

border-bottom:1px solid rgba(255,255,255,.08);

}


/* ==========================
   BOTONES
========================== */

.menu-btn{

transition:.35s;

border-radius:12px;

padding:12px 18px;

}

.menu-btn:hover{

background:#5865F2;

transform:translateY(-3px);

box-shadow:0 0 25px rgba(88,101,242,.5);

}


.btn-principal{

background:#5865F2;

color:white;

border-radius:14px;

padding:15px 30px;

transition:.35s;

font-weight:600;

}

.btn-principal:hover{

transform:scale(1.05);

box-shadow:0 0 30px rgba(88,101,242,.6);

}


/* ==========================
   TARJETAS
========================== */

.card{

background:#141824;

border-radius:22px;

padding:25px;

transition:.35s;

border:1px solid rgba(255,255,255,.05);

}

.card:hover{

transform:translateY(-8px);

border:1px solid #5865F2;

box-shadow:0 0 30px rgba(88,101,242,.35);

}


/* ==========================
   IMÁGENES
========================== */

.imagen{

border-radius:20px;

transition:.35s;

}

.imagen:hover{

transform:scale(1.02);

}


/* ==========================
   TITULOS
========================== */

.titulo{

font-size:56px;

font-weight:800;

line-height:65px;

}

.subtitulo{

font-size:40px;

font-weight:700;

}


/* ==========================
   TEXTO
========================== */

.descripcion{

font-size:18px;

line-height:32px;

color:#B5B5B5;

}


/* ==========================
   EFECTO GLASS
========================== */

.glass{

background:rgba(255,255,255,.05);

backdrop-filter:blur(18px);

border:1px solid rgba(255,255,255,.08);

border-radius:20px;

}


/* ==========================
   ANIMACIÓN
========================== */

.fade{

animation:fade .5s ease;

}

@keyframes fade{

from{

opacity:0;

transform:translateY(20px);

}

to{

opacity:1;

transform:translateY(0px);

}

}


/* ==========================
   FOOTER
========================== */

.footer{

color:#777;

text-align:center;

padding:35px;

margin-top:80px;

}

</style>

""")