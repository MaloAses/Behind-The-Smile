################################################################################
## Galería de escenas (con reproducción de escenas)
##
## Flujo: botón "Galería" del menú principal -> pantalla "galeria" (panel grande)
##        -> pantalla "galeria_escenas" (cuadrícula con tu marco)
##        -> al hacer clic en una escena, se REPRODUCE esa parte de la historia
##           y al terminar vuelve a la cuadrícula.
##
## Cada escena tiene:
##   ("id", "Título", "etiqueta del script", [capas de la miniatura])
## - "id": el que usas en  $ desbloquear("id")  dentro del script.
## - "etiqueta": el  label  que pusiste en script.rpy al inicio de esa escena.
## - capas: fondo + sprites SOLO para dibujar la miniatura. Cada capa es
##   ("nombre de la imagen", posición horizontal de 0.0 a 1.0).
################################################################################

## Aquí se guardan las escenas desbloqueadas (se conserva entre partidas).
default persistent.galeria = set()

## Tu imagen del marco ("SCENE GALLERY" arriba, "RETURN TO THE GALLERY" abajo).
## CAMBIA el nombre por el de tu archivo (debe estar dentro de game/).
define galeria_marco = "gui/gallery_frame.png"

## Tamaño del marco en pantalla (1920x1080). Tu imagen mide 407x240, así que
## se amplía a 1500 de ancho (factor 3.6855). Si usas una imagen más grande,
## deja el ancho igual y cambia solo "galeria_marco_zoom".
define galeria_marco_ancho = 1500
define galeria_marco_zoom = 1500.0 / 407.0

## Tu imagen de hover de la barra de abajo (la morada, de 441x17).
## CAMBIA el nombre por el de tu archivo (debe estar dentro de game/).
## Se estira para cubrir justo la barra del marco (1489x70 en pantalla).
define galeria_retorno_hover = "gui/gallery_return_hover.png"
define galeria_retorno_xzoom = 1489.0 / 441.0
define galeria_retorno_yzoom = 70.0 / 17.0

define galeria_escenas = [
    ("despertar", "Una bonita mañana", "escena_manana",
        [("habitacion manana", 0.5), ("ela happy2", 0.5)]),

    ("claire", "Buenos días, Claire", "escena_claire",
        [("sala2", 0.5), ("clae_loca2", 0.5)]),

    ("abrazo", "El abrazo", "escena_abrazo",
        [("sala2", 0.5), ("clae_fastidio31", 0.85), ("ela uniforme_abrazando1", 0.15)]),
]


init python:

    ## Se llama desde el script para desbloquear una escena:
    ##     $ desbloquear("abrazo")
    def desbloquear(id_escena):
        if id_escena not in persistent.galeria:
            persistent.galeria = set(persistent.galeria) | {id_escena}
            renpy.save_persistent()
            renpy.notify("Escena desbloqueada en la galería")


## Reduce la escena completa (1920x1080) a una miniatura de 384x216.
transform galeria_mini:
    zoom 0.2


## Pantalla 1: panel grande #####################################################
##
## Aquí por ahora solo hay un panel. Para agregar otro más adelante (por
## ejemplo "Finales"), copia el bloque "button:" y colócalo con otro xalign.

screen galeria():

    tag menu

    add gui.main_menu_background

    button:
        xysize (640, 480)
        xalign 0.5
        yalign 0.45
        padding (0, 0)
        hover_foreground Solid("#ffffff44")
        action ShowMenu("galeria_escenas")

        fixed:
            xysize (640, 480)
            clipping True

            ## Imagen de fondo del panel (puedes poner la tuya).
            add Transform("sala2", zoom=0.4445) xalign 0.5 yalign 0.5

            ## Personajes del panel (cámbialos por los que quieras).
            add Transform("ela happy2", zoom=0.5) xalign 0.25 yalign 1.0
            add Transform("clae_loca2", zoom=0.45) xalign 0.85 yalign 1.0

            ## Cinta con el nombre.
            frame:
                background Solid("#ffffffd0")
                xfill True
                yalign 1.0
                padding (20, 10)

                text "GALERÍA DE ESCENAS":
                    size 34
                    color "#1a8f9a"
                    bold True
                    xalign 0.5

    textbutton _("Volver"):
        style "return_button"
        action Return()

    key "game_menu" action Return()


## Pantalla 2: cuadrícula de escenas con tu marco ###############################
##
## Medidas (con el marco a 1500x884):
##   - barra del título:        y   0 a 107
##   - zona de escenas:         y 107 a 811
##   - barra "Return":          y 811 a 884

screen galeria_escenas():

    tag menu

    add gui.main_menu_background

    fixed:
        xysize (galeria_marco_ancho, 884)
        align (0.5, 0.5)

        ## Relleno translúcido detrás de las escenas.
        add Solid("#1b1b3a99", xsize=1470, ysize=704) xpos 15 ypos 107

        ## Tu marco.
        add Transform(galeria_marco, zoom=galeria_marco_zoom)

        ## Zona con las miniaturas (con scroll si hay muchas escenas).
        viewport:
            xpos 100
            ypos 135
            xysize (1330, 660)
            scrollbars "vertical"
            mousewheel True
            draggable True

            hbox:
                box_wrap True
                xsize 1212
                spacing 30

                for id_escena, titulo, etiqueta, capas in galeria_escenas:

                    $ abierta = id_escena in persistent.galeria

                    vbox:
                        spacing 10

                        button:
                            xysize (384, 216)
                            padding (0, 0)
                            background (None if abierta else Solid("#444444"))
                            hover_foreground (Solid("#ffffff40") if abierta else None)
                            sensitive abierta
                            action Replay(etiqueta)

                            if abierta:
                                fixed:
                                    xysize (1920, 1080)
                                    at galeria_mini

                                    for imagen, x in capas:
                                        add imagen xalign x yalign 1.0
                            else:
                                text "?" size 90 xalign 0.5 yalign 0.5 color "#aaaaaa"

                        text (titulo if abierta else "Bloqueada"):
                            size 26
                            xalign 0.5

        ## Botón "RETURN TO THE GALLERY": cubre la barra de abajo del marco.
        ## Al pasar el cursor aparece tu imagen morada de hover.
        imagebutton:
            xpos 7
            ypos 811
            idle Null(1489, 70)
            hover Transform(galeria_retorno_hover, xzoom=galeria_retorno_xzoom, yzoom=galeria_retorno_yzoom)
            action ShowMenu("galeria")

    key "game_menu" action ShowMenu("galeria")