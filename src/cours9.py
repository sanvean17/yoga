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


def palm_raised(seated=False):
    if seated:
        figure = side(
            (0, 48), 90, head=90, armN=((17, 139), -1), armF=((26, 54), -1),
            legN=((40, 12), 1), legF=((37, 12), 1), footN=-60, footF=-60,
        )
        chair(figure, -16)
        return figure
    figure = side(
        (0, 88), 90, head=90, armN=((13, 177), -1), armF=((37, 89), -1),
        legN=((2, 12), 1), legF=((0, 12), 1), footN=-60, footF=-60,
    )
    chair(figure, 40)
    return figure


def triceps_stretch(seated):
    if seated:
        figure = side(
            (0, 48), 90, head=90, armN=("A", 80, -130), armF=((4, 116), -1),
            legN=("A", 0, -90), legF=("A", 2, -88), footN=0, footF=0,
        )
        chair(figure, -16)
        return figure
    return side(
        (0, 9.5), 180, head=180, face=90,
        armN=("A", 110, 203), armF=((-58, 34), 1),
        legN=((36, 4), 1), legF=((32, 4), 1), footN=0, footF=0,
    )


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
    "palm_raised_9": palm_raised,
    "c_palm_raised_9": lambda: palm_raised(seated=True),
    "c_triceps_stretch_9": lambda: triceps_stretch(seated=True),
    "triceps_stretch_floor_9": lambda: triceps_stretch(seated=False),
    "knee_plank_lower_9": knee_plank_lower,
    "c_butterfly_9": lambda: chair_back_wide("down", colored=False),
    "c_resting_hug_9": lambda: resting_hug(seated=True),
    "resting_hug_floor_9": lambda: resting_hug(seated=False),
})
floor_poses.update({
    "supine_knees", "triceps_stretch_floor_9", "knee_plank_lower_9",
    "rbutterfly_f", "resting_hug_floor_9",
})
supported_poses.update({"wall_forearms_9", "wall_dog_high_9", "heel_raise", "palm_raised_9"})


welcome = part("0:00–0:05", "1 · Accueil · de la planche au chien", "1 · Bienvenida · de la plancha al perro",
    card("", "À dire au groupe", "Para decir al grupo",
        "Bonjour ! On prépare le ventre et les épaules au tapis ou sur chaise. Dans la salutation, on trouve l’appui de la planche, puis on plie un peu les coudes avant de passer au chien.",
        "¡Hola! Preparamos el abdomen y los hombros en la esterilla o en la silla. En el saludo al sol, buscamos el apoyo de la plancha y doblamos un poco los codos antes de pasar al perro."),
)

breath = part("0:05–0:10", "2 · Respirer et se poser", "2 · Respirar y sentir el apoyo",
    card("supine_knees chair_sit", "Souffle libre · 5 fois", "Respiración tranquila · 5 veces",
        "[SU] Sur le dos, genoux pliés et pieds à plat. [/SU] [C] Dos au dossier, pieds au sol. [/C] Mains sur les côtes basses. **On inspire** en sentant les côtes bouger, puis **on expire** en relâchant les épaules. Cinq souffles à son rythme. Au tapis, on passe sur le côté et on s’aide des mains pour s’asseoir.",
        "[SU] Boca arriba, rodillas dobladas y pies apoyados. [/SU] [C] Espalda en el respaldo y pies en el suelo. [/C] Manos sobre las costillas bajas. **Inhalamos** y sentimos las costillas moverse. **Exhalamos** y soltamos los hombros. Cinco respiraciones a nuestro ritmo. En la esterilla, giramos de lado y nos sentamos con ayuda de las manos."),
)

