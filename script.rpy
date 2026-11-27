label splashscreen:
    scene black
    with dissolve

    "ADVERTENCIA: Este juego contiene temas maduros, lenguaje fuerte y contenido no apto para menores de edad."
    "Todos los personajes que aparecen en esta obra son ficticios y mayores de 18 años."

    menu:
        "¿Eres mayor de 18 años y deseas continuar?"

        "Sí.":
            return

        "No, vete a jugar Minecraft.":
            $ renpy.quit()

label start:


    python:
        nombre_ingresado = renpy.input("{b}{color=#1c0A23}¿Cómo te llamas?{/color}, {color=#c30010}(por defecto Elara){/color}{/b} ", default="Elara", length=15)
        nombre_ingresado = nombre_ingresado.strip()

    if nombre_ingresado:
        $ nombre_prota = nombre_ingresado
        
        label escena_manana:
        play music "audio/musica/Rainy Morning.mp3"
    "La mañana apenas comenzaba. Los primeros rayos del sol entraban por la ventana, anunciando el inicio de un nuevo día\npara [nombre_prota]."

    scene habitacion manana
    show ela happy2
    ela "Haa... qué bonito amaneció hoy."
    $ desbloquear("despertar")
    ela "Y lo mejor de todo es que no tengo nada que hacer..."
    hide ela happy2

    "[nombre_prota],se encontraba completamente tranquila, disfrutando de la mañana sin ninguna preocupación."
    "Lo que ella no recordaba era un pequeño detalle..."
    "Hoy era su primer día de clases."
    stop music fadeout 0.5
    $ renpy.end_replay()

transform carrera_panico: 

 yalign 1.0
 linear 0.5 xpos 0
 linear 0.5 xpos 1920
 linear 0.5 xpos 0
 linear 0.5 xpos 1920
 linear 0.5 xpos 750

show ela suprised1 at carrera_panico
with dissolve
    
ela "¡¡AAAAAAAAAA!!" with hpunch
ela "Donde, donde , donde esta"
show ela confused2 
ela "Lo habra agarrarado clae?"
ela "Iría a preguntarle pero de seguro esta ocupada\nMejor sigo buscando en otra parte"
ela "Y si busco dentro del armario"
play music "audio/musica/Rainy Morning.mp3"
hide ela suprised1

show ela uniforme_happy
with fade
ela "¡Por fin encontré mi uniforme!"

label escena_claire:
scene sala2 
with fade
show clae_loca2
with dissolve
$ desbloquear("claire")
clae "JOJOJOJO"
clae "Mira quien se ha levantado"
clae "y yo pensando que no te ibas a lenvantar"
p    " Que fastidio estar otro dia con [nombre_prota]"
hide clae_loca2
$ renpy.end_replay()


show ela uniforme_happy
with fade
ela_pensando "Oh,  La Señorita Claire esta aqui"
hide ela uniforme_happy

show ela uniforme_abrazando1 at center
with fade
ela "SEÑORITA CLAE, DEME UN ABRAZO"
show clae_fastidio31 at right
clae "NOOOOO,{w=1.0} NI SE TE OCURRA"

label escena_abrazo:
if _in_replay:
        scene sala2
        with fade

show clae_fastidio31 at right
show ela uniforme_abrazando1 at left
clae "AAAAAAA"
clae "NO , YA DIJE QUE NO"
hide clae_fastidio31
    
menu:
    "Abrazar a Claire":
        $ RutaA = "Porfin"
        $ afecto_claire += 1
        $ ruta_romantica = False

        
    "No abrazar a Claire" if not _in_replay:
        $ RutaA = "QueMal"
        $ decisiones_malas += 1
        $ ruta_mala = True


if RutaA == "Porfin":

    ela "Por fin la abracé, señorita Claire."

    clae "..."
    $ desbloquear("abrazo")
    jump ruta_amor

else:

    hide ela uniforme_abrazando1
    show clae_fastidio31
    with fade

    clae "Qué fastidio es estar contigo."

    jump ruta_mala


label ruta_amor:

    clae "Tal vez... no estuvo tan mal."
    $ renpy.end_replay()

    menu:
        "Decirle a Claire que la amas":
            $ afecto_claire += 1
            clae "¿En serio me amas?"
            ela "Sí, Claire. Te amo."
            clae "Yo también te amo, [nombre_prota]."

            jump ruta_normal
            

        "Alejarse de Claire": 
            clae "Como quieras..."

            jump ruta_normal

label ruta_normal:
            
    scene fuera_casa
     
    ela "Entonces, nos vamos a la escuela?"
    clae "" 
    return           

            
label ruta_mala:

    clae "Cada vez me caes peor."
    $ decisiones_malas += 1

    menu:
        "Intentar disculparse":
            $ decisiones_malas += 1
            clae "No me interesa lo que tengas que decir."
            ela "Lo siento, Claire. No quise molestarte."
            clae "Bueno, supongo que puedo perdonarte esta vez."

        "Ignorar a Claire":
            $ decisiones_malas += 1
            clae "No me interesa lo que tengas que decir."
            ela "..."
            clae "Bueno, supongo que puedo perdonarte esta vez."

    if decisiones_malas >= 3:

        jump ruta_mala_profunda

    else:
        
        return

label ruta_mala_profunda:

    clae "Ya no sé qué quieres de mí."

    return
