"""Tous les textes du site, en 4 langues, dans l'ordre : anglais, français, espagnol, catalan.

Mise en forme : une ligne vide = nouveau paragraphe, retour à la ligne = retour à la ligne,
~petites capitales grises~, **gras**, [texte](lien).
Après une modification : python3 source/build.py
"""
LANGS = ["en", "fr", "es", "ca"]


def same(s):
    return (s, s, s, s)


T = {
    # ------------------------------------------------------------ commun
    "nav.about": ("About me", "À propos", "Sobre mí", "Sobre mi"),
    "ui.top": ("scroll to top", "haut de page", "volver arriba", "tornar a dalt"),
    "ui.prev": ("Previous image", "Image précédente", "Imagen anterior", "Imatge anterior"),
    "ui.next": ("Next image", "Image suivante", "Imagen siguiente", "Imatge següent"),
    "ui.lang": ("Language", "Langue", "Idioma", "Idioma"),
    "perso.atelier": ("Atelier", "Atelier", "Atelier", "Atelier"),
    "ui.making": ("making of", "réalisation", "proceso", "procés"),
    "ui.video": ("Video", "Vidéo", "Vídeo", "Vídeo"),
    "ui.desc": (
        "Portfolio of Flavia Luna: interactive design, creative technology, costumes and face painting.",
        "Portfolio de Flavia Luna : design interactif, technologies créatives, costumes et maquillage artistique.",
        "Portfolio de Flavia Luna: diseño interactivo, tecnología creativa, vestuario y maquillaje artístico.",
        "Portfolio de Flavia Luna: disseny interactiu, tecnologia creativa, vestuari i maquillatge artístic.",
    ),
    # ------------------------------------------------------------ accueil
    "hi.welcome": ("Welcome to my website portfolio", "Bienvenue sur mon portfolio en ligne",
                   "Te doy la bienvenida a mi portfolio", "Et dono la benvinguda al meu portfolio"),
    "hi.koi.t": ("Interactive Sky: Ballad of a Frog",) * 4,
    "hi.koi": ("1st & 2nd master year (2024-2025)\nExhibited Ars Electronica\n\nIndividual work",
               "1re et 2e année de master (2024-2025)\nExposé à Ars Electronica\n\nTravail individuel",
               "1.º y 2.º de máster (2024-2025)\nExpuesto en Ars Electronica\n\nTrabajo individual",
               "1r i 2n de màster (2024-2025)\nExposat a Ars Electronica\n\nTreball individual"),
    "hi.melissa.t": same("Mélissa"),
    "hi.melissa": ("3rd bachelor year (Politecnico di Milano)\n(2022)\n\nCollaborative work with il Polo Formativo",
                   "3e année de licence (Politecnico di Milano)\n(2022)\n\nTravail collectif avec il Polo Formativo",
                   "3.º de grado (Politecnico di Milano)\n(2022)\n\nTrabajo colaborativo con il Polo Formativo",
                   "3r de grau (Politecnico di Milano)\n(2022)\n\nTreball col·laboratiu amb il Polo Formativo"),
    "hi.whisphair.t": same("Whisphair"),
    "hi.whisphair": ("1st master year\n(2024)\n\nCollaborative work", "1re année de master\n(2024)\n\nTravail collectif",
                     "1.º de máster\n(2024)\n\nTrabajo colaborativo", "1r de màster\n(2024)\n\nTreball col·laboratiu"),
    "hi.permissiontoact.t": same("Permission to Act"),
    "hi.permissiontoact": ("4th bachelor year\n(2022)\n\nCollaborative work", "4e année de licence\n(2022)\n\nTravail collectif",
                           "4.º de grado\n(2022)\n\nTrabajo colaborativo", "4t de grau\n(2022)\n\nTreball col·laboratiu"),
    "hi.woodlight.t": same("WoodLight explorer"),
    "hi.woodlight": ("4th bachelor year\n(2023)\n\nIndividual work", "4e année de licence\n(2023)\n\nTravail individuel",
                     "4.º de grado\n(2023)\n\nTrabajo individual", "4t de grau\n(2023)\n\nTreball individual"),
    "hi.abracadabra.t": same("Abracadabra"),
    "hi.abracadabra": ("4th bachelor year\n(2023)\n\nCollaborative work", "4e année de licence\n(2023)\n\nTravail collectif",
                       "4.º de grado\n(2023)\n\nTrabajo colaborativo", "4t de grau\n(2023)\n\nTreball col·laboratiu"),
    "hi.tu_heal.t": same("Tu_Heal"),
    "hi.tu_heal": ("2nd bachelor year\n(2021)\n\nIndividual work", "2e année de licence\n(2021)\n\nTravail individuel",
                   "2.º de grado\n(2021)\n\nTrabajo individual", "2n de grau\n(2021)\n\nTreball individual"),
    "perso.title": ("Outside my studies", "En dehors des études", "Fuera de los estudios", "Fora dels estudis"),
    "perso.sub": ("personal practice", "pratique personnelle", "práctica personal", "pràctica personal"),
    "perso.other": ("Face Painting", "Maquillage artistique", "Maquillaje artístico", "Maquillatge artístic"),
    "perso.costume": ("Costume and Textile Creation", "Costume et création textile", "Vestuario y creación textil", "Vestuari i creació tèxtil"),
    # ------------------------------------------------------------ koi
    "koi.title": ("<small>Interactive Sky:</small>\nBallad of a Frog\n<small>(originally \"Symphony of a Koi\")</small>",
                  "<small>Interactive Sky :</small>\nBallad of a Frog\n<small>(à l'origine « Symphony of a Koi »)</small>",
                  "<small>Interactive Sky:</small>\nBallad of a Frog\n<small>(originalmente «Symphony of a Koi»)</small>",
                  "<small>Interactive Sky:</small>\nBallad of a Frog\n<small>(originalment «Symphony of a Koi»)</small>"),
    "koi.meta": (
        "~date~\n1st & 2nd master year\n(2024-2025)\n\n~exhibited~\nArs Electronica Festival\n(2024-2025)\n\n~individual work~\n\n~keywords:~\ninteractive art for healthcare, gamified interaction, audiovisual, nature, therapeutic immersion",
        "~date~\n1re et 2e année de master\n(2024-2025)\n\n~exposition~\nFestival Ars Electronica\n(2024-2025)\n\n~travail individuel~\n\n~mots-clés :~\nart interactif pour la santé, interaction ludique, audiovisuel, nature, immersion thérapeutique",
        "~fecha~\n1.º y 2.º de máster\n(2024-2025)\n\n~exposición~\nFestival Ars Electronica\n(2024-2025)\n\n~trabajo individual~\n\n~palabras clave:~\narte interactivo para la salud, interacción gamificada, audiovisual, naturaleza, inmersión terapéutica",
        "~data~\n1r i 2n de màster\n(2024-2025)\n\n~exposició~\nFestival Ars Electronica\n(2024-2025)\n\n~treball individual~\n\n~paraules clau:~\nart interactiu per a la salut, interacció ludificada, audiovisual, natura, immersió terapèutica"),
    "koi.intro": (
        "~Introduction~\n\nInteractive Sky: \"Ballad of a Frog\" is an immersive interactive art project designed to enhance the well-being of hospital patients through therapeutic engagement. This project reimagines hospital ceilings as serene, nature-inspired environments where patients can escape the clinical setting and find moments of peace and relaxation.\nBy combining gamified interactions with soothing audiovisual elements, this project aims to alleviate stress and restore a sense of tranquility to patients' hospital experiences.",
        "~Introduction~\n\nInteractive Sky : « Ballad of a Frog » est un projet d'art interactif immersif conçu pour améliorer le bien-être des patients hospitalisés grâce à une participation thérapeutique. Il réinvente les plafonds d'hôpital en environnements sereins, inspirés de la nature, où les patients peuvent s'évader du cadre clinique et trouver des moments de paix et de détente.\nEn associant des interactions ludiques à des éléments audiovisuels apaisants, ce projet cherche à réduire le stress et à redonner de la sérénité au séjour des patients à l'hôpital.",
        "~Introducción~\n\nInteractive Sky: «Ballad of a Frog» es un proyecto de arte interactivo inmersivo diseñado para mejorar el bienestar de los pacientes hospitalizados mediante la participación terapéutica. El proyecto reimagina los techos de hospital como entornos serenos, inspirados en la naturaleza, donde los pacientes pueden evadirse del entorno clínico y encontrar momentos de paz y relajación.\nAl combinar interacciones gamificadas con elementos audiovisuales relajantes, este proyecto busca aliviar el estrés y devolver la tranquilidad a la experiencia hospitalaria de los pacientes.",
        "~Introducció~\n\nInteractive Sky: «Ballad of a Frog» és un projecte d'art interactiu immersiu dissenyat per millorar el benestar dels pacients hospitalitzats mitjançant la participació terapèutica. El projecte reimagina els sostres d'hospital com a entorns serens, inspirats en la natura, on els pacients poden evadir-se de l'entorn clínic i trobar moments de pau i relaxació.\nEn combinar interaccions ludificades amb elements audiovisuals relaxants, aquest projecte vol alleujar l'estrès i retornar la tranquil·litat a l'experiència hospitalària dels pacients."),
    "koi.ongoing": (
        "This is an ongoing project I was able to test in a hospital setting.\nI was also chosen to exhibit during the Ars Electronica Festival of 2024 and 2025.\n\nThis project is also part of my master thesis titled \"Interactive Art: An overview for artists and healthcare professionals\"",
        "C'est un projet en cours, que j'ai pu tester en milieu hospitalier.\nIl a aussi été sélectionné pour être exposé au festival Ars Electronica en 2024 et en 2025.\n\nCe projet fait également partie de mon mémoire de master, intitulé « Interactive Art: An overview for artists and healthcare professionals »",
        "Es un proyecto en curso que pude probar en un entorno hospitalario.\nTambién fue seleccionado para exponerse en el festival Ars Electronica en 2024 y 2025.\n\nEste proyecto forma parte además de mi trabajo final de máster, titulado «Interactive Art: An overview for artists and healthcare professionals»",
        "És un projecte en curs que vaig poder provar en un entorn hospitalari.\nTambé va ser seleccionat per exposar-se al festival Ars Electronica el 2024 i el 2025.\n\nAquest projecte forma part, a més, del meu treball final de màster, titulat «Interactive Art: An overview for artists and healthcare professionals»"),
    "koi.video": ("Here is a video briefly showcasing the project in action on a patient in the Hospital Trueta",
                  "Voici une courte vidéo du projet en action auprès d'un patient de l'hôpital Trueta",
                  "Un breve vídeo del proyecto en acción con un paciente del Hospital Trueta",
                  "Un vídeo breu del projecte en acció amb un pacient de l'Hospital Trueta"),
    "koi.interview": (
        "The Ars Electronica 2024 Festival exhibition\nDORFTV interview\n\n[Full Interface Cultures \"NOUS\" DorfTV interview](https://dorftv.at/video/45153)",
        "L'exposition du festival Ars Electronica 2024\nInterview DORFTV\n\n[Interview DorfTV complète d'Interface Cultures « NOUS »](https://dorftv.at/video/45153)",
        "La exposición del festival Ars Electronica 2024\nEntrevista de DORFTV\n\n[Entrevista completa de DorfTV a Interface Cultures «NOUS»](https://dorftv.at/video/45153)",
        "L'exposició del festival Ars Electronica 2024\nEntrevista de DORFTV\n\n[Entrevista completa de DorfTV a Interface Cultures «NOUS»](https://dorftv.at/video/45153)"),
    "koi.b2025": ("Ars Electronica 2025 booklet archive", "Archive du livret Ars Electronica 2025",
                  "Archivo del folleto de Ars Electronica 2025", "Arxiu del fullet d'Ars Electronica 2025"),
    "koi.b2024": ("Ars Electronica 2024 booklet archive (graphic designer Sara Miravete)",
                  "Archive du livret Ars Electronica 2024 (design graphique : Sara Miravete)",
                  "Archivo del folleto de Ars Electronica 2024 (diseño gráfico: Sara Miravete)",
                  "Arxiu del fullet d'Ars Electronica 2024 (disseny gràfic: Sara Miravete)"),
    # ------------------------------------------------------------ tu_heal
    "tu_heal.title": same("Tu_Heal"),
    "tu_heal.meta": ("~date~\n2nd bachelor year (2021)\n\n~individual work~", "~date~\n2e année de licence (2021)\n\n~travail individuel~",
                     "~fecha~\n2.º de grado (2021)\n\n~trabajo individual~", "~data~\n2n de grau (2021)\n\n~treball individual~"),
    "tu_heal.a": (
        "Tu_Heal is a project that wants you to take more care of your own health through a playful hopscotch. A speaker will ask you some questions about your mental and physical health and, depending on your answers, will inform you what edible plant is more suitable for your needs.",
        "Tu_Heal est un projet qui vous invite à prendre davantage soin de votre santé grâce à une marelle ludique. Un haut-parleur vous pose des questions sur votre santé mentale et physique puis, selon vos réponses, vous indique la plante comestible la mieux adaptée à vos besoins.",
        "Tu_Heal es un proyecto que te invita a cuidar más de tu salud a través de una rayuela lúdica. Un altavoz te hace preguntas sobre tu salud mental y física y, según tus respuestas, te indica qué planta comestible se adapta mejor a tus necesidades.",
        "Tu_Heal és un projecte que et convida a tenir més cura de la teva salut a través d'una xarranca lúdica. Un altaveu et fa preguntes sobre la teva salut mental i física i, segons les teves respostes, t'indica quina planta comestible s'adapta millor a les teves necessitats."),
    "tu_heal.b": (
        "The project is composed of a black neoprene material that is constructed in the same way as a hopscotch, only with Yes or No squares to press with your feet, which is more convenient in the current Covid-19 situation. When stepping on the rectangle shaped \"Start\", the program will automatically run. As said earlier, a series of questions will be asked. In the end, a receipt printer will inform you about what plant is more convenient to you. All of this will be running through Arduino.",
        "Le projet se compose d'un tapis en néoprène noir construit comme une marelle, mais avec des cases Oui ou Non sur lesquelles on appuie avec les pieds, ce qui est plus pratique dans le contexte actuel du Covid-19. Quand on marche sur le rectangle « Start », le programme se lance automatiquement et la série de questions commence. À la fin, une imprimante à tickets vous indique la plante qui vous convient le mieux. Le tout fonctionne avec Arduino.",
        "El proyecto se compone de una alfombra de neopreno negro construida como una rayuela, pero con casillas de Sí o No que se pulsan con los pies, algo más práctico en la situación actual de la covid-19. Al pisar el rectángulo «Start», el programa se inicia automáticamente y comienza la serie de preguntas. Al final, una impresora de tiques te indica qué planta te conviene más. Todo funciona con Arduino.",
        "El projecte es compon d'una catifa de neoprè negre construïda com una xarranca, però amb caselles de Sí o No que es premen amb els peus, cosa més pràctica en la situació actual de la covid-19. En trepitjar el rectangle «Start», el programa s'inicia automàticament i comença la sèrie de preguntes. Al final, una impressora de tiquets t'indica quina planta et convé més. Tot funciona amb Arduino."),
    "tu_heal.c": (
        "The first instruction that was given to us was that it had to be an outdoors, urban playful interaction. It also had to be during this specific Covid pandemic; therefore, people weren't inclined to touch things. Finally, it had to have an artistic/scientific something to learn from it.",
        "La première consigne était de créer une interaction ludique, urbaine et en plein air. Elle devait aussi s'inscrire dans le contexte de la pandémie de Covid, où l'on évitait de toucher les objets. Enfin, elle devait transmettre un apprentissage artistique ou scientifique.",
        "La primera consigna era crear una interacción lúdica, urbana y al aire libre. También tenía que situarse en plena pandemia de covid, cuando la gente evitaba tocar las cosas. Por último, debía aportar un aprendizaje artístico o científico.",
        "La primera consigna era crear una interacció lúdica, urbana i a l'aire lliure. També s'havia de situar en plena pandèmia de covid, quan la gent evitava tocar les coses. Finalment, havia d'aportar un aprenentatge artístic o científic."),
    "tu_heal.d": (
        "With this in mind, I wanted to do something bigger, more spatial and alone, to learn new ways of interactive experiences and learn more code. As is recurrent in my projects, I am inclined to making the user feel better emotionally or physically. After much research, the idea that I wanted to focus on was giving people an edible plant depending on their needs.",
        "Dans cette optique, j'ai voulu créer en solo quelque chose de plus grand et de plus spatial, pour explorer de nouvelles formes d'expériences interactives et progresser en code. Comme souvent dans mes projets, je cherche à ce que l'utilisateur se sente mieux, émotionnellement ou physiquement. Après de nombreuses recherches, j'ai retenu l'idée de proposer à chacun une plante comestible selon ses besoins.",
        "Con esto en mente, quise hacer por mi cuenta algo más grande y más espacial, para descubrir nuevas formas de experiencia interactiva y aprender más código. Como es habitual en mis proyectos, busco que el usuario se sienta mejor, emocional o físicamente. Tras mucha investigación, decidí centrarme en la idea de dar a cada persona una planta comestible según sus necesidades.",
        "Amb això en ment, vaig voler fer pel meu compte una cosa més gran i més espacial, per descobrir noves formes d'experiència interactiva i aprendre més codi. Com és habitual en els meus projectes, busco que l'usuari se senti millor, emocionalment o físicament. Després de molta recerca, vaig decidir centrar-me en la idea de donar a cada persona una planta comestible segons les seves necessitats."),
    # ------------------------------------------------------------ woodlight
    "woodlight.title": same("WoodLight explorer"),
    "woodlight.meta": ("~date~\n4th bachelor year (2023)\n\n~individual work~", "~date~\n4e année de licence (2023)\n\n~travail individuel~",
                       "~fecha~\n4.º de grado (2023)\n\n~trabajo individual~", "~data~\n4t de grau (2023)\n\n~treball individual~"),
    "woodlight.a": (
        "This project is meant to help create a physical and communicative experience in which specifically members of the generation Z are able to meet and speak on a deeper level through a comfortable setting and card game.\n\nIt is made with the focus of creating meaningful platonic connections, since research from Harvard shows that having a close friend is as crucial for our well-being and overall happiness as a partner or partners, and isn't put as much in the front as it should due to amatonormativity.",
        "Ce projet vise à créer une expérience physique et communicative qui permette aux membres de la génération Z de se rencontrer et d'échanger plus en profondeur, grâce à un cadre confortable et à un jeu de cartes.\n\nIl met l'accent sur la création de liens platoniques forts : des recherches de Harvard montrent qu'avoir un ami proche est aussi essentiel à notre bien-être et à notre bonheur qu'avoir un ou plusieurs partenaires, ce que l'amatonormativité relègue trop souvent au second plan.",
        "Este proyecto quiere crear una experiencia física y comunicativa en la que, en particular, los miembros de la generación Z puedan conocerse y hablar con mayor profundidad gracias a un entorno cómodo y un juego de cartas.\n\nSe centra en crear vínculos platónicos significativos, ya que investigaciones de Harvard muestran que tener una amistad íntima es tan crucial para nuestro bienestar y nuestra felicidad como tener una o varias parejas, algo que la amatonormatividad deja en segundo plano.",
        "Aquest projecte vol crear una experiència física i comunicativa en què, en particular, els membres de la generació Z puguin conèixer-se i parlar amb més profunditat gràcies a un entorn còmode i un joc de cartes.\n\nSe centra a crear vincles platònics significatius, ja que investigacions de Harvard mostren que tenir una amistat íntima és tan crucial per al nostre benestar i la nostra felicitat com tenir una o diverses parelles, cosa que l'amatonormativitat deixa en segon pla."),
    "woodlight.b": (
        "The research's topic was about loneliness and it came about because of my own experience for most of my life with isolation and loneliness. After some research, I realized that my generation is actually the most affected group after the elderly.\n\nBut why?",
        "Ma recherche portait sur la solitude, un sujet né de ma propre expérience de l'isolement pendant une grande partie de ma vie. En me documentant, j'ai réalisé que ma génération est en fait la plus touchée après les personnes âgées.\n\nMais pourquoi ?",
        "La investigación trataba sobre la soledad y surgió de mi propia experiencia de aislamiento durante gran parte de mi vida. Al documentarme, me di cuenta de que mi generación es, de hecho, la más afectada después de las personas mayores.\n\nPero ¿por qué?",
        "La recerca tractava sobre la solitud i va sorgir de la meva pròpia experiència d'aïllament durant gran part de la meva vida. En documentar-me, em vaig adonar que la meva generació és, de fet, la més afectada després de la gent gran.\n\nPerò per què?"),
    "woodlight.c": (
        "The mobile generation's need for an online and physical presence makes for less time for physical, interpersonal communications, which are richer and more stable. This, amongst other reasons, explains the increasing amount of depression and anxiety amongst young people.",
        "Le besoin d'être présent à la fois en ligne et physiquement laisse à la génération mobile moins de temps pour les échanges interpersonnels en face à face, plus riches et plus stables. C'est l'une des raisons qui expliquent la hausse de la dépression et de l'anxiété chez les jeunes.",
        "La necesidad de la generación móvil de estar presente tanto en línea como físicamente deja menos tiempo para la comunicación interpersonal cara a cara, más rica y estable. Esto explica, entre otras razones, el aumento de la depresión y la ansiedad entre los jóvenes.",
        "La necessitat de la generació mòbil de ser present tant en línia com físicament deixa menys temps per a la comunicació interpersonal cara a cara, més rica i estable. Això explica, entre altres raons, l'augment de la depressió i l'ansietat entre els joves."),
    "woodlight.d": (
        "The pandemic only further increased the matter, since it happened in a crucial moment where you are trying to define your own identity, which makes for a rising insecurity in themselves.",
        "La pandémie n'a fait qu'aggraver les choses, car elle est survenue à un moment crucial où l'on cherche à définir sa propre identité, ce qui accroît le manque de confiance en soi.",
        "La pandemia no hizo más que agravar el problema, ya que llegó en un momento crucial en el que se intenta definir la propia identidad, lo que aumenta la inseguridad en uno mismo.",
        "La pandèmia no va fer més que agreujar el problema, ja que va arribar en un moment crucial en què s'intenta definir la pròpia identitat, cosa que augmenta la inseguretat en un mateix."),
    "woodlight.e": (
        "Another issue due to communicating almost uniquely online is that isolated or marginalized individuals won't have an incentive to socialize, so there is a need for an external push, and that is where my proposition comes into play.",
        "Autre problème d'une communication presque exclusivement en ligne : les personnes isolées ou marginalisées ne sont pas incitées à socialiser. Il faut donc une impulsion extérieure, et c'est là qu'intervient ma proposition.",
        "Otro problema de comunicarse casi exclusivamente en línea es que las personas aisladas o marginadas no tienen incentivos para socializar, por lo que hace falta un impulso externo, y ahí es donde entra en juego mi propuesta.",
        "Un altre problema de comunicar-se gairebé exclusivament en línia és que les persones aïllades o marginades no tenen incentius per socialitzar, de manera que cal un impuls extern, i aquí és on entra en joc la meva proposta."),
    # ------------------------------------------------------------ melissa
    "melissa.title": same("Mélissa"),
    "melissa.meta": ("~date~\n3rd bachelor year (2022)\n\n~collaborative work~\nwith Alina Sinchuk\nand Sonimar Mendosa",
                     "~date~\n3e année de licence (2022)\n\n~travail collectif~\navec Alina Sinchuk\net Sonimar Mendosa",
                     "~fecha~\n3.º de grado (2022)\n\n~trabajo colaborativo~\ncon Alina Sinchuk\ny Sonimar Mendosa",
                     "~data~\n3r de grau (2022)\n\n~treball col·laboratiu~\namb Alina Sinchuk\ni Sonimar Mendosa"),
    "melissa.a": (
        "Worked with Alina Sinchuk and Sonimar Mendosa at the Politecnico di Milano. Our project was chosen to collaborate with il Polo Formativo to create this table to work at home, being comfortable, practical as well as refined, and received a 30 e lode, the equivalent to an A+ / outstanding distinction.",
        "Projet mené avec Alina Sinchuk et Sonimar Mendosa au Politecnico di Milano. Il a été choisi pour une collaboration avec il Polo Formativo afin de créer cette table pour travailler chez soi, à la fois confortable, pratique et raffinée. Il a reçu la note de 30 e lode, l'équivalent d'un A+ / mention très bien avec félicitations.",
        "Proyecto realizado con Alina Sinchuk y Sonimar Mendosa en el Politecnico di Milano. Fue elegido para colaborar con il Polo Formativo y crear esta mesa para trabajar en casa, cómoda, práctica y a la vez refinada. Obtuvo un 30 e lode, el equivalente a una matrícula de honor.",
        "Projecte fet amb Alina Sinchuk i Sonimar Mendosa al Politecnico di Milano. Va ser escollit per col·laborar amb il Polo Formativo i crear aquesta taula per treballar a casa, còmoda, pràctica i alhora refinada. Va obtenir un 30 e lode, l'equivalent a una matrícula d'honor."),
    "melissa.b": (
        "Its patterns were carefully selected by us. There are no sharp edges and four drawers, two to the front and two to the sides, the latter having specific holes to allow cables for laptops and others to go through them and get out underneath the table for a more practical use.",
        "Nous avons choisi ses motifs avec soin. La table n'a aucun angle vif et compte quatre tiroirs, deux à l'avant et deux sur les côtés. Ces derniers sont percés pour laisser passer les câbles d'ordinateur et autres, qui ressortent sous la table pour un usage plus pratique.",
        "Seleccionamos sus estampados con mucho cuidado. No tiene cantos afilados y cuenta con cuatro cajones, dos delante y dos a los lados; estos últimos tienen orificios específicos para que los cables del portátil y otros pasen y salgan por debajo de la mesa, para un uso más práctico.",
        "Vam seleccionar els seus estampats amb molta cura. No té cantells esmolats i té quatre calaixos, dos al davant i dos als costats; aquests últims tenen forats específics perquè els cables del portàtil i altres hi passin i surtin per sota de la taula, per a un ús més pràctic."),
    "melissa.3d": ("3D Model", "Modèle 3D", "Modelo 3D", "Model 3D"),
    "melissa.mat": ("Materials:\nMultistrato betulla\nFrassino termotrattato\nTranciato\n\nDimensions:\n1300x600x780 mm",
                    "Matériaux :\nMultistrato betulla\nFrassino termotrattato\nTranciato\n\nDimensions :\n1300x600x780 mm",
                    "Materiales:\nMultistrato betulla\nFrassino termotrattato\nTranciato\n\nDimensiones:\n1300x600x780 mm",
                    "Materials:\nMultistrato betulla\nFrassino termotrattato\nTranciato\n\nDimensions:\n1300x600x780 mm"),
    # ------------------------------------------------------------ permission to act
    "permissiontoact.title": same("Permission To Act"),
    "permissiontoact.meta": (
        "~date~\n4th bachelor year (2022)\n\n~collaborative work~\nwith Victoria Stupai,\nSara Miravete,\nAlba Cabiscol\nand Emma Sadova",
        "~date~\n4e année de licence (2022)\n\n~travail collectif~\navec Victoria Stupai,\nSara Miravete,\nAlba Cabiscol\net Emma Sadova",
        "~fecha~\n4.º de grado (2022)\n\n~trabajo colaborativo~\ncon Victoria Stupai,\nSara Miravete,\nAlba Cabiscol\ny Emma Sadova",
        "~data~\n4t de grau (2022)\n\n~treball col·laboratiu~\namb Victoria Stupai,\nSara Miravete,\nAlba Cabiscol\ni Emma Sadova"),
    "permissiontoact.a": (
        "Permission to Act is a role-playing board game that focuses on explaining the reality of the illegal immigration system in the Mediterranean, and how we as European citizens are complicit.",
        "Permission to Act est un jeu de rôle sur plateau qui explique la réalité du système d'immigration illégale en Méditerranée, et la complicité qui est la nôtre en tant que citoyens européens.",
        "Permission to Act es un juego de rol de mesa que explica la realidad del sistema de inmigración ilegal en el Mediterráneo y cómo la ciudadanía europea somos cómplices.",
        "Permission to Act és un joc de rol de taula que explica la realitat del sistema d'immigració il·legal al Mediterrani i com la ciutadania europea en som còmplices."),
    "permissiontoact.b": (
        "Permission to Act is an attempt at trying to nurture a different kind of empathy, one that may be uncomfortable at first, but also that challenges your place in society. You and I are privileged, but let's use that as a tool to hack the system from the inside out; let's help other people reach the lives we all deserve to have.",
        "Permission to Act tente de cultiver une autre forme d'empathie, peut-être inconfortable au début, mais qui remet en question notre place dans la société. Vous et moi avons des privilèges : servons-nous-en comme d'un outil pour pirater le système de l'intérieur, et aidons d'autres personnes à accéder à la vie que nous méritons tous.",
        "Permission to Act intenta cultivar otro tipo de empatía, quizá incómoda al principio, pero que cuestiona tu lugar en la sociedad. Tú y yo tenemos privilegios: usémoslos como herramienta para hackear el sistema desde dentro y ayudemos a otras personas a alcanzar la vida que todos merecemos.",
        "Permission to Act intenta cultivar un altre tipus d'empatia, potser incòmoda al principi, però que qüestiona el teu lloc en la societat. Tu i jo tenim privilegis: fem-los servir com a eina per hackejar el sistema des de dins i ajudem altres persones a assolir la vida que tots mereixem."),
    "permissiontoact.c": (
        "To do this, we must first teach and help each other **understand this system.**",
        "Pour cela, nous devons d'abord nous instruire et nous aider mutuellement à **comprendre ce système.**",
        "Para ello, primero debemos enseñarnos y ayudarnos mutuamente a **entender este sistema.**",
        "Per fer-ho, primer ens hem d'ensenyar i ajudar mútuament a **entendre aquest sistema.**"),
    "permissiontoact.d": (
        "Permission to Act is a role-playing board game based on the illegal migration system in the Mediterranean.\nEach passport is a different actor in this reality: you may be a refugee, a politician who must cooperate with the trafficker, a lifeguard as well as a citizen who can choose their own side.",
        "Permission to Act est un jeu de rôle sur plateau fondé sur le système de migration illégale en Méditerranée.\nChaque passeport correspond à un acteur différent de cette réalité : vous pouvez être un réfugié, un politicien qui doit coopérer avec le trafiquant, un sauveteur en mer ou encore un citoyen libre de choisir son camp.",
        "Permission to Act es un juego de rol de mesa basado en el sistema de migración ilegal en el Mediterráneo.\nCada pasaporte es un actor distinto de esta realidad: puedes ser un refugiado, un político que debe cooperar con el traficante, un socorrista o un ciudadano que puede elegir su propio bando.",
        "Permission to Act és un joc de rol de taula basat en el sistema de migració il·legal al Mediterrani.\nCada passaport és un actor diferent d'aquesta realitat: pots ser un refugiat, un polític que ha de cooperar amb el traficant, un socorrista o un ciutadà que pot triar el seu propi bàndol."),
    "permissiontoact.e": (
        "There is also a website where all the players can vote anonymously, as well as buy the game or download it for free.",
        "Il existe aussi un site web où tous les joueurs peuvent voter anonymement, acheter le jeu ou le télécharger gratuitement.",
        "También hay un sitio web donde todos los jugadores pueden votar de forma anónima, comprar el juego o descargarlo gratis.",
        "També hi ha un lloc web on tots els jugadors poden votar de manera anònima, comprar el joc o descarregar-lo gratis."),
    "permissiontoact.f": (
        "**Game mechanics:**\nThe game is set up to be played by a maximum of 10 people (9 characters + 1 narrator). Each player is secretly assigned a role - Refugee, Politician, Citizen, etc.\n\nYour passport will identify your character, the last page will contain a brief description of them and, at the bottom, you'll find your final objective in the game. The game alternates between night and day phases; there are three refugees who will have to reach day 7 in the game in order to gain their entrance permit to Europe. Depending on your character, **you will either have to help them or eliminate them.**",
        "**Règles du jeu :**\nLe jeu se joue à 10 personnes maximum (9 personnages + 1 narrateur). Chaque joueur reçoit secrètement un rôle : Réfugié, Politicien, Citoyen, etc.\n\nVotre passeport identifie votre personnage ; la dernière page en donne une brève description et, tout en bas, votre objectif final. Le jeu alterne phases de nuit et de jour ; trois réfugiés doivent atteindre le 7e jour pour obtenir leur permis d'entrée en Europe. Selon votre personnage, **vous devrez les aider ou les éliminer.**",
        "**Mecánica del juego:**\nEl juego está pensado para un máximo de 10 personas (9 personajes + 1 narrador). A cada jugador se le asigna en secreto un rol: Refugiado, Político, Ciudadano, etc.\n\nTu pasaporte identifica a tu personaje; la última página contiene una breve descripción y, al final, tu objetivo en el juego. El juego alterna fases de noche y de día; hay tres refugiados que deben llegar al día 7 para obtener su permiso de entrada en Europa. Según tu personaje, **tendrás que ayudarlos o eliminarlos.**",
        "**Mecànica del joc:**\nEl joc està pensat per a un màxim de 10 persones (9 personatges + 1 narrador). A cada jugador se li assigna en secret un rol: Refugiat, Polític, Ciutadà, etc.\n\nEl teu passaport identifica el teu personatge; l'última pàgina en conté una breu descripció i, al final, el teu objectiu en el joc. El joc alterna fases de nit i de dia; hi ha tres refugiats que han d'arribar al dia 7 per obtenir el permís d'entrada a Europa. Segons el teu personatge, **els hauràs d'ajudar o eliminar.**"),
    # ------------------------------------------------------------ abracadabra
    "abracadabra.title": same("Abra\n<i class=\"indent\"></i>cadabra"),
    "abracadabra.meta": tuple(
        "~%s~\n%s (2023)\n\n~%s~\n%s Veronika Gryshchuck,\nSara Miravete,\nSilvia Masclans,\nJaume Alonso Cuevillas,\nAlba Cabiscol,\n%s Alejandro Spiro" % x for x in [
            ("date", "4th bachelor year", "collaborative work", "with", "and"),
            ("date", "4e année de licence", "travail collectif", "avec", "et"),
            ("fecha", "4.º de grado", "trabajo colaborativo", "con", "y"),
            ("data", "4t de grau", "treball col·laboratiu", "amb", "i")]),
    "abracadabra.a": (
        "Abracadabra is a project that aims to create a community of queer artists and individuals in Barcelona using a magazine as a platform to showcase artists' works and relate topics revolving around the LGBTQIA+ community and society.",
        "Abracadabra est un projet qui vise à créer une communauté d'artistes et de personnes queer à Barcelone, avec un magazine comme plateforme pour présenter des œuvres et aborder des sujets liés à la communauté LGBTQIA+ et à la société.",
        "Abracadabra es un proyecto que quiere crear una comunidad de artistas y personas queer en Barcelona, con una revista como plataforma para mostrar obras y tratar temas relacionados con la comunidad LGBTQIA+ y la sociedad.",
        "Abracadabra és un projecte que vol crear una comunitat d'artistes i persones queer a Barcelona, amb una revista com a plataforma per mostrar obres i tractar temes relacionats amb la comunitat LGBTQIA+ i la societat."),
    "abracadabra.b": (
        "Each magazine will focus on a specific concept going from A to Z, in this case the Agender experience.\nThere are three sections, firstly to ease your way on the topic, then a second one where we gather a variety of heavier topics, related with science, sociology, history and/or other.",
        "Chaque numéro se concentre sur un concept précis, de A à Z : ici, l'expérience agenre.\nIl y a trois sections : une première pour entrer en douceur dans le sujet, puis une deuxième qui réunit des thèmes plus denses, liés à la science, à la sociologie, à l'histoire ou à d'autres domaines.",
        "Cada número se centra en un concepto concreto, de la A a la Z: en este caso, la experiencia agénero.\nHay tres secciones: una primera para entrar poco a poco en el tema y una segunda que reúne temas más densos, relacionados con la ciencia, la sociología, la historia u otros ámbitos.",
        "Cada número se centra en un concepte concret, de la A a la Z: en aquest cas, l'experiència agènere.\nHi ha tres seccions: una primera per entrar de mica en mica en el tema i una segona que reuneix temes més densos, relacionats amb la ciència, la sociologia, la història o altres àmbits."),
    "abracadabra.c": (
        "The third/middle section is a compilation of works from various queer artists/musicians/individuals who will have to put something that fits with the letter A or the letter of the specific magazine at hand.",
        "La troisième section, au centre, est une compilation d'œuvres de divers artistes, musiciens et personnes queer, qui proposent quelque chose en lien avec la lettre A ou avec la lettre du numéro en question.",
        "La tercera sección, en el centro, es una recopilación de obras de varios artistas, músicos y personas queer, que aportan algo relacionado con la letra A o con la letra del número en cuestión.",
        "La tercera secció, al centre, és un recull d'obres de diversos artistes, músics i persones queer, que aporten alguna cosa relacionada amb la lletra A o amb la lletra del número en qüestió."),
    "abracadabra.d": (
        "There would be events in which the magazine can be bought as well as where these artists can perform or showcase their ideas and work.",
        "Des événements permettraient d'acheter le magazine et offriraient à ces artistes un lieu pour se produire ou présenter leurs idées et leur travail.",
        "Habría eventos en los que se podría comprar la revista y donde estos artistas podrían actuar o mostrar sus ideas y su trabajo.",
        "Hi hauria esdeveniments on es podria comprar la revista i on aquests artistes podrien actuar o mostrar les seves idees i la seva feina."),
    "abracadabra.e": (
        "The magazine will be supported by the app, which will help to create not only a digital community but also a physical one in which individuals can find support and resources as well as be informed about future queer-related events.",
        "Le magazine s'appuie sur une application, qui aide à créer une communauté non seulement numérique mais aussi physique, où chacun peut trouver du soutien et des ressources et s'informer des prochains événements queer.",
        "La revista cuenta con el apoyo de la aplicación, que ayudará a crear una comunidad no solo digital sino también física, en la que encontrar apoyo y recursos e informarse de los próximos eventos queer.",
        "La revista compta amb el suport de l'aplicació, que ajudarà a crear una comunitat no només digital sinó també física, on trobar suport i recursos i informar-se dels propers esdeveniments queer."),
    "abracadabra.f": ("Here is the promotional video!", "Voici la vidéo promotionnelle !", "¡Aquí está el vídeo promocional!", "Aquí hi ha el vídeo promocional!"),
    # ------------------------------------------------------------ whisphair
    "whisphair.title": same("Whisphair"),
    "whisphair.meta": ("~date~\n1st master year (2024)\n\n~collaborative work~\nwith Camilla Scholz, Lilly Stelzer and Lucia Claus",
                       "~date~\n1re année de master (2024)\n\n~travail collectif~\navec Camilla Scholz, Lilly Stelzer et Lucia Claus",
                       "~fecha~\n1.º de máster (2024)\n\n~trabajo colaborativo~\ncon Camilla Scholz, Lilly Stelzer y Lucia Claus",
                       "~data~\n1r de màster (2024)\n\n~treball col·laboratiu~\namb Camilla Scholz, Lilly Stelzer i Lucia Claus"),
    "whisphair.a": (
        "This project aims to increase the ability to soothe oneself by offering different tactile experiences coupled with an audible output that adapts to your interaction.\nIt allows you to better your self-soothing behaviour in the form of an accessory that can be worn in your everyday life.",
        "Ce projet vise à renforcer la capacité à s'apaiser soi-même en proposant différentes expériences tactiles associées à un retour sonore qui s'adapte à votre interaction.\nIl vous aide à mieux vous apaiser grâce à un accessoire qui se porte au quotidien.",
        "Este proyecto busca aumentar la capacidad de calmarse a uno mismo ofreciendo distintas experiencias táctiles acompañadas de una respuesta sonora que se adapta a tu interacción.\nTe permite mejorar tus hábitos de autorregulación con un accesorio que se puede llevar en el día a día.",
        "Aquest projecte vol augmentar la capacitat de calmar-se un mateix oferint diverses experiències tàctils acompanyades d'una resposta sonora que s'adapta a la teva interacció.\nEt permet millorar els teus hàbits d'autoregulació amb un accessori que es pot portar en el dia a dia."),
    "whisphair.b": (
        "Playing with, stroking, or twirling hair is a common self-soothing behavior. The headband provides an elevated alternative to this type of coping while protecting your hair from being ruined by prolonged, repetitive touch. This project aims to increase the ability to soothe oneself by offering different tactile experiences coupled with an audible output that adapts to your interaction.\n\nThe headband can be designed in different ways and a variety of tactile experiences can be de- and attached to match the headband to your own personal style. It allows you to better your self-soothing behaviour in the form of an accessory that can be worn in your everyday life.",
        "Jouer avec ses cheveux, les caresser ou les enrouler est un geste d'apaisement courant. Le bandeau en offre une alternative plus élaborée, tout en évitant d'abîmer les cheveux par un contact prolongé et répétitif. Ce projet vise à renforcer la capacité à s'apaiser soi-même en proposant différentes expériences tactiles associées à un retour sonore qui s'adapte à votre interaction.\n\nLe bandeau peut être conçu de différentes manières, et divers éléments tactiles s'attachent et se détachent pour l'accorder à votre style. Il vous aide à mieux vous apaiser grâce à un accessoire qui se porte au quotidien.",
        "Jugar con el pelo, acariciarlo o enroscarlo es un gesto habitual para calmarse. La diadema ofrece una alternativa más elaborada a este recurso y protege el cabello del desgaste de un contacto prolongado y repetitivo. Este proyecto busca aumentar la capacidad de calmarse a uno mismo ofreciendo distintas experiencias táctiles acompañadas de una respuesta sonora que se adapta a tu interacción.\n\nLa diadema puede diseñarse de distintas maneras y admite diversos elementos táctiles que se ponen y se quitan para adaptarla a tu estilo personal. Te permite mejorar tus hábitos de autorregulación con un accesorio que se puede llevar en el día a día.",
        "Jugar amb els cabells, acariciar-los o cargolar-los és un gest habitual per calmar-se. La cinta ofereix una alternativa més elaborada a aquest recurs i protegeix els cabells del desgast d'un contacte prolongat i repetitiu. Aquest projecte vol augmentar la capacitat de calmar-se un mateix oferint diverses experiències tàctils acompanyades d'una resposta sonora que s'adapta a la teva interacció.\n\nLa cinta es pot dissenyar de diferents maneres i admet diversos elements tàctils que es posen i es treuen per adaptar-la al teu estil personal. Et permet millorar els teus hàbits d'autoregulació amb un accessori que es pot portar en el dia a dia."),
    "whisphair.c": (
        "Each self-soothing flower is movable. When touched, each placement outputs soothing sounds (sea waves, birds chirping, fire crackling and rain) low enough to not disturb others or overstimulate the person wearing the headband. In the future, new ones could be created as well as new sounds to have a wider range of choice, not only in a tactile and auditory way, but also aesthetically.\n\nThis project was made in a 3-day crash course on interactive textile named Fashion and Technologies at the Interface Cultures master of the Kunstuniversität of Linz.",
        "Chaque fleur apaisante est amovible. Au toucher, chaque emplacement émet des sons apaisants (vagues, chants d'oiseaux, crépitement du feu et pluie), assez bas pour ne pas déranger les autres ni surstimuler la personne qui porte le bandeau. À l'avenir, de nouvelles fleurs et de nouveaux sons pourraient élargir le choix, sur le plan tactile et auditif mais aussi esthétique.\n\nCe projet a été réalisé pendant un cours intensif de 3 jours sur le textile interactif, Fashion and Technologies, dans le cadre du master Interface Cultures de la Kunstuniversität de Linz.",
        "Cada flor relajante se puede mover. Al tocarla, cada posición emite sonidos relajantes (olas del mar, canto de pájaros, crepitar del fuego y lluvia) lo bastante bajos para no molestar a los demás ni sobreestimular a la persona que lleva la diadema. En el futuro se podrían crear nuevas flores y nuevos sonidos para ampliar las opciones, no solo táctiles y auditivas, sino también estéticas.\n\nEste proyecto se realizó en un curso intensivo de 3 días sobre textil interactivo, Fashion and Technologies, dentro del máster Interface Cultures de la Kunstuniversität de Linz.",
        "Cada flor relaxant es pot moure. En tocar-la, cada posició emet sons relaxants (onades del mar, cant d'ocells, crepitació del foc i pluja) prou baixos per no molestar els altres ni sobreestimular la persona que porta la cinta. En el futur es podrien crear noves flors i nous sons per ampliar les opcions, no només tàctils i auditives, sinó també estètiques.\n\nAquest projecte es va fer en un curs intensiu de 3 dies sobre tèxtil interactiu, Fashion and Technologies, dins del màster Interface Cultures de la Kunstuniversität de Linz."),
    # ------------------------------------------------------------ à propos
    "aboutme.title": ("Who am I?", "Qui suis-je ?", "¿Quién soy?", "Qui soc?"),
    "aboutme.meta": tuple(
        "~{0}~\n[LinkedIn](https://linkedin.com/in/flavia-somarriba)\n[Instagram](https://www.instagram.com/fla.via.luna/)\n[Email](mailto:flsomarriba@gmail.com)\n\n~{1}~\n[Ars Electronica 2025](@koi)\n[Ars Electronica 2024](@koi)\n\n~{2}~\n2023-2026 {3}\n{4}\nInterface Cultures\n\n2022 (Erasmus) {5}\nPolitecnico di Milano\n{6}\n\n2019-2023 {7}\n{8}\n{9}\n\n2017 {10}\nUniversity of the Arts\n{11}\n\n2007-2019 {12}\nLycée Français de Barcelone\n{13}".format(*x) for x in [
            ("My socials", "Exhibitions", "My studies", "Master", "Kunstuniversität of Linz", "6 months", "Design Communication, Product Wood Design & Brand Identity", "Bachelor", "University School of Design and Engineering of Barcelona", "Interactive Design", "Summer course", "Fashion/Apparel Design Course", "School", "Baccalauréat, Economics"),
            ("Mes réseaux", "Expositions", "Mes études", "Master", "Kunstuniversität de Linz", "6 mois", "Design de communication, design produit en bois et identité de marque", "Licence", "École universitaire de design et d'ingénierie de Barcelone", "Design interactif", "Cours d'été", "Cours de stylisme et création de vêtements", "Scolarité", "Baccalauréat, économie"),
            ("Mis redes", "Exposiciones", "Mis estudios", "Máster", "Kunstuniversität de Linz", "6 meses", "Diseño de comunicación, diseño de producto en madera e identidad de marca", "Grado", "Escuela Universitaria de Diseño e Ingeniería de Barcelona", "Diseño interactivo", "Curso de verano", "Curso de diseño de moda", "Escuela", "Baccalauréat, economía"),
            ("Les meves xarxes", "Exposicions", "Els meus estudis", "Màster", "Kunstuniversität de Linz", "6 mesos", "Disseny de comunicació, disseny de producte en fusta i identitat de marca", "Grau", "Escola Universitària de Disseny i Enginyeria de Barcelona", "Disseny interactiu", "Curs d'estiu", "Curs de disseny de moda", "Escola", "Baccalauréat, economia")]),
    "aboutme.a": (
        "I am an Interactive design and creative technology graduate with an international academic background across France, Spain, Italy and Austria. Focused on experiential design, human-centered innovation and cultural environments.",
        "J'ai un diplôme en design interactif et technologies créatives, avec un parcours universitaire international entre la France, l'Espagne, l'Italie et l'Autriche. Mon travail porte sur le design d'expérience, l'innovation centrée sur l'humain et les environnements culturels.",
        "Tengo formación universitaria en diseño interactivo y tecnología creativa, con una trayectoria académica internacional entre Francia, España, Italia y Austria. Mi trabajo se centra en el diseño de experiencias, la innovación centrada en las personas y los entornos culturales.",
        "Tinc formació universitària en disseny interactiu i tecnologia creativa, amb una trajectòria acadèmica internacional entre França, Espanya, Itàlia i Àustria. La meva feina se centra en el disseny d'experiències, la innovació centrada en les persones i els entorns culturals."),
    "aboutme.b": (
        "I create interactive pieces that respond to presence, light, sound, or touch, offering a small sense of agency during moments that are often out of one's control.",
        "Je crée des pièces interactives qui réagissent à la présence, à la lumière, au son ou au toucher, et redonnent un peu de prise dans des moments qui échappent souvent à notre contrôle.",
        "Creo piezas interactivas que responden a la presencia, la luz, el sonido o el tacto y que ofrecen una pequeña sensación de control en momentos que a menudo se nos escapan.",
        "Creo peces interactives que responen a la presència, la llum, el so o el tacte i que ofereixen una petita sensació de control en moments que sovint se'ns escapen."),
    "aboutme.c": (
        "My practice has always been interdisciplinary, shaped as much by theatre, face painting, sewing, dance, traditional art and voice work as by design methods or programming. I come from a multicultural background of performance and storytelling, and I carry that into creating interactivity.",
        "Ma pratique a toujours été interdisciplinaire, nourrie autant par le théâtre, le maquillage artistique, la couture, la danse, l'art traditionnel et le travail de la voix que par les méthodes de design ou la programmation. Je viens d'un milieu multiculturel de spectacle et de récit, que je prolonge dans la création interactive.",
        "Mi práctica siempre ha sido interdisciplinar, marcada tanto por el teatro, el maquillaje artístico, la costura, la danza, el arte tradicional y el trabajo de voz como por los métodos de diseño o la programación. Vengo de un entorno multicultural de artes escénicas y narración, y lo traslado a la creación de interactividad.",
        "La meva pràctica sempre ha estat interdisciplinària, marcada tant pel teatre, el maquillatge artístic, la costura, la dansa, l'art tradicional i el treball de veu com pels mètodes de disseny o la programació. Vinc d'un entorn multicultural d'arts escèniques i narració, i ho trasllado a la creació d'interactivitat."),
    "aboutme.d": (
        "My master thesis research titled \"Interactive Art in Hospitals: An overview for artists and healthcare professionals\" includes my project \"Ballad of a Frog\", and focuses on the implementation of interactive projects in hospitals to help create a holistic landscape to improve the emotional journey of patients and everyone in that environment.",
        "Mon mémoire de master, intitulé « Interactive Art in Hospitals: An overview for artists and healthcare professionals », inclut mon projet « Ballad of a Frog ». Il porte sur la mise en place de projets interactifs à l'hôpital, pour créer un environnement holistique qui améliore le vécu émotionnel des patients et de toutes les personnes présentes.",
        "Mi trabajo final de máster, titulado «Interactive Art in Hospitals: An overview for artists and healthcare professionals», incluye mi proyecto «Ballad of a Frog» y se centra en la implantación de proyectos interactivos en hospitales para crear un entorno holístico que mejore la vivencia emocional de los pacientes y de todas las personas presentes.",
        "El meu treball final de màster, titulat «Interactive Art in Hospitals: An overview for artists and healthcare professionals», inclou el meu projecte «Ballad of a Frog» i se centra en la implantació de projectes interactius als hospitals per crear un entorn holístic que millori la vivència emocional dels pacients i de totes les persones presents."),
    # ------------------------------------------------------------ maquillage & +
    "other.archive": ("Archive", "Archive", "Archivo", "Arxiu"),
    "costume.crochet1": ("Crochet 2 pieces\n2025", "Ensemble au crochet\n2025", "Conjunto de ganchillo\n2025", "Conjunt de ganxet\n2025"),
    "costume.crochet": ("Crochet", "Crochet", "Ganchillo", "Ganxet"),
    "atelier.earrings": ("Earrings", "Boucles d'oreilles", "Pendientes", "Arracades"),
    "other.drawings": ("Drawings & casual makeup", "Dessins & maquillage", "Dibujos y maquillaje", "Dibuixos i maquillatge"),
    "costume.pierrot": ("Pierrot 2023\nfull costume & makeup", "Pierrot 2023\ncostume complet & maquillage", "Pierrot 2023\ntraje completo y maquillaje", "Pierrot 2023\nvestit complet i maquillatge"),
    "costume.carnaval": ("Carnaval 2026\nfull costume, cape and mask", "Carnaval 2026\ncostume complet, cape et masque", "Carnaval 2026\ntraje completo, capa y máscara", "Carnaval 2026\nvestit complet, capa i màscara"),
    "costume.h26": ("Halloween 2026\nfull costume and makeup", "Halloween 2026\ncostume complet\net maquillage", "Halloween 2026\ntraje completo\ny maquillaje", "Halloween 2026\nvestit complet\ni maquillatge"),
    "costume.h24": ("Halloween 2024\nfull costume & makeup", "Halloween 2024\ncostume complet & maquillage", "Halloween 2024\ntraje completo y maquillaje", "Halloween 2024\nvestit complet i maquillatge"),
    "costume.h24b": ("top & collar pictures of the making process unfindable", "photos de la confection du haut et de la collerette introuvables", "fotos del proceso del top y el cuello, imposibles de encontrar", "fotos del procés del top i el coll, impossibles de trobar"),
    "costume.h22": ("Halloween 2022\nfull costume & makeup", "Halloween 2022\ncostume complet & maquillage", "Halloween 2022\ntraje completo y maquillaje", "Halloween 2022\nvestit complet i maquillatge"),
    "costume.hatter": ("Mad Hatter 2024\npartial costume & makeup", "Chapelier fou 2024\ncostume partiel & maquillage", "Sombrerero loco 2024\ntraje parcial y maquillaje", "Barreter boig 2024\nvestit parcial i maquillatge"),
    "other.p1": ("2026 (-1h)\nCreative makeup on friends", "2026 (-1h)\nMaquillage créatif sur des amis", "2026 (-1h)\nMaquillaje creativo a amigos", "2026 (-1h)\nMaquillatge creatiu a amics"),
    "other.p2": ("2026 (-1h)\npre-Halloween Thriller choreography", "2026 (-1h)\nChorégraphie Thriller pré-Halloween", "2026 (-1h)\nCoreografía de Thriller pre-Halloween", "2026 (-1h)\nCoreografia de Thriller pre-Halloween"),
    "other.p13": ("2024 (-1h)\nEveryday clown", "2024 (-1h)\nClown de tous les jours", "2024 (-1h)\nPayaso de cada día", "2024 (-1h)\nPallasso de cada dia"),
    "other.p3": ("2020 (-1h)\nJapanese ceramic", "2020 (-1h)\nCéramique japonaise", "2020 (-1h)\nCerámica japonesa", "2020 (-1h)\nCeràmica japonesa"),
    "other.p4": ("2019 (3-4h)\nArteries", "2019 (3-4h)\nArtères", "2019 (3-4h)\nArterias", "2019 (3-4h)\nArtèries"),
    "other.p5": ("2019 (2-3h)\nInspired by the black paintings of Goya", "2019 (2-3h)\nInspiré des peintures noires de Goya", "2019 (2-3h)\nInspirado en las pinturas negras de Goya", "2019 (2-3h)\nInspirat en les pintures negres de Goya"),
    "other.p6": same("2018 (2-3h)\nHalloween"),
    "other.p7": same("2019 (1-2h)\nHalloween\nPennywise"),
    "other.p8": same("2018 (2-3h)\nCarnaval"),
    "other.p9": same("2018 (2-3h)\nHalloween"),
    "other.p10": ("2017 (2-3h)\nClown Mari", "2017 (2-3h)\nClown Mari", "2017 (2-3h)\nPayaso Mari", "2017 (2-3h)\nPallasso Mari"),
    "other.p11": ("2016 (4-5h)\nTiger", "2016 (4-5h)\nTigre", "2016 (4-5h)\nTigre", "2016 (4-5h)\nTigre"),
    "other.p12": ("2015 (1h)\nFirst makeup", "2015 (1h)\nPremier maquillage", "2015 (1h)\nPrimer maquillaje", "2015 (1h)\nPrimer maquillatge"),
    "other.more": ("More to add soon", "D'autres à venir bientôt", "Pronto habrá más", "Aviat n'hi haurà més"),
}
