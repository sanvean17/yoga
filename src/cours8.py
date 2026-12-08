"""Generate the Spanish or French course 8 script with `python3 cours8.py es` or `fr`."""
from cours6 import card, chair_poses, floor_poses, pages as familiar_pages, part, supported_poses, t, write_course
from poses import ALL, back, chair, chair_front, side, wall


def boat(seated):
    if seated:
        figure = side(
            (0, 48), 103, head=93, armN=((22, 53), 1), armF=((20, 53), 1),
            legN=('A', 0, -90), legF=('A', 2, -88), footN=0, footF=0,
        )
        chair(figure, -16)
        return figure
    return side(
        (0, 10), 104, head=93, armN=((24, 21), 1), armF=((22, 21), 1),
        legN=((55, 4), 1), legF=((52, 4), 1), footN=0, footF=0,
    )


def wall_press(bent=False):
    reach = 48 if bent else 62
    figure = side(
        (0, 78), 65 if bent else 76, head=72 if bent else 82,
        armN=((reach, 113), -1), armF=((reach, 112), -1),
        legN=((-20, 4), 1), legF=((-22, 4), 1), footN=0, footF=0,
    )
    wall(figure, reach, h=143)
    return figure


def wall_step(returning=False):
    right = (17, 4) if returning else (-34, 4)
    left = (-34, 4) if returning else (17, 4)
    figure = side(
        (0, 78), 78, head=85, armN=((59, 113), -1), armF=((59, 112), -1),
        legN=(right, 1), legF=(left, 1), footN=0, footF=0,
        sideN="R", sideF="L",
    )
    wall(figure, 59, h=144)
    return figure


def wall_dog():
    figure = side(
        (0, 78), 21, head=24, face=-42,
        armN=((90, 109), -1), armF=((90, 108), -1),
        legN=((6, 4), 1), legF=((2, 4), 1), footN=0, footF=0,
    )
    figure.arrow([(2, 89), (-17, 91)], bulge=1)
    wall(figure, 90, h=143)
    return figure


def kneeling_hip_back():
    return side(
        (-20, 36), 13, head=8, face=-58,
        armN=((52, 2), -1), armF=((50, 2), -1),
        legN=((-35, 5), -1), legF=((-38, 5), -1), footN=180, footF=180,
        extra=[("arrow", [(-11, 51), (-31, 47)], 1)],
    )


def seated_opposite_reach():
    figure = side(
        (0, 48), 90, head=90, armN=((49, 88), -1), armF=((14, 46), 1),
        legN=('A', 0, -90), legF=((61, 4), 1), footN=0, footF=18, sideN="R", sideF="L",
    )
    chair(figure, -16)
    return figure


def half_moon(lifted=False):
    left_foot = (-54, 18) if lifted else (-48, 9)
    figure, _ = back(
        (0, 75), 44, head=49, gaze=-48, armR=((62, 88), 1), armL=((-7, 86), -1),
        legR=((17, 4), 1), legL=(left_foot, -1), footR=(0, 10), footL=(-60, 10),
    )
    chair_front(figure, 57)
    if lifted:
        figure.arrow([(-65, 5), (-65, 21)], bulge=-1)
    return figure


def half_moon_seated():
    figure, _ = back(
        (0, 52), 72, head=80, armR=((17, 46), 1), armL=((-8, 63), -1),
        legR=((16, 4), 1), legL=((-47, 9), -1),
        footR=(-90, 3), footL=(-60, 10),
    )
    chair_front(figure, -16)
    return figure


def arm_arc(seated):
    if seated:
        figure = side(
            (0, 48), 89, head=90, armN=((32, 132), 1), armF=((29, 131), 1),
            legN=('A', 0, -90), legF=('A', 2, -88), footN=0, footF=0,
            extra=[("arrow", [(52, 108), (48, 134)], -5)],
        )
        chair(figure, -16)
        return figure
    return side(
        (0, 9.5), 180, head=180, face=90,
        armN=((-87, 40), 1), armF=((-84, 39), 1),
        legN=((35, 4), 1), legF=((31, 4), 1), footN=0, footF=0,
        extra=[("arrow", [(-62, 53), (-88, 52)], -5)],
    )


