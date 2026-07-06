# THE SCRIPT

image splashbg = Color("#FBF0D9")

image ctc_atl:
    "gui/ctc.png",
    subpixel True
    yalign 0.93 xalign 0.5
    parallel:
        block:
            linear 2.0 alpha 1.0
            linear 1.0 alpha 0.3
            repeat
    parallel:
        block:
            linear 0.5 rotate 50
            linear 0.5 rotate -50
            repeat

# Персонажи
define e = Character("Эйлин", color="#404040", ctc="ctc_atl", ctc_position="fixed")
define h = Character("[player_name]", color="#0000A0")
define a = Character("Анима", color="#FF1493")
define s = Character("Скаут", color="#FF1493")
define v = Character("Вивиан", color="#FF1493")
define t = Character("Учитель", color="#0000A0")
define g = Character("Девушка", color="#FF1493")
define g2 = Character("Девушка 2", color="#FF1493")
define qg = Character("Тихая девушка", color="#FF1493")
define c = Character("Одноклассник", color="#9400D3")
define av = Character("Анима и Вивиан", color="#FF1493")
define gu = Character("Парень", color="#0000A0")
define a_d = Character("Отец Анимы", color="#0000A0")
define a_m = Character("Мать Анимы", color="#FF1493")
define s_d = Character("Отец Скаут", color="#0000A0")
define s_m = Character("Мать Скаут", color="#FF1493")
define v_b = Character("Брат Вивиан", color="#0000A0")
define h_d = Character("Отец", color="#0000A0")
define h_m = Character("Мать", color="#FF1493")
define r_s1 = Character("Случайный студент 1", color="#0000A0")
define r_s2 = Character("Случайный студент 2", color="#0000A0")
define ma = Character("Мужчина", color="#0000A0")
define wo = Character("Женщина", color="#FF1493")
define k = Character("Ребёнок", color="#0000A0")

define narrator = Character(None, ctc="ctc_atl", ctc_position="fixed")

#Backgrounds
#Ayaemo
image bg outsideschool = "images/bg/Ayaemo/outsideschool.png"
image bg outsideschoolrain = "images/bg/Ayaemo/outsideschoolrain.png"
image bg schoolsiderain = "images/bg/Ayaemo/schoolsiderain.png"
image bg schoolside = "images/bg/Ayaemo/schoolside.png"
image bg schoolsidenight = "images/bg/Ayaemo/schoolsidenight.png"
image bg schoolsidebench = "images/bg/Ayaemo/schoolsidebench.png"
image bg schoolsidebenchnight = "images/bg/Ayaemo/schoolsidebenchnight.png"
image bg schoolroofnight = "images/bg/Ayaemo/schoolroofnight.png"
image bg schoolroof = "images/bg/Ayaemo/schoolroof.png"
image bg waytoschoolrain = "images/bg/Ayaemo/waytoschoolrain.png"
image bg hallway = "images/bg/Ayaemo/hallway.png"
image bg classroom = "images/bg/Ayaemo/classroom.png"
image bg cafe = "images/bg/Ayaemo/cafe.png"
image bg vivroom = "images/bg/Ayaemo/vivroom.png"

#Pixabay
image bg auditorium = "images/bg/Pixabay/auditorium.png"
image bg cafeteria = "images/bg/Pixabay/cafeteria.png"
image bg lounge = "images/bg/Pixabay/lounge.png"
image bg dormroom = "images/bg/Pixabay/dormroom.png"
image bg dormroomnight = "images/bg/Pixabay/dormroomnight.png"
image bg basement = "images/bg/Pixabay/basement.png"
image bg basement2 = "images/bg/Pixabay/basement2.png"
image bg funeral = "images/bg/Pixabay/funeral.png"

#Three Stars
image bg neighborhood = "images/bg/Three Stars/neighborhood.png"
image bg mall = "images/bg/Three Stars/mall.png"
image bg arcade = "images/bg/Three Stars/arcade.png"
image bg stairsdown = "images/bg/Three Stars/stairsdown.png"

#Classic Root
image bg park = "images/bg/Classic Root/park.png"
image bg outsidedorm = "images/bg/Classic Root/dormhallway.png"
image bg bighouse = "images/bg/Classic Root/bighouse.png"
image bg bighousestairs = "images/bg/Classic Root/bighousestairs.png"
image bg bighouseupstairs = "images/bg/Classic Root/bighouseupstairs.png"

#CG
image censoredviolence = "images/cg/vivdeath.jpg"
image censoredplate = "images/cg/censoredplate.jpg"

#Sprites
image anima angry = "images/sprites/Anima/saki_angry.png"
image anima curious = "images/sprites/Anima/saki_curious.png"
image anima happy = "images/sprites/Anima/saki_happy.png"
image anima normal = "images/sprites/Anima/saki_normal.png"
image anima surprised = "images/sprites/Anima/saki_surprised.png"
image anima worried = "images/sprites/Anima/saki_worried.png"

image scout smile = "images/sprites/Scout/miu_catsmile.png"
image scout normal = "images/sprites/Scout/miu_neutral.png"
image scout pout = "images/sprites/Scout/miu_pout.png"
image scout sad = "images/sprites/Scout/miu_sad.png"
image scout surprised = "images/sprites/Scout/miu_surprised.png"

image vivian annoyed = "images/sprites/Vivian/reina_annoyed.png"
image vivian dirty = "images/sprites/Vivian/reina_dirty.png"
image vivian laugh = "images/sprites/Vivian/reina_laugh.png"
image vivian normal = "images/sprites/Vivian/reina_normal.png"
image vivian sad = "images/sprites/Vivian/reina_sad.png"
image vivian smile = "images/sprites/Vivian/reina_smile.png"