# Keep the familiar warm-up sequence in a compact opening page.
_, _, _, cat, wrists, _ = previous_pages[2][0][2]
warm_up = part("0:10–0:21", "3 · Étirements et ventre · sol ou chaise", "3 · Estiramientos y abdomen · suelo o silla",
    card("c_shoulders seated_neck", "Épaules et nuque · 2 souffles par côté", "Hombros y cuello · 2 respiraciones por lado",
        "[SU] Assises jambes pliées ou croisées. [/SU] [C] Pieds au sol. [/C] Mains sur les cuisses. On monte et relâche les épaules trois fois. Quatre cercles dans chaque sens. Épaules basses, regard devant, on incline l’oreille vers l’épaule. On sent l’autre côté du cou s’étirer. Deux souffles, puis on change.",
        "[SU] Sentadas con las piernas dobladas o cruzadas. [/SU] [C] Pies apoyados. [/C] Manos en los muslos. Subimos y soltamos los hombros tres veces. Cuatro círculos en cada sentido. Hombros bajos, mirada al frente. Acercamos una oreja al hombro y sentimos el otro lado del cuello. Dos respiraciones y cambiamos."),
    card("c_side_R sidebend_R", "Flancs · 2 souffles par côté", "Costados · 2 respiraciones por lado",
        "[SU] Assises, une main au tapis près de la hanche. [/SU] [C] Pieds au sol, une main sur l’assise. [/C] L’autre main reste à la taille ou se lève. On se grandit et on s’incline vers l’appui, les deux fesses posées. On sent le flanc s’allonger. Deux souffles, puis on change.",
        "[SU] Sentadas, una mano en el suelo junto a la cadera. [/SU] [C] Pies apoyados, una mano en el asiento. [/C] La otra mano en la cintura o arriba. Nos alargamos y nos inclinamos hacia el apoyo, con los dos glúteos apoyados. Sentimos el estiramiento en el costado. Dos respiraciones y cambiamos."),
    card("c_boat_8 boat_floor_8", "Petit bateau · 4 fois", "Barco suave · 4 veces",
        "[SU] Genoux pliés, pieds au tapis, mains derrière les cuisses. [/SU] [C] Pieds à plat, mains sur les cuisses. [/C] Dos long. **On expire**, on incline le buste un tout petit peu en arrière et on revient. On sent le ventre travailler. Si le bas du dos se crispe, on réduit le geste. Quatre fois.",
        "[SU] Rodillas dobladas, pies apoyados, manos detrás de los muslos. [/SU] [C] Pies apoyados, manos sobre los muslos. [/C] Espalda larga. **Exhalamos**, llevamos el torso un poquito atrás y volvemos. Sentimos trabajar el abdomen. Si se tensa la zona lumbar, hacemos un gesto más pequeño. Cuatro veces."),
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
    card("wall_press_start_8 wall_forearms_9", "1 · Planche au mur · 2 fois", "1 · Plancha en la pared · 2 veces",
        "[CP] Paumes au mur à hauteur de poitrine, à la largeur des épaules. Pieds proches. On pousse doucement le mur, bras longs, ventre tonique et souffle libre. Épaules, bassin et chevilles restent dans la même ligne. On tient un souffle, puis on se redresse. Si les poignets gênent, on essaie les avant-bras. [/CP] [C] Dos long, pieds à plat. On presse doucement les mains sur les cuisses et on relâche. [/C]",
        "[CP] Palmas en la pared a la altura del pecho y al ancho de los hombros. Pies cerca. Empujamos suave, con los brazos largos. Sentimos el abdomen y seguimos respirando. Hombros, pelvis y tobillos quedan en una línea. Una respiración, luego nos incorporamos. Si molestan las muñecas, probamos con los antebrazos. [/CP] [C] Espalda larga, pies apoyados. Presionamos suave las manos sobre los muslos y soltamos. [/C]"),
    card("wall_press_start_8 wall_press_bend_8", "2 · Mini-descente au mur · 2 fois", "2 · Bajada pequeña en la pared · 2 veces",
        "[CP] Depuis la planche, on plie un peu les coudes vers l’arrière, à côté des côtes. La poitrine et le bassin avancent ensemble. On s’arrête assez haut pour pouvoir remonter aisément. **On expire** en repoussant le mur et on sent l’arrière des bras travailler. Si le dos se creuse, on se redresse et on rapproche les pieds. [/CP] [C] On presse les paumes sur les cuisses en soufflant, puis on relâche. [/C] Si le bas du dos fait mal, on se redresse et on arrête la descente.",
        "[CP] Desde la plancha, doblamos un poco los codos hacia atrás, al lado de las costillas. El pecho y la pelvis avanzan juntos. Bajamos solo hasta donde podamos volver con facilidad. **Exhalamos** al empujar la pared y sentimos la parte de atrás de los brazos. Si se arquea la espalda, nos incorporamos y acercamos los pies. [/CP] [C] Presionamos las palmas sobre los muslos al soltar el aire y aflojamos. [/C] Si duele la zona lumbar, nos incorporamos y paramos la bajada."),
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
    card("wall_press_start_8 wall_dog_high_9", "2 · Refaire au mur, buste haut", "2 · Repetir en la pared, con el torso alto",
        "[CP] Mains au mur à hauteur des épaules, pieds proches. On garde les genoux souples. En poussant doucement le mur, on recule le bassin de quelques centimètres. Le buste s’incline avec le bassin. On laisse la nuque suivre le dos et on respire. Si l’appui est difficile, on rapproche les pieds et on fait plus petit. [/CP] Le trait vert montre la direction du bassin à la nuque.",
        "[CP] Manos en la pared a la altura de los hombros, pies cerca. Dejamos las rodillas suaves. Empujamos la pared y llevamos la pelvis unos centímetros atrás. El torso se inclina con la pelvis. Dejamos que la nuca siga la espalda y respiramos. Si cuesta apoyarse, acercamos los pies y hacemos el gesto más pequeño. [/CP] La línea verde marca la dirección de la pelvis a la nuca."),
)

