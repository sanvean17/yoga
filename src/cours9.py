"""Generate the Spanish or French course 9 script with `python3 cours9.py es` or `fr`."""
from cours6 import block, card, floor_poses, legacy, part, supported_poses, t, write_pages
from cours8 import pages as previous_pages
from poses import ALL, back, chair, chair_back2, chair_back_wide, side, wall


def small_hip_hinge():
    figure = side(
        (0, 48), 73, head=76, armN=((31, 51), 1), armF=((29, 51), 1),
        legN=("A", 0, -90), legF=("A", 2, -88), footN=0, footF=0,
    )
    chair(figure, -16)
    figure.line([(-9, 56), (7, 111)], "#26756b", w=2, layer=4)
    return figure


def forearm_wall_plank():
    figure = side(
        (0, 78), 77, head=81,
        armN=("A", -4, 90), armF=("A", -6, 90),
        legN=((-15, 4), 1), legF=((-17, 4), 1), footN=0, footF=0,
    )
    wall(figure, 38, h=160)
    return figure


def high_wall_dog():
    figure = side(
        (0, 79), 47, head=44, face=-28,
        armN=((73, 124), -1), armF=((72, 123), -1),
        legN=((7, 4), 1), legF=((4, 4), 1), footN=0, footF=0,
    )
    wall(figure, 73, h=151)
    figure.arrow([(2, 91), (-15, 92)], bulge=1)
    figure.line([(-9, 87), (35, 136)], "#26756b", w=2, layer=4)
    return figure


def shoulder_reach(seated):
    if seated:
        figure = side(
            (0, 48), 90, head=90, armN=("A", 0, 0), armF=((25, 50), 1),
            legN=("A", 0, -90), legF=("A", 2, -88), footN=0, footF=0,
            extra=[("arrow", [(36, 104), (59, 104)], 0)],
        )
        chair(figure, -16)
        return figure
    return side(
        (0, 9.5), 180, head=180, face=90, armN=("A", 90, 90), armF=((-6, 5), 1),
        legN=((36, 4), 1), legF=((32, 4), 1), footN=0, footF=0,
        extra=[("arrow", [(-32, 38), (-32, 64)], 0)],
    )


def high_half_lift():
    figure = side(
        (-8, 78), 61, head=61, face=-29,
        armN=((46, 88), -1), armF=((44, 88), -1),
        legN=((2, 4), 1), legF=((0, 4), 1), footN=-4, footF=-4,
        extra=[("arrow", [(-11, 92), (-27, 92)], 0)],
    )
    chair(figure, 48)
    return figure


def low_leg_balance():
    figure = side(
        (0, 78), 90, head=90, armN=((38, 89), -1), armF=((36, 89), -1),
        legN=((26, 9), 1), legF=((0, 4), 1), footN=28, footF=-4,
        sideN="R", sideF="L", extra=[("arrow", [(39, 3), (39, 23)], 0)],
    )
    chair(figure, 40)
    return figure


def resting_chest(seated):
    if seated:
        return chair_back2((((31, 47), 1), ((-31, 47), -1)), colored=False)
    figure, _ = back(
        (0, 0), 180, face_up=True, colored=False,
        armR=((-3, -48), -1), armL=((-3, 48), 1),
        legR=((51, -14), 1), legL=((51, 14), -1), footR=(0, 6), footL=(0, 6),
    )
    figure.top_mat = (-82, -57, 78, 57)
    return figure


def knee_plank_lower():
    return side(
        (16.6, 22), 24, head=24, face=-24,
        armN=((61, 3), -1), armF=((59, 3), -1),
        legN=((-56, 4), 1), legF=((-58, 4), 1), footN=180, footF=180,
    )


def resting_hug(seated):
    if seated:
        return chair_back2((((-10, 87), -1), ((10, 84), 1)), colored=False)
    figure, _ = back(
        (0, 0), 180, face_up=True, colored=False,
        armR=((-43, -10), 1), armL=((-40, 11), -1),
        legR=((65, -16), 1), legL=((65, 16), -1), footR=(0, 6), footL=(0, 6),
    )
    figure.top_mat = (-82, -45, 80, 45)
    return figure