# Music
define audio.conspiracy = "audio/bgm/Boy Sounds/The Dark.mp3"
define audio.raincleared = "audio/bgm/Boy Sounds/boy23.mp3"
define audio.rainingtheme = "audio/bgm/Boy Sounds/Butterfly.mp3"

define audio.nofriendcredits = "audio/bgm/Maou Damashii/A Relaxing Moment.mp3"
define audio.romancecredits = "audio/bgm/Maou Damashii/Always There.mp3"
define audio.badendcredits = "audio/bgm/Maou Damashii/Beyond The Road Of Time.mp3"
define audio.friendshipcredits = "audio/bgm/Maou Damashii/Messenger Of The Horizon.mp3"
define audio.title = "audio/bgm/Maou Damashii/Merry-Go-Round.mp3"
define audio.problems_solved = "audio/bgm/Maou Damashii/Healing 10.mp3"
define audio.richpresence = "audio/bgm/Maou Damashii/Orchestra 07.mp3"
define audio.past = "audio/bgm/Maou Damashii/Piano 04.mp3"
define audio.fancyvivian = "audio/bgm/Maou Damashii/Piano 09.mp3"
define audio.movingon = "audio/bgm/Maou Damashii/Piano 19.mp3"
define audio.weak = "audio/bgm/Maou Damashii/Star Tears.mp3"

define audio.afterschool = "audio/bgm/OtoLogic/Still In Love.mp3"
define audio.scout_theme = "audio/bgm/OtoLogic/Mysterious Aura.mp3"
define audio.gaming = "audio/bgm/OtoLogic/Candy Crush.mp3"
define audio.want_to_be_together = "audio/bgm/OtoLogic/I Want To Know You.mp3"
define audio.teacher = "audio/bgm/OtoLogic/Entertainment Committee.mp3"
define audio.problem = "audio/bgm/OtoLogic/Puzzle.mp3"
define audio.despair = "audio/bgm/OtoLogic/Flower Blooming In Sadness.mp3"
define audio.dangerwithscout = "audio/bgm/OtoLogic/Formidable Enemy.mp3"
define audio.suspicious_scout = "audio/bgm/OtoLogic/Killing Time.mp3"
define audio.outatnight = "audio/bgm/OtoLogic/Crowded At Night.mp3"
define audio.bartheme = "audio/bgm/OtoLogic/Special To Me.mp3"
define audio.calm = "audio/bgm/OtoLogic/Calm Time.mp3"
define audio.daytheme = "audio/bgm/OtoLogic/Daytime Activity.mp3"

define audio.viviantheme = "audio/bgm/Soundscape/Office Work.mp3"
define audio.weekend = "audio/bgm/Soundscape/Light Melody.mp3"
define audio.startingschool = "audio/bgm/Soundscape/Morning Dew.mp3"
define audio.creepy = "audio/bgm/Soundscape/Disappearance.mp3"
define audio.planning = "audio/bgm/Soundscape/Secret Meeting.mp3"
define audio.cloudy = "audio/bgm/Soundscape/Gray Sky.mp3"
define audio.doingstuff = "audio/bgm/Soundscape/Beautiful Sweets.mp3"
define audio.newexperience = "audio/bgm/Soundscape/New Life.mp3"
define audio.dormtheme = "audio/bgm/Soundscape/HOME.mp3"
define audio.goingout = "audio/bgm/Soundscape/Hot Cake Lunch In The Blue Sky.mp3"
define audio.animatheme = "audio/bgm/Soundscape/MY STYLE.mp3"
define audio.schoolevent = "audio/bgm/Soundscape/School Life.mp3"
define audio.shopping = "audio/bgm/Soundscape/Shopping Mall.mp3"
define audio.restaurant = "audio/bgm/Soundscape/Gourmet Spot.mp3"
define audio.badfeeling = "audio/bgm/Soundscape/Suspicion.mp3"
define audio.happytohavethings = "audio/bgm/Soundscape/Treasure.mp3"
define audio.whatusedtobehad = "audio/bgm/Soundscape/Lost.mp3"

#Sound Effects
#Sound Bible
define audio.board = "audio/sfx/Sound Bible/board-creak.mp3"
define audio.cryingmale = "audio/sfx/Sound Bible/sadmale.mp3"
define audio.cryingfemale = "audio/sfx/Sound Bible/womancrying.mp3"
define audio.sigh = "audio/sfx/Sound Bible/sigh.mp3"
define audio.splash = "audio/sfx/Sound Bible/slimesplash.mp3"
define audio.unpacking = "audio/sfx/Sound Bible/trashbag.mp3"

