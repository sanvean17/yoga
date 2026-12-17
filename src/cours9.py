"""Generate the Spanish or French course 9 script with `python3 cours9.py es` or `fr`."""
from cours6 import card, floor_poses, pages as earlier_pages, part, supported_poses, t, write_course
from cours8 import pages as previous_pages
from poses import ALL, back, chair, chair_back2, chair_back_wide, side, wall


def small_hip_hinge():
    figure = side(
        (0, 48), 73, head=76, armN=((31, 51), 1), armF=((29, 51), 1),
        legN=("A", 0, -90), legF=("A", 2, -88), footN=0, footF=0,
    )
    chair(figure, -16)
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
    card("supine_knees chair_sit", "À dire au groupe", "Para decir al grupo",
        "Bonjour ! On commence sur le tapis avec quelques étirements doux et deux exercices pour sentir le ventre nous soutenir. On peut les faire sur chaise. Pour la salutation au soleil, on va trouver l’appui de la planche avant de plier les coudes. On prendra aussi le temps de faire un petit chien au mur. Chacune bouge à son rythme.",
        "¡Hola! Empezamos en la esterilla con unos estiramientos suaves y dos ejercicios para sentir cómo nos sostiene el abdomen. También podemos hacerlos en la silla. Para el saludo al sol, buscamos el apoyo de la plancha antes de doblar los codos. También haremos un perro pequeño en la pared. Cada una se mueve a su ritmo."),
)

breath = part("0:05–0:10", "2 · Respirer et se poser", "2 · Respirar y sentir el apoyo",
    card("supine_knees chair_sit", "Souffle libre · 5 fois", "Respiración tranquila · 5 veces",
        "[SU] Sur le dos, genoux pliés et pieds à plat. On sent la tête et le bassin posés. [/SU] [C] Pieds au sol et dos soutenu par le dossier. [/C] On pose les mains sur les côtes basses. **On inspire** et on sent les côtes bouger. **On expire** en relâchant les épaules. Cinq souffles, chacune à son rythme. Au tapis, on se tourne sur le côté, puis on s’aide des mains pour s’asseoir tranquillement.",
        "[SU] Boca arriba, con las rodillas dobladas y los pies apoyados. Sentimos la cabeza y la pelvis en la esterilla. [/SU] [C] Pies en el suelo y espalda apoyada en el respaldo. [/C] Ponemos las manos en las costillas bajas. **Inhalamos** y sentimos cómo se mueven. **Exhalamos** y soltamos los hombros. Cinco respiraciones, cada una a su ritmo. En la esterilla, nos giramos de lado y usamos las manos para sentarnos despacio."),
)

# Reuse familiar warm-up movements and finish with the opposite arm and leg.
neck, boat, _, cat, wrists, reach = previous_pages[2][0][2]
flanks = earlier_pages[2][0][2][2]
warm_up = part("0:10–0:21", "3 · Étirements et ventre · sol ou chaise", "3 · Estiramientos y abdomen · suelo o silla",
    neck, flanks, boat, cat, wrists, reach,
)