ALL.update({
    "c_small_hinge_9": small_hip_hinge,
    "wall_forearms_9": forearm_wall_plank,
    "wall_dog_high_9": high_wall_dog,
    "c_shoulder_reach_9": lambda: shoulder_reach(seated=True),
    "shoulder_reach_floor_9": lambda: shoulder_reach(seated=False),
    "half_lift_high_9": high_half_lift,
    "low_leg_balance_9": low_leg_balance,
    "c_resting_chest_9": lambda: resting_chest(seated=True),
    "resting_chest_floor_9": lambda: resting_chest(seated=False),
    "knee_plank_lower_9": knee_plank_lower,
    "c_butterfly_9": lambda: chair_back_wide("down", colored=False),
    "c_resting_hug_9": lambda: resting_hug(seated=True),
    "resting_hug_floor_9": lambda: resting_hug(seated=False),
})
floor_poses.update({
    "supine_knees", "heel_f", "shoulder_reach_floor_9", "knee_plank_lower_9",
    "rbutterfly_f", "resting_chest_floor_9", "resting_hug_floor_9", "legs_chair_f",
})
supported_poses.update({"wall_forearms_9", "wall_dog_high_9", "half_lift_high_9", "low_leg_balance_9"})


welcome = part("0:00–0:05", "1 · Accueil · prendre appui puis bouger", "1 · Bienvenida · apoyarnos antes de movernos",
    card("", "À dire au groupe", "Para decir al grupo",
        "Bonjour ! La dernière fois, on a fait la salutation au mur. Aujourd’hui, on cherche ce qui nous aide à bouger avec plus de contrôle. On sent d’abord l’appui des mains ou des pieds, puis on fait un petit mouvement. On va retrouver ce geste jusque dans l’équilibre.",
        "¡Hola! La última vez hicimos el saludo al sol en la pared. Hoy probamos cómo movernos con más control. Primero sentimos el apoyo de las manos o de los pies. Después hacemos un movimiento pequeño. Vamos a probarlo también en el equilibrio."),
)

breath = part("0:05–0:10", "2 · Respirer et se poser", "2 · Respirar y sentir el apoyo",
    card("supine_knees chair_sit", "Souffle libre · 5 fois", "Respiración tranquila · 5 veces",
        "[SU] Sur le dos, genoux pliés et pieds à plat. [/SU] [C] Dos au dossier, pieds au sol. [/C] Mains sur les côtes basses. **On inspire** et on sent les côtes s’ouvrir. **On expire** et on relâche les épaules. Cinq souffles à son rythme pour se poser avant de bouger.",
        "[SU] Boca arriba, rodillas dobladas y pies apoyados. [/SU] [C] Espalda en el respaldo y pies en el suelo. [/C] Manos sobre las costillas bajas. **Inhalamos** y sentimos cómo se abren las costillas. **Exhalamos** y soltamos los hombros. Cinco respiraciones, cada una a su ritmo, para empezar con calma."),
)

