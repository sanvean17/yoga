"""Generate the Spanish or French course 9 script with `python3 cours9.py es` or `fr`."""
from cours6 import card, floor_poses, part, supported_poses, t, write_course
from cours8 import pages as previous_pages
from poses import ALL, _cross_legs, back, chair, chair_back2, side, wall


def low_forearm_opening(seated):
    arms = (("A", -86, 23), ("A", -94, 157))
    if seated:
        return chair_back2(arms, colored=False)
    figure, _ = back(
        (0, 15), 90, armR=arms[0], armL=arms[1],
        colored=False, **_cross_legs(),
    )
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


ALL.update({
    "c_low_forearm_9": lambda: low_forearm_opening(seated=True),
    "low_forearm_floor_9": lambda: low_forearm_opening(seated=False),
    "wall_forearms_9": forearm_wall_plank,
    "wall_dog_high_9": high_wall_dog,
    "palm_raised_9": palm_raised,
    "c_palm_raised_9": lambda: palm_raised(seated=True),
    "c_triceps_stretch_9": lambda: triceps_stretch(seated=True),
    "triceps_stretch_floor_9": lambda: triceps_stretch(seated=False),
})
floor_poses.update({"low_forearm_floor_9", "triceps_stretch_floor_9"})
supported_poses.update({"wall_forearms_9", "wall_dog_high_9", "heel_raise", "palm_raised_9"})


welcome = part("0:00–0:05", "1 · Accueil · de la planche au chien", "1 · Bienvenida · de la plancha al perro",
    card("chair_sit", "À dire au groupe", "Para decir al grupo",
        "Bonjour ! On reprend la salutation au soleil. Aujourd’hui, on prend le temps de sentir les appuis des mains. Dans la planche, le ventre et les bras nous soutiennent. Dans le chien, on recule les hanches pour laisser le dos s’allonger. On commence avec des gestes courts et on respire à son rythme.",
        "¡Hola! Hoy retomamos el saludo al sol. Vamos a sentir bien el apoyo de las manos. En la plancha nos sostienen el abdomen y los brazos. En el perro llevamos las caderas atrás para alargar la espalda. Empezamos con gestos pequeños y respiramos cada una a su ritmo."),
)

# Keep the boat and give the shoulders a gentle preparation before the wall work.
warm_up = previous_pages[2][0]
neck, boat, hinge, cat, wrists, _ = warm_up[2]
forearms = card(
    "c_low_forearm_9 low_forearm_floor_9",
    "Ouvrir les avant-bras · 4 fois", "Abrir los antebrazos · 4 veces",
    "[C] On s’assoit, pieds à plat. [/C] [SU] On s’assoit jambes pliées ou croisées. On sent les deux fesses au tapis. [/SU] On garde les coudes pliés près des côtes, paumes vers le haut. **On inspire** et on ouvre un peu les avant-bras sur les côtés. Les épaules restent souples. **On expire** et on ramène les mains devant. On sent bouger le haut des bras et s’ouvrir le devant des épaules. Quatre fois.",
    "[C] Nos sentamos con los pies apoyados. [/C] [SU] Nos sentamos con las piernas dobladas o cruzadas y los dos glúteos apoyados. [/SU] Doblamos los codos junto a las costillas, palmas hacia arriba. **Inhalamos** y abrimos un poco los antebrazos a los lados. Los hombros quedan sueltos. **Exhalamos** y volvemos. Sentimos cómo se mueven los brazos y se abre la parte de delante de los hombros. Cuatro veces.",
)