#Taira Komori
define audio.bookclose = "audio/sfx/Taira Komori/bookclose2.mp3"
define audio.building_stairs = "audio/sfx/Taira Komori/building_stairs.mp3"
define audio.cafeconvos = "audio/sfx/Taira Komori/cafe_girls.mp3"
define audio.car_rain = "audio/sfx/Taira Komori/car_and_rain.mp3"
define audio.sniffle = "audio/sfx/Taira Komori/catching_a_cold.mp3"
define audio.glass = "audio/sfx/Taira Komori/cleaning_glass_parts2.mp3"
define audio.glass2 = "audio/sfx/Taira Komori/clinking2.mp3"
define audio.enteringdoor = "audio/sfx/Taira Komori/entering_a_house1.mp3"
define audio.fallstreets = "audio/sfx/Taira Komori/fall_streets1.mp3"
define audio.gamecenter = "audio/sfx/Taira Komori/game_center.mp3"
define audio.heartbeat = "audio/sfx/Taira Komori/heartbeat1.mp3"
define audio.thudlight = "audio/sfx/Taira Komori/hitting_a_floor1.mp3"
define audio.thudhard = "audio/sfx/Taira Komori/hitting_a_floor2.mp3"
define audio.festivalconvos = "audio/sfx/Taira Komori/Japanese_festival1.mp3"
define audio.kiss = "audio/sfx/Taira Komori/kiss1.mp3"
define audio.kissintense = "audio/sfx/Taira Komori/kiss2.mp3"
define audio.knocking = "audio/sfx/Taira Komori/knocking_a_wooden_door1.mp3"
define audio.rain_noise = "audio/sfx/Taira Komori/rain_loop.mp3"
define audio.cafeconvoseng = "audio/sfx/Taira Komori/restwalla2.mp3"
define audio.runninginhall = "audio/sfx/Taira Komori/running_in_a_hall.mp3"
define audio.running = "audio/sfx/Taira Komori/running1.mp3"
define audio.punch = "audio/sfx/Taira Komori/short_punch1.mp3"
define audio.footsteps = "audio/sfx/Taira Komori/small_footsteps.mp3"
define audio.bigsplash = "audio/sfx/Taira Komori/small_wave1.mp3"
define audio.quickstairs = "audio/sfx/Taira Komori/stairs2.mp3"
define audio.punchlight = "audio/sfx/Taira Komori/straight_punch.mp3"
define audio.walkingatnight = "audio/sfx/Taira Komori/walking_at_night.mp3"
define audio.walkingoutside = "audio/sfx/Taira Komori/walking_on_a_fall_street.mp3"
define audio.walkinginside = "audio/sfx/Taira Komori/walking_on_floor1.mp3"
define audio.wind_noise = "audio/sfx/Taira Komori/wind.mp3"
define audio.thudhard = "audio/sfx/Taira Komori/hitting_a_floor2.mp3"
define audio.festivalconvos = "audio/sfx/Taira Komori/Japanese_festival1.mp3"

label splashscreen:
    $ renpy.pause(0)
    scene black
    with Pause(0.5)

    show splashbg with Dissolve(1.0)
    centered "Conor Hehr"

    scene black
    with Dissolve(1.0)
    with Pause(1.0)

    return

# Переменные
default AnimaPoints = 0
default AnimaBadPoints = 0
default ScoutPoints = 0
default ScoutBadPoints = 0
default VivianPoints = 0
default VivianBadPoints = 0
default PutFemale = False
default CalledScoutAnIdiot = False
default PunchedVivBro = False
default AdmitToLove = False
default REDACTED = "[REDACTED]"

