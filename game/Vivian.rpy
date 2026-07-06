label vivianpartner:
    stop music fadeout 1.0
    play music viviantheme
    $ achievement.grant("Vivian_Roommate")
    t "Ты будешь жить в одной комнате с Вивиан Кин."
    "Я правильно услышал?"
    "Я буду жить в комнате... с Вивиан?"
    "В одной комнате с девушкой...?"
    "Которая к тому же является извращенкой!?"
    show vivian smile with dissolve
    v "Что ж, ты со мной застрял."
    h "Да уж..."
    show vivian dirty with dissolve
    v "Хмм... Готова поспорить, ты рад."
    show vivian laugh with dissolve
    v "Если я буду в хорошем настроении, может, позволю тебе их потрогать."
    h "Потрогать что?"
    show vivian dirty with dissolve
    v "Мою грудь."
    h "Нет уж, спасибо."
    "Почему мне кажется, что все на меня пялятся?"
    "Я не знаю, что и думать о том, что буду жить в одной комнате с девушкой."
    "Что ещё хуже, это Вивиан."
    "Смогу ли я так выжить?"
    show vivian normal with dissolve
    v "Что-то не так?"
    h "А, нет."
    hide vivian normal with dissolve
    show anima angry with dissolve
    a "Это нечестно, Вив."
    hide anima angry with dissolve
    show vivian normal with dissolve
    v "Что нечестно?"
    hide vivian normal with dissolve
    show anima angry with dissolve
    a "Ты забираешь [player_name] себе!"
    hide anima angry with dissolve
    show vivian smile with dissolve
    v "Не знаю, что тебе сказать."
    hide vivian smile with dissolve
    show scout normal with dissolve
    s "Я буду молиться за тебя, [player_name]."
    show scout smile with dissolve
    s "Я готова организовать твои похороны на случай, если ты умрёшь."
    h "Чё-!?"
    hide scout smile with dissolve
    show vivian normal with dissolve
    v "Пойдём в нашу комнату."
    hide vivian normal with dissolve
################################################################################
    scene bg dormroom with fade
    h "Эта комната намного больше, чем я ожидал."
    show vivian normal with dissolve
    v "Она меньше моей комнаты."
    h "Моя комната точно меньше."
    show vivian dirty with dissolve
    v "Какого рода вещи ты хранишь под кроватью?"
    h "Я ничего не храню под кроватью."
    show vivian laugh with dissolve
    v "Что ж, тогда я могу использовать твою кровать для всего, что не помещается под моей?"
    play sound unpacking
    "Внезапно на полу появляется куча порножурналов."
    h "С-Сколько тебе нужно такого?"
    hide vivian laugh with dissolve
    "У нас неловкий разговор, пока мы распаковываем вещи."
    "Я правда беспокоюсь о своём рассудке."
    stop sound fadeout 1.0
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music calm
    "Мы распаковали все наши вещи."
    h "Думаю, это всё."
    show vivian normal with dissolve
    v "Не могу поверить, что у тебя ничего грязного не было."
    h "Я не ты."
    show vivian dirty with dissolve
    v "Готова поспорить, ты из тех парней, что дрочат в одиночку."
    #Нет, он в научной команде
    h "Я почти уверен, что большинство людей, смотрящих порно, делают это в одиночку."
    show vivian smile with dissolve
    v "Так... как насчёт сейчас?"
    h "Что?"
    show vivian laugh with dissolve
    v "Хочешь потрогать их сейчас?"
    h "У меня нет желания трогать тебя неподобающим образом."
    show vivian dirty with dissolve
    v "Да ладно. Я думала, это мечта каждого парня...?"
    h "Эм..."
    show vivian sad with dissolve
    v "С тобой скучно."
    h "У меня нет намерения делать с тобой что-то непристойное."
    show vivian dirty with dissolve
    v "Я совращу тебя раньше, чем ты заметишь."
    h "О, отлично. Ещё одна вещь, которой стоит ждать."
    "Я потеряю рассудок ещё до конца года, да?"
    h "О, ты не глянешь на время?"
    h "Нам пора спать."
    show vivian smile with dissolve
    v "Хочешь поспать вместе?"
    h "Нет!"
    h "Мы будем спать в своих кроватях, ладно?"
    show vivian sad with dissolve
    v "Опять. С тобой скучно."
    hide vivian sad with dissolve

################
#День 2 - Вторник
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Я плохо спал прошлой ночью."
    "Даже не хочу вставать с кровати."
    "Когда я открываю глаза, я вижу, что Вивиан всё ещё в кровати."
    "Я хочу встать, но чувствую себя запертым."
    "Я застрял под одеялом."
    "..."
    "Давай, [player_name]."
    "Ты же можешь встать, да?"
    "Медленно, я заставляю себя встать с кровати и натягиваю одежду."
    "...Что мне теперь с ней делать?"
    "...Может, мне просто оставить её?"
    v "Куда ты идёшь?"
    h "В столовую."
    h "Не хочу опоздать."
    v "..."
    v "Уже пора вставать?"
    h "Да."
    v "Я устала."
    h "Ну, чья это вина?"
    v "Это не моя вина, что эта школа не хочет подстраиваться под мой график."
    h "Не знаю, что тебе сказать."
################################################################################
    scene bg cafeteria with fade
    show anima surprised with dissolve
    a "Ого, ты выглядишь изнурённым!"
    h "Это потому что я {i}и есть{/i} изнурённый."
    show anima curious with dissolve
    a "Так что случилось?"
    h "Сложно уснуть, когда всю ночь слушаешь чьи-то стоны."
    show anima surprised with dissolve
    a "Только не говори мне... ты сделал это прямо перед ним?"
    hide anima surprised with dissolve
    show vivian normal with dissolve
    v "Тч."
    show vivian sad with dissolve
    v "Почему-то он даже не заинтересовался."
    hide vivian sad with dissolve
    show anima surprised with dissolve
    a "Боже мой. С тобой что-то не так."
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "Я не понимаю. Что случилось?"
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Расскажем, когда ты подрастёшь, Скаут."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "Но мы одного возраста."
    h "А, да. А вы двое?"
    hide scout pout with dissolve
    show anima normal with dissolve
    a "Нас поселили в одну комнату вместе."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "Она раздражает."
    hide scout pout with dissolve
    show anima angry with dissolve
    a "Э-эй!"
    h "Мне так жаль, что тебе приходится с этим мириться."
    hide anima angry with dissolve
    show scout pout with dissolve
    s "А ты?"
    show scout normal with dissolve
    s "Ты уверен, что сможешь жить с этой штукой?"
    hide scout normal with dissolve
    show vivian annoyed with dissolve
    v "Эй, кого ты называешь штукой!?"
    hide vivian annoyed with dissolve
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music daytheme
    "Пока мы с Вивиан идём на следующий урок вместе, мне кажется, что все на нас пялятся."
    h "Мне это не нравится."
    show vivian smile with dissolve
    v "Тебе что-то не нравится?"
    h "Мне кажется, все пялятся..."
    show vivian normal with dissolve
    v "Это проблема?"
    h "..."
    show vivian laugh with dissolve
    v "Тебе стыдно идти с девушкой?"
    h "Нет, дело не в этом."
    show vivian normal with dissolve
    v "Тогда в чём дело?"
    h "Что ж, думаю, на нас бы не пялились, если бы мы не были соседями по комнате."
    show vivian sad with dissolve
    v "..."
    h "Мы не одного пола."
    show vivian normal with dissolve
    v "Я не дура. Я знаю."
    show vivian dirty with dissolve
    v "Они, наверное, просто завидуют."
    h "Тч. Когда они узнают, какая ты на самом деле, сомневаюсь, что будут чувствовать то же самое."
    show vivian annoyed with dissolve
    v "Что это должно значить?"
    hide vivian annoyed with dissolve
################################################################################
    scene classroom with fade
    "Мы в классе, и это невероятно скучно."
    "У меня впереди ещё миллион таких дней."
    "Смогу ли я вообще выжить?"
    t "Надеюсь, все уже устроились в своих новых комнатах."
    t "И надеюсь, вы ладите со своими партнёрами."
    "Трудно представить, что я полажу с Вивиан."
    "Она слишком уж извращёнка."
    t "И есть кое-что важное, что я должен сказать."
    t "Если кто-то из вас создаст проблемы, его партнёр тоже пострадает от последствий."
    t "Это может звучать глупо, но надеюсь, это удержит вас от того, чтобы делать то, что не следует."
    "Возможно, это слишком многого для трёх девушек, с которыми я только что познакомился."
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music afterschool
    "Мне казалось, этот день никогда не закончится."
    "Даже не знаю, понравится ли мне остальное время здесь."
    "Ну, школа есть школа."
    t "А, [player_name]."
    h "Что-то нужно?"
    t "Вижу, тебе достался... интересный партнёр."
    h "Я не могу получить нового, да?"
    t "Нет."
    t "Как только партнёр выбран, вы застряли вместе."
    t "Единственный способ получить нового — это если один из вас перестанет посещать школу по какой-либо причине."
    "Я вздыхаю."
    t "Прошло не так много времени, так что у тебя есть время узнать её получше."
    h "Думаю, ты прав."
    t "Как думаешь, ты сможешь это сделать?"

menu:
    "Думаю, смогу":
        jump ithinkican

    "Не уверен, что сможем":
        jump iamnotsureifwecan

    "Ни за что в жизни":
        jump thereisnowayinhell

label ithinkican:
    $ VivianPoints += 1
    h "Думаю, смогу."
    h "...Я сделаю всё возможное."
    t "Надеюсь, ей пойдёт на пользу, если рядом будет кто-то вроде тебя."
    h "..."
    jump teacherasksaboutvivian

label iamnotsureifwecan:
    h "Не уверен, что мы сможем."
    t "Что ж, тебе лучше научиться ладить."
    t "Не забывай. Вы двое застряли вместе."
    h "Да, я знаю."
    jump teacherasksaboutvivian

label thereisnowayinhell:
    $ VivianBadPoints += 1
    h "Ни за что в жизни."
    t "Так вот как ты себя чувствуешь, да?"
    t "Что ж, надеюсь, ты передумаешь."
    t "Потому что ты с ней застрял."
    jump teacherasksaboutvivian

label teacherasksaboutvivian:
    t "Тебе нравится твоя комната?"
    h "Она больше моей комнаты дома, так что всё нормально."
    t "А что насчёт школы?"
    h "Школа есть школа."
    h "Не буду врать."
    h "Она невероятно скучная."
    t "Мне жаль, что ты так думаешь."
    t "Что ж, не хочу тебя больше задерживать."
    t "Большинство студентов идут в столовую после уроков."
    t "Она открыта ещё пару часов на случай, если кто-то опаздывает."
    t "А теперь беги."
    t "У меня есть работа."
    h "Да, сэр."
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    h "Вивиан, что ты делаешь?"
    show censoredplate with dissolve
    show vivian dirty with dissolve
    v "Делаю [[ЦЕНЗУРА]. На что это похоже?"
    h "..."
    hide censoredplate with dissolve
    hide vivian dirty with dissolve
    show scout surprised with dissolve
    s "...Что это за штука?"
    hide scout surprised with dissolve
    show vivian laugh with dissolve
    v "Ты никогда такого не видела?"
    show vivian dirty with dissolve
    v "Ну, это волшебная штука, которая [[ЦЕНЗУРА]..."
    "Почему у меня начинается головная боль?"
    hide vivian dirty with dissolve
    show anima worried with dissolve
    a "Ты в порядке, [player_name]?"
    h "Я в порядке."
    hide anima worried with dissolve
    show scout normal with dissolve
    s "...Ты в порядке?"
    h "Да."
    h "...Ты уже закончила есть?"
    show scout smile with dissolve
    s "Мне нужно ещё."
    hide scout smile with dissolve
    show anima surprised with dissolve
    a "Ого! Тебе нужно ещё еды после того, как ты сожрала целую гору!?"
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "...Да."
    hide scout normal with dissolve
    play sound sigh
    "Этот разговор прерывается тем, что Вивиан издаёт грязные звуки."
    h "Можешь вести себя непристойно где-нибудь ещё!?"
    h "...И желательно не в нашей комнате."
    h "По крайней мере, не когда я там."
    stop sound fadeout 1.0
    show vivian annoyed with dissolve
    v "У тебя есть проблема?"
    show vivian sad with dissolve
    v "Ты говоришь мне, что живёшь мечтой любого парня, и тебе это не нужно?"
    h "Любой извращенец настолько бы испугался тебя, что потерял бы интерес к извращениям."
    hide vivian sad with dissolve
    show anima surprised with dissolve
    a "Ты признаёшь, что ты извращенец?"
    hide anima surprised with dissolve
    show vivian smile with dissolve
    v "Так чью грудь ты бы хотел потрогать первой?"
    h "Понятия не имею, о чём ты, но я не хочу ничего трогать."
    hide vivian smile with dissolve
    show scout normal with dissolve
    s "Это связано с [[ЦЕНЗУРА]?"
    hide scout normal with dissolve
    show censoredplate with dissolve
    "Не знаю, что меня больше беспокоит: аппетит Скаут или то, как цензурная плашка всегда появляется над едой Вивиан."
    hide censoredplate with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Это наша вторая ночь в нашей комнате."
    h "Ты правда меня сегодня вымотала."
    show vivian normal with dissolve
    v "Ты жалок."
    h "Эй."
    h "Это за что?"
    show vivian sad with dissolve
    v "В чём проблема?"
    h "Все на нас сегодня пялились."
    h "Это было некомфортно."
    show vivian laugh with dissolve
    v "Они просто завидуют, потому что у тебя гарем."
    h "Можешь не говорить такое?"
    h "Я не хочу быть испорченным."
    show vivian dirty with dissolve
    v "О, я только начинаю."
    h "Что ж, как насчёт того, чтобы ты начала останавливаться?"
    show vivian smile with dissolve
    v "Нет."
    h "Не уверен, что смогу с тобой справиться."
    show vivian normal with dissolve
    v "Просто дай мне время."
    h "Нет, я не позволю тебе меня совратить!"
    show vivian sad with dissolve
    v "Э-э, нет. Я не это имела в виду."
    h "Тогда что ты имела в виду?"
    show vivian smile with dissolve
    v "Люди перестанут пялиться. Можешь мне в этом поверить."
    h "..."
    h "Угу."
    hide vivian smile with dissolve