sun = part("0:35–0:41", "6 · Salutation au soleil A · au mur", "6 · Saludo al sol A · en la pared",
    card("tadasana_heart arms_up wall_step_back_8",
        "1 · Lever les bras et trouver la planche", "1 · Subir los brazos y encontrar la plancha",
        "[CP] Mains au cœur. **On inspire**, on lève les bras à hauteur confortable. **On expire**, on pose les mains au mur. On sent le poids sur le pied gauche, puis on recule le pied droit et le gauche. On retrouve les deux pieds et un souffle dans la planche. [/CP] [C] On lève puis on baisse les bras. On glisse le pied droit derrière et on le ramène. [/C]",
        "[CP] Manos al pecho. **Inhalamos** y subimos los brazos a una altura cómoda. **Exhalamos** y ponemos las manos en la pared. Sentimos el apoyo en el pie izquierdo, llevamos el derecho atrás y luego el izquierdo. Sentimos los dos pies y respiramos una vez en la plancha. [/CP] [C] Subimos y bajamos los brazos. Llevamos atrás el pie derecho y lo traemos. [/C]"),
    card("wall_press_bend_8 wall_dog_high_9 wall_step_return_8",
        "2 · Mini-descente, petit chien et retour", "2 · Bajada pequeña, perro y vuelta",
        "[CP] Si la descente était confortable à l’atelier, on plie un peu les coudes, puis **on expire** en repoussant le mur. Depuis les bras longs, on assouplit les genoux et on recule un peu les hanches. On avance le pied droit, puis le gauche. On se redresse, mains au cœur. [/CP] [C] On presse les mains sur les cuisses. On relâche, on incline le buste un peu, puis on se redresse. [/C] [JU] On reprend en commençant à gauche. On peut respirer entre les gestes. [/JU]",
        "[CP] Si la bajada fue cómoda al practicarla, doblamos un poco los codos y **exhalamos** al empujar la pared. Con los brazos largos, aflojamos las rodillas y llevamos las caderas un poco atrás. Adelantamos el pie derecho y luego el izquierdo. Nos incorporamos, manos al pecho. [/CP] [C] Presionamos las manos sobre los muslos. Aflojamos, nos inclinamos un poco y nos incorporamos. [/C] [JU] Repetimos empezando con el izquierdo. Podemos respirar entre gestos. [/JU]"),
)