ALL.update({
    "c_boat_8": lambda: boat(seated=True),
    "boat_floor_8": lambda: boat(seated=False),
    "wall_press_start_8": wall_press,
    "wall_press_bend_8": lambda: wall_press(bent=True),
    "wall_step_back_8": wall_step,
    "wall_step_return_8": lambda: wall_step(returning=True),
    "wall_dog_8": wall_dog,
    "hip_back_8": kneeling_hip_back,
    "c_opposite_reach_8": seated_opposite_reach,
    "half_moon_supported_8": half_moon,
    "half_moon_lifted_8": lambda: half_moon(lifted=True),
    "c_half_moon_8": half_moon_seated,
    "c_arm_arc_8": lambda: arm_arc(seated=True),
    "arm_arc_floor_8": lambda: arm_arc(seated=False),
})
chair_poses.add("fig4_chair")
floor_poses.update({"boat_floor_8", "hip_back_8", "arm_arc_floor_8", "bird_dog", "fig4_floor"})
supported_poses.update({
    "wall_press_start_8", "wall_press_bend_8", "wall_step_back_8", "wall_step_return_8",
    "wall_dog_8", "half_moon_supported_8", "half_moon_lifted_8",
})


welcome = part("0:00–0:05", "1 · Accueil · trouver ses appuis", "1 · Bienvenida · encontrar los apoyos",
    card("chair_sit", "À dire au groupe", "Para decir al grupo",
        "Bonjour ! On reprend la salutation au soleil. Quand on change de position, on peut prendre un moment pour sentir où on s’appuie. Le mur nous aide à sentir le travail des bras et le recul des hanches. On va aussi prendre le temps de retrouver les deux pieds au sol avant de se redresser. Chacune bouge et respire à son rythme.",
        "¡Hola! Hoy retomamos el saludo al sol. Al cambiar de posición, nos damos tiempo para sentir los apoyos. La pared nos ayuda a notar cómo trabajan los brazos y cómo se mueven las caderas hacia atrás. Antes de subir, sentiremos los dos pies en el suelo. Cada una se mueve y respira a su ritmo."),
)

# The boat follows the familiar shoulder mobility card.
warm_up = familiar_pages[2][0]
warm_up_cards = list(warm_up[2])
warm_up_cards[1] = card(
    "c_boat_8 boat_floor_8",
    "Petit bateau · 4 fois", "Barco suave · 4 veces",
    "[C] On s’assoit vers l’avant de la chaise, pieds à plat et mains sur les cuisses. [/C] [SU] On s’assoit genoux pliés, pieds au tapis, mains derrière les cuisses. [/SU] On grandit le dos. **On expire**, on incline le buste un tout petit peu en arrière, les pieds bien posés. On revient doucement en respirant. On sent le ventre travailler un peu pour tenir le buste. Si le bas du dos se crispe, on réduit le geste. Quatre fois, chacune à son rythme.",
    "[C] Nos sentamos cerca del borde de la silla, con los pies apoyados y las manos sobre los muslos. [/C] [SU] Nos sentamos con las rodillas dobladas, los pies en el suelo y las manos detrás de los muslos. [/SU] Alargamos la espalda. **Exhalamos** y nos inclinamos un poquito hacia atrás, con los pies bien apoyados. Volvemos despacio y seguimos respirando. Sentimos cómo trabaja suavemente el abdomen. Si la espalda se tensa, hacemos un gesto más pequeño. Cuatro veces, cada una a su ritmo.",
)
# Replace the side bend with a reach after the wrists have warmed up.
warm_up_cards.pop(2)
warm_up_cards.append(card(
    "c_opposite_reach_8 bird_dog",
    "Bras et jambe opposés · 2 fois par côté", "Brazo y pierna contrarios · 2 veces por lado",
    "[SU] À quatre pattes, mains sous les épaules et genoux sous les hanches. Regard au tapis. On glisse la pointe gauche derrière et on la ramène. On allonge le bras droit devant et on repose la main. Si on est stable, on réunit les deux gestes, pointe au tapis. On peut décoller un peu le pied gauche en gardant le bassin face au tapis. [/SU] [C] Main gauche sur l’assise, pied droit à plat. On glisse le talon gauche devant et on allonge le bras droit. [/C] On respire librement et on sent le ventre et le dos tenir le buste. On revient puis on change. Deux fois par côté.",
    "[SU] A cuatro patas, manos bajo los hombros y rodillas bajo las caderas. Miramos al suelo. Deslizamos la punta izquierda hacia atrás y volvemos. Alargamos el brazo derecho al frente y apoyamos la mano. Si estamos firmes, unimos los dos gestos con la punta en el suelo. Podemos levantar un poquito el pie izquierdo con la pelvis hacia el suelo. [/SU] [C] Mano izquierda en el asiento y pie derecho apoyado. Deslizamos el talón izquierdo hacia delante y alargamos el brazo derecho. [/C] Respiramos con calma y sentimos cómo nos sostienen el abdomen y la espalda. Volvemos y cambiamos. Dos veces por lado.",
))