# Игра
label start:

    $ player_name = renpy.input("Как тебя зовут?", length=18)
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name="Гарольд"

    scene bg outsideschool with fade
    play music startingschool
    play sound wind_noise
    "Холодный ветер дул мне в лицо, пока я стоял снаружи здания."
    "Я сглотнул, нервничая, думая о том, как я вообще оказался в такой ситуации."
    stop sound fadeout 1.0
    "Меня зовут [player_name], и я неудачник."
    "Позвольте объяснить."
    "Какое-то время мне удавалось более-менее справляться в школе, но когда я вышел в реальный мир, у меня возникло много проблем."
    "Я нигде не мог найти работу. Никто не хотел меня нанимать."
    "Дело не в том, что я мог положиться на друзей в поддержке или что-то в этом роде."
    "А всё потому, что... их у меня никогда не было."
    "Я совсем один."
    "Мои родители тоже не особо помогали."
    "Я просто продолжал терпеть неудачи, а они продолжали утверждать, что я даже не пытаюсь."
    "Думаю, им это в конце концов надоело, и они отправили меня сюда."
    "Это школа для тех, у кого нет друзей, по тем или иным причинам."
    "Почему вообще существует такое место, я сказать не могу."
    "Я просто переживаю, что когда зайду внутрь, всё будет точно так же."
    "Я не заведу друзей."
    "Я буду один."
    show scout normal with dissolve
    g "..."
    "Что ж, ладно. Думаю, мне просто нужно с этим разобраться."
    "Чем скорее я зайду внутрь, тем скорее всё закончится."
    show scout pout with dissolve
    g "Эм..."
    "Ты справишься, [player_name]!"
    "Всё будет хорошо!"
    show scout normal with dissolve
    g "Как долго ты собираешься тут стоять?"
    h "Ах!"
    h "Ты давно здесь?"
    show scout pout with dissolve
    g "Десять минут."
    h "Ты просто стояла тут десять минут?"
    show scout normal with dissolve
    g "Я думала, ты сдвинёшься, если подожду, но ты не двигался."
    show scout pout with dissolve
    g "Я думала, ты мёртв."
    "Эта девушка... кажется странной."
    hide scout pout with dissolve
    show vivian normal with dissolve
    g2 "Если вы двое собираетесь флиртовать, делайте это где-нибудь в другом месте."
    show vivian smile with dissolve
    g2 "Или, может... вы хотите сделать что-то большее...?"
    h "Что...?"
    show vivian dirty with dissolve
    g2 "Готова поспорить, твоя голова полна всяких грязных мыслей..."
    h "Ты вообще ничего обо мне не знаешь...!"
    hide vivian dirty with dissolve
    show scout normal with dissolve
    g "...Можем зайти внутрь?"
    h "Я уже иду..."
    hide scout normal with dissolve
    "Что за чертовщина с девушками здесь происходит?"

    scene bg hallway with fade
    stop music fadeout 1.0
    play music daytheme
    "Я захожу внутрь, и две девушки идут за мной."
    "Вскоре я теряю их и с облегчением вздыхаю."
    g "Ты выглядишь уставшим."
    "Кто это на этот раз...?"
    h "Я в порядке."
    show anima curious with dissolve
    "Я поднимаю взгляд и вижу совершенно другую девушку."
    "Может, эта будет милой?"
    show anima normal with dissolve
    g "Ты милый."
    h "Что...?"
    "Как мне на это реагировать?"
    show anima happy with dissolve
    g "Итак, за что тебя сюда отправили?"
    show anima curious with dissolve
    g "Ты ограбил банк, убил свою собаку или разделся на публике?"
    h "Это школа, не тюрьма."
    show anima surprised with dissolve
    g "Это школа?"
    "Ладно, эта тоже странная."
    show anima curious with dissolve
    h "А ты за что здесь?"
    show anima happy with dissolve
    g "Ты не хочешь знать."
    show anima angry with dissolve
    g "С последним человеком, который спрашивал, случилось что-то плохое."
    "У неё серьёзное выражение лица."
    h "...Что-то плохое?"
    show anima happy with dissolve
    g "Так что ты не хочешь знать, что именно."
    h "Что ж, когда ты говоришь «не хочешь знать», мне ещё больше хочется узнать."
    show anima curious with dissolve
    g "Хммм..."
    h "Что ж... эм..."
    show anima surprised with dissolve
    g "Я пролила на него пудинг~."
    h "И это всё?"
    show anima happy with dissolve
    g "Выглядело так, будто он был покрыт какашками!"
    h "Ага..."
    h "Что ж, мне нужно идти в актовый зал."
    h "Хочу узнать, какие у меня будут классы."
    show anima surprised with dissolve
    g "Это школа?"
    "Что не так с девушками здесь? Надеюсь, они не все такие."
    hide anima surprised with dissolve

    scene bg auditorium with fade
    stop music fadeout 1.0
    play music teacher
    "Я иду в актовый зал и нахожу себе место."
    "Сначала никто не садится рядом со мной."
    "Но потом места рядом со мной заполняются."
    "Слева от меня та тихая девушка, которую я видел снаружи, а справа — остальные."
    "Та, с которой я только что разговаривал, сидит сразу справа."
    show anima happy with dissolve
    g "Эй, я только что видела тебя там~!"
    h "Это был я?"
    h "Откуда ты знаешь, что это не мой злой двойник?"
    show anima surprised with dissolve
    g "У тебя есть двойник?"
    "Она правда настолько наивна?"
    show anima normal with dissolve
    a "В любом случае, я Анима."
    h "[player_name]."
    show anima happy with dissolve
    g "А это Вивиан."
    hide anima happy with dissolve
    show vivian normal with dissolve
    v "Йо."
    h "Привет."
    show vivian smile with dissolve
    v "Думаю, я знаю, о чём ты сейчас думаешь."
    h "Хм?"
    show vivian normal with dissolve
    v "Готова поспорить, ты сейчас очень рад."
    h "Хм? Хм?"
    show vivian smile with dissolve
    v "Да, любой парень был бы рад в твоём положении."
    h "Хм? Хм? Хм?"
    hide vivian smile with dissolve
    show anima curious with dissolve
    a "Я не понимаю. О чём мы говорим?"
    hide anima curious with dissolve
    show vivian laugh with dissolve
    v "О парнях."
    h "Хм? Хм? Хм? Хм?"
    hide vivian laugh with dissolve
    show anima normal with dissolve
    a "...Ладно."
    hide anima normal with dissolve
    show vivian dirty with dissolve
    v "Ты рад, потому что думаешь, что только что завёл себе гарем!"
    h "ОБЪЕ-простите, что?"
    show vivian smile with dissolve
    v "Ничего страшного, если ты возбуждён..."
    h "Я не думаю своим пахом."
    hide vivian smile with dissolve
    show anima curious with dissolve
    a "Это нормально?"
    h "Заткнись."
    hide anima curious with dissolve
    show scout pout with dissolve
    qg "Вы слишком громкие."
    hide scout pout with dissolve
    show anima surprised with dissolve
    a "А, прости!"
    hide anima surprised with dissolve
    show vivian dirty with dissolve
    v "Ты ревнуешь?"
    hide vivian dirty with dissolve
    show scout normal with dissolve
    qg "О чём ты?"
    hide scout normal with dissolve
    show vivian laugh with dissolve
    v "Что тебя оставляют за бортом гарема..."
    h "С каких пор это гарем...?"
    hide vivian laugh with dissolve
    show scout normal with dissolve
    qg "...Я не понимаю."
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Я так и не узнала твоё имя."
    hide anima normal with dissolve
    show scout smile with dissolve
    s "Скаут."
    show scout normal with dissolve
    s "А теперь вы можете помолчать? Думаю, они начинают."
    hide scout normal with dissolve
    stop music fadeout 1.0
    play music newexperience
    t "Хорошо, все. Вы знаете, зачем вы здесь."
    t "Потому что вы все кучка жалких неудачников, у которых нет друзей!"
    "Это было слишком резко, нет?"
    show anima angry with dissolve
    a "Эй, пошла нахер!"
    "Я смотрю в сторону и вижу, что Анима встала."
    h "Эй, сядь!"
    t "И ты показал нам, почему у тебя нет друзей."
    show anima worried with dissolve
    a "Тебе вмазать в лицо!?"
    t "Продолжай в том же духе, и у нас будет долгий разговор в моём кабинете."
    hide anima worried with dissolve
    "Анима садится обратно."
    t "В любом случае, мы здесь, чтобы поработать с вами."
    t "И мы надеемся, что вы уйдёте хотя бы с одним другом к концу."
    t "Мы также не успокоимся, пока не найдём вам место для работы после."
    "Интересно..."
    t "Поскольку сегодня первый день, мы потратим время, чтобы узнать вас."
    t "Как только мы узнаем о вас достаточно, этого будет достаточно, чтобы соединить вас с кем-то."
    t "Когда это произойдёт, вы окажетесь в одной комнате."
    t "Мы выясним, кто ваши партнёры, сегодня вечером."
    t "Для начала мы проведём небольшой опрос."
    t "Мой ассистент раздаст планшеты."
    t "Возьмите один и ответьте на вопросы."
    "В следующее мгновение кто-то вручает мне планшет и карандаш."
    "Я беру их и смотрю на вопросы."
    "Какой у вас пол?"

    menu:
        "Мужской":
            jump pickedmale
        "Женский":
            jump pickedfemale
        "Другой":
            jump pickedother