balance = part("0:41–0:44", "7 · Équilibre · la montagne sur demi-pointes", "7 · Equilibrio · la montaña de puntillas",
    card("heel_raise palm_raised_9 c_palm_raised_9",
        "Tadasana sur demi-pointes · 2 fois", "Tadasana de puntillas · 2 veces",
        "[CP] Pieds sous le bassin, deux mains sur le dossier d’une chaise calée contre le mur. On se grandit et on fixe un point devant. On soulève les talons d’un tout petit peu. On sent l’appui sous l’avant des deux pieds et les mollets qui travaillent. Un souffle, puis on repose les talons. Deux fois. Si l’appui est sûr, on peut garder une main sur le dossier et lever l’autre bras à hauteur confortable. [/CP] [C] Assises, on soulève puis on repose les talons. On peut lever un bras, puis l’autre. [/C]",
        "[CP] Pies bajo las caderas y dos manos en el respaldo de una silla firme, contra la pared. Nos alargamos y miramos un punto fijo al frente. Levantamos los talones un poquito. Sentimos el apoyo en la parte delantera de los pies y el trabajo de las pantorrillas. Una respiración y bajamos los talones. Dos veces. Si estamos firmes, podemos dejar una mano en el respaldo y subir el otro brazo hasta una altura cómoda. [/CP] [C] Sentadas, levantamos y bajamos los talones. Podemos subir un brazo y luego el otro. [/C]"),
)

_, child, _, _, _, _, knee = previous_pages[6][0][2]

stretches = (
    card(child[0], "1 · Enfant adapté · 3 souffles", "1 · Postura del niño adaptada · 3 respiraciones",
        child[2][1], child[2][0]),
    card("rbutterfly_f c_butterfly_9",
        "2 · Papillon allongé · 3 souffles", "2 · Mariposa tumbada · 3 respiraciones",
        "[SU] Sur le dos, plantes des pieds ensemble, talons loin du bassin. Les genoux s’ouvrent à leur aise. On sent l’intérieur des cuisses se relâcher. Si ça gêne, on repose les pieds à plat. [/SU] [C] Dos au dossier, pieds un peu écartés et genoux dans le même sens. Les mains reposent sur les cuisses. [/C] Trois souffles tranquilles.",
        "[SU] Boca arriba, juntamos las plantas de los pies, talones lejos de la pelvis. Las rodillas se abren a gusto. Sentimos cómo se sueltan los muslos por dentro. Si molesta, apoyamos los pies. [/SU] [C] Espalda apoyada, pies un poco separados y rodillas en la misma dirección. Manos sobre los muslos. [/C] Tres respiraciones tranquilas."),
    card("triceps_stretch_floor_9 c_triceps_stretch_9",
        "3 · Arrière du bras, coude soutenu · 2 souffles par côté",
        "3 · Parte de atrás del brazo, codo apoyado · 2 respiraciones por lado",
        "[SU] Sur le dos, genoux pliés et pieds au sol. [/SU] [C] Pieds à plat et dos long. [/C] On lève le bras droit à hauteur confortable. On plie le coude, main vers l’épaule. L’autre main soutient le coude. On relâche la nuque. On sent un étirement doux derrière le bras. Si l’épaule tire, on baisse le coude. Deux souffles, puis on change.",
        "[SU] Boca arriba, rodillas dobladas y pies apoyados. [/SU] [C] Pies apoyados, espalda larga. [/C] Subimos el brazo derecho a una altura cómoda. Doblamos el codo, mano hacia el hombro. La otra mano sostiene el codo. Soltamos el cuello. Sentimos un estiramiento suave detrás del brazo. Si tira el hombro, bajamos el codo. Dos respiraciones y cambiamos."),
    card("fig4_floor fig4_chair",
        "4 · Fessier, jambe croisée · 2 souffles par côté",
        "4 · Glúteo, pierna cruzada · 2 respiraciones por lado",
        "[SU] Sur le dos, genoux pliés, on pose la cheville droite sur la cuisse gauche. [/SU] [C] On fait le même croisement, pied gauche au sol, puis on incline légèrement le buste. [/C] On laisse le genou droit s’ouvrir et on sent un étirement doux dans le fessier. Si ça gêne, on remet les deux pieds au sol. Deux souffles, puis on change.",
        "[SU] Boca arriba, rodillas dobladas, apoyamos el tobillo derecho sobre el muslo izquierdo. [/SU] [C] Cruzamos igual, con el pie izquierdo en el suelo, y nos inclinamos un poco. [/C] Dejamos abrir la rodilla derecha y sentimos un estiramiento suave en el glúteo. Si molesta, apoyamos los dos pies. Dos respiraciones y cambiamos."),
    card("resting_hug_floor_9 c_resting_hug_9",
        "5 · Haut du dos, bras croisés · 3 souffles", "5 · Espalda alta, brazos cruzados · 3 respiraciones",
        "[SU] Sur le dos, on garde les genoux pliés et la tête posée. [/SU] [C] On s’assoit, pieds à plat et dos soutenu. [/C] On croise les bras et on pose les mains sur les bras opposés. Les coudes restent souples. On relâche les épaules et on sent le haut du dos s’élargir avec le souffle. Trois souffles tranquilles, puis on ouvre les bras.",
        "[SU] Boca arriba, dejamos las rodillas dobladas y la cabeza apoyada. [/SU] [C] Nos sentamos con los pies y la espalda bien apoyados. [/C] Cruzamos los brazos y dejamos las manos sobre el brazo contrario. Los codos quedan sueltos. Relajamos los hombros y sentimos cómo se ensancha la parte alta de la espalda al respirar. Tres respiraciones tranquilas y abrimos los brazos."),
    card("calf_floor calf_chair",
        "6 · Mollets · 2 souffles par côté", "6 · Pantorrillas · 2 respiraciones por lado",
        "[SU] Sur le dos, on allonge une jambe et on garde l’autre pied à plat. [/SU] [C] On avance un talon, genou souple. [/C] On rapproche doucement les orteils du tibia en gardant le talon posé. On sent le mollet s’étirer un peu. Deux souffles, puis on relâche le pied et on change de côté.",
        "[SU] Boca arriba, alargamos una pierna y dejamos el otro pie apoyado. [/SU] [C] Adelantamos un talón con la rodilla suave. [/C] Acercamos un poco los dedos del pie a la espinilla, con el talón apoyado. Sentimos un estiramiento suave en la pantorrilla. Dos respiraciones, soltamos el pie y cambiamos."),
    knee,
)