_, _, _, cat, wrists, _ = previous_pages[2][0][2]
warm_up = part("0:10–0:21", "3 · Étirements et ventre · sol ou chaise", "3 · Estiramientos y abdomen · suelo o silla",
    card("heel_f heel_c", "Ventre et talon glissé · 3 fois par côté", "Deslizar el talón · 3 veces por lado",
        "[SU] Sur le dos, pieds à plat. [/SU] [C] Assises, pieds sous les genoux. [/C] On laisse le pied gauche bien posé. **On expire** et on fait glisser le talon droit un peu vers l’avant. On sent le ventre garder le bassin tranquille. On ramène le pied en inspirant, puis on change. Si le bassin bouge, on raccourcit le trajet.",
        "[SU] Boca arriba, pies apoyados. [/SU] [C] Sentadas, pies debajo de las rodillas. [/C] Dejamos el pie izquierdo bien apoyado. **Exhalamos** y deslizamos el talón derecho un poco hacia delante. Sentimos cómo el abdomen mantiene la pelvis quieta. Volvemos al inhalar y cambiamos de lado. Si la pelvis se mueve, acortamos el recorrido."),
    card("shoulder_reach_floor_9 c_shoulder_reach_9", "Bras long, épaule mobile · 3 fois par bras", "Brazo largo, hombro móvil · 3 veces por brazo",
        "[SU] Sur le dos, bras droit vers le plafond. [/SU] [C] Dos au dossier, bras droit devant. [/C] On va un peu plus loin avec les doigts, bras long. On sent l’omoplate glisser. On relâche, puis on change de bras. Au tapis, on tourne sur le côté et on s’aide des mains pour s’asseoir.",
        "[SU] Boca arriba, brazo derecho hacia el techo. [/SU] [C] Espalda apoyada, brazo derecho al frente. [/C] Llevamos los dedos un poco más lejos, con el brazo largo. Sentimos cómo se mueve el omóplato. Aflojamos y cambiamos de brazo. En la esterilla, giramos de lado y nos sentamos con las manos."),
    card("c_shoulders seated_neck", "Épaules et nuque · 2 souffles par côté", "Hombros y cuello · 2 respiraciones por lado",
        "[SU] Assises jambes pliées ou croisées. [/SU] [C] Pieds au sol. [/C] Mains sur les cuisses. On monte et relâche les épaules trois fois. Quatre cercles dans chaque sens. Épaules basses, regard devant, on incline l’oreille vers l’épaule. On sent l’autre côté du cou s’étirer. Deux souffles, puis on change.",
        "[SU] Sentadas con las piernas dobladas o cruzadas. [/SU] [C] Pies apoyados. [/C] Manos en los muslos. Subimos y soltamos los hombros tres veces. Cuatro círculos en cada sentido. Hombros bajos, mirada al frente. Acercamos una oreja al hombro y sentimos el otro lado del cuello. Dos respiraciones y cambiamos."),
    cat,
    wrists,
    card("c_opposite_reach_8 bird_dog", "Bras et jambe opposés · 2 fois par côté", "Brazo y pierna contrarios · 2 veces por lado",
        "[SU] À quatre pattes, mains sous les épaules. On essaie pointe gauche derrière, puis bras droit devant, un à la fois. Si l’appui est sûr, on réunit les deux gestes, pointe au tapis ou un peu décollée. [/SU] [C] Main gauche sur l’assise. On avance le talon gauche et on allonge le bras droit. [/C] On respire et on sent le ventre nous tenir. Deux fois par côté.",
        "[SU] A cuatro patas, manos bajo los hombros. Probamos la punta izquierda atrás y el brazo derecho al frente, por separado. Si estamos firmes, unimos los dos gestos, punta apoyada o un poquito levantada. [/SU] [C] Mano izquierda en el asiento. Adelantamos el talón izquierdo y alargamos el brazo derecho. [/C] Respiramos y sentimos el apoyo del abdomen. Dos veces por lado."),
)