practice = part("0:21–0:27", "4 · Trois gestes à essayer au mur", "4 · Tres gestos para probar en la pared",
    card("", "Une démonstration, puis on essaie", "Primero lo muestro y luego lo probamos",
        "[JU] Je vous montre d’abord trois gestes séparés. On les essaie ensemble et on les relie ensuite dans la salutation. Vous pouvez suivre au mur ou sur une chaise stable. Prenez un souffle entre deux gestes si vous en avez besoin. [/JU]",
        "[JU] Primero os muestro tres gestos por separado. Los probamos juntas y después los unimos en el saludo. Podéis seguir en la pared o en una silla firme. Si os hace falta, tomad una respiración entre un gesto y otro. [/JU]"),
    card("wall_press_start_8 wall_press_bend_8", "Petite pompe au mur · 4 fois", "Flexión pequeña en la pared · 4 veces",
        "[CP] Face au mur, mains à hauteur de poitrine et à largeur d’épaules. On recule les pieds d’un petit pas. On plie un peu les coudes vers l’arrière, près des côtes. La poitrine et le bassin avancent ensemble. **On expire** en repoussant le mur. On sent l’arrière des bras travailler. Quatre petites répétitions. [/CP] [C] Pieds au sol, on presse doucement les paumes sur les cuisses en soufflant. On relâche les mains. [/C]",
        "[CP] De cara a la pared, ponemos las manos a la altura del pecho y al ancho de los hombros. Damos un paso corto hacia atrás. Doblamos un poco los codos hacia atrás, cerca de las costillas. El pecho y la pelvis se acercan juntos. **Exhalamos** al empujar la pared. Sentimos el trabajo en la parte de atrás de los brazos. Cuatro veces. [/CP] [C] Con los pies apoyados, presionamos suavemente las palmas sobre los muslos al soltar el aire. Luego aflojamos las manos. [/C]"),
    card("wall_dog_8 c_hinge", "Chien au mur · 2 fois", "Perro en la pared · 2 veces",
        "[CP] On garde les mains au mur. On repousse le mur avec les paumes et on recule les hanches en pliant un peu les genoux. Les bras restent longs et le regard descend. On sent le dos s’allonger. Si ça tire beaucoup derrière les cuisses, on rapproche un peu les pieds du mur et on incline moins le buste. [/CP] [C] Pieds à plat, mains sur les cuisses, on incline un peu le buste depuis les hanches. Le dos reste long. [/C]",
        "[CP] Dejamos las manos en la pared. Empujamos con las palmas y llevamos las caderas atrás con las rodillas un poco dobladas. Los brazos se quedan largos y la mirada baja. Sentimos cómo se alarga la espalda. Si tira mucho detrás de los muslos, acercamos los pies a la pared y nos inclinamos menos. [/CP] [C] Con los pies apoyados y las manos en los muslos, nos inclinamos un poco desde las caderas. La espalda se queda larga. [/C]"),
    card("wall_step_return_8", "Ramener les pieds · 1 fois par côté", "Acercar los pies · 1 vez por lado",
        "[CP] Depuis les hanches en arrière, on avance le pied droit d’un petit pas, puis le gauche. Les mains restent au mur. On sent les deux pieds à plat, on prend un souffle et on se redresse. On recommence avec le pied gauche. [/CP] [C] On glisse le talon droit devant, puis on le ramène. Deux pieds au sol, on se grandit. Puis on change. [/C]",
        "[CP] Con las caderas atrás, damos un paso corto hacia delante con el pie derecho y luego con el izquierdo. Dejamos las manos en la pared. Sentimos los dos pies apoyados, respiramos y nos incorporamos. Luego empezamos con el pie izquierdo. [/CP] [C] Deslizamos el talón derecho hacia delante y lo traemos de vuelta. Con los dos pies apoyados, nos alargamos. Luego cambiamos. [/C]"),
)

