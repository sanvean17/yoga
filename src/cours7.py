"""Generate the Spanish or French script with `python3 cours7.py es` or `fr`."""
from cours6 import (
    card,
    floor_poses,
    pages as previous_pages,
    part,
    supported_poses,
    t,
    write_course,
)
from poses import ALL, _cross_legs, back, chair, chair_back2, side


def open_arm_chair():
    return chair_back2(
        (((62, 92), -1), ((-22, 49), 1)),
        gaze=0,
        arrows=[([(35, 100), (62, 105)], -5)],
    )


def open_arm_floor():
    figure, _ = back(
        (0, 15), 90, gaze=0, armR=((62, 58), -1), armL=((-31, 18), 1),
        arrows=[([(35, 66), (62, 71)], -5)], **_cross_legs(),
    )
    return figure


def wide_bend_start():
    figure, _ = back(
        (0, 79), 90, armR=((18, 59), -1), armL=((-18, 59), 1),
        legR=((30, 4), 1), legL=((-30, 4), -1),
        footR=(-90, 3), footL=(-90, 3), colored=False,
    )
    return figure


def gentle_wide_bend():
    return side(
        (0, 75), 54, head=54, face=-33,
        armN=((19, 51), 1), armF=((17, 51), 1),
        legN=((6, 4), 1), legF=((3, 4), 1), footN=0, footF=0,
    )


def supported_wide_bend():
    figure = side(
        (0, 75), 47, head=47, face=-32,
        armN=((62, 88), -1), armF=((61, 88), -1),
        legN=((8, 4), 1), legF=((5, 4), 1), footN=0, footF=0,
    )
    chair(figure, 64, back_left=True)
    return figure


def staggered_seat():
    figure = side(
        (0, 48), 84, head=85, armN=((29, 52), -1), armF=((26, 52), -1),
        legN=((48, 4), 1), legF=((32, 4), 1), footN=0, footF=0, sideN="R", sideF="L",
    )
    chair(figure, -10, back_left=True)
    return figure


def shoulder_stretch_floor():
    return side(
        (0, 9.5), 180, head=180, face=90,
        armN=((-38, 45), 1), armF=((-33, 43), -1),
        legN=((34, 5), 1), legF=((30, 5), 1), footN=0, footF=0,
    )


ALL.update({
    "c_open_arm_7": open_arm_chair,
    "open_arm_floor_7": open_arm_floor,
    "wide_bend_start_7": wide_bend_start,
    "wide_bend_7": gentle_wide_bend,
    "wide_bend_supported_7": supported_wide_bend,
    "c_staggered_7": staggered_seat,
    "shoulder_stretch_floor_7": shoulder_stretch_floor,
    "c_shoulder_stretch_7": ALL["sh_chair"],
})
floor_poses.update({"open_arm_floor_7", "shoulder_stretch_floor_7"})
supported_poses.update({"wide_bend_supported_7", "tandem_stand"})


welcome = part("0:00–0:05", "1 · Accueil · à l’arrivée de l’hiver", "1 · Bienvenida · con la llegada del invierno",
    card("chair_sit", "À dire au groupe", "Para decir al grupo",
        "Bonjour ! Avec l’arrivée de l’hiver, il arrive qu’on bouge moins et qu’on se sente un peu raides en commençant. Aujourd’hui, on part de petits mouvements pour se réchauffer. On fait bouger les épaules, le dos et les hanches, puis on retrouve la salutation au soleil d’hier, chacune à son rythme. À la fin, quand on sera bien réchauffées, on s’étirera tranquillement.",
        "¡Hola! Con la llegada del invierno, a veces nos movemos menos y llegamos un poco rígidas. Hoy empezamos con movimientos pequeños para entrar en calor. Vamos a mover los hombros, la espalda y las caderas. Después retomamos el saludo al sol de ayer, cada una a su ritmo. Al final, cuando hayamos entrado en calor, nos estiramos con calma."),
    card("", "Se réchauffer en bougeant doucement", "Entrar en calor poco a poco",
        "Les épaules bougent d’abord avec le souffle, puis le dos et les jambes prennent le relais. Chacune agrandit le geste quand elle se sent prête. Si la salle est fraîche, vous pouvez garder une couche au début et la remettre au moment de vous allonger ou de vous asseoir pour la relaxation.",
        "Primero movemos los hombros con la respiración. Después movemos la espalda y las piernas. Cada una amplía el gesto cuando le resulte cómodo. Si hace fresco, podéis empezar con una prenda de abrigo y volver a ponérosla para la relajación."),
)