practice = part("0:21–0:29", "4 · Chaturanga adapté · planche puis descente", "4 · Chaturanga adaptado · plancha y bajada",
    card("", "Une démonstration de profil", "Primero lo muestro de perfil",
        "[JU] On essaie d’abord la planche, le temps d’un souffle. Puis je montre comment plier un peu les coudes. Choisissez le mur, le tapis si vous êtes à l’aise à genoux, ou la chaise. On fait une pause si les bras tremblent fort ou si un geste fait mal. [/JU]",
        "[JU] Primero probamos la plancha durante una respiración. Después os muestro cómo doblar un poco los codos. Elegid la pared, la esterilla si estáis cómodas de rodillas, o la silla. Hacemos una pausa si tiemblan mucho los brazos o si un gesto duele. [/JU]"),
    card("wall_press_start_8 wall_forearms_9", "1 · Planche haute · deux petites poussées", "1 · Plancha alta · dos empujes suaves",
        "[CP] Paumes au mur à largeur d’épaules, pieds proches. On allonge le corps des chevilles aux épaules. Bras longs, on repousse un peu le mur, comme avec les doigts au plafond. On sent les omoplates s’écarter, puis on relâche un peu. Deux fois, en respirant. Si les poignets gênent, on pose les avant-bras et on tient un souffle. [/CP] [C] Pieds au sol, on presse doucement les paumes sur les cuisses, puis on relâche. [/C]",
        "[CP] Palmas en la pared al ancho de los hombros, pies cerca. Alargamos el cuerpo desde los tobillos hasta los hombros. Con los brazos largos, empujamos un poco la pared, como con los dedos hacia el techo. Sentimos que los omóplatos se separan. Aflojamos un poquito. Dos veces, respirando. Si molestan las muñecas, apoyamos los antebrazos durante una respiración. [/CP] [C] Pies apoyados. Presionamos suave las palmas sobre los muslos y soltamos. [/C]"),
    card("wall_press_start_8 wall_press_bend_8", "2 · Mini-descente au mur · 2 fois", "2 · Bajada pequeña en la pared · 2 veces",
        "[CP] Depuis la planche, on plie un peu les coudes vers l’arrière, près des côtes. La poitrine et le bassin avancent ensemble, de quelques centimètres. **On expire** en repoussant le mur et on sent l’arrière des bras travailler. Si le dos se creuse, on se redresse et on rapproche les pieds. [/CP] [C] On presse les paumes sur les cuisses en soufflant, puis on relâche. [/C] Si le bas du dos fait mal, on se redresse et on arrête la descente.",
        "[CP] Desde la plancha, doblamos un poco los codos hacia atrás, cerca de las costillas. El pecho y la pelvis avanzan juntos, unos centímetros. **Exhalamos** al empujar la pared y sentimos la parte de atrás de los brazos. Si se arquea la espalda, nos incorporamos y acercamos los pies. [/CP] [C] Presionamos las palmas sobre los muslos al soltar el aire y aflojamos. [/C] Si duele la zona lumbar, nos incorporamos y paramos la bajada."),
    card("tabletop plank_knees knee_plank_lower_9",
        "Option au tapis · planche sur les genoux, puis un petit pli",
        "Opción en la esterilla · plancha con rodillas apoyadas y bajada pequeña",
        "[SU] À quatre pattes, on recule les genoux d’un petit pas. Les épaules restent au-dessus des mains. On pousse les paumes et on respire une fois. Si l’appui est stable et confortable, on fait un petit pli des coudes. Les épaules restent plus hautes que les coudes. On repousse le tapis en soufflant, puis on ramène les genoux sous les hanches. [/SU]",
        "[SU] A cuatro patas, llevamos un poco atrás las rodillas. Los hombros quedan sobre las manos. Empujamos con las palmas y respiramos una vez. Si estamos firmes y cómodas, doblamos un poquito los codos. Los hombros quedan más altos que los codos. Empujamos el suelo al soltar el aire y volvemos con las rodillas bajo las caderas. [/SU]"),
    card("", "Si la descente réveille les lombaires", "Si la bajada provoca dolor lumbar",
        "Pour cette séance, propose une planche très haute au mur le temps d’un souffle, si elle est confortable. Sur chaise, pieds à plat, une légère pression des paumes sur les cuisses est une autre option. Montre la descente de profil et donne un seul repère à la fois.",
        "En esta clase, ofrece una plancha casi vertical en la pared durante una respiración, si es cómoda. En la silla, con los pies apoyados, otra opción es presionar suave las manos sobre los muslos. Muestra la bajada de perfil y da una indicación cada vez."),
)