sun = part("0:27–0:34", "5 · Salutation au soleil A · au mur", "5 · Saludo al sol A · en la pared",
    card("tadasana_heart arms_up wall_press_start_8", "1 · S’allonger et prendre appui", "1 · Alargarnos y buscar el apoyo",
        "[CP] Face au mur, on place les pieds sous le bassin et les mains au cœur. On est assez près pour poser facilement les paumes. **On inspire** et on lève les bras à hauteur confortable pour allonger les flancs. **On expire** et on pose les mains au mur. [/CP] [C] On fait les mêmes gestes, pieds à plat. On pose les mains sur les cuisses quand les bras redescendent. [/C]",
        "[CP] De cara a la pared, ponemos los pies bajo las caderas y las manos al pecho. Nos colocamos lo bastante cerca para apoyar bien las palmas. **Inhalamos** y subimos los brazos a una altura cómoda para alargar los costados. **Exhalamos** y ponemos las manos en la pared. [/CP] [C] Hacemos lo mismo con los pies apoyados. Cuando bajan los brazos, dejamos las manos en los muslos. [/C]"),
    card("wall_step_back_8 wall_press_bend_8", "2 · Reculer puis plier les coudes", "2 · Dar un paso atrás y doblar los codos",
        "[CP] On recule le pied droit, puis le gauche, un petit pas à la fois. On garde le poids sur les deux pieds. On plie un peu les coudes vers l’arrière et on sent les bras freiner doucement le mouvement. [/CP] [C] On glisse le pied droit un peu en arrière, puis on le ramène. On souffle en pressant doucement les paumes sur les cuisses. [/C]",
        "[CP] Llevamos atrás el pie derecho, luego el izquierdo, con pasos cortos. Repartimos el peso entre los dos pies. Doblamos un poco los codos hacia atrás y sentimos cómo los brazos frenan el movimiento. [/CP] [C] Deslizamos un poco el pie derecho hacia atrás y volvemos. Soltamos el aire al presionar suavemente las palmas sobre los muslos. [/C]"),
    card("wall_press_start_8 wall_dog_8", "3 · Repousser et reculer les hanches", "3 · Empujar y llevar las caderas atrás",
        "[CP] **On expire** en repoussant le mur. On laisse les bras longs, on assouplit les genoux et on envoie les hanches derrière. On respire librement et on sent le dos s’allonger. [/CP] [C] On relâche la pression des mains et on incline le buste un peu depuis les hanches. On garde les pieds bien posés. [/C]",
        "[CP] **Exhalamos** al empujar la pared. Dejamos los brazos largos, aflojamos las rodillas y llevamos las caderas atrás. Respiramos con calma y sentimos cómo se alarga la espalda. [/CP] [C] Aflojamos las manos e inclinamos un poco el torso desde las caderas. Dejamos los pies bien apoyados. [/C]"),
    card("wall_step_return_8 tadasana_heart", "4 · Retrouver les pieds et se redresser", "4 · Recuperar los apoyos y subir",
        "[CP] On avance le pied droit, puis le gauche. Les mains restent au mur le temps de sentir les deux pieds stables. On se redresse doucement et on revient mains au cœur. [/CP] [C] On glisse le talon droit devant et on le ramène. On se grandit et on revient mains au cœur. [/C] [JU] On refait à gauche. Le pied qui part en premier revient en premier. On se donne le temps de respirer entre les gestes. [/JU]",
        "[CP] Adelantamos el pie derecho y luego el izquierdo. Dejamos las manos en la pared hasta sentir bien los dos pies. Subimos despacio y volvemos con las manos al pecho. [/CP] [C] Adelantamos el talón derecho y lo traemos de vuelta. Nos alargamos y volvemos con las manos al pecho. [/C] [JU] Repetimos con el izquierdo. El pie que va primero atrás vuelve primero delante. Nos damos tiempo para respirar entre los gestos. [/JU]"),
)