practice = part("0:21–0:29", "4 · Planche, puis descente", "4 · Plancha y después la bajada",
    card("", "Une démonstration de profil", "Primero lo muestro de perfil",
        "[JU] On essaie d’abord la planche, le temps d’un souffle. Puis je montre comment plier un peu les coudes. Choisissez le mur, le tapis si vous êtes à l’aise à genoux, ou la chaise. On fait une pause si les bras tremblent fort ou si un geste fait mal. [/JU]",
        "[JU] Primero probamos la plancha durante una respiración. Después os muestro cómo doblar un poco los codos. Elegid la pared, la esterilla si estáis cómodas de rodillas, o la silla. Hacemos una pausa si tiemblan mucho los brazos o si un gesto duele. [/JU]"),
    card("wall_press_start_8 wall_forearms_9", "1 · Planche au mur · 2 fois", "1 · Plancha en la pared · 2 veces",
        "[CP] Mains au mur à la largeur des épaules. On recule d’un petit pas. On pousse doucement le mur, bras longs, et on sent le ventre nous tenir. Épaules, bassin et chevilles suivent une même ligne. Un souffle libre, puis on rapproche les pieds. Si les poignets gênent, on essaie les avant-bras. [/CP] [C] Dos long, pieds à plat. On presse doucement les mains sur les cuisses, puis on relâche. [/C]",
        "[CP] Manos en la pared, al ancho de los hombros. Damos un paso corto atrás. Empujamos suave, con los brazos largos, y sentimos cómo nos sostiene el abdomen. Hombros, pelvis y tobillos quedan en una línea. Una respiración, luego acercamos los pies. Si molestan las muñecas, probamos con los antebrazos. [/CP] [C] Espalda larga, pies apoyados. Presionamos suave las manos sobre los muslos y soltamos. [/C]"),
    card("wall_press_start_8 wall_press_bend_8", "2 · Mini-descente au mur · 2 fois", "2 · Bajada pequeña en la pared · 2 veces",
        "[CP] On retrouve la planche, pieds assez près du mur. On plie les coudes près des côtes, de quelques centimètres. La poitrine et le bassin avancent ensemble. **On expire** en repoussant le mur. On sent l’arrière des bras travailler. Si l’effort se concentre dans le bas du dos, on se redresse et on essaie plus petit, pieds plus près. [/CP] [C] On presse les paumes sur les cuisses en soufflant, puis on relâche. [/C]",
        "[CP] Volvemos a la plancha, con los pies cerca de la pared. Doblamos los codos junto a las costillas, solo unos centímetros. El pecho y la pelvis se acercan juntos. **Exhalamos** al empujar la pared y sentimos trabajar la parte de atrás de los brazos. Si el esfuerzo se queda en la zona lumbar, nos incorporamos, acercamos los pies y probamos un gesto más pequeño. [/CP] [C] Presionamos las palmas sobre los muslos al soltar el aire y aflojamos. [/C]"),
    card("tabletop plank_knees knee_plank_lower_9",
        "Option au tapis · planche sur les genoux, puis un petit pli",
        "Opción en la esterilla · plancha con rodillas apoyadas y bajada pequeña",
        "[SU] À quatre pattes, on recule les genoux d’un petit pas. Les épaules restent au-dessus des mains. On pousse les paumes et on respire une fois. Si l’appui est stable et confortable, on plie un tout petit peu les coudes vers l’arrière, puis on repousse le tapis en soufflant. On ramène les genoux sous les hanches et on se repose. [/SU]",
        "[SU] A cuatro patas, llevamos un poco atrás las rodillas. Los hombros quedan sobre las manos. Empujamos con las palmas y respiramos una vez. Si estamos firmes y cómodas, doblamos un poquito los codos hacia atrás y empujamos el suelo al soltar el aire. Volvemos con las rodillas bajo las caderas y descansamos. [/SU]"),
)

dog = part("0:29–0:35", "5 · Chien · retrouver le recul du bassin", "5 · Perro · llevar las caderas atrás",
    card("wall_press_start_8 wall_dog_high_9", "Au mur, buste haut · 2 essais", "En la pared, torso alto · 2 veces",
        "[CP] Mains au mur à hauteur des épaules, pieds assez proches. On assouplit les genoux, puis on recule les hanches de quelques centimètres. On pousse les paumes et on sent le dos s’allonger. On garde le buste haut et le souffle libre. Si l’appui est difficile, on rapproche les pieds et on réduit le geste. On se redresse tranquillement. [/CP]",
        "[CP] Manos en la pared a la altura de los hombros y pies cerca. Aflojamos las rodillas y llevamos las caderas unos centímetros atrás. Empujamos con las palmas y sentimos que la espalda se alarga. Mantenemos el torso alto y respiramos con calma. Si cuesta apoyarse, acercamos los pies y hacemos un gesto más pequeño. Nos incorporamos despacio. [/CP]"),
    card("c_small_hinge_9 tabletop hip_back_8", "Même geste · sur chaise ou au tapis", "El mismo gesto · en la silla o en la esterilla",
        "[C] Pieds à plat, genoux pliés, mains sur les cuisses. On incline un tout petit peu le buste depuis les hanches, puis on revient. [/C] [SU] Mains sous les épaules, genoux sous les hanches. On garde les genoux au tapis et on recule le bassin d’un petit peu. On revient à quatre pattes. Si les bras tremblent fort, on se repose, puis on peut reprendre plus haut au mur. [/SU]",
        "[C] Pies apoyados, rodillas dobladas y manos en los muslos. Nos inclinamos un poquito desde las caderas y volvemos. [/C] [SU] Manos bajo los hombros y rodillas bajo las caderas. Dejamos las rodillas apoyadas y llevamos la pelvis un poco atrás. Volvemos a cuatro patas. Si tiemblan mucho los brazos, descansamos. Podemos retomar el gesto más arriba, en la pared. [/SU]"),
)