dog = part("0:29–0:35", "5 · Chien · incliner le buste depuis les hanches", "5 · Perro · inclinar el torso desde las caderas",
    card("c_small_hinge_9 hip_back_8", "1 · Sentir le pli des hanches", "1 · Sentir el pliegue de las caderas",
        "[C] Pieds à plat. On pose les doigts au pli des hanches, là où les cuisses rejoignent le bassin. On se grandit et on incline un tout petit peu le buste depuis ce pli. La nuque suit le dos. On revient. [/C] [SU] À quatre pattes, mains sous les épaules. On garde les genoux posés et on recule un peu le bassin, puis on revient. Si les bras tremblent fort, on fait une pause. [/SU]",
        "[C] Pies apoyados. Ponemos los dedos en el pliegue donde los muslos se unen a la pelvis. Nos alargamos y nos inclinamos un poquito desde ahí. La nuca sigue la línea de la espalda. Volvemos. [/C] [SU] A cuatro patas, manos bajo los hombros. Dejamos las rodillas apoyadas y llevamos un poco la pelvis atrás. Volvemos. Si los brazos tiemblan mucho, hacemos una pausa. [/SU]"),
    card("wall_press_start_8 wall_dog_high_9", "2 · Planche ↔ chien haut · 2 allers-retours", "2 · Plancha ↔ perro alto · 2 idas y vueltas",
        "[CP] Planche haute, mains et pieds en place. Repoussez le mur. Reculez les fesses comme pour vous asseoir, juste un peu. Les genoux se délient, la nuque suit le dos. On sent le dos s’allonger. On avance le bassin pour retrouver la planche. Deux fois. Si ça tire trop ou que les bras tremblent, on se redresse. On peut faire plus petit, plus près du mur. [/CP] De profil, montre le trait vert du bassin à la nuque.",
        "[CP] Plancha alta, manos y pies en su sitio. Empujad la pared. Llevad las nalgas un poco atrás, como para sentaros. Aflojamos las rodillas. La nuca sigue la espalda y sentimos que la espalda se alarga. Adelantamos la pelvis para volver a la plancha. Dos veces. Si tira mucho o tiemblan los brazos, nos incorporamos. Podemos probar más cerca de la pared, con el torso más alto. [/CP] De perfil, muestra la línea verde, de la pelvis a la nuca."),
)

sun = part("0:35–0:39", "6 · Salutation au soleil A · au mur", "6 · Saludo al sol A · en la pared",
    card("tadasana_heart arms_up wall_step_back_8",
        "1 · Lever les bras et trouver la planche", "1 · Subir los brazos y encontrar la plancha",
        "[CP] Mains au cœur. **On inspire**, on lève les bras à hauteur confortable. **On expire**, on pose les mains au mur. On sent le poids sur le pied gauche, puis on recule le pied droit et le gauche. On retrouve les deux pieds et un souffle dans la planche. [/CP] [C] On lève puis on baisse les bras. On glisse le pied droit derrière et on le ramène. [/C]",
        "[CP] Manos al pecho. **Inhalamos** y subimos los brazos a una altura cómoda. **Exhalamos** y ponemos las manos en la pared. Sentimos el apoyo en el pie izquierdo, llevamos el derecho atrás y luego el izquierdo. Sentimos los dos pies y respiramos una vez en la plancha. [/CP] [C] Subimos y bajamos los brazos. Llevamos atrás el pie derecho y lo traemos. [/C]"),
    card("wall_press_bend_8 wall_dog_high_9 wall_step_return_8",
        "2 · Mini-descente, petit chien et retour", "2 · Bajada pequeña, perro y vuelta",
        "[CP] Si la descente était confortable à l’atelier, on plie un peu les coudes, puis **on expire** en repoussant le mur. Depuis les bras longs, on assouplit les genoux et on recule un peu les hanches. On avance le pied droit, puis le gauche. On se redresse, mains au cœur. [/CP] [C] On presse les mains sur les cuisses. On relâche, on incline le buste un peu, puis on se redresse. [/C] [JU] On reprend en commençant à gauche. On peut respirer entre les gestes. [/JU]",
        "[CP] Si la bajada fue cómoda al practicarla, doblamos un poco los codos y **exhalamos** al empujar la pared. Con los brazos largos, aflojamos las rodillas y llevamos las caderas un poco atrás. Adelantamos el pie derecho y luego el izquierdo. Nos incorporamos, manos al pecho. [/CP] [C] Presionamos las manos sobre los muslos. Aflojamos, nos inclinamos un poco y nos incorporamos. [/C] [JU] Repetimos empezando con el izquierdo. Podemos respirar entre gestos. [/JU]"),
)