practice = part("0:21–0:31", "4 · Atelier · planche, triceps et chien", "4 · Práctica · plancha, tríceps y perro",
    card("", "Une démonstration de profil", "Primero lo muestro de perfil",
        "[JU] Je vous montre chaque geste au mur. On l’essaie avant de passer au suivant. Vous pouvez aussi suivre sur une chaise stable. Prenez un souffle entre deux essais. [/JU]",
        "[JU] Os muestro cada gesto de perfil en la pared. Probamos uno antes de pasar al siguiente. También podéis seguir en una silla firme. Tomad una respiración entre intentos. [/JU]"),
    card("wall_press_start_8 wall_forearms_9", "Planche haute · 2 fois, 1 souffle", "Plancha alta · 2 veces, 1 respiración",
        "[CP] Paumes au mur à hauteur et largeur d’épaules. On recule d’un petit pas. On pousse doucement le mur, bras longs. Épaules, bassin et chevilles s’alignent. On sent le ventre et le haut du dos nous tenir. Un souffle libre, puis on rapproche les pieds. Plus près du mur, l’appui est plus léger. Si les poignets gênent, on essaie les avant-bras au mur. [/CP] [C] Pieds au sol, dos long. On presse doucement les paumes sur les cuisses le temps d’un souffle, puis on relâche. [/C]",
        "[CP] Palmas en la pared a la altura y al ancho de los hombros. Damos un paso corto atrás. Empujamos suave, con los brazos largos. Alineamos los hombros, la pelvis y los tobillos. Sentimos cómo nos sostienen el abdomen y la espalda alta. Respiramos una vez y acercamos los pies. Más cerca de la pared, apoyamos menos peso. Si molestan las muñecas, probamos con los antebrazos en la pared. [/CP] [C] Pies apoyados y espalda larga. Presionamos suave las manos sobre los muslos durante una respiración y soltamos. [/C]"),
    card("wall_press_bend_8 wall_press_start_8", "Triceps · 3 mini-flexions", "Tríceps · 3 flexiones pequeñas",
        "[CP] Depuis la planche au mur, on laisse les coudes plier de quelques centimètres vers l’arrière, près des côtes. La poitrine et le bassin avancent ensemble. **On expire** en repoussant le mur et on sent l’arrière des bras travailler. On retrouve les bras longs entre les répétitions. Si les épaules montent, on réduit le pli. [/CP] [C] Mains sur les cuisses, on presse en soufflant puis on relâche. Trois fois. [/C]",
        "[CP] Desde la plancha en la pared, doblamos un poco los codos hacia atrás, cerca de las costillas. El pecho y la pelvis se acercan juntos. **Exhalamos** al empujar la pared y sentimos la parte de atrás de los brazos. Volvemos a alargar los brazos entre repeticiones. Si suben los hombros, hacemos un gesto más pequeño. [/CP] [C] Con las manos sobre los muslos, presionamos al soltar el aire y aflojamos. Tres veces. [/C]"),
    card("wall_dog_high_9 wall_dog_8 c_hinge", "Chien au mur · 2 essais", "Perro en la pared · 2 veces",
        "[CP] On garde les mains au mur. D’abord on plie un tout petit peu les genoux. Puis on recule les hanches en poussant les paumes. On garde le dos long, le regard un peu plus bas et la nuque souple. On fait un premier essai buste haut. Si le dos s’allonge facilement, on recule un peu plus les hanches au deuxième. [/CP] [C] Pieds à plat, genoux déjà pliés et mains sur les cuisses. On incline le buste depuis les hanches et on sent le dos s’allonger. [/C] Si ça tire beaucoup derrière les cuisses, on fait plus petit. On respire librement.",
        "[CP] Dejamos las manos en la pared. Primero doblamos un poquito las rodillas. Después llevamos las caderas atrás y empujamos con las palmas. Dejamos la espalda larga, la mirada un poco más baja y el cuello suelto. Probamos primero con el torso alto. Si la espalda se alarga con facilidad, llevamos un poco más atrás las caderas en el segundo intento. [/CP] [C] Pies apoyados, rodillas dobladas y manos en los muslos. Nos inclinamos desde las caderas y sentimos cómo se alarga la espalda. [/C] Si tira mucho detrás de los muslos, hacemos un gesto más pequeño. Seguimos respirando."),
    card("", "Repère pour la professeure", "Nota para la profesora",
        "((Entre les essais, donne un seul repère à la fois. Si le poids repart vers les mains, demande de sentir les pieds au sol puis de faire un tout petit recul des hanches. Si le mouvement reste difficile, fais d’abord sentir le pli des hanches sur chaise.))",
        "((Entre intentos, da una sola indicación. Si el peso vuelve hacia las manos, pide que sientan los pies en el suelo y lleven las caderas un poquito atrás. Si sigue costando, prueba primero la inclinación desde las caderas en la silla.))"),
)