label pickedmale:
    $ ScoutPoints += 1
    "Очевидно."
    jump surveychoice2

label pickedfemale:
    $ VivianPoints += 1
    $ PutFemale = True
    "Хех."
    jump surveychoice2

label pickedother:
    $ AnimaPoints += 1
    "Я могу быть кем захочу."
    jump surveychoice2

label surveychoice2:
    "Какое ваше любимое животное?"

    menu:
        "Кошка":
            jump pickedcat
        "Собака":
            jump picked_dog
        "Обезьяна":
            jump pickedmonkey
        "Другое":
            jump pickedotheranimal

label pickedcat:
    $ ScoutPoints += 1
    "Они такие милые."
    jump surveychoice3

label picked_dog:
    $ VivianPoints += 1
    "Они такие игривые."
    jump surveychoice3

label pickedmonkey:
    $ AnimaPoints += 1
    "Не знаю почему, но пусть будет так."
    jump surveychoice3

label pickedotheranimal:
    "Я не уверен, если честно..."
    jump surveychoice3

label surveychoice3:
    "Как вы любите проводить свободное время?"

    menu:
        "Играть в видеоигры":
            jump playingvideogames
        "Читать книги":
            jump readingbooks
        "Гулять":
            jump goingout
        "Спать":
            jump sleeping
        "Смотреть порно в интернете":
            jump beinghornyonline
        "Разыгрывать людей":
            jump prankingpeople

label playingvideogames:
    $ AnimaPoints += 1
    "Если подумать, есть ещё много игр, в которые я хочу поиграть."
    jump surveychoice4

label readingbooks:
    $ ScoutPoints += 1
    "Если подумать, есть книги, которые мне нужно прочитать."
    jump surveychoice4

label goingout:
    $ VivianPoints += 1
    "Да, я люблю выходить на улицу и фантазировать о том, чего у меня никогда не будет!"
    jump surveychoice4

label sleeping:
    $ ScoutPoints += 1
    "Да ну, заниматься чем-то — это перебор."
    jump surveychoice4

label beinghornyonline:
    $ VivianPoints += 1
    "Хех."
    jump surveychoice4

label prankingpeople:
    $ AnimaPoints += 1
    "Это не то чтобы кто-то из них мои друзья или что-то такое."
    jump surveychoice4

label surveychoice4:
    "Какой тип личности вас привлекает?"

    menu:
        "Загадочная":
            jump pickedmysterious
        "Безумная":
            jump pickedcrazy
        "Весёлая":
            jump pickedfun
        "Я не знаю":
            jump pickeduncertainty

label pickedmysterious:
    $ ScoutPoints += 1
    "Не знаю почему. Просто кажется интересной."
    jump surveyisover

label pickedcrazy:
    $ AnimaPoints += 1
    "Думаю, мне бы понравился кто-то... интересный."
    jump surveyisover

label pickedfun:
    $ VivianPoints += 1
    "Я хочу, чтобы рядом был кто-то весёлый."
    jump surveyisover

label pickeduncertainty:
    "Хм?"
    jump surveyisover

label surveyisover:
    "И это все вопросы."
    "Даже не знаю, что чувствую по поводу некоторых из них."
    "Мы все молча передаём планшеты обратно ассистенту."
    stop music fadeout 1.0
    play music startingschool
    show anima curious with dissolve
    a "Итак, что ты написал?"
    h "Это довольно личное, не так ли?"
    show anima happy with dissolve
    a "Но что если одна из нас станет твоим партнёром?"
    h "Этого не случится."
    hide anima happy with dissolve
    show vivian laugh with dissolve
    v "Ты не хочешь потерять девственность?"
    h "Что за чёрт?"
    h "Кто сказал, что я хочу заняться сексом?"
    show vivian dirty with dissolve
    v "Разве это не единственное, о чём думает каждый парень?"
    h "Наверное, я не парень, потому что я об этом не думаю."
    hide vivian dirty with dissolve
    show anima curious with dissolve
    a "Это значит, что ты девушка...?"

    if PutFemale == True:
        jump putfemaleonsurvey
    else:
        jump continueasnormal

label putfemaleonsurvey:
    "Наверное, мне не стоит упоминать, что я отметил «женский» в опросе."