prep = part("0:39–0:41", "7a · Demi-pince haute", "7a · Media pinza alta",
    card("half_lift_high_9 c_small_hinge_9", "Ardha Uttanasana · 2 fois", "Ardha Uttanasana · 2 veces",
        "[CP] Pieds sous le bassin, mains au dossier d’une chaise calée contre le mur. Si on est stable, les mains peuvent rester sur les cuisses. [/CP] [C] Pieds à plat, mains sur les cuisses. [/C] **On expire** et on se penche un peu depuis les hanches, comme dans le chien. Genoux souples, dos long. On peut sentir l’arrière des cuisses s’allonger debout. **On inspire** et on se redresse en poussant dans les deux pieds.",
        "[CP] Pies bajo las caderas, manos en el respaldo de una silla firme contra la pared. Si estamos firmes, podemos apoyar las manos en los muslos. [/CP] [C] Pies apoyados, manos sobre los muslos. [/C] **Exhalamos** y nos inclinamos un poco desde las caderas, como en el perro. Rodillas suaves, espalda larga. De pie, podemos notar que se estira la parte de atrás de los muslos. **Inhalamos** y subimos empujando con los dos pies."),
)

balance = part("0:41–0:44", "7b · Équilibre, jambe basse devant", "7b · Equilibrio, pierna baja al frente",
    card("low_leg_balance_9 heel_c",
        "Vers Utthita Hasta Padangusthasana · 1 souffle par côté",
        "Hacia Utthita Hasta Padangusthasana · 1 respiración por lado",
        "[CP] Deux mains sur le dossier, regard fixe devant. On sent le poids sur le pied gauche. On glisse le talon droit devant, orteils levés. Buste haut, genou d’appui souple. Si on est stable, on soulève le pied droit de quelques centimètres. On sent la jambe gauche travailler. Un souffle, on repose, puis on change. [/CP] [C] Pied gauche à plat, on avance le talon droit. Un souffle, on revient et on change. [/C]",
        "[CP] Dos manos en el respaldo, mirada fija al frente. Sentimos el peso en el pie izquierdo. Deslizamos el talón derecho hacia delante, con los dedos arriba. Torso alto y rodilla de apoyo suave. Si estamos firmes, levantamos el pie derecho unos centímetros. Sentimos el trabajo en la pierna izquierda. Una respiración, apoyamos el pie y cambiamos. [/CP] [C] Con el pie izquierdo apoyado, adelantamos el talón derecho. Una respiración, volvemos y cambiamos. [/C]"),
)

_, child, _, _, _, _, knee = previous_pages[6][0][2]