sun = part("0:35–0:41", "6 · Salutation au soleil A · au mur", "6 · Saludo al sol A · en la pared",
    card("tadasana_heart arms_up wall_step_back_8",
        "1 · Lever les bras et trouver la planche", "1 · Subir los brazos y encontrar la plancha",
        "[CP] Mains au cœur. **On inspire**, on lève les bras à hauteur confortable. **On expire**, on pose les mains au mur. On sent le poids sur le pied gauche, puis on recule le pied droit et le gauche. On retrouve les deux pieds et un souffle dans la planche. [/CP] [C] On lève puis on baisse les bras. On glisse le pied droit derrière et on le ramène. [/C]",
        "[CP] Manos al pecho. **Inhalamos** y subimos los brazos a una altura cómoda. **Exhalamos** y ponemos las manos en la pared. Sentimos el apoyo en el pie izquierdo, llevamos el derecho atrás y luego el izquierdo. Sentimos los dos pies y respiramos una vez en la plancha. [/CP] [C] Subimos y bajamos los brazos. Llevamos atrás el pie derecho y lo traemos. [/C]"),
    card("wall_press_bend_8 wall_dog_high_9 wall_step_return_8",
        "2 · Mini-descente, petit chien et retour", "2 · Bajada pequeña, perro y vuelta",
        "[CP] Si l’appui est confortable, on plie un peu les coudes. **On expire** en repoussant le mur. Bras longs, genoux souples, on recule un peu les hanches. On sent les pieds au sol, on avance le droit, puis le gauche. On se redresse, mains au cœur. [/CP] [C] On presse les mains sur les cuisses. On relâche, on incline le buste un peu, puis on se redresse. [/C] [JU] On reprend en commençant à gauche. On peut respirer entre les gestes. [/JU]",
        "[CP] Si el apoyo es cómodo, doblamos un poco los codos. **Exhalamos** al empujar la pared. Con los brazos largos y las rodillas suaves, llevamos las caderas un poco atrás. Sentimos los pies en el suelo, adelantamos el derecho y luego el izquierdo. Nos incorporamos, manos al pecho. [/CP] [C] Presionamos las manos sobre los muslos. Aflojamos, nos inclinamos un poco y nos incorporamos. [/C] [JU] Repetimos empezando con el izquierdo. Podemos respirar entre gestos. [/JU]"),
)

balance = part("0:41–0:44", "7 · Équilibre · la montagne sur demi-pointes", "7 · Equilibrio · la montaña de puntillas",
    card("heel_raise palm_raised_9 c_palm_raised_9",
        "Tadasana sur demi-pointes · 2 fois", "Tadasana de puntillas · 2 veces",
        "[CP] Pieds sous le bassin, deux mains sur le dossier d’une chaise calée contre le mur. On se grandit et on fixe un point devant. On soulève les talons d’un tout petit peu. On sent l’appui sous l’avant des deux pieds et les mollets qui travaillent. Un souffle, puis on repose les talons. Deux fois. Si l’appui est sûr, on peut garder une main sur le dossier et lever l’autre bras à hauteur confortable. [/CP] [C] Assises, on soulève puis on repose les talons. On peut lever un bras, puis l’autre. [/C]",
        "[CP] Pies bajo las caderas y dos manos en el respaldo de una silla firme, contra la pared. Nos alargamos y miramos un punto fijo al frente. Levantamos los talones un poquito. Sentimos el apoyo en la parte delantera de los pies y el trabajo de las pantorrillas. Una respiración y bajamos los talones. Dos veces. Si estamos firmes, podemos dejar una mano en el respaldo y subir el otro brazo hasta una altura cómoda. [/CP] [C] Sentadas, levantamos y bajamos los talones. Podemos subir un brazo y luego el otro. [/C]"),
)

_, child, _, _, _, _, knee = previous_pages[6][0][2]

stretch = part("0:44–0:53", "8 · Sept postures pour relâcher les muscles", "8 · Siete posturas para soltar los músculos",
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

pages = [
    (welcome,),
    (breath,),
    (warm_up,),
    (practice,),
    (dog,),
    (sun, balance),
    (stretch,),
    previous_pages[7],
]

sources = [
    ("NHS · Wall press-ups and calf raises", "https://www.nhs.uk/live-well/exercise/strength-exercises/"),
    ("YogaUOnline · Supported plank", "https://yogauonline.com/pose-library/7-reasons-to-practice-plank-pose-and-4-awesome-versions-to-keep-you-safe/"),
    ("YogaUOnline · Downward dog for beginners", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-for-beginners/downward-facing-dog-for-beginners-5-ways-to-practice/"),
    ("YogaUOnline · Boat pose variations", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-practice-tips/navasana-3-yoga-variations-for-practicing-boat-pose/"),
    ("Yoga Basics · Balancing table", "https://www.yogabasics.com/asana/balancing-table/"),
    ("Ministry of Ayush · Common Yoga Protocol, Tadasana", "https://www.mea.gov.in/images/pdf/common-yoga-protocol-english.pdf"),
    ("Yoga Journal · Reclining bound angle", "https://www.yogajournal.com/poses/reclining-bound-angle-pose/"),
    ("Healthline · Supported triceps stretch", "https://www.healthline.com/health/exercise-fitness/tricep-stretches"),
    ("NHS · Back pain and exercise", "https://www.nhs.uk/conditions/back-pain/"),
]


if __name__ == "__main__":
    write_course(9, t("Yoga suave · De la plancha al perro", "Yoga doux · De la planche au chien"), pages, sources)