##################
#День 3 - Среда
##################
    stop music fadeout 1.0
    scene bg dormroom with fade
    "Пора вставать, и я всё ещё устал."
    "Мне удаётся открыть глаза и увидеть, что Вивиан всё ещё спит."
    "Наверное, не стоит ожидать, что она встанет вовремя."
    "Что ж, я просто встану сам."
    "Я даже не буду её будить."
    "Она сама о себе позаботится, да?"
    stop music fadeout 1.0
    play music viviantheme
    v "Ты ведь не уйдёшь без меня, правда?"
    h "Эм, есть причина, по которой мы должны быть вместе?"
    v "Мы же партнёры, нет?"
    v "Партнёры делают что-то вместе."
    v "Включая три «с»."
    v "Сон, душ и секс."
    h "...Думаю, это не те три «с»."
    h "И всё это запрещено правилами школы."
    v "Я не говорила, что мы будем делать это в кампусе."
    h "Мне неинтересно делать с тобой всё это дерьмо."
    v "Я думала, это мечта каждого парня...?"
    h "Какой ты меня извращенцем считаешь...?"
    v "Не думай, что я не замечаю."
    v "Я могу сказать, что ты тоже извращенец."
    h "...Ну, может я и есть, но я не настолько, как ты!"
    v "Как разочаровывает."
    h "Почему разочаровывает?"
    v "Не бери в голову."
################################################################################
    scene bg cafeteria with fade
    "Время завтрака."
    h "Не знаю, как ты продолжаешь это делать."
    show censoredplate with dissolve
    show vivian smile with dissolve
    v "Это просто требует много мастерства."
    hide censoredplate with dissolve
    h "Разве нужно много мастерства, чтобы быть извращенкой в столовой?"
    show vivian dirty with dissolve
    v "Ты завидуешь моему таланту?"
    h "Не особо."
    h "Это совершенно бесполезный навык."
    show vivian annoyed with dissolve
    v "Эй, я могу когда-нибудь им воспользоваться..."
    h "Да, для [[ЦЕНЗУРА]."
    hide vivian annoyed with dissolve
    show anima curious with dissolve
    a "Давайте, вы двое."
    show anima normal with dissolve
    a "Такой разговор неуместен при Скаут."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "Но мы же одного возраста..."
    h "Ладно."
    h "Так вы двое ладите?"
    hide scout pout with dissolve
    show anima normal with dissolve
    a "Вроде ладим."
    show anima curious with dissolve
    a "А вы двое?"
    h "Можем поменяться партнёрами?"
    hide anima curious with dissolve
    show vivian annoyed with dissolve
    v "Эй!"
    hide vivian annoyed with dissolve
    show anima normal with dissolve
    a "Прости, но я не думаю, что смогу отдать Скаут."
    show anima happy with dissolve
    a "Она слишком милая!"
    "Она наклоняется и обнимает Скаут."
    hide anima happy with dissolve
    show scout pout with dissolve
    s "Отпусти меня."
    hide scout pout with dissolve
    show vivian smile with dissolve
    v "Мы не можем поменять партнёров, так что ты застрял со мной."
    h "Как неудачно."
    show vivian annoyed with dissolve
    v "Ты козёл."
    h "Тч."
    hide vivian annoyed with dissolve
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music teacher
    "Мы снова в классе."
    "Нужно бороться с желанием уснуть..."
    t "У меня особое задание для всех вас."
    t "Вы будете работать со своим назначенным партнёром."
    t "Вместе вы вдвоём проведёте исследование."
    t "Выберите одну из тем, которые я вывесил на доске."
    t "Некоторые из них были предложены мне вчера."
    t "Мне пришлось отклонить пару."
    t "Так что... мы не будем изучать ничего сексуального и ничего, связанного со смертью."
    show anima angry with dissolve
    a "Это чушь!"
    hide anima angry with dissolve
    show vivian annoyed with dissolve
    v "Какого чёрта!?"
    hide vivian annoyed with dissolve
    t "Закройте свои бесконечные чёртовы рты."
    v "..."
    t "Хорошо, есть вопросы?"
    t "Нет?"
    t "Отлично."
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music viviantheme
    show vivian normal with dissolve
    v "Итак, у тебя есть какие-нибудь идеи?"
    h "Для чего?"
    show vivian sad with dissolve
    v "Для задания, дура."
    h "...Это было лишнее."
    h "И нет, я пока не знаю."
    show vivian dirty with dissolve
    v "Что насчёт [[ЦЕНЗУРА]...?"
    h "Нам уже сказали, что такого делать нельзя..."
    show vivian laugh with dissolve
    v "Можем всё равно?"
    h "Нет, мы должны быть нормальными."
    h "Если мы будем делать что захотим, наши оценки пострадают."
    show vivian normal with dissolve
    v "Что для тебя важнее: мои оценки или твои?"

menu:
    "Мои (очевидно)":
        jump mineduh

    "Твои, конечно":
        jump yoursofcourse

    "Обе важны":
        jump bothareimportant

label mineduh:
    $ VivianBadPoints += 1
    h "Мне на самом деле плевать на твои."
    h "Меня просто волнует, что это повлияет на мою собственную оценку."
    show vivian annoyed with dissolve
    v "...Ты мудак."
    jump vivgradequestion

label yoursofcourse:
    h "Очевидно, твои важны."
    show vivian laugh with dissolve
    v "Почему тебя больше волнует моя оценка, чем твоя?"
    h "А почему не должна?"
    show vivian normal with dissolve
    v "Ты странный."
    jump vivgradequestion

label bothareimportant:
    $ VivianPoints += 1
    h "Обе наши оценки важны."
    h "Просто если кто-то из нас сделает что-то неправильно, пострадает и другой."
    h "Я не хотел бы так поступать с тобой, и серьёзно надеюсь, ты не поступишь так со мной."
    show vivian normal with dissolve
    v "..."
    jump vivgradequestion

label vivgradequestion:
    show vivian smile with dissolve
    v "Ладно, я отнесусь к этому серьёзно."
    h "Хорошо."
    show vivian normal with dissolve
    v "Так что нам делать?"
    h "Что ж, давай подумаем..."
    show vivian smile with dissolve
    v "Как думаешь, автор был слишком ленив, чтобы придумать, что это за темы?"
    h "Понятия не имею, о чём ты."
    h "В любом случае, давай работать, ладно?"
    show vivian normal with dissolve
    v "Понял."
    hide vivian normal with dissolve
################################################################################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music calm
    "Мы вдвоём в нашей комнате делаем исследование."
    "И Вивиан оказалась намного продуктивнее, чем я думал."
    "Думаю, даже она серьёзно относится к школьной работе."
    "...Думаю, быть извращенкой — это не вся её суть."
    show vivian normal with dissolve
    v "О чём думаешь?"
    h "Ни о чём."
    show vivian laugh with dissolve
    v "Ты ведь не влюбился в меня?"
    h "Тч. Мечтай."
    hide vivian laugh with dissolve
    "Мы немного болтаем во время работы."
    "Мы не говорим ничего важного, но впервые она меня не раздражает."
    "Кто знает? Может, у нас действительно что-то получится."
    "Просто нужно немного поработать над этим."
    show vivian normal with dissolve
    v "Ты вообще работаешь?"
    h "О, прости."
    h "Я вернусь к работе."
    show vivian dirty with dissolve
    v "Ты мечтал о том, где меня потрогать?"
    h "Нет."
    show vivian smile with dissolve
    v "Я позволю тебе потрогать, если хочешь."
    h "Я отказываюсь."
    show vivian normal with dissolve
    v "С тобой скучно, [player_name]."
    h "А ты странная, Вивиан."
    hide vivian normal with dissolve
    scene bg dormroomnight with dissolve
    "Мы работаем над исследованием до поздней ночи."
    "А потом засыпаем прямо посреди работы."
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music cloudy
    "Я открываю глаза."
    "Середина ночи."
    "Эх, сколько я был без сознания?"
    "Я осматриваюсь и нахожу Вивиан на полу."
    h "Эй."
    v "...Ммм?"
    v "О, что мы делаем?"
    v "...На полу..."
    h "Ничего непристойного, если ты это имеешь в виду."
    h "Давай. Пошли спать."
    show vivian laugh with dissolve
    v "О, что это?"
    h "Мы спим в своих кроватях, дура."
    show vivian sad with dissolve
    v "Ты просто не дашь мне повеселиться, да?"
    h "Заткнись."
    "Я веду её к кровати."
    hide vivian sad with dissolve
    h "Что ж, спокойной ночи."
    v "Ты уверен, что не хочешь поспать со мной?"
    h "Опять. Я пас."
    h "Я совершенно не заинтересован."
    h "Поспи немного."
    h "А утром обратись за помощью."
    v "...Спокойной ночи."

#################
#День 4 - Четверг
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Ещё одно утро."
    "Медленно открываю глаза."
    "Похоже, Вивиан всё ещё в кровати."
    "Интересно... стоит ли её будить?"

menu:
    "Разбудить Вивиан по-доброму":
        jump wakevivianupnicely

    "Разбудить Вивиан грубо":
        jump wakevivianuprudely

    "Она встанет сама":
        jump shewillgetherselfup

label wakevivianupnicely:
    $ VivianPoints += 1
    "Думаю, это было бы правильным поступком."
    "После того как я встал с кровати и надел одежду, я подхожу к её кровати."
    h "Утро."
    v "Утро?"
    h "Да."
    h "Так что ты можешь встать когда-нибудь в этом году."
    v "Ладно, дай мне час."
    h "Я бы предпочёл несколько минут."
    v "Я буду готова как только смогу, ладно?"
    jump decisiontowakevivup

label wakevivianuprudely:
    $ VivianBadPoints += 1
    "Наверное, мне стоит попытаться её разбудить."
    "После того как я встал с кровати и надел одежду, я подхожу к её кровати."
    h "ДОБРОЕ УТРО!!!"
    v "ААА!"
    v "Какого чёрта это было!?"
    h "Просто хотел тебя разбудить."
    v "Не обязательно было так громко..."
    h "Я думал, ты не услышишь, если я буду тихим."
    v "Просто иди. Я встану через минутку."
    jump decisiontowakevivup

label shewillgetherselfup:
    "Вивиан уже достаточно взрослая, чтобы встать самой."
    "Я же не нянька ей, в конце концов."
    "Я встаю с кровати и надеваю одежду."
    "Интересно, стоит ли мне подождать, пока она проснётся."
    "Она, наверное, разозлится, если я уйду без неё."
    v "[player_name]?"
    h "Я всё ещё здесь."
    v "Уже утро?"
    h "Да, утро."
    v "Чёрт. Я хотела ещё поспать."
    h "Ты можешь поспать сегодня вечером."
    v "Я буду готова через минутку."
    jump decisiontowakevivup

label decisiontowakevivup:
################################################################################
    scene bg cafeteria with fade
    show anima curious with dissolve
    a "У вас двоих всё нормально с заданием?"
    h "У нас дела идут намного лучше, чем я ожидал."
    h "Кто бы мог подумать, что Вивиан на самом деле трудолюбивая..."
    hide anima curious with dissolve
    show vivian annoyed with dissolve
    v "Это что, должно было значить!?"
    show vivian sad with dissolve
    v "Во мне есть нечто большее, чем просто быть похотливой всё время, знаешь ли?"
    hide vivian sad with dissolve
    show anima surprised with dissolve
    a "Серьёзно? Я думала, это вся твоя суть."
    hide anima surprised with dissolve
    show vivian annoyed with dissolve
    v "Заткнись, ты!"
    hide vivian annoyed with dissolve
    show scout pout with dissolve
    s "Ещё слишком рано, чтобы вы так шумели..."
    hide scout pout with dissolve
################################################################################
    stop music fadeout 1.0
    scene bg dormroomnight with fade
    "Мы с Вивиан снова в нашей комнате."
    "Вместе мы делаем огромный прогресс."
    "Я очень уверен, что мы закончим вовремя."
    "Оба работаем до поздней ночи, а потом ложимся спать."