# Keep the familiar warm-up and replace the chest opener from course 6.
warm_up = previous_pages[2][0]
warm_up_cards = list(warm_up[2])
warm_up_cards[1] = card(
    "c_open_arm_7 open_arm_floor_7",
    "Ouvrir un bras · 3 fois par côté", "Abrir un brazo · 3 veces por lado",
    "[C] On pose les pieds à plat et on s’assoit bien sur la chaise. [/C] [SU] On s’assoit jambes pliées ou croisées, les deux fesses au sol. [/SU] La main gauche reste sur la cuisse gauche. **On inspire**, on ouvre le bras droit sur le côté, à hauteur confortable, et la poitrine suit un peu. Le bassin reste devant. **On expire**, on ramène la main. On sent le haut du dos bouger et le devant de la poitrine s’ouvrir. On garde l’épaule basse. Trois fois, puis on change de côté.",
    "[C] Nos sentamos con los pies apoyados. [/C] [SU] Nos sentamos con las piernas dobladas o cruzadas y los dos glúteos en el suelo. [/SU] Dejamos la mano izquierda sobre el muslo izquierdo. **Inhalamos** y abrimos el brazo derecho a una altura cómoda. El pecho gira un poco y la pelvis sigue al frente. **Exhalamos** y volvemos al centro. Sentimos cómo se mueve la espalda alta y se abre el pecho. El hombro queda bajo. Tres veces y cambiamos de lado.",
)

review = part("0:21–0:28", "4 · Retrouver ses appuis pour remonter", "4 · Recuperar los apoyos antes de subir",
    card("", "Rappel de la salutation d’hier", "Repaso del saludo de ayer",
        "[JU] On reprend le salut d’hier. Je vous remontre le retour du pied devant et la remontée. Ensuite, on essaie une fois de chaque côté. Au tapis, au mur ou sur chaise, chacune choisit son appui. Prenez le temps de respirer entre deux gestes. [/JU]",
        "[JU] Retomamos el saludo de ayer. Os muestro cómo traer el pie delante y cómo subir. Luego lo probamos una vez por lado. Cada una elige su apoyo: la esterilla, la pared o la silla. Tomamos una respiración entre un gesto y otro. [/JU]"),
    card("downdog tabletop step_back_L_knee", "Ramener le pied devant", "Traer el pie delante",
        "[SU] On repart à quatre pattes. Si on est dans le chien, on repose d’abord les genoux. On avance le pied droit près de la main droite, en plusieurs petits mouvements si besoin. Le genou arrière reste posé. On prend un souffle et on sent le pied avant bien à plat. [/SU] [CP] Mains au mur, depuis les hanches en arrière, on avance le pied droit d’un petit pas et on sent l’appui sous tout le pied. [/CP] [C] On redresse un peu le buste et on glisse le talon droit devant. [/C]",
        "[SU] Partimos a cuatro patas. Si estamos en el perro, primero apoyamos las rodillas. Adelantamos el pie derecho junto a la mano derecha, poco a poco si hace falta. La rodilla de atrás sigue apoyada. Respiramos y sentimos todo el pie de delante en el suelo. [/SU] [CP] Con las manos en la pared y las caderas atrás, damos un paso corto adelante con el pie derecho. Sentimos el pie entero. [/CP] [C] Levantamos un poco el torso y deslizamos el talón derecho hacia delante. [/C]"),
    card("fold arms_up c_arms_up", "Se redresser à son rythme", "Incorporarse a su ritmo",
        "[SU] On retrouve un appui stable avant de remonter. Si on part d’un genou au sol, on prend son appui habituel pour se relever. On rapproche les pieds, on garde les genoux souples et on redresse le buste à son rythme. On sent les jambes nous porter. [/SU] [CP] On rapproche l’autre pied et on redresse le buste, les mains encore au mur. [/CP] [C] On ramène les pieds sous les genoux et on se grandit sur la chaise. [/C]",
        "[SU] Buscamos un apoyo firme antes de subir. Si partimos con una rodilla en el suelo, usamos el apoyo habitual para levantarnos. Juntamos los pies, dejamos las rodillas suaves y subimos a nuestro ritmo. Sentimos que las piernas nos sostienen. [/SU] [CP] Acercamos el otro pie y levantamos el torso, con las manos aún en la pared. [/CP] [C] Ponemos los pies bajo las rodillas y nos alargamos en la silla. [/C]"),
    card("", "Repère pour la professeure", "Nota para la profesora",
        "((Si la descente ou le petit cobra a demandé plus de temps jeudi, revoir ce geste à la place. Pour la descente, repartir à quatre pattes, genoux posés et coudes près des côtes. Pour le cobra, garder le bassin au sol et avancer la poitrine de quelques centimètres.))",
        "((Si el jueves costó más la bajada o la cobra, repasar ese gesto. Para la bajada, partir de cuatro patas, con las rodillas en el suelo y los codos cerca de las costillas. Para la cobra, dejar la pelvis apoyada y adelantar un poco el pecho.))"),
)