stretch_start = part("0:44–0:48", "8 · Détente · dos, hanches et bras", "8 · Relajación · espalda, caderas y brazos", *stretches[:3])
stretch_end = part("0:48–0:53", "8 · Détente · suite", "8 · Relajación · continuación", *stretches[3:])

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
.compact-flow .qgrid.c1 .qc.c2 { flex-direction: column; }
.compact-flow .qgrid.c1 .qf.row2 { width: 100%; }
"""

sources = [
    ("NHS · Wall press-ups and calf raises", "https://www.nhs.uk/live-well/exercise/strength-exercises/"),
    ("Cambridge University Hospitals · Wall push-up", "https://www.cuh.nhs.uk/patient-information/elbow-range-of-movement-exercises/"),
    ("Yoga International · Chaturanga", "https://yogainternational.com/article/view/four-limbed-staff-pose1/"),
    ("South Tees Hospitals · Wall and knee press-ups", "https://www.southtees.nhs.uk/resources/combined-press-ups/"),
    ("YogaUOnline · Supported plank", "https://yogauonline.com/pose-library/7-reasons-to-practice-plank-pose-and-4-awesome-versions-to-keep-you-safe/"),
    ("YogaUOnline · Downward dog for beginners", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-for-beginners/downward-facing-dog-for-beginners-5-ways-to-practice/"),
    ("YogaUOnline · Boat pose variations", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-practice-tips/navasana-3-yoga-variations-for-practicing-boat-pose/"),
    ("Yoga Basics · Balancing table", "https://www.yogabasics.com/asana/balancing-table/"),
    ("Ministry of Ayush · Common Yoga Protocol, Tadasana", "https://www.mea.gov.in/images/pdf/common-yoga-protocol-english.pdf"),
    ("Yoga Journal · Reclining bound angle", "https://www.yogajournal.com/poses/reclining-bound-angle-pose/"),
    ("Healthline · Supported triceps stretch", "https://www.healthline.com/health/exercise-fitness/tricep-stretches"),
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
        ("pg compact-page", f'<div class="compact-flow">{block(*sun)}</div>' + block(*balance)
         + rest_heading + f'<div class="floor-page">{block(*stretch_start)}</div>'),
        ("pg compact-page floor-page", blocks(stretch_end, *previous_pages[7])),
    ]
    title = t("Yoga suave · De la plancha al perro", "Yoga doux · De la planche au chien")
    write_pages(9, title, pages, sources, COMPACT_STYLE)