################
#День 5 - Пятница
################
    scene bg dormroom with fade
    play music viviantheme
    "Утро."
    v "Доброе утро, [player_name]!"
    h "Ты уже встала?"
    v "О, нет. Я всё ещё в кровати."
    h "О."
    v "Мне нужна помощь."
    h "Почему?"
    v "Я не могу встать."
    h "Ты правда собираешься быть такой ленивой сегодня?"
    v "...Ага."
    h "Дай мне минуту."
    "Я выбираюсь из кровати, надеваю одежду и иду к её кровати."
    play sound thudhard
    "Я хватаю её за руку и поднимаю, и мы падаем."
    "Внезапно она оказывается на мне."
    v "Ого. Как это произошло?"
    play sound heartbeat
    "Моё сердце колотится."
    h "Это твоя вина, знаешь ли?"
    v "Что ты имеешь в виду?"
    h "Если бы ты не заставила меня сделать это, мы бы не оказались в такой передряге."
    v "Но разве тебе сейчас не хорошо?"
    h "Не делай предположений."
    v "Но предположения — это весело."
    h "Пожалуйста, прекрати."
    h "И слезь с меня уже."
    "Она встаёт."
    v "С тобой совершенно не весело, [player_name]."
    h "..."
    stop sound fadeout 1.0
################################################################################
    scene bg cafeteria with fade
    show anima curious with dissolve
    a "С тобой что-то случилось?"
    h "Нет, ничего."
    hide anima curious with dissolve
    show vivian dirty with dissolve
    v "Мы боролись... без одежды."
    h "Нет, мы не боролись!"
    h "Не выдумывай!"
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Тебе не было бы холодно?"
    h "Не бери в голову. Это была ложь."
    show scout surprised with dissolve
    s "Так это была ложь?"
    hide scout surprised with dissolve
    show vivian smile with dissolve
    v "Нет, я никогда не вру."
    hide vivian smile with dissolve
    show scout normal with dissolve
    s "Так это была правда."
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Определённо ложь, Скаут."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "О."
    show scout pout with dissolve
    s "Пожалуйста, не ври. Лгать — это плохо."
    hide scout pout with dissolve
    show vivian normal with dissolve
    v "Верно."
    hide vivian normal with dissolve
    show anima curious with dissolve
    a "Так как у вас дела с заданием?"
    h "Думаю, мы почти закончили."
    hide anima curious with dissolve
    show scout pout with dissolve
    s "Я бы почти закончила, если бы Анима перестала бездельничать всё время."
    h "Я бы поменялся с тобой и Вивиан местами, если бы мог."
    hide scout pout with dissolve
    show vivian annoyed with dissolve
    v "Почему ты такой?"
    h "Почему ты такая?"
    hide vivian annoyed with dissolve
################################################################################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Учебный день закончился."
    "Мы снова в нашей комнате."
    "Удивительно, но нам особо нечего делать."
    "Я знал, что мы почти закончили, но вау, это было почти ничего."
    h "Мы уже закончили?"
    show vivian smile with dissolve
    v "Похоже на то."
    h "Что ж, что нам теперь делать?"
    show vivian dirty with dissolve
    v "Есть много вещей-"
    h "Желательно ничего непристойного."
    show vivian normal with dissolve
    v "Что ж, у меня нет идей."
    h "Ты безнадёжна."
    hide vivian normal with dissolve

#################
#День 6 - Суббота
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music weekend
    "Выходные наконец-то наступили."
    "Я так рад, что у нас наконец-то есть выходной от школы."
    "Интересно, как мне провести сегодняшний день."
    "Я медленно встаю и одеваюсь."
    "Вивиан вскоре присоединяется."
    h "Доброе утро."
    show vivian smile with dissolve
    v "Утро."
    h "Похоже, ночью ты не так шумела."
    show vivian normal with dissolve
    v "Даже я устаю от этого."
    h "Серьёзно?"
    show vivian sad with dissolve
    v "Да. Я не только это, знаешь ли?"
    "Если подумать, мы не так уж долго вместе."
    "Что значит, я на самом деле не знаю её хорошо."
    h "Эй, Вивиан?"
    show vivian normal with dissolve
    v "Что?"
    h "Почему бы нам... не сделать что-нибудь вместе?"
    show vivian smile with dissolve
    v "Ты приглашаешь меня на свидание?"
    h "Не делай это странным."
    h "Я не прошу тебя стать моей девушкой или что-то в этом роде."
    h "...Я просто хочу провести с тобой время."
    show vivian normal with dissolve
    v "Что ты имеешь в виду?"
    h "Я не знаю. Я не задумывался так далеко."
    show vivian laugh with dissolve
    v "Что ж, я знаю несколько мест, куда можно пойти."
    show vivian normal with dissolve
    v "Торговый центр неподалёку, аркада, кафе и парк."
    show vivian smile with dissolve
    v "Куда бы ты хотел пойти?"

menu:
    "Пойти в парк":
        jump gototheparkwithvivian

    "Пойти в кафе":
        jump gotoacafewithvivian

    "Пойти за покупками":
        jump goshoppingwithvivian

    "Пойти в аркаду":
        jump gotoarcadewithvivian

label gototheparkwithvivian:
    h "Почему бы нам не пойти в парк?"
    h "Думаю, было бы неплохо провести время на свежем воздухе."
    show vivian normal with dissolve
    v "Ладно."
    hide vivan normal with dissolve
    scene bg park with fade
    stop music fadeout 1.0
    play music doingstuff
    "Мы вдвоём идём в ближайший парк."
    "Когда мы приходим, там не так много людей."
    show vivian smile with dissolve
    v "Что ж, мы на месте."
    show vivian normal with dissolve
    v "Что ты хочешь делать?"
    h "Не знаю."
    show vivian smile with dissolve
    v "Давай найдём, где сесть."
    hide vivian smile with dissolve
################################################################################
    scene bg park with fade
    "Мы вдвоём сидим на скамейке и просто разговариваем."
    show vivian dirty with dissolve
    v "Ты уверен, что не хочешь их потрогать?"
    h "Мы на публике."
    show vivian laugh with dissolve
    v "И что?"
    h "Я не хочу, чтобы мы пугали людей."
    show vivian smile with dissolve
    v "Но здесь никого нет."
    h "Это не делает это нормальным."
    show vivian smile with dissolve
    v "Ладно, может потом."
    h "Я бы предпочёл никогда."
    "Она просто смеётся."
    "Пока мы разговариваем, я понимаю, что мне действительно нравится."
    "Может, Вивиан не так уж плоха..."
################################################################################
    play sound walkingoutside
    scene bg park with fade
    "Теперь мы гуляем по парку."
    stop sound fadeout 1.0
    show vivian smile with dissolve
    v "Я хорошо провела время."
    show vivian dirty with dissolve
    v "Давай как-нибудь повторим."
    h "Угу."
    hide vivian dirty with dissolve
    jump endofviviandate

label gotoacafewithvivian:
    h "Хочу пойти в кафе."
    h "А ты?"
    show vivian normal with dissolve
    v "Ладно."
    hide vivian normal with dissolve
################################################################################
    scene bg cafe with fade
    stop music fadeout 1.0
    play music bartheme
    "Здесь очень мало людей."
    h "Не ожидал, что здесь будет так пусто."
    h "Что ж... давай найдём место."
    "Оба садимся за столик."
    h "Эм... что думаешь о школе?"
    show vivian normal with dissolve
    v "Нормально."
    h "..."
    show vivian sad with dissolve
    v "Что?"
    h "Я думал, ты скажешь что-нибудь непристойное."
    show vivian annoyed with dissolve
    v "Это всё, чем я для тебя являюсь?"
    h "Ну, не было ещё дня, чтобы ты не сказала или не сделала что-нибудь непристойное."
    show vivian normal with dissolve
    v "Я могу иногда быть серьёзной."
    h "Очень на это надеюсь."
    h "Не знаю, выдержу ли я тебя, если ты будешь такой 24/7."
    hide vivian normal with dissolve
################################################################################
    "Мы получаем еду, едим, а потом уходим."
    jump endofviviandate

label goshoppingwithvivian:
    h "Давай пойдём за покупками."
    show vivian laugh with dissolve
    v "Тебе нравится шоппинг?"
    show vivian dirty with dissolve
    v "Хочешь помочь мне выбрать одежду?"
    h "Я не это имел в виду."
    h "Просто думал, может, найдём что-то, что понравится хотя бы одному из нас."
    hide vivian dirty with dissolve
################################################################################
    scene bg mall with fade
    stop music fadeout 1.0
    play music shopping
    "В итоге мы идём в торговый центр."
    show vivian smile with dissolve
    v "Что ж, куда пойдём сначала?"
    h "Куда угодно, где на нас не будут пялиться."
    show vivian dirty with dissolve
    v "Так ты не хочешь помочь мне примерить одежду?"
    show vivian laugh with dissolve
    v "Я дам тебе увидеть всё..."
    h "Давай не надо."
    show vivian normal with dissolve
    v "Тч. Ладно."
    h "Ладно, давай осмотримся."
    hide vivian normal with dissolve
    "Мы ходим по всему торговому центру с Вивиан."
    "Интересно, думает ли кто-нибудь здесь, что мы пара."
    "Вряд ли такое когда-нибудь случится."
    "В конце концов Вивиан находит то, что хочет."
    "Это... грязная манга."
    h "Серьёзно?"
    show vivian smile with dissolve
    v "Да."
    show vivian laugh with dissolve
    v "Круто, правда?"
    h "Мне от этого не по себе."
    show vivian normal with dissolve
    v "..."
    h "Ладно."
    hide vivian normal with dissolve
    "Нерешительно, я покупаю это для неё, прежде чем мы уходим из торгового центра."
    jump endofviviandate

label gotoarcadewithvivian:
    h "Как насчёт аркады?"
    h "Я давно ни во что не играл."
    show vivian normal with dissolve
    v "Думаешь, сможешь меня победить?"
    h "Не знаю."
    show vivian laugh with dissolve
    v "Не могу дождаться, чтобы надрать тебе зад."
    hide vivian laugh with dissolve
################################################################################
    scene bg arcade with fade
    stop music fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/game_center.mp3", loop=True)
    play music gaming
    "Вместе мы заходим в аркаду."
    show vivian smile with dissolve
    v "Во что хочешь поиграть сначала?"
    h "Не знаю. Здесь много всего."
    show vivian dirty with dissolve
    v "Как насчёт этой?"
    h "Выглядит непристойно."
    h "Почему тебя так привлекает всё это?"
    show vivian smile with dissolve
    v "Можем сыграть во что-нибудь другое, если тебе некомфортно."
    "Почему мне кажется, что она в будущем попытается заставить меня смотреть с ней порно?"
    hide vivian smile with dissolve
    stop sound fadeout 1.0
################################################################################
    scene bg arcade with fade
    "Вместо того чтобы играть в то, что изначально хотела Вивиан, мы заканчиваем тем, что играем в головоломку."
    "Я очень сосредоточен на своей стороне экрана."
    "Затем бросаю взгляд и вижу... Вивиан на самом деле не так уж плоха в этом."
    "Интересно, стоит ли мне стараться меньше?"
    "Может, она сможет не отставать."
    "Я выиграл."
    show vivian normal with dissolve
    v "Чёрт. Я э-э, не была готова?"
    h "Тогда давай ещё раз."
    hide vivian normal with dissolve
################################################################################
    scene bg arcade with fade
    "Пока мы продолжали играть, мы шли то наравне."
    "Я бы выиграл раунд, а затем Вивиан выиграла бы следующий."
    show vivian smile with dissolve
    v "Чёрт. Ты намного лучше в этом, чем я думал."
    h "Я не совсем знал, чего от тебя ожидать, но ты тоже неплоха."
    hide vivian smile with dissolve
################################################################################
    scene bg arcade with fade
    show vivian normal with dissolve
    v "Не могу поверить, что в итоге мы сыграли вничью."
    h "Мы можем когда-нибудь сыграть ещё раз, ладно?"
    show vivian laugh with dissolve
    v "Я определённо надраю тебе зад в следующий раз!"
    h "Угу."
    show vivian smile with dissolve
    v "Пойдём."
    hide vivian smile with dissolve
    jump endofviviandate

label endofviviandate:
    scene bg waytoschoolrain
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    stop music fadeout 1.0
    play music rainingtheme
    "Начался дождь."
    show vivian normal with dissolve
    v "Надо было взять зонт."
    h "...Я не думал, что будет дождь."
    show vivian annoyed with dissolve
    v "Тч. Эти чёртовы прогнозы погоды никогда не точны."
    h "Я... вообще-то не обращаю на них внимания."
    show vivian normal with dissolve
    v "Хорошо, что ты не обращаешь."
    show vivian smile with dissolve
    v "Ты бы зря тратил время, если бы делал это."
    h "Что ж, нам лучше зайти внутрь, пока мы не промокли."
    show vivian normal with dissolve
    v "Ага."
    play sound car_rain
    play sound bigsplash
    "Сразу после этого я чувствую, как меня обрызгивает."
    stop sound fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    h "Ах, чёрт."
    show vivian laugh with dissolve
    v "Тебе, наверное, не стоило ходить так близко к дороге."
    "По крайней мере, не она меня обрызгала."
    show vivian dirty with dissolve
    v "Не могу поверить, что машина тебя намочила."
    show vivian smile with dissolve
    v "Теперь я вижу, что тебе нравится."
    h "Зачем ты делаешь вещи хуже?"
    show vivian dirty with dissolve
    v "Обещаю, я не буду осуждать твою фетиш."
    h "Это, наверное, потому что у тебя есть каждая фетиш в мире."
    show vivian normal with dissolve
    v "У меня не все они."
    show vivian sad with dissolve
    v "Некоторые из них действительно отвратительны, знаешь ли?"
    h "Значит, ты не отрицаешь, что у тебя их много?"
    show vivian normal with dissolve
    v "Я правда не могу."
    h "Я никогда не встречал девушку, которая бы так спокойно говорила о таком."
    h "Большинство знакомых просто были бы в ужасе."
    show vivian laugh with dissolve
    v "Ты правда думаешь, что я разговаривал с девушками до того, как поступил сюда?"
    h "Эй, это не значит, что мы были друзьями или что-то такое."
    h "И я даже ни с кем не встречался."
    show vivian normal with dissolve
    v "Не забывай. Мы поступили в нашу школу, потому что у нас не было друзей."
    h "Это правда."
    show vivian sad with dissolve
    v "Но если серьёзно... чья это была идея создать такую школу?"
    h "Есть проблема?"
    show vivian normal with dissolve
    v "Мне это кажется странным. В чём смысл?"
    show vivian sad with dissolve
    v "Я бы не ожидала, что школа будет заботиться о чём-то подобном."
    h "Да, они сказали, что хотят, чтобы каждый из нас ушёл хотя бы с одним другом."
    show vivian normal with dissolve
    v "Так, [player_name]... мы друзья?"