label continueasnormal:
    h "Нет."
    h "Только потому, что я парень, не значит, что я хочу секса."
    h "К тому же, в правилах школы написано, что нам нельзя употреблять алкоголь, наркотики, заниматься насилием и сексом, и самое главное — сексом."
    h "Подожди... они написали «секс» дважды?"
    hide anima curious with dissolve
    show vivian smile with dissolve
    v "Там также сказано, что мы можем делать что хотим за пределами кампуса!"
    hide vivian smile with dissolve
    show anima surprised with dissolve
    a "Эй, не вкладывай мне идеи!"
    h "Хватит вести себя так, будто я хочу делать всё это!"
    hide anima surprised with dissolve
    t "Хорошо, похоже, все ваши опросы сданы."
    t "Мы будем наблюдать за вами весь день."
    t "А пока идите на занятия."
    t "Мой ассистент будет у двери, чтобы раздать ваши расписания."

    scene bg classroom with fade
    stop music fadeout 1.0
    play music teacher
    "Классная комната тихая."
    "Ну, поначалу."
    play sound board
    c "Что ты там рисуешь на доске?"
    show vivian dirty with dissolve
    v "Пенис."
    hide vivian dirty with dissolve
    show anima curious with dissolve
    a "Недостаточно большой."
    hide anima curious with dissolve
    show scout pout with dissolve
    stop sound fadeout 1.0
    s "Зачем ты рисуешь что-то подобное?"
    hide scout pout with dissolve
    show vivian dirty with dissolve
    v "Потому что это горячо."
    hide vivian dirty with dissolve
    show anima happy with dissolve
    a "Потому что это весело."
    hide anima happy with dissolve
    show scout normal with dissolve
    s "А как насчёт этого?"
    "Скаут берёт ластик для доски и стирает пенис с доски."
    play sound board
    "После этого она берёт маркер и начинает рисовать."
    show scout smile with dissolve
    stop sound fadeout 1.0
    s "Вот. Это пистолет."
    hide scout smile with dissolve
    show vivian normal with dissolve
    v "Но пенис был смешнее..."
    hide vivian normal with dissolve
    show anima curious with dissolve
    a "А пистолет может стрелять огнём?"
    hide anima curious with dissolve
    show scout normal with dissolve
    s "Он стреляет пулями."
    hide scout normal with dissolve
    c "Вы двое прекратите рисовать на доске?"
    c "Учитель придёт с минуты на минуту."
    "Интересно... стоит ли мне...?"

    menu:
        "Ввязаться":
            jump getinvolved
        "Не ввязываться":
            jump donotgetinvolved

label getinvolved:
    $ achievement.grant("Whiteboard_Draw")
    "Да, ладно. Я поговорю с ними."
    play sound walkinginside
    "Я подхожу к девушкам."
    h "Что вы делаете?"
    stop sound fadeout 1.0
    av "Рисуем пенис на доске."
    show scout normal with dissolve
    s "Рисуем пистолет на доске."
    hide scout normal with dissolve
    show anima curious with dissolve
    a "Эй, так что из этого лучше?"
    h "Что?"
    show anima normal with dissolve
    a "Что из этого смешнее?"

    menu:
        "Пенис":
            jump chosethepenis
        "Пистолет":
            jump chosethegun
        "А пистолет может стрелять огнём?":
            jump canthegunshootfire

label chosethepenis:
    $ VivianPoints += 1
    h "Пенис, ладно?"
    hide anima normal with dissolve
    c "О, только не ты."
    h "Заткнись."
    jump teacherarrives

label chosethegun:
    $ ScoutPoints += 1
    h "Пистолет."
    hide anima normal with dissolve
    c "Серьёзно?"
    h "Помолчи."
    jump teacherarrives

label canthegunshootfire:
    $ AnimaPoints += 1
    h "А пистолет может стрелять огнём?"
    hide anima normal with dissolve
    show scout normal with dissolve
    s "Он стреляет пулями."
    h "Было бы круче, если бы он стрелял огнём."
    hide scout normal with dissolve
    c "Что с вами, людьми, не так?"
    h "Не лезь."
    jump teacherarrives

label donotgetinvolved:
    "Нет, не хочу вмешиваться."
    "Просто сяду и буду смотреть, как всё это разворачивается."
    "Девушки продолжают спорить друг с другом."
    "Никогда бы не подумал, что настанет день, когда услышу, как девушки спорят о том, что смешнее — пенисы или пистолеты..."
    "Пока они ссорятся, кто-то продолжает пытаться их остановить."
    jump teacherarrives