transfer = part("0:34–0:39", "6 · Retrouver le recul des hanches", "6 · Volver a llevar las caderas atrás",
    card("tabletop hip_back_8 downdog",
        "Même geste · 2 essais", "El mismo gesto · 2 veces",
        "[JU] On choisit le tapis si on descend et remonte aisément. On peut refaire le même geste au mur ou sur chaise. [/JU] [SU] À quatre pattes, mains sous les épaules et genoux sous les hanches. On pousse les paumes, on recule un peu les hanches et on revient. Deux fois. On sent le dos s’allonger. Si l’appui est confortable, on rentre les orteils et on monte les hanches vers le haut et l’arrière, genoux pliés et talons libres. Un souffle, puis on repose les genoux. Pour remonter, on reprend son appui habituel. [/SU] [CP] Deux petits reculs de hanches au mur. [/CP] [C] Deux inclinaisons depuis les hanches, mains sur les cuisses. [/C]",
        "[JU] Elegimos la esterilla si bajamos y subimos con facilidad. Podemos hacer el mismo gesto en la pared o en la silla. [/JU] [SU] A cuatro patas, manos bajo los hombros y rodillas bajo las caderas. Empujamos con las palmas, llevamos un poco las caderas atrás y volvemos. Dos veces. Sentimos cómo se alarga la espalda. Si el apoyo es cómodo, apoyamos los dedos de los pies y llevamos las caderas arriba y atrás, con las rodillas dobladas y los talones libres. Una respiración y volvemos a apoyar las rodillas. Usamos nuestro apoyo habitual para levantarnos. [/SU] [CP] Llevamos las caderas un poco atrás dos veces en la pared. [/CP] [C] Nos inclinamos desde las caderas dos veces, con las manos en los muslos. [/C]"),
)

balance = part("0:39–0:44", "7 · Équilibre · la demi-lune", "7 · Equilibrio · la media luna",
    card("half_moon_supported_8 half_moon_lifted_8 c_half_moon_8",
        "Ardha Chandrasana · 1 souffle par côté", "Ardha Chandrasana · 1 respiración por lado",
        "[CP] On place une chaise stable contre le mur, à notre droite. On tourne le pied droit vers la chaise et on pose la main droite sur le dossier. La main gauche va sur la hanche. On assouplit le genou droit et on incline un peu le buste vers la chaise. La poitrine reste ouverte de côté. On porte le poids sur le pied droit et on allonge la jambe gauche de l’autre côté, pointe au sol. On fixe un point bas. Si l’appui est stable, on décolle la pointe gauche d’un tout petit peu, le temps d’un souffle. On sent la hanche d’appui travailler. On repose le pied, on se redresse avec le dossier et on refait de l’autre côté. [/CP] [C] La main droite tient le côté de l’assise, pied droit à plat. On glisse la pointe gauche sur le côté et on ouvre un peu la poitrine, main gauche sur la hanche. Un souffle, puis on revient et on change. [/C]",
        "[CP] Colocamos una silla firme contra la pared, a nuestra derecha. Giramos el pie derecho hacia la silla y apoyamos la mano derecha en el respaldo. La mano izquierda va a la cadera. Aflojamos la rodilla derecha y nos inclinamos un poco hacia la silla. El pecho se queda abierto de lado. Llevamos el peso al pie derecho y alargamos la pierna izquierda hacia el otro lado, con la punta en el suelo. Fijamos la mirada en un punto bajo. Si estamos firmes, levantamos la punta izquierda un poquito durante una respiración. Sentimos cómo trabaja la cadera de la pierna de apoyo. Volvemos a apoyar el pie, nos incorporamos con el respaldo y cambiamos de lado. [/CP] [C] Sujetamos el asiento con la mano derecha, con el pie derecho apoyado. Llevamos la punta izquierda al lado y abrimos un poco el pecho, con la mano izquierda en la cadera. Una respiración, volvemos y cambiamos. [/C]"),
)