menu:

    "Конечно":
        jump ofcourseweare

    "Как ты думаешь?":
        jump whatdoyouthink

    "Конечно нет!":
        jump ofcoursenot

label ofcourseweare:
    $ VivianPoints += 1
    h "Конечно."
    h "Мы не могли бы ими не быть."
    show vivian smile with dissolve
    v "Спасибо."
    jump areharoldandvivfriends

label whatdoyouthink:
    h "Как ты думаешь?"
    h "Мы проводим время вместе."
    show vivian smile with dissolve
    v "Думаю, тогда да."
    jump areharoldandvivfriends

label ofcoursenot:
    $ VivianBadPoints += 1
    h "Конечно нет!"
    "Я не уверен, что хочу, чтобы мы были друзьями."
    show vivian sad with dissolve
    v "[player_name]. Нет причин, по которым мы не можем начать сейчас."
    h "...Думаю, да."
    jump areharoldandvivfriends

label areharoldandvivfriends:
    show vivian normal with dissolve
    v "Знаешь, ты можешь просто звать меня Вив, если хочешь."
    show vivian smile with dissolve
    v "Так меня обычно зовёт Анима."
    h "Угу."
    "Думаю, в этой девушке действительно есть нечто большее, чем её вульгарная личность..."
    hide vivian smile with dissolve
    stop sound fadeout 1.0
################################################################################
    scene bg outsidedorm with fade
    stop music fadeout 1.0
    play music raincleared
    "Поговорив какое-то время, мы добираемся до общежитий."
    show anima surprised with dissolve
    a "О, что случилось с [player_name]?"
    hide anima surprised with dissolve
    show vivian dirty with dissolve
    v "Его обрызгала машина."
    show vivian laugh with dissolve
    v "О, подожди. Разве я не должна была делиться твоей фетишью со всеми?"
    h "Это не фетиш."
    hide vivian laugh with dissolve
    show anima normal with dissolve
    a "...Тебе не стоит ходить так близко к дороге."
    hide anima normal with dissolve
    show scout surprised with dissolve
    s "Так, [player_name] любит машины?"
    h "Нет!"
    hide scout surprised with dissolve
    show anima happy with dissolve
    a "Это была шутка. Вив просто ведёт себя как Вив."
    hide anima happy with dissolve
    show scout normal with dissolve
    s "...О."
    hide scout normal with dissolve
################################################################################
    scene bg cafeteria with fade
    "Мы вчетвером едим вместе."
    "Прошло почти неделя, но я начинаю к этому привыкать."
    "Я правда рад, что эти трое — мои друзья."
    show vivian normal with dissolve
    v "Хватит пялиться на мою грудь."
    h "Я не пялюсь!"
    h "Я просто думал, вот и всё."
    show vivian laugh with dissolve
    v "О моей груди?"
    h "Нет!"
    h "Почему ты всегда делаешь вещи хуже?"
    show vivian smile with dissolve
    v "Потому что я такая, какая есть."
    h "Ты опять."
    show vivian dirty with dissolve
    show censoredplate with dissolve
    v "Ты завидуешь моему [[ЦЕНЗУРА]?"
    hide censoredplate with dissolve
    h "Не особо."
    h "Меня всё ещё удивляет, как это вообще возможно."
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Я всё ещё голодна."
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "Но ты только что съела три порции!"
    "Она уже съела три порции!?"
    hide anima surprised with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music viviantheme
    show vivian dirty with dissolve
    v "В моей кровати полно места."
    h "Мне и в своей хорошо, ладно?"
    show vivian normal with dissolve
    v "С тобой совершенно не весело."
    h "Прости, что не хочу делать ничего непристойного."
    show vivian smile with dissolve
    v "Так кто тебе нравится больше всех?"
    h "Что ты имеешь в виду?"
    show vivian laugh with dissolve
    v "Мы же друзья, правда?"
    h "Ну, да, но..."
    show vivian normal with dissolve
    v "Так... рассказывай."
    show vivian smile with dissolve
    v "В кого ты влюблён?"
    h "Я ни в кого не влюблён."
    h "К тому же, единственные девушки, которых я здесь знаю — это ты, Анима и Скаут."
    h "Сложно представить, что я заинтересован в ком-то из вас."
    show vivian sad with dissolve
    v "Оу, теперь мне нечем сплетничать..."
    h "Ты из тех людей, которые сливают чужие секреты, да?"
    show vivian laugh with dissolve
    v "Например, о твоей автомобильной фетиш?"
    h "У меня нет автомобильной фетиши!"
    show vivian dirty with dissolve
    v "Но машина же тебя намочила!"
    h "Это потому что она проехала по луже."
    h "И что ж... я был слишком близко к дороге."
    show vivian smile with dissolve
    v "Но если тебе нравятся машины, есть одна компьютерная игра, которую я могу тебе показать."
    h "Зная тебя, это наверняка что-то очень странное."
    show vivian dirty with dissolve
    v "Что странного в... [[ЦЕНЗУРА]?"
    h "..."
    h "Я иду спать."
    h "В свою кровать."
    show vivian smile with dissolve
    v "Могу я присоединиться к тебе?"
    h "Нет. Спи в своей."
    hide vivian smile with dissolve

################
#День 7 - Воскресенье
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Ещё одно утро."
    "По крайней мере, сегодня нет уроков."
    "Я медленно выбираюсь из кровати."
    "Вивиан ещё не встала."
    v "Ты ведь не уйдёшь без меня, правда?"
    h "Что, будешь скучать без меня?"
    v "Тч. Я не от тебя завишу."
    h "Слушай. Мы можем сегодня вместе погулять, если хочешь, ладно?"
################################################################################
    scene bg cafeteria with fade
    show anima curious with dissolve
    a "Так о чём думаешь?"
    h "Ни о чём, на самом деле."
    hide anima curious with dissolve
    show vivian normal with dissolve
    v "..."
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "Что-то не так?"
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "О, нет. Всё нормально."
    show vivian smile with dissolve
    v "Просто думаю, как всё это здорово."
    hide vivian smile with dissolve
    show scout normal with dissolve
    s "Что здорово?"
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Просто... быть со всеми вами."
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "..."
    show scout smile with dissolve
    s "Да."
    show scout normal with dissolve
    s "...Ещё."
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "Ты ещё не закончила есть?"
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "Всё ещё голодна."
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "Но ты уже вставала семь раз!"
    "Я даже не видел, чтобы она хоть раз вставала!"
    hide anima surprised with dissolve
################################################################################
    scene bg lounge with fade
    stop music fadeout 1.0
    play music goingout
    "В итоге я провёл день с Вивиан."
    "Даже если она время от времени отпускает грязные шуточки, всё равно приятно."
    show vivian dirty with dissolve
    v "Мои глаза здесь."
    h "..."
    h "Я не смотрю на твою грудь."
    show vivian smile with dissolve
    v "Позволь мне смутить тебя хоть раз."
    h "После истории с машиной, думаю, хватит."
    show vivian normal with dissolve
    v "Да ладно..."
    h "Нет."
    hide vivian normal with dissolve
################################################################################
    scene bg outsidedorm with fade
    "Я раньше особо не думал об этом, но эта школа на самом деле довольно хорошая."
    "Не считая всех тех частей, где нужно учиться."
    "Вот это отстой."
    show vivian smile with dissolve
    v "Я рада, что сюда поступила."
    h "Хм?"
    show vivian normal with dissolve
    v "Если бы не это, я бы не встретила тебя и остальных."
    h "О."
    h "Да."
    hide vivian normal with dissolve
################################################################################
    stop music fadeout 1.0
    scene bg hallway with fade
    "Сегодня был хороший день."
    "Не вижу, что может пойти не так."
    play sound thudhard
    "Я спотыкаюсь и падаю, а Вивиан вскоре падает следом."
    stop music fadeout 1.0
    play music badfeeling
    h "Знаешь, ты можешь слезть с меня в любой момент..."
    show vivian normal with dissolve
    v "Верно..."
    play sound heartbeat
    "Моё сердце... не останавливается..."
    show vivian dirty with dissolve
    v "О, ты возбуждён?"
    h "..."
    stop sound fadeout 1.0
    t "Что вы двое делаете?"
    "Чёрт."
    "Вивиан быстро встаёт."
    show vivian normal with dissolve
    v "Мы просто споткнулись и упали."
    t "Я знаю, что сказал, что хочу, чтобы вы двое поладили, но это уже слишком, нет?"
    show vivian sad with dissolve
    v "Это был несчастный случай."
    t "Когда вы за пределами кампуса, вы двое можете делать что хотите, но пока вы здесь, такое поведение запрещено."
    h "Эй, это не то, что мы занимались сексом или чем-то таким."
    h "Мы просто споткнулись и упали. Вот и всё."
    show vivian annoyed with dissolve
    v "И почему нас вообще поселили в одну комнату?"
    show vivian normal with dissolve
    v "В большинстве мест парню и девушке, остающимся наедине, это вообще не разрешили бы!"
    t "Вы двое взрослые и должны понимать, что к чему."
    show vivian annoyed with dissolve
    v "Вы не будете слушать, сколько бы мы ни говорили, что мы ничего плохого не делали, да?"
    t "..."
    t "Завтра вы двое будете помогать с подготовкой к школьному фестивалю."
    show vivian sad with dissolve
    v "Почему?"
    t "Вам нужно усвоить, что за действия есть последствия."
    h "Он всё равно не будет слушать, что бы мы ни сказали."
    h "Нам просто придётся это вытерпеть."
    show vivian annoyed with dissolve
    v "Это полный отстой."
    t "Помните, фестиваль начинается в четверг, так что у вас будет несколько дней на подготовку."
    h "Отлично..."
    hide vivian annoyed with dissolve

################
#День 8 - Понедельник
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Ещё один учебный день."
    "И сегодня мы с Вивиан должны начать подготовку к школьному фестивалю."
    "И всё из-за нашего маленького инцидента вчера."
    "Ну, я думаю, это выглядело плохо."
    "Но всё же, это был просто несчастный случай."
    "Однако, похоже, мы не можем спорить."
    "Так что всё, что мы можем сейчас сделать — это просто делать то, что нам сказали."
################################################################################
    scene bg schoolside with fade
    show anima curious with dissolve
    a "С вами двумя что-то случилось?"
    hide anima curious with dissolve
    show vivian sad with dissolve
    v "Можно и так сказать."
    hide vivian sad with dissolve
    show scout pout with dissolve
    s "Это было связано с [[ЦЕНЗУРА]?"
    h "Нет, мы ничего такого не делали."
    show scout normal with dissolve
    s "Хорошо. Потому что это отвратительно."
    h "Так что у вас двоих происходит?"
    show scout pout with dissolve
    s "Анима вчера ночью играла с огнём."
    "..."
    show scout sad with dissolve
    s "Она чуть не подожгла лаунж."
    h "Боже..."
    hide scout sad with dissolve
    show anima happy with dissolve
    a "Это не моя вина, что он такой огнеопасный!"
    h "Тебе вообще не стоит играть с огнём в помещении."
    h "Это значит, вы двое тоже будете помогать с подготовкой к фестивалю?"
    show anima angry with dissolve
    a "Ни за что."
    hide anima angry with dissolve
    show scout normal with dissolve
    s "Да."
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Так что из этого?"
    hide vivian normal with dissolve
    show anima happy with dissolve
    a "Никогда!"
    hide anima happy with dissolve
    show scout pout with dissolve
    s "Будем."
    h "Думаю, это значит, что они будут."
    hide scout pout with dissolve
    show anima angry with dissolve
    a "Я не говорила, что буду!"
    show anima surprised with dissolve
    a "Эй, подожди?"
    show anima curious with dissolve
    a "Откуда ты это знаешь?"
    hide anima curious with dissolve
    show vivian sad with dissolve
    v "Мы тоже будем помогать с подготовкой."
    hide vivian sad with dissolve
    show anima curious with dissolve
    a "Так что вы натворили?"
    hide anima curious with dissolve
    show vivian normal with dissolve
    v "...Не переживай об этом."
    hide vivian normal with dissolve
    show anima happy with dissolve
    a "Это только заставит меня волноваться."
    hide anima happy with dissolve
    show vivian annoyed with dissolve
    v "Заткнись."
    hide vivian annoyed with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music daytheme
    "Вот мы и здесь: на улице, готовимся к фестивалю."
    "В смысле, я усердно работаю с Вивиан и Скаут."
    "Анима продолжает убегать с нашими инструментами."
    h "Этой девушке нужен поводок."
    show vivian dirty with dissolve
    v "Только не говори мне, что тебе такое тоже нравится."
    h "Конечно нет!"
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Меньше разговоров. Больше работы."
    h "Э-э, д-да."
    hide scout pout with dissolve