# The twelve steps and their three levels stay familiar. Change the coaching on the second round.
sun_cards = list(previous_pages[4][0][2])
last_poses, last_names, last_cues = sun_cards[-1]
round_cues = (
    " [JU] Première ronde guidée à droite puis à gauche. Pour la deuxième, à droite puis à gauche, on peut choisir de changer d’appui. Quelques mots suffisent : cœur, bras, flexion. Pied en arrière, genoux, descente. Petit cobra, chien, pied devant. On rapproche, on remonte, on revient au cœur. Chacune respire à son rythme. [/JU]",
    " [JU] Primera vuelta guiada, a la derecha y luego a la izquierda. En la segunda, derecha e izquierda, podemos cambiar de apoyo. Digo solo las claves: manos al pecho, brazos, flexión. Pie atrás, rodillas, bajada. Cobra baja, perro, pie delante. Juntamos, subimos y volvemos al pecho. Cada una respira a su ritmo. [/JU]",
)
last_fr = last_cues[1].partition(" [JU]")[0] + round_cues[0]
last_es = last_cues[0].partition(" [JU]")[0] + round_cues[1]
sun_cards[-1] = card(last_poses, last_names[1], last_names[0], last_fr, last_es)
sun = part("0:28–0:38", "5 · Salutation A · deux rondes", "5 · Saludo al sol A · dos vueltas", *sun_cards)

standing = part("0:38–0:41", "6 · Debout · le grand angle", "6 · De pie · flexión con piernas separadas",
    card("wide_bend_start_7 wide_bend_7 wide_bend_supported_7 c_hinge",
        "Le grand angle · 2 à 3 souffles", "Flexión suave · 2 a 3 respiraciones",
        "[DP] On écarte les pieds un peu plus que le bassin, orteils vers l’avant. On garde les genoux souples et on pose les mains sur les cuisses. [/DP] [CP] On place les deux mains sur le dossier d’une chaise calée contre le mur. Les pieds sont écartés, le poids sur les deux. [/CP] [C] Assises près du bord, on écarte les pieds à plat et on pose les mains sur les cuisses. [/C] **On inspire** pour se grandir. **On expire** et on incline un peu le buste depuis les hanches, le dos long. On sent un étirement doux à l’intérieur ou à l’arrière des cuisses. Deux ou trois souffles, puis on remonte lentement et on rapproche les pieds.",
        "[DP] Separamos los pies un poco más que las caderas, con las puntas hacia delante. Dejamos las rodillas suaves y ponemos las manos sobre los muslos. [/DP] [CP] Apoyamos las dos manos en el respaldo de una silla firme, colocada contra la pared. Separamos los pies y repartimos el peso. [/CP] [C] Cerca del borde de la silla, separamos los pies y apoyamos las manos en los muslos. [/C] **Inhalamos** y nos alargamos. **Exhalamos** y nos inclinamos un poco desde las caderas, con la espalda larga. Sentimos un estiramiento suave por dentro o detrás de los muslos. Después de dos o tres respiraciones, subimos despacio y acercamos los pies."),
)