label teacherarrives:
    scene bg classroom with fade
    "Наш учитель в конце концов приходит и велит нам сесть."
    stop music fadeout 1.0
    play music newexperience
    play sound board
    "Он быстро берёт ластик и очищает доску."
    stop sound fadeout 1.0
    t "Вы можете рисовать пистолеты и пенисы сколько угодно вне занятий."
    t "Но ограничьтесь только рисованием."
    t "Я не хочу, чтобы кто-то из вас сравнивал размеры."
    t "Или засовывал свой куда-либо."
    t "Если это произойдёт, нам, возможно, придётся это отрезать."
    t "Но хватит об этом."
    t "Для вашего первого урока это не совсем обычный урок."
    t "Здесь мы просто обсуждаем общие школьные дела."
    t "Обсудим объявления и вместе поработаем над большими проектами."
    t "Как было сказано на собрании ранее, мы наблюдаем за вами."
    t "Так что надеемся, что вам понравится сегодня."
    t "И мы также надеемся, что ваш партнёр вам подойдёт."
    t "Помните, ваш партнёр определяется вашими действиями в течение дня."
    t "И как только вы с партнёром окажетесь вместе, вы останетесь вместе."
    t "Если только кто-то из вас не умрёт или что-то в этом роде, нового партнёра вы не получите."
    t "Есть вопросы?"
    "Остаток урока довольно скучный."

    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    "Я дотягиваю до обеда."
    "Столовая переполнена."
    "Надеюсь, у них не закончится еда."
    "Нужно немного времени, чтобы взять еду, но вскоре я сажусь."
    "Затем ко мне присоединяются те три девушки."
    "Они не могут оставить меня в покое или что?"
    "Что с ними не так?"
    "И почему Анима играет с едой?"
    "А Вивиан — она лепит из своей еды что-то, что я не могу разобрать."
    play sound glass2
    show censoredplate with dissolve
    "Это под цензурой."
    "Как, чёрт возьми, она умудряется сделать это под цензурой!?"
    hide censoredplate with dissolve
    "Что касается Скаут, она действительно ест свою еду как нормальный человек."
    "Я просто молча ем."
    show vivian smile with dissolve
    v "Итак, ты положил глаз на кого-нибудь?"
    h "Нет!"
    show vivian normal with dissolve
    v "О, да ладно!"
    show vivian smile with dissolve
    v "Должен же быть кто-то, кто тебе нравится!"
    h "Правда нет."
    hide vivian smile with dissolve
    show anima surprised with dissolve
    a "Ты уже закончил есть?"
    h "Да. Я взял немного."
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "Я думала, парни много едят."
    h "Раньше ел, но я перерос-"
    h "Откуда взялась вся эта еда?"
    show scout smile with dissolve
    s "Я взяла ещё."
    h "И ты можешь съесть всё это?"
    "Скаут кивнула."
    "Она начала запихивать еду в рот."
    hide scout smile with dissolve
    show vivian dirty with dissolve
    v "Чью грудь ты больше всего хочешь потрогать?"
    h "Какое это имеет отношение к чему-либо!?"
    hide vivian dirty with dissolve
    "Обед намного оживлённее, чем я привык."
    "Не успеваю оглянуться, как он заканчивается, и нам нужно возвращаться в класс."

    scene bg classroom with fade
    stop music fadeout 1.0
    play music afterschool
    "Все наши уроки наконец-то закончились."
    "Слава Богу."
    "Не знаю, выдержал бы ещё секунду этого."
    "Но... это не последний день."
    "Одному Богу известно, сколько их ещё осталось."
    show anima happy with dissolve
    a "Эй!"
    h "Привет."
    h "Ты что-то хотела?"
    show anima normal with dissolve
    a "Все идут ужинать. Ты идёшь?"
    h "Э-э, да. Я буду через минуту."
    show anima happy with dissolve
    a "Отлично. Увидимся позже."
    play sound runninginhall
    hide anima happy with dissolve
    "Она убегает."
    stop sound fadeout 1.0
    t "Похоже, ты ладишь с этими девушками."
    h "Это так выглядит?"
    t "Теперь скажи мне, что ты думаешь об этой школе?"

    menu:
        "Она отличная!":
            jump schoolisgreat
        "Она скучная":
            jump schoolisboring
        "Когда урок полового воспитания?":
            jump askaboutsexed

label schoolisgreat:
    $ ScoutPoints += 1
    h "Думаю, мне здесь нравится."
    t "Это хорошо слышать."
    jump teacheraskedharoldaquestion

label schoolisboring:
    $ AnimaPoints += 1
    h "Не буду врать. Было довольно скучно."
    t "Ну, это школа."
    t "Большинству людей она не нравится."
    h "Да."
    jump teacheraskedharoldaquestion

label askaboutsexed:
    $ VivianPoints += 1
    "Нет! Я не могу спросить такое!"
    h "Она... нормально, наверное."
    t "Просто нормально, да?"
    jump teacheraskedharoldaquestion

label teacheraskedharoldaquestion:
    t "Теперь скажи мне."
    t "Как думаешь, у тебя появятся друзья к концу года?"
    h "Не знаю."
    t "Уверен, кто-нибудь да найдётся."
    h "Посмотрим."
    t "Что ты думаешь о тех трёх девушках?"
    t "Они немного неуправляемые, но все, кажется, ты им нравишься."
    h "Я же ничего не делал. Что им во мне может нравиться?"
    t "Боюсь, на этот вопрос я не могу ответить."
    t "У меня есть ещё один вопрос, прежде чем я уйду."
    t "Может показаться случайным, но это повлияет на твоё будущее."
    h "Конечно..."
    t "Какие книги тебе нравятся?"

    menu:
        "Комиксы":
            jump ireadcomicbooks
        "Непристойные книги":
            jump ireadnaughtybooks
        "Детективные романы":
            jump ireadmysterynovels
        "Порножурналы":
            jump ireadpornomags
        "Приключенческие книги":
            jump ireadadventurebooks
        "Документальные книги":
            jump ireadnonfictionbooks

label ireadcomicbooks:
    $ AnimaPoints += 1
    h "Думаю, мне нравятся комиксы."
    t "Понятно."
    jump endofbookquestion

label ireadnaughtybooks:
    $ VivianPoints += 1
    h "Не буду врать. Я не читаю самый чистый материал."
    t "Вот как...?"
    "Что за взгляд...?"
    jump endofbookquestion

label ireadmysterynovels:
    $ ScoutPoints += 1
    h "Мне нравится читать детективные романы."
    t "Понятно."
    jump endofbookquestion

label ireadpornomags:
    $ VivianPoints += 1
    h "Это... не самый чистый материал."
    t "О?"
    "Что за пристальный взгляд...?"
    jump endofbookquestion

label ireadadventurebooks:
    $ AnimaPoints += 1
    h "Приключенческие книги — это больше моё."
    t "Значит, ты предпочитаешь более захватывающие книги..."
    h "Да."
    jump endofbookquestion