################################################################################
    scene bg schoolside with fade
    t "Вижу, вы трое усердно работаете."
    h "Да. Только мы втроём."
    t "Боже мой. Куда эта девушка убежала?"
    "Думаю, Анима ушла посреди работы и не вернулась..."
    h "Наверное, она ушла куда-то далеко."
    t "Видимо, этого было недостаточно для наказания."
    t "Возможно, нам придётся пригрозить отчислением."
    show vivian normal with dissolve
    v "Разве это не слишком?"
    t "Кто знает...?"
    hide vivian normal with dissolve
################################################################################
    scene bg schoolside with fade
    t "Хорошо, вы можете все остановиться."
    t "Завтра продолжим."
    t "И я удостоверюсь, что Анима действительно поможет."
    show vivian smile with dissolve
    v "Спасибо."
    t "И [player_name], я хотел бы поговорить с тобой немного."
    h "Да, сэр."
    hide vivian smile with fade
    play sound walkingoutside
    "Вивиан и Скаут уходят."
    stop sound fadeout 1.0
    t "Так вы с Вивиан ладите?"
    h "Да."
    t "После вчерашнего инцидента я переживал, что вы слишком уж поладили..."
    h "Это был просто несчастный случай."
    t "Верно..."
    t "Так что ты о ней думаешь?"
    h "Что это должно значить?"
    t "Просто любопытно. Вот и всё."

menu:
    "Мне нравится, что она рядом":
        jump ilikehavingheraround

    "Я не уверен насчёт неё":
        jump iamnotsureabouther

    "Она мне не нравится":
        jump idonotlikeher

    "Кажется, она мне немного нравится...":
        jump ikindalikeher

label ilikehavingheraround:
    $ VivianPoints += 1
    h "Мне нравится, что она рядом."
    h "Трудно представить жизнь без неё."
    t "Рад, что вы двое ладите."
    jump teachaskedfeelsaboutviv

label iamnotsureabouther:
    h "Я правда не уверен."
    h "Она хороший человек, но немного раздражает."
    t "Понимаю."
    jump teachaskedfeelsaboutviv

label idonotlikeher:
    $ VivianBadPoints += 1
    h "Мне всё это не особо нравится."
    t "Что ж, это прискорбно."
    t "Я надеялся, что ты будешь тем, кто ей нужен."
    h "..."
    jump teachaskedfeelsaboutviv

label ikindalikeher:
    $ VivianPoints += 1
    h "Ну, я э-э..."
    h "Да, она мне нравится."
    t "Понимаю."
    jump teachaskedfeelsaboutviv

label teachaskedfeelsaboutviv:
    t "Это всё, что мне действительно нужно было знать."
    t "Ты свободен идти, [player_name]."
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music calm
    show vivian smile with dissolve
    v "Я очень, очень устала."
    h "Хорошо. Тогда, может, мне не придётся слушать твои стоны всю ночь."
    show vivian annoyed with dissolve
    v "Эй, я давно так не делала..."
    h "У нас осталось пара дней до фестиваля."
    h "Как думаешь, мы успеем закончить вовремя?"
    show vivian normal with dissolve
    v "Я правда не знаю."
    show vivian sad with dissolve
    v "Пока Анима ведёт себя как обычно, я не могу быть уверена."
    h "Что ж, ей лучше взяться за ум. Это вернётся и укусит её за задницу."
    show vivian smile with dissolve
    v "Ты выглядишь довольно мотивированным."
    h "Ты тоже."
    show vivian normal with dissolve
    v "Я могу быть серьёзной, когда нужно."
    show vivian laugh with dissolve
    v "Просто я не серьёзна всё время, потому что это было бы скучно."
    h "Понимаю."
    show vivian smile with dissolve
    v "Что ж... спокойной ночи, [player_name]."
    h "Ты спишь в своей кровати, кстати."
    show vivian annoyed with dissolve
    v "Знаю."
    show vivian normal with dissolve
    v "Сколько раз нам ещё придётся вести этот разговор?"
    hide vivian normal with dissolve

#################
#День 9 - Вторник
#################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    show vivian dirty with dissolve
    v "Правда ли, что парни переживают экзистенциальный кризис после мастурбации?"
    h "Как мы вообще дошли до этого разговора?"
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Мы не пришли. Она сама его начала."
    hide scout pout with dissolve
    show vivian smile with dissolve
    v "Ну?"
    h "Без комментариев."
    show vivian dirty with dissolve
    v "Ты мастурбируешь?"
    h "Без комментариев."
    hide vivian dirty with dissolve
    show anima worried with dissolve
    a "Может, поговорим о чём-нибудь другом?"
    hide anima worried with dissolve
    show vivian normal with dissolve
    v "Верно."
    show vivian smile with dissolve
    v "Нам всё ещё нужно готовиться к фестивалю."
    show vivian normal with dissolve
    v "И ты тоже помогаешь в этот раз, Анима..."
    hide vivian normal with dissolve
    show anima angry with dissolve
    a "Знаю."
    show anima worried with dissolve
    a "Меня отчислят, если я не..."
    "Учитель серьёзно пригрозил ей..."
    hide anima worried with dissolve
    show scout normal with dissolve
    s "Это значит, что нельзя убегать с нашими вещами."
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Ладно."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "И не бездельничай."
    hide scout pout with dissolve
    show anima normal with dissolve
    a "Ладно."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "И не-"
    hide scout normal with dissolve
    show anima worried with dissolve
    a "Ладно, я поняла."
    hide anima worried with dissolve
    show scout normal with dissolve
    s "Я всё ещё голодна."
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "...Ты вставала восемь раз!"
    "Она вставала восемь раз? Я видел, как она встала только один раз!"
    hide anima surprised with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music doingstuff
    "К моему удивлению, Анима действительно работает."
    "Она... действительно та же самая девушка?"
    show vivian smile with dissolve
    v "Похоже, мы действительно можем закончить вовремя."
    h "Ага."
    h "Я немного переживал, что Анима всё испортит."
    hide vivian smile with dissolve
    show scout pout with dissolve
    s "Никаких флиртов. Возвращайся к работе."
    hide scout pout with dissolve
    h "А, прости."
    "Мы замолкаем и возвращаемся к работе."
################################################################################
    scene bg schoolside with fade
    show vivian smile with dissolve
    v "Похоже, на сегодня мы закончили."
    hide vivian smile with dissolve
    show scout smile with dissolve
    s "Может, закончим завтра."
    show scout pout with dissolve
    s "Анима, ничего не сломай."
    hide scout pout with dissolve
    show anima angry with dissolve
    a "Тч. Что я для тебя, собака?"
    hide anima angry with dissolve
    show vivian normal with dissolve
    v "Думаю, нам стоит пойти внутрь."
    h "Ага."
    h "...Вы, ребята, идите вперёд."
    show vivian smile with dissolve
    v "...Ладно."
    hide vivian smile with dissolve
    play sound walkingoutside
################################################################################
    scene bg schoolsidebench with fade
    "Я просто провожу время в одиночку, гуляя на улице."
    "Удивительно, как много всего произошло."
    "С тех пор как я сюда попал, у меня появилось три друга."
    "На самом деле, это больше, чем у меня когда-либо было."
    "Когда я так думаю, это на самом деле немного грустно."
    "Вивиан немного раздражает, но она также очень помогает."
    "Анима, хоть и хулиганка, может быть очень мотивированной."
    "А Скаут... она немного милая, когда командует Анимой."
    stop sound fadeout 1.0
    show vivian dirty with dissolve
    v "Думаешь о грязных мыслях?"
    h "Ах! Я думал, ты ушла!"
    show vivian smile with dissolve
    v "Я ушла."
    show vivian normal with dissolve
    v "Но я переживала за тебя."
    show vivian laugh with dissolve
    v "Так ты думаешь о грязных мыслях?"
    h "Нет."
    h "А {i}ты{/i} думаешь о грязных мыслях?"
    show vivian smile with dissolve
    v "Возможно."
    h "Знаешь, большинство людей не признались бы в таком."
    show vivian normal with dissolve
    v "Неужели?"
    h "И с каких пор ты обо мне переживаешь?"
    show vivian smile with dissolve
    v "Я не могу переживать за своего партнёра?"
    show vivian normal with dissolve
    v "Почему ты остался?"
    h "Ничего особенного."
    h "Пойдём."
    hide vivian normal with dissolve

###################
#День 10 - Среда
###################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music calm
    "Мы почти закончили работу."
    h "Не могу поверить, что мы почти закончили."
    show vivian smile with dissolve
    v "Что ж, Скаут присматривала за Анимой."
    show vivian laugh with dissolve
    v "Это объяснило бы, почему она не доставляла неприятностей."
    h "Мне кажется забавным, что Скаут её запугивает."
    hide vivian laugh with dissolve
    show scout normal with dissolve
    s "Вы двое работаете?"
    h "Да, работаем."
    hide scout normal with dissolve
################################################################################
    scene bg schoolside with fade
    show anima happy with dissolve
    a "Наконец-то! Я думала, мы никогда не закончим."
    hide anima happy with dissolve
    show vivian normal with dissolve
    v "Мы бы закончили раньше, если бы ты не валяла дурака в тот день."
    hide vivian normal with dissolve
    show anima angry with dissolve
    a "Это не моя вина, что это так скучно."
    show anima normal with dissolve
    a "И больно."
    show anima happy with dissolve
    a "...И скучно."
    hide anima happy with dissolve
    show scout pout with dissolve
    s "Хватит жаловаться."
    hide scout pout with dissolve
    show anima surprised with dissolve
    a "Когда ты стала моей мамой?"
    hide anima surprised with dissolve
    show scout surprised with dissolve
    s "Хочешь, я буду твоей мамой?"
    hide scout surprised with dissolve
    show anima angry with dissolve
    a "Нет!"
    h "Вы двое, кажется, отлично ладите."
    hide anima angry with dissolve
    show scout surprised with dissolve
    s "Правда?"
    hide scout surprised with dissolve
    show anima surprised with dissolve
    a "..."
    show anima curious with dissolve
    a "А что у вас двоих?"
    show anima happy with dissolve
    a "Вы уже целовались?"
    h "...Что!? Это ещё что?"
    hide anima happy with dissolve
    show vivian normal with dissolve
    v "...Мне неинтересно."
    hide vivian normal with dissolve
    show anima curious with dissolve
    a "Это значит, что ты играешь за другую команду?"
    hide anima curious with dissolve
    show vivian annoyed with dissolve
    v "Нет! Мне просто [player_name]... неинтересен. В этом смысле."
    hide vivian annoyed with dissolve
    show anima normal with dissolve
    a "Угу..."
    h "Может, не будем об этом говорить?"
    show anima happy with dissolve
    a "Звучит неплохо."
    hide anima happy with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Я падаю на кровать, как только мы возвращаемся в нашу комнату."
    show vivian normal with dissolve
    v "Ты серьёзно так устал, да?"
    h "Уверен, ты тоже устала."
    show vivian smile with dissolve
    v "Да, устала."
    "Она тоже падает на мою кровать."
    h "Эм, Вив? Это {i}моя{/i} кровать."
    show vivian laugh with dissolve
    v "Знаю."
    h "Ты не можешь здесь спать."
    show vivian dirty with dissolve
    v "Почему нет?"
    h "Потому что я так сказал."
    show vivian normal with dissolve
    v "Но я не собираюсь ничего делать."
    h "Если ты спишь в моей кровати, я буду спать в твоей."
    show vivian smile with dissolve
    v "Тогда сделай это."
    h "Ты такая странная."
    show vivian laugh with dissolve
    v "Ты тоже."
    show vivian normal with dissolve
    v "Так, [player_name]..."
    h "Что?"
    show vivian smile with dissolve
    v "Давай завтра погуляем на фестивале."
    h "Конечно."
    hide vivian smile with dissolve

##################
#День 11 - Четверг
##################
    scene bg dormroom with fade
    "День фестиваля наступил."
    "Открываю глаза и вижу, что... мы оба отрубились на моей кровати прошлой ночью."
    "Чёрт возьми."
    h "Я же говорил тебе спать в своей кровати."
    show vivian normal with dissolve
    v "Я думала, я говорила, что ты можешь спать в моей, раз я в твоей."
    h "Зачем нам просто перекладываться в кровати?"
    show vivian smile with dissolve
    v "Потому что я первая уснула?"
    "Вообще-то, я не знаю, кто из нас первым отрубился..."
    hide vivian smile with dissolve