balance = part("0:41–0:44", "7 · Équilibre · les pieds décalés", "7 · Equilibrio · un pie un poco delante",
    card("tandem_stand c_staggered_7", "Un pied un peu devant · 2 souffles par côté", "Un pie un poco delante · 2 respiraciones por lado",
        "[CP] On tient le dossier d’une chaise calée contre le mur, les deux mains posées. On place le pied droit un peu devant et à côté du gauche. On garde les deux pieds à plat, les genoux souples et le regard sur un point fixe. On sent le poids sous les deux pieds et les chevilles qui travaillent pour nous stabiliser. Après deux souffles, on revient pieds parallèles et on change. Si on se sent stable, on peut rapprocher un peu les pieds en gardant l’appui. [/CP] [C] On place le pied droit un peu devant. Mains sur les cuisses, on avance légèrement le poids vers le pied avant, puis on revient au milieu. On sent l’appui sous le pied. On change de côté. [/C]",
        "[CP] Nos agarramos con las dos manos al respaldo de una silla firme, contra la pared. Ponemos el pie derecho un poco delante y al lado del izquierdo. Dejamos los dos pies apoyados, las rodillas suaves y la mirada fija en un punto. Sentimos el peso en los dos pies y cómo trabajan los tobillos para mantenernos firmes. Tras dos respiraciones, volvemos a poner los pies en paralelo y cambiamos. Si nos sentimos estables, acercamos un poco los pies y mantenemos el apoyo. [/CP] [C] Colocamos el pie derecho un poco delante. Con las manos en los muslos, llevamos un poco el peso hacia el pie de delante y volvemos al centro. Sentimos el apoyo bajo el pie. Luego cambiamos. [/C]"),
)

# Replace the open book in the final stretch sequence while keeping seven cards.
stretch = previous_pages[6][0]
stretch_cards = list(stretch[2])
stretch_cards[2] = card(
    "c_shoulder_stretch_7 shoulder_stretch_floor_7",
    "3 · Bras devant la poitrine · 2 souffles par côté", "3 · Brazo por delante del pecho · 2 respiraciones por lado",
    "[SU] On s’allonge sur le dos, genoux pliés et pieds au sol. [/SU] [C] On s’assoit, pieds à plat et dos long. [/C] On passe le bras droit devant la poitrine et on le soutient de l’autre main juste au-dessus du coude. On relâche la nuque et on garde l’épaule basse. On cherche un étirement léger derrière l’épaule. Deux souffles, puis on relâche et on change de côté.",
    "[SU] Nos tumbamos boca arriba, con las rodillas dobladas y los pies apoyados. [/SU] [C] Nos sentamos con los pies apoyados y la espalda larga. [/C] Llevamos el brazo derecho por delante del pecho y lo sostenemos con la otra mano justo por encima del codo. Soltamos el cuello y dejamos el hombro bajo. Sentimos un estiramiento suave detrás del hombro. Respiramos dos veces, soltamos y cambiamos de lado.",
)

pages = [
    (welcome,),
    previous_pages[1],
    ((warm_up[0], warm_up[1], tuple(warm_up_cards)),),
    (review,),
    (sun,),
    (standing, balance),
    ((stretch[0], stretch[1], tuple(stretch_cards)),),
    previous_pages[7],
]

sources = [
    ("NIH · Exercising in cold weather", "https://www.nia.nih.gov/sites/default/files/2024-03/5-Tips-Exercising-Safely-During-Cold-Weather.pdf"),
    ("American Heart Association · Flexibility exercise", "https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/flexibility-exercise-stretching/"),
    ("NHS · Sitting exercises", "https://www.nhs.uk/live-well/exercise/sitting-exercises/"),
    ("The Art of Living · Classic Sun Salutation", "https://www.artofliving.org/us-en/yoga/poses/sun-salutation"),
    ("Yoga Vastu · Wide-legged forward bend", "https://yogavastu.com/p/prasarita-padottanasana-concave-spine/"),
    ("Worcestershire Acute Hospitals NHS · Balance", "https://www.worcsacute.nhs.uk/leaflets/balance-exercise-booklet-one/"),
    ("Cambridge University Hospitals · Seated shoulder stretches", "https://www.cuh.nhs.uk/our-services/physiotherapy-outpatients/outpatient-physio-resources/resources/shoulder/seated-stretches/"),
    ("Boston Sports Medicine · Supine cross-chest stretch", "https://bostonsportsmedicine.com/wp-content/uploads/2024/01/shoulder_exercise_descriptions_for_bankart.pdf"),
]


if __name__ == "__main__":
    write_course(7, t("Yoga suave · Entrar en calor", "Yoga doux · Se réchauffer en bougeant"), pages, sources)