# Keep the start of the familiar salute, then pause briefly in the plank.
start = previous_pages[4][0][2][0]
sun = part("0:31–0:36", "5 · Salutation au soleil A · au mur", "5 · Saludo al sol A · en la pared",
    start,
    card("wall_step_back_8 wall_press_start_8 wall_press_bend_8",
        "2 · Reculer, planche, mini-flexion", "2 · Paso atrás, plancha y flexión pequeña",
        "[CP] On sent le pied gauche porter le poids et on recule le pied droit. Puis on recule le gauche. On retrouve un appui sur les deux pieds. Bras longs, on prend un souffle dans la planche. Si l’appui est confortable, on plie un tout petit peu les coudes. [/CP] [C] On glisse le pied droit un peu derrière, puis on le ramène. Deux pieds au sol, on presse doucement les mains sur les cuisses. [/C]",
        "[CP] Sentimos el apoyo en el pie izquierdo y llevamos el derecho atrás. Luego llevamos atrás el izquierdo. Volvemos a repartir el peso entre los dos pies. Con los brazos largos, respiramos una vez en la plancha. Si el apoyo es cómodo, doblamos un poquito los codos. [/CP] [C] Deslizamos un poco el pie derecho hacia atrás y lo traemos. Con los dos pies apoyados, presionamos suave las manos sobre los muslos. [/C]"),
    card("wall_press_start_8 wall_dog_high_9",
        "3 · Repousser et passer au chien", "3 · Empujar y pasar al perro",
        "[CP] **On expire** en repoussant le mur. On retrouve les bras longs. On assouplit les genoux et on recule les hanches, juste assez pour sentir le dos s’allonger. On peut rester assez haut. [/CP] [C] On relâche les mains. On incline un peu le buste depuis les hanches, puis on revient en respirant. [/C]",
        "[CP] **Exhalamos** al empujar la pared. Volvemos a alargar los brazos. Aflojamos las rodillas y llevamos las caderas atrás hasta sentir que la espalda se alarga. Podemos quedarnos con el torso alto. [/CP] [C] Aflojamos las manos. Nos inclinamos un poco desde las caderas y volvemos respirando. [/C]"),
    card("wall_step_return_8 tadasana_heart",
        "4 · Revenir par petits pas", "4 · Volver con pasos cortos",
        "[CP] On sent l’appui à gauche pour avancer un peu le pied droit, puis l’appui à droite pour avancer le gauche. On peut faire plusieurs petits pas. Les mains restent au mur jusqu’à sentir les deux pieds à plat. On se redresse et on revient mains au cœur. [/CP] [C] On glisse le talon droit devant, puis on le ramène. On se grandit, mains au cœur. [/C] [JU] On refait à gauche. Chacune peut respirer entre deux pas. [/JU]",
        "[CP] Sentimos el apoyo izquierdo para adelantar un poco el pie derecho. Luego sentimos el apoyo derecho para adelantar el izquierdo. Podemos dar varios pasos cortos. Las manos se quedan en la pared hasta sentir bien los dos pies. Nos incorporamos y volvemos con las manos al pecho. [/CP] [C] Deslizamos el talón derecho delante y lo traemos. Nos alargamos, manos al pecho. [/C] [JU] Repetimos con el izquierdo. Cada una puede respirar entre dos pasos. [/JU]"),
)

transfer = part("0:36–0:40", "6 · Retrouver les mêmes appuis", "6 · Encontrar los mismos apoyos",
    card("tabletop plank_knees hip_back_8",
        "Planche sur les genoux → recul des hanches", "Plancha con rodillas apoyadas → caderas atrás",
        "[JU] On choisit le tapis si on descend et remonte aisément. On peut continuer au mur ou sur chaise. [/JU] [SU] À quatre pattes, mains sous les épaules, on recule les genoux d’un petit pas. On pousse les paumes. On sent que le ventre nous soutient quand les épaules, le bassin et les genoux sont dans la même ligne. Un souffle libre. On ramène les genoux sous les hanches. On recule ensuite les hanches et on sent le dos s’allonger. [/SU] [CP] Une planche haute et un petit chien au mur. [/CP] [C] On presse les mains sur les cuisses, puis on relâche et on incline un peu le buste. [/C]",
        "[JU] Elegimos la esterilla si bajamos y subimos con facilidad. Podemos seguir en la pared o en la silla. [/JU] [SU] A cuatro patas, manos bajo los hombros. Llevamos las rodillas un poco atrás y empujamos con las palmas. Sentimos el apoyo del abdomen al alinear los hombros, la pelvis y las rodillas. Una respiración tranquila. Volvemos con las rodillas bajo las caderas. Luego llevamos las caderas atrás y sentimos cómo se alarga la espalda. [/SU] [CP] Hacemos una plancha alta y un perro pequeño en la pared. [/CP] [C] Presionamos las manos sobre los muslos, aflojamos y nos inclinamos un poco. [/C]"),
    card("hip_back_8 downdog",
        "Option · Monter en chien pour 1 souffle", "Opción · Subir al perro durante 1 respiración",
        "[SU] Si le recul des hanches est facile, on rentre les orteils. **On expire**, on pousse le tapis et on monte les hanches vers le haut et l’arrière, genoux bien pliés et talons libres. On sent la longueur des mains au bassin. Un souffle, puis on repose les genoux. Pour remonter, on reprend son appui habituel. [/SU]",
        "[SU] Si podemos llevar las caderas atrás con comodidad, apoyamos los dedos de los pies. **Exhalamos**, empujamos el suelo y llevamos las caderas arriba y atrás, con las rodillas bien dobladas y los talones libres. Sentimos que nos alargamos desde las manos hasta las caderas. Una respiración y volvemos a apoyar las rodillas. Usamos nuestro apoyo habitual para levantarnos. [/SU]"),
)