################################################################################
    scene bg cafeteria with fade
    show anima curious with dissolve
    a "Так вы двое идёте на свидание?"
    h "Пожалуйста, не говори так. Мы просто друзья."
    hide anima curious with dissolve
    show scout normal with dissolve
    s "Но разве это не то, что называют, когда парень и девушка делают что-то вместе наедине?"
    h "А как это называется, когда две девушки делают что-то вместе или когда два парня делают что-то вместе?"
    h "Обычно люди не думают, что они геи и встречаются друг с другом, да?"
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Хорошая точка."
    hide anima normal with dissolve
    show vivian smile with dissolve
    v "Вы правда думаете, что [player_name] мог бы на самом деле завести девушку?"
    hide vivian smile with dissolve
    show anima happy with dissolve
    a "Нет!"
    hide anima happy with dissolve
    show scout smile with dissolve
    s "Нет."
    "Вау, как больно ранить мою хрупкую мужскую самооценку..."
    show scout normal with dissolve
    s "Я всё ещё голодна."
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Ты всегда голодна."
    hide anima normal with dissolve
    show vivian smile with dissolve
    v "Вот, можешь поесть это."
    play sound glass
    hide vivian smile with dissolve
    show censoredplate with dissolve
    "Вивиан передаёт свою тарелку Скаут."
    show scout surprised with dissolve
    s "Почему она в форме [[ЦЕНЗУРА]?"
    hide censoredplate with dissolve
    show scout pout with dissolve
    s "...Я больше не голодна."
    hide scout pout with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/Japanese_festival1.mp3", loop=True)
    play music schoolevent
    "Думаю, я проведу день с Вивиан."
    h "Так что ты хочешь сделать сначала?"
    show vivian normal with dissolve
    v "Я не уверена."
    show vivian smile with dissolve
    v "Что ты имеешь в виду?"
    h "Мне всё равно."
    show vivian normal with dissolve
    v "Как насчёт того?"
    h "Угу."
    hide vivian normal with dissolve
    stop sound fadeout 1.0
################################################################################
    scene bg schoolside with fade
    "Я хожу по всему кампусу с Вивиан."
    "Мы заходим на несколько стендов и играем в разные игры."
    "У меня было несколько побед и несколько поражений."
    "В конце концов, я потратил на неё много денег."
################################################################################
    scene bg schoolsidebenchnight with fade
    show vivian normal with dissolve
    v "Почему всегда ты тратишь деньги?"
    h "...Просто так захотелось."
    show vivian smile with dissolve
    v "А если {i}я{/i} захочу потратить на тебя?"
    h "..."
    show vivian laugh with dissolve
    v "В смысле, у меня, наверное, денег больше, чем у тебя."
    h "..."
    show vivian normal with dissolve
    v "Почему ты молчишь?"
    h "Потому что я не знаю, что сказать."
    show vivian smile with dissolve
    v "Позволишь мне потратить на тебя хоть раз?"
    h "Я подумаю."
    hide vivian smile with dissolve
################################################################################
    scene bg schoolroofnight with fade
    "Теперь мы наедине на крыше."
    "Честно говоря, я отлично провёл время сегодня."
    "Прошло много времени с тех пор, как я так веселился."
    "Впервые за долгое время я действительно счастлив быть живым."
    stop music fadeout 1.0
    play music happytohavethings
    show vivian smile with dissolve
    v "Я правда рада, что мы встретились."
    h "Хм?"
    show vivian normal with dissolve
    v "Просто говорю, что рада, что ты мой друг."
    show vivian smile with dissolve
    v "У нас были... разногласия, но думаю, мы ладим."
    h "Да."
    h "Я правда рад, что мы оба попали в эту школу."
    h "И думаю, я рад, что мы соседи по комнате."
    show vivian sad with dissolve
    v "До того, как я встретила тебя, мне не с кем было поговорить."
    show vivian normal with dissolve
    v "Я никогда не была счастлива."
    h "Понимаю."
    h "До того, как я попал сюда, у меня не было никого, с кем можно поговорить."
    h "Но это изменилось."
    show vivian normal with dissolve
    v "[player_name]..."
    show vivian smile with dissolve
    v "Я хочу, чтобы мы всегда были друзьями."
    show vivian normal with dissolve
    v "Могу ли я рассчитывать на тебя?"

menu:
    "Мы всегда будем лучшими друзьями":
        jump wewillalwaysbebestfriends

    "Я всегда буду рядом":
        jump iwillalwaysbehere

    "Я постараюсь":
        jump iwilltrytobethere

    "Не могу ничего обещать":
        jump cannotmakeanypromisesviv

label wewillalwaysbebestfriends:
    $ VivianPoints += 1
    h "Мы всегда будем лучшими друзьями."
    show vivian smile with dissolve
    v "..."
    show vivian laugh with dissolve
    v "Надеюсь на это."
    h "Я знаю, что будем."
    show vivian smile with dissolve
    v "Да, ты прав."
    jump willharoldandvivalwaysbefriends

label iwillalwaysbehere:
    $ VivianPoints += 1
    h "Я всегда буду рядом."
    show vivian smile with dissolve
    v "..."
    show vivian normal with dissolve
    v "Не забывай, что я тоже рядом с тобой."
    h "Как будто я мог бы забыть."
    show vivian smile with dissolve
    v "Да..."
    jump willharoldandvivalwaysbefriends

label iwilltrytobethere:
    h "Я постараюсь."
    show vivian sad with dissolve
    v "Думаю, ни в чём в этом мире нельзя быть уверенным."
    h "Это просто печальная правда о жизни."
    show vivian smile with dissolve
    v "Даже если мы перестанем быть друзьями по какой-то причине, надеюсь, ты никогда меня не забудешь."
    h "Обещаю... я никогда не смог бы забыть такую, как ты."
    jump willharoldandvivalwaysbefriends

label cannotmakeanypromisesviv:
    $ VivianBadPoints += 1
    h "Не могу врать."
    h "Я правда не могу ничего обещать."
    show vivian sad with dissolve
    v "Да, мы не можем быть уверены ни в чём, правда?"
    show vivian smile with dissolve
    v "Что ж, если мы перестанем быть друзьями по какой-то причине, пожалуйста, не забывай меня."
    h "Не думаю, что когда-либо смог бы."
    jump willharoldandvivalwaysbefriends

label willharoldandvivalwaysbefriends:
    show vivian normal with dissolve
    v "Спасибо, что провёл со мной день."
    h "Я готов проводить с тобой время в любое время."
    h "У меня всегда будет время для моего лучшего друга."
    show vivian smile with dissolve
    v "[player_name]..."
    "Она... обнимает меня."
    "Это чувство, которое я испытываю прямо сейчас..."
    "Это чувство, которое я никогда не хочу потерять."
    hide vivian smile with dissolve
################################################################################
    stop music fadeout 1.0
    scene bg dormroomnight with fade
    "Когда мы вернулись в нашу комнату, Вивиан мгновенно отрубилась."
    "Так что, как хороший парень, я отнёс её в её кровать и укрыл одеялом."
    v "Спокойной ночи, [player_name]."
    h "О, не говори мне, что ты притворялась..."
    "Сразу после этого она начинает храпеть."
    "Должно быть, она говорила во сне."
    h "Спокойной ночи, Вив."
    h "Увидимся завтра."

################
#День 12 - Пятница
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music viviantheme
    show vivian smile with dissolve
    v "Доброе утро, [player_name]!"
    play sound thudlight
    h "Ах!"
    h "Это за что?"
    show vivian laugh with dissolve
    v "Просто хотела убедиться, что ты не мёртв."
    h "Что ж, я не мёртв."
    h "Почему ты уже встала?"
    h "Обычно я встаю раньше тебя."
    show vivian normal with dissolve
    v "Не знаю."
    show vivian smile with dissolve
    v "Наверное, просто с нетерпением жду, чтобы провести ещё день вместе."
    hide vivian smile with dissolve
################################################################################
    scene bg cafeteria with fade
    "Анимы и Скаут нет в столовой."
    show vivian smile with dissolve
    v "Интересно, поняли ли они свои чувства друг к другу."
    show vivian dirty with dissolve
    v "Они, наверное, сейчас занимаются сомнительными вещами в своей комнате."
    h "Сомневаюсь. Они же не ты, в конце концов."
    show vivian normal with dissolve
    v "Эй, мы ничего странного не делали в {i}нашей{/i} комнате."
    h "Ну, не вместе."
    h "Мне приходилось слушать, как ты дрочишь, много раз."
    show vivian annoyed with dissolve
    v "Почему ты слушаешь?"
    h "Почему {i}ты{/i} так громко стонешь!?"
    hide vivian annoyed with dissolve
    show anima normal with dissolve
    a "Доброе утро, вы двое."
    h "Утро. Где Скаут?"
    show anima happy with dissolve
    a "Она всё ещё спит."
    h "Ты ушла без неё?"
    show anima normal with dissolve
    a "Ну, да."
    show anima happy with dissolve
    a "Она выглядела такой милой, я не хотела её беспокоить."
    h "Но она, наверное, будет чувствовать себя одиноко без тебя."
    show anima normal with dissolve
    a "С ней всё будет в порядке."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "Почему ты ушла без меня?"
    hide scout pout with dissolve
    show anima surprised with dissolve
    a "Ой."
    h "Я же говорил."
    hide anima surprised with dissolve
    "Когда все собираются вместе, завтрак такой же оживлённый, как обычно."
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music schoolevent
    show vivian normal with dissolve
    v "А потом ты попросил меня потереть тебе спину."
    show vivian dirty with dissolve
    v "И я это сделала."
    show vivian normal with dissolve
    v "Ты продолжал говорить и говорить о том, что это сон или что-то в этом роде."
    show vivian laugh with dissolve
    v "Потом ты подрался со всеми остальными в нашей гильдии."
    h "Что за чёрт ты несёшь?"
    show vivian normal with dissolve
    v "Сон, который мне снился прошлой ночью."
    h "Пожалуйста, выкинь из головы мысль о том, что мы вместе купаемся."
    show vivian dirty with dissolve
    v "Оу, разве это тебя не возбуждает?"
    h "Давай просто займёмся чем-нибудь, ладно?"
    show vivian normal with dissolve
    v "...Ладно."
    hide vivian normal with dissolve
################################################################################
    scene bg schoolsidebench with fade
    "Мы занимались многим из того, чем вчера, но хотя бы нам было весело."
    "Теперь мы сидим на скамейке и болтаем."
    show vivian dirty with dissolve
    v "Это облако похоже на [[ЦЕНЗУРА]."
    h "Я вообще так не вижу."
    h "Больше похоже на утку."
    show vivian laugh with dissolve
    v "О. А это похоже на [[ЦЕНЗУРА]."
    h "...Я вижу кошку."
    show vivian smile with dissolve
    v "О, а это-"
    h "Меч."
    show vivian dirty with dissolve
    v "Хех."
    h "Не тот вид меча!"
    hide vivian dirty with dissolve
################################################################################
    play sound walkingoutside
    scene bg schoolsidenight with fade
    "Теперь мы гуляем, разговаривая о разных вещах."
    "Но... что-то на уме у Вивиан."
    stop sound fadeout 1.0
    "Я смотрю и вижу толпу незнакомых взрослых."
    "Подождите... это родители всех?"
    show scout pout with dissolve
    s "А потом она сломала это."
    s_d "Твоя подруга звучит как та ещё штучка."
    show scout smile with dissolve
    s "Да, но она правда хорошая."
    s_d "Рад это слышать."
    "Мужчина гладит дочь по голове."
    hide scout smile with dissolve
    h "Вив?"
    stop music fadeout 1.0
    play music past
    "Она не двигается."
    "Она ничего не говорит."
    h "Эй, что случилось?"
    wo "[player_name]?"
    "Оборачиваюсь и вижу своих родителей."
    h "Что вы двое здесь делаете?"
    h_d "Просто хотели посмотреть, как у тебя дела."
    h_d "Ты завёл друзей?"
    h "Да, троих."
    h "Это-"
    h "..."
    "Вивиан убежала."
    "Что за чёрт?"
    "Думаю, что-то её действительно беспокоит."
    h_m "Что-то случилось?"

menu:
    "Искать Вивиан":
        jump lookforvivian

    "Поговорить с родителями":
        jump talktoparents

    "Солгать родителям":
        jump lietoparents

label lookforvivian:
    $ VivianPoints += 1
    h "Простите, но мне нужно идти."
    h "Это очень важно."
    h_m "Куда ты идёшь?"
    h "Найти мою подругу!"
    play sound running
    "Я убегаю, не оглядываясь."
    "Может, это было немного грубо, но сейчас я слишком переживаю за Вивиан."
    "Куда ты, чёрт возьми, убежала, Вив?"
    stop sound fadeout 1.0
################################################################################
    scene bg schoolroofnight with fade
    "Нахожу её на крыше."
    h "Вот ты где."
    show vivian normal with dissolve
    v "Ты пришёл искать меня?"
    h "Ты мой лучший друг. Конечно."
    show vivian smile with dissolve
    v "Верно."
    h "Так скажи мне, что тебя беспокоит?"
    show vivian sad with dissolve
    v "Думаю, мне стоит тебе рассказать."
    show vivian normal with dissolve
    v "Было бы неправильно держать лучшего друга в неведении."
    show vivian smile with dissolve
    v "Вчера я сказала, что у меня, наверное, денег больше, чем у тебя."
    show vivian normal with dissolve
    v "Я имела это в виду."
    h "..."
    show vivian smile with dissolve
    v "Я из богатой семьи."
    show vivian sad with dissolve
    v "Но мои родители всегда были так заняты работой, что никогда не обращали на меня внимания."
    show vivian annoyed with dissolve
    v "Их всегда больше интересовало, сколько денег они зарабатывают, чем существование их дочери."
    show vivian sad with dissolve
    v "Когда родился мой брат, казалось, что они полностью забыли, что я вообще существую."
    show vivian normal with dissolve
    v "И за время одиночества у меня появились... странные интересы."
    h "...Мне жаль."
    show vivian smile with dissolve
    v "Тебе не за что извиняться, [player_name]."
    show vivian sad with dissolve
    v "Это просто печальная правда."
    show vivian smile with dissolve
    v "Но всё же, спасибо, что выслушал."
    jump thehuntforviv