stretches = (
    card(child[0], "1 · Enfant adapté · 3 souffles", "1 · Postura del niño adaptada · 3 respiraciones",
        child[2][1], child[2][0]),
    card("rbutterfly_f c_butterfly_9",
        "2 · Papillon allongé · 3 souffles", "2 · Mariposa tumbada · 3 respiraciones",
        "[SU] Sur le dos, plantes des pieds ensemble, talons loin du bassin. Les genoux s’ouvrent à leur aise. On sent l’intérieur des cuisses se relâcher. Si ça gêne, on repose les pieds à plat. [/SU] [C] Dos au dossier, pieds un peu écartés et genoux dans le même sens. Les mains reposent sur les cuisses. [/C] Trois souffles tranquilles.",
        "[SU] Boca arriba, juntamos las plantas de los pies, talones lejos de la pelvis. Las rodillas se abren a gusto. Sentimos cómo se sueltan los muslos por dentro. Si molesta, apoyamos los pies. [/SU] [C] Espalda apoyada, pies un poco separados y rodillas en la misma dirección. Manos sobre los muslos. [/C] Tres respiraciones tranquilas."),
    card("resting_chest_floor_9 c_resting_chest_9",
        "3 · Poitrine et épaules, bras bas · 3 souffles",
        "3 · Pecho y hombros, brazos bajos · 3 respiraciones",
        "[SU] Sur le dos, pieds à plat. On pose les bras un peu écartés, bien en dessous des épaules. [/SU] [C] Dos au dossier, on laisse les bras près du corps. [/C] Paumes ouvertes, coudes souples. On sent le devant des épaules s’ouvrir avec le souffle. Si ça tire, on rapproche les bras du corps.",
        "[SU] Boca arriba, pies apoyados. Dejamos los brazos un poco separados y bien por debajo de los hombros. [/SU] [C] Con la espalda apoyada, dejamos los brazos cerca del cuerpo. [/C] Palmas abiertas, codos sueltos. Sentimos que se abre la parte de delante de los hombros al respirar. Si tira, acercamos los brazos al cuerpo."),
    card("fig4_floor fig4_chair",
        "4 · Fessier, jambe croisée · 2 souffles par côté",
        "4 · Glúteo, pierna cruzada · 2 respiraciones por lado",
        "[SU] Sur le dos, genoux pliés, on pose la cheville droite sur la cuisse gauche. [/SU] [C] On fait le même croisement, pied gauche au sol, puis on incline légèrement le buste. [/C] On laisse le genou droit s’ouvrir et on sent un étirement doux dans le fessier. Si ça gêne, on remet les deux pieds au sol. Deux souffles, puis on change.",
        "[SU] Boca arriba, rodillas dobladas, apoyamos el tobillo derecho sobre el muslo izquierdo. [/SU] [C] Cruzamos igual, con el pie izquierdo en el suelo, y nos inclinamos un poco. [/C] Dejamos abrir la rodilla derecha y sentimos un estiramiento suave en el glúteo. Si molesta, apoyamos los dos pies. Dos respiraciones y cambiamos."),
    card("resting_hug_floor_9 c_resting_hug_9",
        "5 · Haut du dos, bras croisés · 3 souffles", "5 · Espalda alta, brazos cruzados · 3 respiraciones",
        "[SU] Sur le dos, on garde les genoux pliés et la tête posée. [/SU] [C] On s’assoit, pieds à plat et dos soutenu. [/C] On croise les bras et on pose les mains sur les bras opposés. Les coudes restent souples. On relâche les épaules et on sent le haut du dos s’élargir avec le souffle. Trois souffles tranquilles, puis on ouvre les bras.",
        "[SU] Boca arriba, dejamos las rodillas dobladas y la cabeza apoyada. [/SU] [C] Nos sentamos con los pies y la espalda bien apoyados. [/C] Cruzamos los brazos y dejamos las manos sobre el brazo contrario. Los codos quedan sueltos. Relajamos los hombros y sentimos cómo se ensancha la parte alta de la espalda al respirar. Tres respiraciones tranquilas y abrimos los brazos."),
    card(knee[0], "6 · Genou vers la poitrine · 2 souffles par côté", "6 · Rodilla hacia el pecho · 2 respiraciones por lado",
        knee[2][1], knee[2][0]),
    card("legs_chair_f c_relax",
        "7 · Jambes au repos · 3 souffles", "7 · Piernas en reposo · 3 respiraciones",
        "[SU] On cale la chaise contre le mur, assise vers le tapis. Sur le dos, on pose un mollet puis l’autre sur l’assise, genoux pliés. Si on préfère, les pieds restent à plat au tapis. [/SU] [C] Dos au dossier, pieds bien à plat. [/C] On laisse les jambes peser et le bas du dos se relâcher.",
        "[SU] Colocamos la silla contra la pared, con el asiento hacia la esterilla. Boca arriba, apoyamos una pantorrilla y luego la otra en el asiento, con las rodillas dobladas. Si lo preferimos, dejamos los pies apoyados en la esterilla. [/SU] [C] Espalda en el respaldo, pies bien apoyados. [/C] Dejamos pesar las piernas y soltamos la zona lumbar."),
)

stretch_start = part("0:44–0:48", "8 · Détente · dos, hanches et bras", "8 · Relajación · espalda, caderas y brazos", *stretches[:3])
stretch_end = part("0:48–0:53", "8 · Détente · suite", "8 · Relajación · continuación", *stretches[3:])

relax = part("0:53–0:58", "9 · Relaxation au chaud", "9 · Relajación al abrigo",
    card("c_relax legs_chair_f", "Repos · 5 minutes", "Descanso · 5 minutos",
        "[SU] On peut rester les mollets sur l’assise ou remettre les pieds au tapis, un à la fois. [/SU] [C] Dos au dossier, pieds au sol et mains posées. [/C] On se couvre si on a froid. On relâche la mâchoire, les épaules et les mains. On laisse le poids du corps se déposer et le souffle aller et venir. [Silence.]",
        "[SU] Podemos dejar las pantorrillas en el asiento o volver a apoyar los pies en la esterilla, uno a uno. [/SU] [C] Espalda en el respaldo, pies apoyados y manos en reposo. [/C] Nos abrigamos si hace frío. Soltamos la mandíbula, los hombros y las manos. Dejamos que el cuerpo pese y que el aire entre y salga. [Silencio.]"),
)