label ireadnonfictionbooks:
    $ ScoutPoints += 1
    h "Мне нравится читать документальные книги."
    t "Ну, не могу сказать, что ожидал это от тебя услышать."
    h "А что вы ожидали?"
    t "Не бери в голову."
    jump endofbookquestion

label endofbookquestion:
    t "Спасибо за твоё время."
    t "Не хочу задерживать тебя дольше."
    t "Тебя могут не пустить, если опоздаешь."
    h "Эм... что будет, если я опоздаю?"
    t "Не волнуйся, столовая будет открыта ещё пару часов."
    t "Увидимся позже."
    h "Ладно."
    "Я направляюсь в сторону столовой."

    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    "Я нахожу место рядом с этими тремя девушками."
    "И они такие же оживлённые, как и весь день."
    "Даже не хочу знать, что Вивиан делает со своей едой."
    "Что касается Анимы, она снова играет с едой."
    "А Скаут просто не перестаёт есть."
    "Серьёзно, сколько она вообще может съесть!?"
    "Это нелепо."
    "Я ем свою еду молча."
    show vivian dirty with dissolve
    v "Итак, чью грудь из нас ты хочешь потрогать?"
    "Я давлюсь едой."
    h "Что за чёрт? Зачем ты задаёшь такие вопросы?"
    show vivian smile with dissolve
    v "Я просто хочу знать..."
    h "Ну, ничью. Не хочу ничего трогать."
    show vivian normal with dissolve
    v "Ты не весёлый..."
    hide vivian normal with dissolve
    show anima surprised with dissolve
    a "Нет, монстр атакует!"
    "Я смотрю на Аниму, которая, кажется, играет в какую-то военную игру со своей едой."
    "Затем она разыгрывает драматичную сцену смерти каждый раз, когда кладёт что-то в рот."
    hide anima surprised with dissolve
    "Я вздыхаю."

    stop music fadeout 1.0
    play music calm
    scene bg lounge with fade
    "Вскоре мы все оказываемся в общежитиях."
    "Похоже, все будут спать в одном здании."
    "Я честно думал, что они хотя бы разделят парней и девушек, но нет."
    "Скоро мы узнаем, кто наши партнёры."
    "Чувствую, что некоторые из нас взволнованы, но я очень нервничаю."
    "Что если мне достанется кто-то, кого я не выношу?"
    "Что если мне достанется случайный человек, с которым я едва ли буду разговаривать?"
    "Что если мне достанется одна из тех странных девушек?"
    "Да, точно. Не может быть."
    "Правда?"
    show anima curious with dissolve
    a "Ты взволнован, [player_name]?"
    h "Не знаю, как тут можно быть взволнованным."
    show anima happy with dissolve
    a "Но не знать, кто будет твоим партнёром — это часть веселья!"
    hide anima happy with dissolve
    show vivian dirty with dissolve
    v "Ты можешь трогать мою грудь, если окажемся в одной комнате."
    h "Я пас."
    hide vivian dirty with dissolve
    show scout smile with dissolve
    s "...Если мы будем вместе, пожалуйста, помоги мне охотиться на призраков."
    h "Что?"
    hide scout smile with dissolve
    "Наш классный руководитель внезапно появляется перед нами."
    t "Хорошо, у нас есть все результаты, и мы решили, кто будут ваши партнёры."
    "Он начинает читать имена..."
    "Думаю, теперь мне остаётся только ждать."
    "В конце концов он называет моё имя."

    if AnimaPoints >= 5:
        jump animapartner
    elif ScoutPoints >= 5:
        jump scoutpartner
    elif VivianPoints >= 5:
        jump vivianpartner
    else:
        jump genericpartner

label genericpartner:
    stop music fadeout 1.0
    play music rainingtheme
    $ achievement.grant("Guy_Roommate")
    t "Ты будешь жить в одной комнате с Гаем Эллингсвортом."
    "Думаю, я буду жить с каким-то случайным парнем."
    "Кажется, я помню парня с таким именем в одном из моих классов."
    c "Привет."
    h "А?"
    gu "Думаю, мы будем жить вместе. Я Гай."
    h "О, привет."
    show anima worried with dissolve
    a "Это нечестно."
    hide anima worried with dissolve
    show vivian dirty with dissolve
    v "Интересно, чем двое парней занимаются наедине..."
    h "Э-э, вы можете идти."
    show vivian smile with dissolve
    v "Да, мы идём."
    hide vivian smile with dissolve
    "Похоже, Анима и Вивиан оказались в одной комнате."
    "Что касается Скаут, я ничего не знаю о девушке, с которой она живёт."
    "Ну ладно, просто переедем в мою новую комнату."

    stop music fadeout 1.0
    play music dormtheme
    scene bg dormroom with fade
    play sound enteringdoor
    gu "Это наша комната."
    stop sound fadeout 1.0
    h "Она больше, чем я ожидал."
    gu "Да, она размером с маленькую квартиру."
    h "Что ж, время распаковывать вещи."
    play sound unpacking
    "Мы оба взяли свои вещи и вывалили их в комнате."
    "Мы организовали свои вещи и поболтали какое-то время."
    stop sound fadeout 1.0
    gu "Что ж, надеюсь, мы поладим."
    h "Да. Мне тоже."
    "Но... эти слова ничего не значили."
    "Чем больше времени мы проводили в школе, тем меньше мы разговаривали."
    "Мне так и не удалось построить с ним настоящие отношения."
    "Думаю, мне действительно не суждено завести друзей."
    "ХУДШАЯ КОНЦОВКА — Друзей не будет"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/NoFriendCredits.webm", delay=59, loops=0, stop_music=True)
    return