label talktoparents:
    h "Моя подруга исчезла."
    h_d "О, они типа, настоящие?"
    h_m "Эй, не говори так!"
    h_d "Я просто хотел убедиться, что они не вымышленные!"
    h "Нет, они настоящие."
    "Может, пока не стоит упоминать, что они все девушки."
    "Чувствую, что если скажу что-нибудь, мне никогда не дадут покоя с их поддразниваниями."
    h_m "Кто была та девушка, с которой ты был раньше?"
    "Чёрт. Думаю, мне не удастся это скрыть."
    h "О, это та, которая убежала."
    h_d "Ты ведь её не напугал?"
    h "А, нет. Я не знаю, что не так."
    h_m "[player_name]... ты уверен, что тебе стоит тут стоять и разговаривать с нами?"
    h_m "Иди найди её, ладно?"
    h "...Да, думаю, мне стоит пойти и поискать её."
    h_d "Не облажайся, сынок!"
    play sound running
    "Закатываю глаза на то, что он говорит, и убегаю."
    stop sound fadeout 1.0
################################################################################
    scene bg schoolroofnight with fade
    stop sound fadeout 1.0
    "Похоже, Вивиан была на крыше."
    h "Нашёл тебя."
    show vivian normal with dissolve
    v "Я чувствовала, что ты придёшь искать."
    h "Скажи мне. Что тебя беспокоит?"
    show vivian sad with dissolve
    v "Думаю, мне стоит тебе рассказать."
    show vivian normal with dissolve
    v "Было бы неправильно держать лучшего друга в неведении."
    show vivian smile with dissolve
    v "Вчера я сказала, что у меня, наверное, денег больше, чем у тебя."
    show vivian normal with dissolve
    v "Это потому что я из богатой семьи."
    show vivian sad with dissolve
    v "Однако, поскольку мои родители всегда были так заняты работой, они никогда не обращали на меня внимания."
    show vivian annoyed with dissolve
    v "Их больше интересовало, сколько денег они зарабатывают, чем существование их дочери."
    show vivian sad with dissolve
    v "После рождения моего брата, казалось, что они полностью забыли обо мне."
    show vivian normal with dissolve
    v "После многих лет одиночества у меня появились... странные интересы."
    h "..."
    show vivian smile with dissolve
    v "Спасибо, что выслушал, [player_name]."
    jump thehuntforviv

label lietoparents:
    $ VivianBadPoints += 1
    h "А, нет. Всё нормально."
    h_m "Ты уверен?"
    h_m "Твоё лицо говорит о другом."
    h_d "Что ж, если ты так говоришь..."
    "Немного болтаю с родителями."
################################################################################
    scene bg schoolroofnight with fade
    "Некоторое время спустя мы расстаёмся, и я оказываюсь на крыше."
    h "Вив?"
    show vivian sad with dissolve
    v "Я здесь, [player_name]."
    h "Что не так?"
    show vivian normal with dissolve
    v "Было бы неправильно это от тебя скрывать."
    show vivian smile with dissolve
    v "Я из богатой семьи."
    show vivian sad with dissolve
    v "Однако, поскольку мои родители всегда были так заняты работой, они никогда не обращали на меня внимания."
    show vivian annoyed with dissolve
    v "Их больше интересовало, сколько денег они зарабатывают, чем существование их дочери."
    show vivian sad with dissolve
    v "После рождения моего брата, казалось, что они полностью забыли обо мне."
    show vivian normal with dissolve
    v "После многих лет одиночества у меня появились... странные интересы."
    h "..."
    show vivian smile with dissolve
    v "Спасибо, что выслушал, [player_name]."
    jump thehuntforviv

label thehuntforviv:
    "Понятия не имею, что сказать."
    "Вивиан только что рассказала мне о части своих проблем."
    "Не знаю, смогу ли я их решить."
    "Но я хочу быть рядом с ней столько, сколько смогу."
    "И я хочу, чтобы это было навсегда."
    "Не думая, я начинаю её обнимать."
    h "Не могу сказать, что полностью понимаю, что ты чувствуешь."
    h "Но это потому, что мои обстоятельства не такие."
    h "Я тоже был довольно одинок."
    h "Но теперь ты рядом со мной."
    show vivian normal with dissolve
    v "..."
    show vivian smile with dissolve
    v "Я хочу, чтобы ты завтра пошёл со мной куда-нибудь."
    h "...Ладно."
    hide vivian smile with dissolve

#################
#День 13 - Суббота
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music weekend
    "Нас заставили убираться после фестиваля прошлой ночью."
    "Ну, раз мы помогали с подготовкой, этого следовало ожидать."
    "Похоже, Вивиан довольно устала."
    "Она уснула почти мгновенно."
    "Я... тоже не особо хочу вставать."
    "Но... надо!"
    "Вытаскиваю себя из кровати, борясь с одеялом."
    "Затем надеваю одежду и иду будить Вивиан."
    v "Уже утро?"
    v "Чёрт. Это была короткая ночь."
    h "Что ж, мы легли довольно поздно."
    v "Верно."
    h "Так куда ты хочешь сегодня пойти?"
    v "Это секрет."
    h "Чем больше ты это скрываешь, тем больше мне хочется знать."
    v "Узнаешь, когда придём."
################################################################################
    scene bg cafeteria with fade
    show anima curious with dissolve
    a "Вы двое идёте на свидание?"
    h "Эм, мы не встречаемся."
    show anima happy with dissolve
    a "Можно мне хоть раз подшутить над вами?"
    h "Я не давал тебе на это разрешения."
    show anima curious with dissolve
    a "Так куда ты его ведёшь?"
    hide anima curious with dissolve
    show vivian dirty with dissolve
    v "В моё секс-подземелье."
    h "Ладно, я ухожу."
    "Я встаю."
    hide vivian dirty with dissolve
    show vivian sad with dissolve
    v "Нет-нет. Подожди. Это была шутка!"
    "Я сажусь обратно."
    h "Я знаю."
    show vivian annoyed with dissolve
    v "Ты мудак."
    hide vivian annoyed with dissolve
    show scout sad with dissolve
    s "Вы ссоритесь?"
    h "Нет, мы всегда такие."
    show scout pout with dissolve
    s "Но разве это не ссора?"
    h "Настоящие друзья могут говорить друг другу всякое дерьмо, не обижая чувств."
    hide scout pout with dissolve
    show anima curious with dissolve
    a "..."
    show anima normal with dissolve
    a "Если ты так говоришь..."
    hide anima normal with dissolve
################################################################################
    scene bg neighborhood with fade
    play sound walkingoutside
    "Мы на улице."
    h "Так ты всё ещё не собираешься говорить мне, куда мы идём?"
    show vivian laugh with dissolve
    v "Боюсь, это всё ещё секрет."
    h "..."
    h "Как долго ещё?"
    show vivian smile with dissolve
    v "Минут пятнадцать пешком."
    h "Мы уже идём час."
    show vivian normal with dissolve
    v "Всё будет хорошо."
    hide vivian normal with dissolve
################################################################################
    scene bg bighouse with fade
    stop music fadeout 1.0
    play music fancyvivian
    "Мы приходим к огромному дому."
    h "Где мы?"
    show vivian normal with dissolve
    v "Это дом моей семьи."
    h "Разве не грубо появляться без предупреждения?"
    show vivian sad with dissolve
    v "Насколько им известно, меня даже не существует."
    h "О, точно. Извини."
    show vivian smile with dissolve
    v "Не переживай об этом."
    h "Так зачем ты хотела мне это показать?"
    show vivian normal with dissolve
    v "Ну, я рассказала тебе об этом вчера."
    show vivian smile with dissolve
    v "Я подумала, ты можешь захотеть это увидеть."
    show vivian normal with dissolve
    v "Пойдём внутрь?"
    h "Угу."
    hide vivian normal with dissolve
################################################################################
    scene bg bighousestairs with fade
    "Внутри место огромное."
    "Честно говоря, не могу привыкнуть к тому, что Вивиан из такой богатой семьи."
    "Но думаю, это не особо много значит, если все её игнорируют."
    show vivian normal with dissolve
    v "На что уставился?"
    h "Ни на что."
    show vivian smile with dissolve
    v "Так что думаешь?"
    h "Большой."
    show vivian normal with dissolve
    v "Это всё?"
    h "Честно говоря, чувствую, что здесь можно заблудиться."
    show vivian laugh with dissolve
    v "Когда я была маленькой, я тут постоянно терялась."
    stop music fadeout 1.0
    play music richpresence
    k "Вы кто такие?"
    show vivian annoyed with dissolve
    v "Знаешь, это не смешно."
    k "Я серьёзно."
    show vivian sad with dissolve
    v "Ты не узнаёшь свою сестру?"
    k "Какую сестру?"
    show vivian normal with dissolve
    v "Тч."
    "О, так это, наверное, её брат."
    v_b "Так зачем ты вломилась?"
    show vivian annoyed with dissolve
    v "У меня есть ключ от дома, ты придурок!"
    v_b "И откуда ты его взяла?"
    show vivian sad with dissolve
    v "От наших родителей, ты придурок!"
    v_b "Тебе так легко."
    show vivian annoyed with dissolve
    v "Я же говорила, это не чёртово смешно."
    v_b "Кто этот неудачник?"
    v_b "Он твой парень?"
    show vivian normal with dissolve
    v "Он не неудачник."
    show vivian sad with dissolve
    v "...И он не мой парень."
    v_b "Тч. Неважно."
    v_b "Можешь делать что хочешь."
    v_b "Ты и так довольно незначительна."
    show vivian annoyed with dissolve
    v "Грр."
    stop music fadeout 1.0
    play music movingon
    play sound runninginhall
    hide vivian annoyed with dissolve
    "Она убегает."
    h "Вив!"
    stop sound fadeout 1.0
    v_b "Зачем ты тратишь на неё время?"

menu:

    "Потому что Вив мой лучший друг":
        jump becausevivismybestfriend

    "Потому что я люблю её":
        jump becauseiloveher

    "Ударить его":
        jump punch_him

    "Ты ужасный брат":
        jump youareaterriblebrother

label becausevivismybestfriend:
    $ VivianPoints += 1
    h "Я не трачу время зря."
    h "В конце концов, Вив мой лучший друг."
    v_b "Похоже, неудачники притягивают неудачников."
    h "Следи за своим чёртовым языком."
    v_b "Не забывай, в чьём ты доме, придурок."
    h "Скажи мне, куда Вив могла убежать?"
    v_b "Спроси у кого-нибудь из слуг."
    v_b "Не трать моё время."
    play sound walkinginside
    "Затем он уходит."
    "Какой козёл."
    jump invivroom

label becauseiloveher:
    $ VivianPoints += 1
    $ AdmitToLove = True
    h "Я не трачу время зря."
    h "В конце концов, я... влюблён в неё."
    v_b "Похоже, неудачники влюбляются в неудачников."
    h "Ты ублюдок!"
    v_b "Не забывай, в чьём ты доме, придурок."
    h "Ты можешь сказать мне, куда она могла убежать?"
    v_b "Спроси у кого-нибудь из слуг."
    v_b "Не трать моё время."
    play sound walkinginside
    "Затем он уходит."
    "Какая головная боль."
    stop sound fadeout 1.0
    jump invivroom

label punch_him:
    $ VivianBadPoints += 1
    $ PunchedVivBro = True
    "Я так зол, что не могу себя контролировать."
    play sound punchlight
    $ achievement.grant("Brother_Punch")
    "В итоге я бью его."
    stop sound fadeout 1.0
    h "Ты ублюдок!"
    h "Я убью тебя!"
    v_b "Знай своё место, придурок."
    v_b "Лучше уйди отсюда, пока слуги тебя не поймали."
    h "Скажи мне. Куда могла убежать Вив?"
    v_b "Тч. Наверное, плачет в своей комнате."
    play sound walkinginside
    "Затем он уходит."
    "Какое ужасное подобие человека."
    stop sound fadeout 1.0
    jump invivroom

label youareaterriblebrother:
    h "Ты реально кусок дерьма, ты в курсе?"
    h "Почему ты такой?"
    v_b "Не говори со мной так."
    h "Я буду говорить с тобой так, если захочу, маленькая сука."
    v_b "Не забывай, в чьём ты доме, придурок."
    h "Тогда... ты можешь просто сказать мне, куда Вив могла убежать?"
    v_b "Спроси у кого-нибудь из слуг."
    v_b "Не трать моё время."
    play sound walkinginside
    "Затем он уходит."
    "Какой козёл."
    stop sound fadeout 1.0
    jump invivroom

label invivroom:
    scene bg vivroom with fade
    stop sound fadeout 1.0
    stop music fadeout 1.0
    play music weak
    "Я добрался до комнаты Вивиан."
    show vivian sad with dissolve
    v "[player_name]..."

    if PunchedVivBro == True:
        jump punchedvivlines
    else:
        jump didnotpunchbro