# Vary one shoulder movement and one hip stretch in the seven-card cool-down.
stretch = familiar_pages[6][0]
stretch_cards = list(stretch[2])
stretch_cards[2] = card(
    "c_arm_arc_8 arm_arc_floor_8",
    "3 · Bras en arc · 3 fois", "3 · Brazos en arco · 3 veces",
    "[C] On pose les pieds à plat et on grandit le dos. [/C] [SU] On s’allonge sur le dos, genoux pliés et pieds au sol. [/SU] Bras devant la poitrine, paumes face à face. **On inspire** et on monte les bras en arc jusqu’à une hauteur confortable. Les épaules restent souples et le buste tranquille. On sent les épaules bouger et les flancs s’allonger un peu. **On expire** et on ramène les bras. Trois fois. On peut faire un bras à la fois.",
    "[C] Apoyamos los pies y alargamos la espalda. [/C] [SU] Nos tumbamos boca arriba, con las rodillas dobladas y los pies apoyados. [/SU] Llevamos los brazos delante del pecho, con las palmas enfrentadas. **Inhalamos** y subimos los brazos en arco hasta una altura cómoda. Los hombros quedan sueltos y el torso tranquilo. Sentimos cómo se mueven los hombros y se alargan un poco los costados. **Exhalamos** y volvemos. Tres veces. Podemos hacerlo con un brazo cada vez.",
)
stretch_cards[3] = card(
    "fig4_chair fig4_floor",
    "4 · Fessier, jambe croisée · 2 souffles par côté", "4 · Glúteo, pierna cruzada · 2 respiraciones por lado",
    "[SU] Sur le dos, on plie les genoux et on garde le pied gauche au sol. On pose la cheville droite sur la cuisse gauche, juste au-dessus du genou. Le dos reste posé. [/SU] [C] Pied gauche à plat, on pose la cheville droite sur la cuisse gauche. On incline un peu le buste depuis les hanches, le dos long. [/C] On laisse le genou droit s’ouvrir à son aise. On sent un étirement doux dans le fessier droit. Si le genou gêne, on garde les deux pieds posés et on ouvre un peu un genou. Deux souffles, puis on change.",
    "[SU] Boca arriba, doblamos las rodillas y dejamos el pie izquierdo en el suelo. Apoyamos el tobillo derecho sobre el muslo izquierdo, justo por encima de la rodilla. La espalda queda apoyada. [/SU] [C] Con el pie izquierdo plano, apoyamos el tobillo derecho sobre el muslo izquierdo. Nos inclinamos un poco desde las caderas, con la espalda larga. [/C] Dejamos que la rodilla derecha se abra solo un poco. Sentimos un estiramiento suave en el glúteo derecho. Si molesta la rodilla, dejamos los dos pies apoyados y abrimos un poco una rodilla. Dos respiraciones y cambiamos.",
)

pages = [
    (welcome,),
    familiar_pages[1],
    ((warm_up[0], warm_up[1], tuple(warm_up_cards)),),
    (practice,),
    (sun,),
    (transfer, balance),
    ((stretch[0], stretch[1], tuple(stretch_cards)),),
    familiar_pages[7],
]

sources = [
    ("NHS · Strength exercises", "https://www.nhs.uk/live-well/exercise/strength-exercises/"),
    ("NHS · Balance exercises", "https://www.nhs.uk/live-well/exercise/balance-exercises/"),
    ("YogaUOnline · Boat pose variations", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-practice-tips/navasana-3-yoga-variations-for-practicing-boat-pose/"),
    ("Yoga Basics · Balancing table", "https://www.yogabasics.com/asana/balancing-table/"),
    ("YogaUOnline · Downward dog for beginners", "https://yogauonline.com/yoga-practice-teaching-tips/yoga-for-beginners/downward-facing-dog-for-beginners-5-ways-to-practice/"),
    ("Yoga Vastu · Ardha Chandrasana", "https://yogavastu.com/p/ardha-chandrasana/"),
    ("YogaUOnline · Chair-supported balances for seniors", "https://yogauonline.com/yoga-practice-teaching-tips/advanced-balance-poses-and-chair-yoga-for-senior-citizens/"),
    ("YogaUOnline · Seated and supine glute stretches", "https://yogauonline.com/yoga-and-healthy-aging/yoga-for-back-pain/hip-back-and-knee-pain-try-these-3-yoga-stretches-for-your-glutes/"),
]


if __name__ == "__main__":
    write_course(8, t("Yoga suave · Encontrar los apoyos", "Yoga doux · Trouver ses appuis"), pages, sources)