balance = part("0:40–0:44", "7 · Équilibre · la montagne sur demi-pointes", "7 · Equilibrio · la montaña de puntillas",
    card("heel_raise palm_raised_9 c_palm_raised_9",
        "Tadasana sur demi-pointes · 2 fois", "Tadasana de puntillas · 2 veces",
        "[CP] Pieds sous le bassin, deux mains sur le dossier d’une chaise calée contre le mur. On se grandit et on fixe un point devant. On soulève les talons d’un tout petit peu. On sent l’appui sous l’avant des deux pieds et les mollets qui travaillent. Un souffle, puis on repose les talons. Deux fois. Si l’appui est sûr, on peut garder une main sur le dossier et lever l’autre bras à hauteur confortable. [/CP] [C] Assises, on soulève puis on repose les talons. On peut lever un bras, puis l’autre. [/C]",
        "[CP] Pies bajo las caderas y dos manos en el respaldo de una silla firme, contra la pared. Nos alargamos y miramos un punto fijo al frente. Levantamos los talones un poquito. Sentimos el apoyo en la parte delantera de los pies y el trabajo de las pantorrillas. Una respiración y bajamos los talones. Dos veces. Si estamos firmes, podemos dejar una mano en el respaldo y subir el otro brazo hasta una altura cómoda. [/CP] [C] Sentadas, levantamos y bajamos los talones. Podemos subir un brazo y luego el otro. [/C]"),
)

stretch = previous_pages[6][0]
stretch_cards = list(stretch[2])
stretch_cards[2] = card(
    "c_triceps_stretch_9 triceps_stretch_floor_9",
    "3 · Arrière du bras, coude soutenu · 2 souffles par côté",
    "3 · Parte de atrás del brazo, codo apoyado · 2 respiraciones por lado",
    "[C] Assises, pieds à plat et dos long. [/C] [SU] Sur le dos, genoux pliés et pieds au sol. [/SU] On lève le bras droit à hauteur confortable et on plie le coude. La main droite va vers l’épaule. L’autre main soutient le bras près du coude. On relâche la nuque et on sent un léger étirement derrière le bras. On garde le coude plus bas si l’épaule tire. Deux souffles, puis on change.",
    "[C] Sentadas, con los pies apoyados y la espalda larga. [/C] [SU] Boca arriba, con las rodillas dobladas y los pies apoyados. [/SU] Subimos el brazo derecho hasta una altura cómoda y doblamos el codo. La mano derecha va hacia el hombro. Con la otra mano sostenemos el brazo cerca del codo. Soltamos el cuello y sentimos un estiramiento suave detrás del brazo. Si tira el hombro, dejamos el codo más bajo. Dos respiraciones y cambiamos.",
)

pages = [
    (welcome,),
    previous_pages[1],
    ((warm_up[0], warm_up[1], (neck, forearms, boat, hinge, cat, wrists)),),
    (practice,),
    (sun,),
    (transfer, balance),
    ((stretch[0], stretch[1], tuple(stretch_cards)),),
    previous_pages[7],
]

sources = [
    ("NHS · Wall press-ups and calf raises", "https://www.nhs.uk/live-well/exercise/strength-exercises/"),
    ("YogaUOnline · Supported plank", "https://yogauonline.com/pose-library/7-reasons-to-practice-plank-pose-and-4-awesome-versions-to-keep-you-safe/"),
    ("YogaUOnline · Downward dog for beginners", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-for-beginners/downward-facing-dog-for-beginners-5-ways-to-practice/"),
    ("Ministry of Ayush · Common Yoga Protocol, Tadasana", "https://www.mea.gov.in/images/pdf/common-yoga-protocol-english.pdf"),
    ("YogaUOnline · Boat pose variations", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-practice-tips/navasana-3-yoga-variations-for-practicing-boat-pose/"),
    ("Healthline · Supported triceps stretch", "https://www.healthline.com/health/exercise-fitness/tricep-stretches"),
]


if __name__ == "__main__":
    write_course(9, t("Yoga suave · De la plancha al perro", "Yoga doux · De la planche au chien"), pages, sources)