COMPACT_STYLE = """
.compact-page .qcue { font-size: 10.5pt; line-height: 1.2; }
.compact-page .qn { font-size: 11pt; }
.compact-page .qc { padding: 1mm 1.6mm; }
.compact-page .qf svg { max-height: 17mm; }
.compact-page .qgrid.c2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.compact-page .qgrid.c3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.compact-page .qt { min-width: 0; }
.compact-page .qgrid.c1 .qc.c2, .compact-opening .qgrid.c2 .qc.c2 {
    flex-direction: row;
    align-items: center;
}
.compact-page .qgrid.c1 .qf.row2, .compact-opening .qgrid.c2 .qf.row2 {
    width: 41mm;
    gap: 1mm;
}
.compact-opening .qgrid.c2 { grid-template-columns: minmax(0, 1fr); }
.compact-opening .qcue { line-height: 1.17; }
.compact-opening .vb { margin-block: .35mm; padding-block: .25mm; }
.compact-flow .qgrid.c1 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.standing-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.5mm; }
.standing-pair > div { break-inside: avoid; }
.compact-flow .qgrid.c1 .qc.c2, .standing-pair .qgrid.c1 .qc.c2 { flex-direction: column; }
.compact-flow .qgrid.c1 .qf.row2, .standing-pair .qgrid.c1 .qf.row2 { width: 100%; }
"""

sources = [
    ("Chartered Society of Physiotherapy · Heel slides", "https://www.csp.org.uk/conditions/back-pain/video-exercises-back-pain"),
    ("Physitrack · Supine shoulder blade reach", "https://us.physitrack.com/home-exercise-video/serratus-punch-in-supine---version-2"),
    ("Yoga International · Chaturanga", "https://yogainternational.com/article/view/four-limbed-staff-pose1/"),
    ("South Tees Hospitals · Wall and knee press-ups", "https://www.southtees.nhs.uk/resources/combined-press-ups/"),
    ("YogaUOnline · Downward dog for beginners", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-for-beginners/downward-facing-dog-for-beginners-5-ways-to-practice/"),
    ("Yoga.org · Half Lift", "https://learn.yoga.org/poses/ardha-uttanasana"),
    ("B.K.S. Iyengar · Utthita Hasta Padangusthasana", "https://iyengarbks.yoga/pose/utthita-hasta-padangusthasana"),
    ("CP Resource · Adaptive Yoga Guide", "https://cpresource.org/sites/www/files/2024-04/Adaptive%20Yoga%20Guide%20%282%29.pdf#page=33"),
    ("NHS · Sitting exercises", "https://www.nhs.uk/live-well/exercise/sitting-exercises/"),
    ("Yoga Journal · Reclining bound angle", "https://www.yogajournal.com/poses/reclining-bound-angle-pose/"),
    ("Yoga International · Legs on a Chair", "https://yogainternational.com/class/legs-on-a-chair-pose/"),
    ("NHS · Back pain and exercise", "https://www.nhs.uk/conditions/back-pain/"),
]


def blocks(*sections):
    return "".join(block(*section) for section in sections)


if __name__ == "__main__":
    practice_heading = legacy["part"](1, "De pie, en la silla o en la esterilla", "Debout, sur chaise ou au tapis")
    rest_heading = legacy["part"](2, "En la silla o en el suelo", "Sur la chaise ou au sol")
    pages = [
        ("pg compact-page compact-opening", blocks(welcome, breath, warm_up)),
        ("pg compact-page", practice_heading + blocks(practice, dog)),
        ("pg compact-page", f'<div class="compact-flow">{block(*sun)}</div>'
         + f'<div class="standing-pair"><div>{block(*prep)}</div><div>{block(*balance)}</div></div>'
         + rest_heading + f'<div class="floor-page">{block(*stretch_start)}</div>'),
        ("pg compact-page floor-page", blocks(stretch_end, relax, previous_pages[7][1])),
    ]
    title = t("Yoga suave · Apoyo y movimiento", "Yoga doux · Appui et mouvement")
    write_pages(9, title, pages, sources, COMPACT_STYLE)