label punchedvivlines:
    show vivian normal with dissolve
    v "Я рада, что ты обо мне заботишься, но это было немного чрезмерно."
    show vivian sad with dissolve
    v "Мне пришлось убеждать слуг, чтобы тебя не выгнали."
    show vivian normal with dissolve
    v "Это было нелегко, кстати."
    h "Прости."
    show vivian sad with dissolve
    v "Да, и прости, что тебе пришлось всё это увидеть."
    jump continuefrompunch

label didnotpunchbro:
    show vivian normal with dissolve
    v "Прости, что тебе пришлось это увидеть."
    h "..."
    show vivian sad with dissolve
    v "Я правда не хотела сюда возвращаться."
    h "Тогда зачем пришла?"
    show vivian smile with dissolve
    v "Потому что... я хотела, чтобы ты узнал обо мне больше."
    jump continuefrompunch

label continuefrompunch:
    h "Так твой брат всегда был таким?"
    show vivian normal with dissolve
    v "Да, к сожалению."
    h "Не могу поверить, что тебе приходилось с этим мириться."
    show vivian sad with dissolve
    v "Когда мы окончим эту школу, я не хочу иметь ничего общего с этой семьёй."
    h "Вив..."
    h " Помни, ты не одна."
    h "Я рядом с тобой."
    h "Я... всегда буду на твоей стороне."
    h "Ты можешь забыть о своей семье."

    if AdmitToLove == True:
        jump admit_to_loving_viv
    else:
        jump did_not_admit_to_love

label admit_to_loving_viv:
    h "К тому же, ты всегда можешь прийти в мою."
    show vivian dirty with dissolve
    v "...Подожди, это значит, что ты хочешь на мне жениться или что-то такое?"
    h "Я эм, ээ..."
    show vivian smile with dissolve
    v "Это нормально, если ты так чувствуешь."
    h "Хех."
    jump continuefromloveadmission

label did_not_admit_to_love:
    h "Моя семья, наверное, была бы рада с тобой познакомиться."
    h "Они довольно принимающие."
    h "На самом деле, ты могла бы с ними поговорить, если бы не убежала вчера."
    show vivian normal with dissolve
    v "Прости."
    h "Всё... нормально."
    jump continuefromloveadmission

label continuefromloveadmission:
    show vivian sad with dissolve
    v "Я немного боюсь, правда."
    show vivian normal with dissolve
    v "Что если мне некуда будет пойти в будущем?"
    h "Ты всегда можешь пойти со мной."
    show vivian smile with dissolve
    v "...Спасибо, [player_name]."
    hide vivian smile with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    show vivian annoyed with dissolve
    v "Тьфу, сегодня был утомительный день."
    show vivian sad with dissolve
    v "Наверное, не стоило этого делать."
    h "Нет смысла сейчас об этом волноваться."
    show vivian normal with dissolve
    v "Наверное."
    show vivian sad with dissolve
    v "Что сделано, то сделано."
    show vivian dirty with dissolve
    v "Так... хочешь поспать вместе?"
    h "Нет."
    show vivian laugh with dissolve
    v "Нууу, но весело же будет..."
    h "Мы всё ещё должны следовать правилам, ладно?"
    show vivian normal with dissolve
    v "...Ладно."
    show vivian smile with dissolve
    v "Спокойной ночи."
    hide vivian smile with dissolve

################
#День 14 - Воскресенье
################
    stop music fadeout 1.0
    scene bg dormroom with fade
    "Утро наконец наступило."
    "Я на самом деле довольно хорошо поспал прошлой ночью!"

    if VivianPoints >= 15:
        jump vivian_love_ending
    elif VivianBadPoints >= 7:
        jump vivian_bad_ending
    else:
        jump vivian_friendship_ending

label vivian_love_ending:
    "Подожди. Что-то на мне сверху."
    "Открываю глаза."
    h "Вив, что ты делаешь!?"
    stop music fadeout 1.0
    play music problems_solved
    show vivian dirty with dissolve
    v "Это."
    play sound kissintense
    "Она приблизила своё лицо и поцеловала меня."
    "...Я не хотел, чтобы это прекращалось."
    stop sound fadeout 1.0
    show vivian smile with dissolve
    v "Я... влюбилась в тебя."
    h "Так, мы оба чувствуем одно и то же?"
    show vivian laugh with dissolve
    v "Я на самом деле знала это уже несколько дней."
    h "Знала что?"
    show vivian normal with dissolve
    v "Что ты испытываешь ко мне чувства."
    h "...Ты правда могла это понять?"
    show vivian smile with dissolve
    v "Это было не так уж сложно, честно говоря."
    show vivian normal with dissolve
    v "Но имеет ли это теперь значение?"
    h "Нет, думаю, нет."
    hide vivian normal with dissolve
################################################################################
    scene bg cafeteria with fade
    show anima surprised with dissolve
    a "Что? Ты беременна от него!?"
    h "Какого чёрта!? Мы даже не занимались сексом!"
    hide anima surprised with dissolve
    show vivian dirty with dissolve
    v "Это была шутка."
    show vivian smile with dissolve
    v "Мы просто целовались."
    hide vivian smile with dissolve
    show anima surprised with dissolve
    a "Подожди, так вы двое теперь вместе?"
    hide anima surprised with dissolve
    show scout smile with dissolve
    s "Поздравляю."
    hide scout smile with dissolve
    "Завтрак немного неловкий, потому что прошло всего несколько минут с тех пор, как мы с Вивиан стали парой."
################################################################################
    scene bg schoolside with fade
    "Мы с Вивиан сейчас одни снаружи."
    show vivian smile with dissolve
    v "Не могу сказать, что ожидала, что всё обернётся так."
    h "Но ты ведь этому рада?"
    show vivian normal with dissolve
    v "Конечно."
    show vivian smile with dissolve
    v "Потому что я знаю... мы всегда будем вместе."
    show vivian dirty with dissolve
    v "Но предупреждаю... я дикая под одеялом."
    h "Может, помедленнее?"
    show vivian laugh with dissolve
    v "Думаю, это нормально, если хочешь подождать."
    h "Я люблю тебя, Вив."
    show vivian smile with dissolve
    v "Я тоже тебя люблю, [player_name]."
    "Я влюбился в своего лучшего друга."
    "И она... чувствовала то же самое."
    "И я чувствую, что это продлится вечно."
    "Просто знаю, что у нас будет счастливая жизнь вместе."
    $ achievement.grant("Vivian_Romance")
    "КОНЦОВКА-РОМАНТИКА - Вивиан"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/LoveCredits.webm", delay=121, loops=0, stop_music=True)
    return

label vivian_friendship_ending:
    "Хм? Что-то на мне сверху?"
    "Открываю глаза."
    h "Вив, что ты делаешь!?"
    stop music fadeout 1.0
    play music happytohavethings
    show vivian smile with dissolve
    v "Бужу тебя."
    "Она ткнула меня в нос."
    show vivian dirty with dissolve
    v "Тебе некомфортно?"
    h "Немного, да."
    h "Но ты, наверное, единственный человек, которому я бы это позволил."
    show vivian laugh with dissolve
    v "Я открыта для любого извращённого дерьма, которое ты захочешь, чтобы я сделала."
    h "Я пас."
    show vivian normal with dissolve
    v "Хех. Видимо."
    show vivian smile with dissolve
    v "Думаю, мне пора слезь с тебя."
    show vivian dirty with dissolve
    v "Нехорошо, если у тебя весь день будет стояк."
    "..."
    "Чёрт. У меня {i}правда{/i} стоит."
    hide vivian dirty with dissolve
################################################################################
    scene bg cafeteria with fade
    show anima curious with dissolve
    a "Так что случилось?"
    h "Ничего."
    show anima surprised with dissolve
    a "Что? Ты выглядишь таким довольным."
    hide anima surprised with dissolve
    show scout pout with dissolve
    s "Это, вообще-то, не наше дело, да?"
    hide scout pout with dissolve
    show vivian smile with dissolve
    v "Так вы двое встречаетесь?"
    hide vivian smile with dissolve
    show anima angry with dissolve
    a "Я не интересуюсь девушками!"
    hide anima angry with dissolve
    show scout normal with dissolve
    s "...?"
    hide scout normal with dissolve
    "Когда мы едим вместе, я понимаю, что мне всегда нравится проводить время с этими девушками."
################################################################################
    scene bg schoolside with fade
    "Мы с Вивиан сейчас одни снаружи."
    show vivian normal with dissolve
    v "Столько всего произошло с тех пор, как мы сюда попали."
    h "Да..."
    show vivian smile with dissolve
    v "Я не знала, что мы с тобой станем так близки."
    h "Не буду врать. Несколько недель назад это было трудно представить."
    show vivian normal with dissolve
    v "Хех."
    show vivian smile with dissolve
    v "С нетерпением жду будущего."
    show vivian laugh with dissolve
    v "Потому что... я знаю, что мы всегда будем вместе."
    show vivian smile with dissolve
    v "Ты очень важна для меня, [player_name]."
    h "Я чувствую то же самое к тебе."
    "Несколько недель назад у меня не было друзей."
    "А теперь у меня есть лучший друг."
    "И я уверен, что наша дружба продлится вечно."
    "Ничто не сможет нас разлучить."
    $ achievement.grant("Vivian_Friendship")
    "КОНЦОВКА-ДРУЖБА - Вивиан"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/FriendCredits.webm", delay=121, loops=0, stop_music=True)
    return

label vivian_bad_ending:
    stop music fadeout 1.0
    play music conspiracy
    "Что-то не так."
    "Открываю глаза."
    h "Доброе утро, Вив."
    h "...Вив?"
    "Осматриваюсь..."
    "Какого... чёрта!?"
    scene censoredviolence with fade
    "Её кровать залита кровью."
    "И лежащее в ней — её безжизненное тело."
    play sound runninginhall
    "Я подбегаю и вижу нож в её груди."
    #########################################
    stop sound fadeout 1.0
    h "ААААААААААААААААААААААААААААААААААААААААААААААААААХХХХХХХХХХХХХХХХХХХХХХХХХХХХХХХХХ!!!"
    play sound cryingmale
    "...Я плачу."
    "Как такое могло случиться!?"
    stop sound fadeout 1.0
################################################################################
    scene bg funeral with fade
    stop music fadeout 1.0
    play music whatusedtobehad
    "Я на её похоронах."
    "Её семья даже не потрудилась прийти."
    "Честно говоря, я даже не удивлён."
    "Почему это должно было случиться?"
    play sound cryingmale
    "Даже не могу сдержать слёзы."
    "Анима и Скаут здесь со мной, но... даже они не знают, что сказать или сделать."
    show anima worried with dissolve
    a "..."
    hide anima worried with dissolve
    show scout sad with dissolve
    s "..."
    hide scout sad with dissolve
    "Хочу перестать плакать, но не могу."
    "Всё было слишком."
    stop sound fadeout 1.0
################################################################################
    scene bg outsidedorm with fade
    "Когда я увидел её тело, я был в таком шоке, что не заметил её предсмертной записки."
    "Но она написала обо всём, что её беспокоило."
    "Её семья игнорировала её, многие другие тоже, и в целом к ней относились как к мусору."
    "Почему я не смог это предотвратить?"
    h "Почему?"
    h "..."
    h "Я не остановил её."
    show anima curious with dissolve
    a "[player_name], это не твоя вина."
    h "Заткнись!"
    show anima worried with dissolve
    a "...Извини."
    hide anima sad with dissolve
    show scout sad with dissolve
    s "..."
    "Могу сказать, что эти двое очень обо мне беспокоятся."
    hide scout sad with dissolve
################################################################################
    scene bg dormroom with fade
    "Из нас троих я переживал это тяжелее всех, потому что был ближе к Вивиан, чем они."
    "Будучи в таком унынии, я был не в состоянии ходить на уроки, так что мне разрешили пропускать."
    "Анима и Скаут заходили ко мне в комнату время от времени."
    "Если бы не они, я, наверное, тоже покончил бы с собой."
    "Такова жизнь."
    "Она даёт тебе что-то, а потом забирает это, вот так."
    "Ничто не может по-настоящему заменить потерянное, но... есть те, кто может помочь."
    "Тем не менее, я всё ещё чувствую сожаление о том, что произошло в тот день."
    "Если бы я принял другие решения, смог бы я предотвратить её самоубийство?"
    "Просто не знаю."
    "Правда не знаю."
################################################################################
    scene bg dormroom with fade
    "Не знаю, сколько дней прошло."
    "Знаю только, что их было много."
    "Я снова хожу на уроки и учусь не так хорошо, как раньше."
    "Немного хуже, так что, кажется, я в более-менее нормальном состоянии."
    play sound knocking
    "Стук в дверь."
    stop sound fadeout 1.0
    "Открываю и вижу Аниму и Скаут."
    show anima normal with dissolve
    a "Утро."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "Пойдём завтракать."
    hide scout normal with dissolve
    h "Угу."
    "Эти двое — единственные друзья, на которых я могу положиться."
    "Я буду в бешенстве, если их у меня тоже отберут."
    $ achievement.grant("Vivian_Gone")
    "ПЛОХАЯ КОНЦОВКА - Самоубийство Вивиан"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/BadCredits.webm", delay=144, loops=0, stop_music=True)
    return
