label animapartner:
    stop music fadeout 1.0
    play music animatheme
    $ achievement.grant("Anima_Roommate")
    t "Ты будешь жить в комнате с Анимой Фриман."
    "Я правильно услышал?"
    "Я буду жить в комнате... с Анимой?"
    "Что за чёрт!?"
    show anima happy with dissolve
    a "Ты слышал, [player_name]?"
    h "Ага, слышал."
    hide anima happy with dissolve
    show vivian dirty with dissolve
    v "Интересно, чем вы двое будете заниматься, когда останетесь одни..."
    h "Не все такие извращенцы, как ты!"
    show vivian smile with dissolve
    v "Что ж, ладно."
    "Почему-то мне кажется, что все на меня пялятся."
    "Это вообще нормально? Я буду жить в одной комнате с девушкой."
    "Я качаю головой."
    hide vivian dirty with dissolve
    show anima curious with dissolve
    a "Ты в порядке?"
    h "Ага, в порядке."
    h "Пойдём?"
    show anima normal with dissolve
    a "Да, пойдём."
    "Мы вдвоём идём в нашу комнату."
    hide anima curious with dissolve
################################################################################
    play sound enteringdoor
    scene bg dormroom with fade
    h "Ого, она намного больше, чем я ожидал."
    stop sound fadeout 1.0
    show anima surprised with dissolve
    a "Ух ты, она размером с однокомнатную квартиру."
    h "Что ж, я распакую вещи."
    show anima curious with dissolve
    a "А у тебя под кроватью есть... ну ты знаешь, грязные вещи?"
    h "Это больше похоже на то, что сказала бы Вивиан."
    h "В любом случае, нет. Ничего такого у меня нет."
    show anima normal with dissolve
    a "Как думаешь, сколько всего такого есть у Вивиан?"
    h "Мне жаль того, кто будет её соседом."
    hide anima normal with dissolve
    play sound unpacking
    "Мы разговариваем, пока распаковываем вещи."
    "Я до сих пор не знаю, что чувствую по поводу всего этого."
    stop sound fadeout 1.0
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music calm
    "Мы распаковали все наши вещи."
    h "Вроде всё."
    show anima normal with dissolve
    a "Удивлена, что у тебя ничего такого нет."
    h "Я не Вивиан."
    show anima curious with dissolve
    a "Как думаешь, она привезла какие-нибудь особые игрушки?"
    h "Что делают другие — не моё дело."
    show anima normal with dissolve
    a "Так... каково это?"
    h "Каково что?"
    show anima happy with dissolve
    a "Жить в одной комнате с девушкой..."
    h "Я вообще не знаю, что я должен чувствовать."
    h "Просто не создавай мне проблем, и я не буду делать ничего такого с тобой."
    show anima curious with dissolve
    a "Что именно ты мог бы со мной сделать?"
    h "Не знаю, стукнуть по голове?"
    h "Ничего такого, что сделала бы Вивиан, если ты об этом."
    show anima surprised with dissolve
    a "Нет... я вообще не об этом думала!"
    show anima curious with dissolve
    a "Наверное."
    "Это будет длинный год, да...?"
    h "Уже поздно, так что давай готовиться ко сну?"
    h "...И спать будем в своих кроватях, кстати."
    show anima normal with dissolve
    a "Ты же в курсе, что я не Вивиан, да?"
    hide anima normal with dissolve
    h "Иногда я не знаю, кто из вас хуже."

################
#День 2 - Вторник
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Я просыпаюсь, чувствуя себя хорошо."
    "Если подумать, это мой первый раз, когда я остаюсь в школе на ночь."
    "И я тут не один..."
    "А... точно."
    "Моя соседка по комнате — Анима."
    "Как я вообще оказался в одной комнате с девушкой?"
    "И почему это вообще разрешили?"
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "Доброе утро, [player_name]!"
    play sound thudlight
    h "Ох!"
    show anima worried with dissolve
    a "Не могу поверить, что ты всё ещё в кровати."
    h "Ты давно встала?"
    show anima curious with dissolve
    a "Эм... около минуты."
    h "И ты уже оделась?"
    show anima happy with dissolve
    a "Ага."
    show anima normal with dissolve
    a "Ты видел что-нибудь, что тебе понравилось, пока я переодевалась?"
    h "Ты что, серьёзно переодевалась прямо передо мной?"
    show anima happy with dissolve
    a "Нет~."
    h "Ты меня на секунду напугала."
    show anima curious with dissolve
    a "Ты разочарован?"
    h "Конечно нет!"
    show anima normal with dissolve
    a "Что ж, почему бы тебе не встать?"
    h "Встану, ладно."
    hide anima normal with dissolve

################################################################################
    scene bg cafeteria with fade
    "Все снова завтракают вместе."
    "Почему-то я чувствую усталость."
    "Что странно, потому что мне казалось, я нормально спал."
    "А, точно. Это Анима."
    show vivian dirty with dissolve
    v "Итак, что вы двое делали вместе?"
    h "Ничего из того, что ты подумала."
    show vivian laugh with dissolve
    v "Значит, вы не обнимались и тому подобное?"
    h "С чего бы нам обниматься?"
    show vivian smile with dissolve
    v "Без одежды~."
    h "Почему ты такая?"
    hide vivian smile with dissolve
    show anima curious with dissolve
    a "Тебя вообще что-то из этого возбуждает?"
    h "Не особо."
    hide anima curious with dissolve
    show scout pout with dissolve
    s "Вы двое слишком громкие."
    h "Хоть кто-то здесь-"
    show scout normal with dissolve
    s "Так что вы двое делали?"
    h "Не важно."
    h "Мы ничего странного не делали. Просто распаковали вещи и легли спать."
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Итак, Анима... сколько у него было журналов?"
    hide vivian dirty with dissolve
    show anima normal with dissolve
    a "Меньше, чем у тебя."
    hide anima normal with dissolve
    show vivian normal with dissolve
    v "У меня много, так что это мне мало что говорит."
    h "Я ничего не привозил!"
    show vivian smile with dissolve
    v "Что, типа забыл, или как?"
    h "Не забыл! У меня их никогда и не было, понятно?"
    hide vivian smile with dissolve
    show scout surprised with dissolve
    s "Значит, вы ничего плохого не делали?"
    h "Нет, а с чего бы?"
    h "Если уж волноваться, то тебе стоит беспокоиться о том, что эта может выкинуть что-то странное."
    "Я указываю на Вивиан."
    hide scout surprised with dissolve
    show vivian smile with dissolve
    v "Что ты имеешь в виду?"
    h "Не важно. Давай просто оставим это."
    hide vivian smile with dissolve
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music startingschool
    "Эти девушки довольно быстро высосали из меня энергию."
    "У нас даже первого урока ещё не было!"
    "Пока я иду по коридору в одиночку, мне кажется, что все на меня пялятся."
    "Интересно, с чего бы это?"
    t "[player_name]."
    h "Что?"
    t "Итак... как тебе комната?"
    h "Нормально."
    t "Надеюсь, твоя соседка не доставит тебе слишком много хлопот."
    h "С моей соседкой сложно справиться."
    t "Я рассчитываю, что ты присмотришь за ней."
    h "А это вообще нормально, кстати?"
    t "Что именно нормально?"
    h "Жить в одной комнате... с девушкой?"
    t "Пока ты не делаешь ничего странного на территории школы, всё в порядке."
    t "Просто не поднимай из этого большой шум, и всё будет хорошо."
    h "Я не хочу, но... мне кажется, все на меня пялятся."
    t "Мы не так уж часто селим студентов с противоположным полом."
    t "Может, они просто завидуют...?"
    h "Вот как?"
    t "А теперь скажи мне. Ты доволен тем, как всё складывается?"

menu:
    "Определённо да":
        jump isureamhappy

    "Не знаю":
        jump dunnoifiamhappy

    "Не особо":
        jump iamnothappyatall

label isureamhappy:
    $ AnimaPoints += 1
    h "Думаю, да."
    t "Хорошо."
    t "Потому что сменить комнаты было бы сущим кошмаром."
    jump animaroommatequestion

label dunnoifiamhappy:
    h "Не уверен."
    h "Я вообще её плохо знаю."
    t "Ну, время ещё есть..."
    jump animaroommatequestion

label iamnothappyatall:
    $ AnimaBadPoints += 1
    h "Не особо."
    h "Не уверен, что смогу с ней справиться."
    t "Что ж, тогда остаётся только ждать и смотреть."
    jump animaroommatequestion

label animaroommatequestion:
    t "Похоже, этот год будет интересным."
    t "Не могу дождаться, чтобы увидеть, как всё сложится."
    h "..."
    h "А у тебя разве нет урока, который нужно вести?"

################################################################################
    stop music fadeout 1.0
    play music teacher
    scene bg classroom with fade
    "Урок такой же скучный, как и вчера."
    "На протяжении всего урока я слышу шёпот."
    "Похоже, остальные действительно завидуют."
    "Мне казалось, что взгляды каждого парня в комнате вонзаются в меня, как ножи."
    "Мне совсем не нравится это чувство."
################################################################################
    scene bg classroom with fade
    "Ещё урок. Ещё взгляды."
    "У этих людей вообще есть дела поинтереснее?"
    "Не моя вина, что я оказался в одной комнате с... ней."
    "Что мне вообще делать?"
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music afterschool
    "Наконец-то день закончился."
    show anima happy with dissolve
    a "Эй, [player_name]!"
    h "Что?"
    show anima normal with dissolve
    a "Ну, мы теперь партнёры."
    h "И?"
    show anima happy with dissolve
    a "Да ладно, это значит, что мы должны делать что-то вместе!"
    h "Должны?"
    show anima curious with dissolve
    a "Да ладно, мы же друзья, нет?"

menu:

    "Конечно, друзья":
        jump surewearefriends

    "С каких пор мы друзья?":
        jump sincewhenarewefriends

label surewearefriends:
    $ AnimaPoints += 1
    h "Конечно."
    show anima happy with dissolve
    a "Отлично, пошли!"
    jump anima_asks_if_you_are_friends

label sincewhenarewefriends:
    $ AnimaBadPoints += 1
    h "С каких пор мы друзья?"
    show anima angry with dissolve
    a "Не будь таким грубым!"
    show anima happy with dissolve
    a "Но всё же... пошли!"
    jump anima_asks_if_you_are_friends

label anima_asks_if_you_are_friends:
    hide anima happy with dissolve
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    "Анима в итоге утаскивает меня в столовую."
    "Мы берём еду и садимся вместе."
    h "Итак, каким был для тебя урок?"
    show anima curious with dissolve
    a "Что ты имеешь в виду?"
    h "Было что-нибудь... что тебя беспокоило?"
    show anima normal with dissolve
    a "Например, что?"
    h "Ну, я чувствовал, что все пялились на меня весь день."
    show anima curious with dissolve
    a "А, вот ты о чём."
    show anima happy with dissolve
    a "Все спрашивали меня, каково это — жить в одной комнате с парнем."
    show anima normal with dissolve
    a "Честно говоря, я ничего особенного в этом не вижу."
    show anima happy with dissolve
    a "У меня дома есть старший брат."
    show anima curious with dissolve
    a "А у тебя? Есть братья или сёстры?"
    h "Единственный ребёнок."
    show anima normal with dissolve
    a "Оу."
    hide anima normal with dissolve
    show vivian normal with dissolve
    v "Вижу, вы двое поладили."
    "Вивиан и Скаут появляются перед нами."
    h "Я думал, «поладить» в твоём понимании значит больше прикосновений."
    show vivian laugh with dissolve
    v "Что за извращенец ты, по-твоему?"
    h "Я как-то думал, что это твоя черта характера."
    show vivian annoyed with dissolve
    v "Я не извращенка!"
    hide vivian annoyed with dissolve
    show scout pout with dissolve
    s "А как же все те порножурналы, которые ты прячешь под кроватью?"
    hide scout pout with dissolve
    show vivian annoyed with dissolve
    v "Они не мои!"
    h "..."
    hide vivian annoyed with dissolve
    show anima curious with dissolve
    a "[player_name], ты выглядишь уставшим."
    h "Наверное, потому что я и есть уставший."
    hide anima curious with dissolve
    "Мы все доедаем, а потом возвращаемся в свои комнаты."
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    show anima normal with dissolve
    a "Я тоже, если честно, устала."
    h "Правда?"
    h "Я не думал, что ты вообще устаёшь."
    show anima happy with dissolve
    a "Всем нужен сон, [player_name]."
    "Анима садится на мою кровать."
    h "Эм... это {i}моя{/i} кровать."
    show anima curious with dissolve
    a "Мы не можем спать вместе?"
    h "Конечно нет."
    h "Спи в своей кровати."
    show anima worried with dissolve
    a "С тобой не весело."
    hide anima worried with dissolve

##################
#День 3 - Среда
##################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "[player_name], утро! Утро!"
    h "С каких пор ты стала моим будильником?"
    show anima normal with dissolve
    a "С... пяти секунд назад."
    h "Ну так прекрати. Это раздражает."
    show anima curious with dissolve
    a "Но если я не буду тебя доставать, ты не встанешь с кровати."
    h "Я способен встать сам."
    h "...Как давно ты встала?"
    show anima normal with dissolve
    a "Я только встала сама."
    "Как она умудряется так быстро одеваться?"
    h "Что ж, я встаю."
    hide anima normal with dissolve
################################################################################
    scene bg cafeteria with fade
    "Мы вдвоём завтракаем одни."
    "Почему-то Скаут и Вивиан к нам не присоединились."
    "Может, мы просто пришли раньше?"
    show anima happy with dissolve
    a "Умри!"
    "Анима протыкает свою еду вилкой."
    h "Ты всегда играешь с едой?"
    show anima normal with dissolve
    a "Ты мне не мама. Не указывай мне, что делать."
    "Я вздыхаю."
    hide anima normal with dissolve
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music daytheme
    "Мне кажется, все всё ещё на меня пялятся."
    "Они реально до сих пор завидуют?"
    "Боже, это так раздражает."
    t "Хорошо, для следующего задания вы будете работать со своим партнёром."
    t "То есть с тем, с кем вы делите комнату, если вы забыли."
    "Отлично. Интересно, как пойдёт работа над проектом с Анимой?"
################################################################################
    scene bg classroom with fade
    show anima curious with dissolve
    a "Итак, какую тему будем исследовать?"
    h "Нужно выбрать одну из предложенных."
    show anima normal with dissolve
    a "Хмм... что ты думаешь?"
    h "Думаю, у нас ещё есть время определиться."
    hide anima normal with dissolve
################################################################################
    scene bg dormroom with fade
    h "Итак, мы определились с темой?"
    show anima happy with dissolve
    a "Нет."
    show anima curious with dissolve
    a "А что мы вообще должны исследовать?"
    h "Просто выбрать одну из предложенных тем."
    show anima normal with dissolve
    a "Интересно, кому-то было лень написать, что они из себя представляют."
    h "О чём ты?"
    show anima happy with dissolve
    a "Ни о чём. Просто разговариваю со стеной."
    h "Ага..."
    h "Итак, что думаешь об этой теме?"
    show anima worried with dissolve
    a "Звучит скучно."
    h "Ну, школа — это не развлечение."
    show anima normal with dissolve
    a "Эй, мне вот эта нравится."
    h "Окей, давай возьмём её."
    hide anima normal with dissolve

#################
#День 4 - Четверг
#################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music doingstuff
    "В школе ничего особо интересного не происходит."
    "Люди всё ещё бросают на меня неловкие взгляды, но мне кажется, их стало чуть меньше."
    "На некоторых уроках у нас было свободное время, и мы использовали его, чтобы поработать."
    "В смысле, я делал большую часть работы, а Анима в основном дурачилась."
################################################################################
    scene bg dormroom with fade
    "Она становится намного продуктивнее, когда мы возвращаемся в нашу комнату."
    h "Ты делаешь большие успехи."
    show anima curious with dissolve
    a "Это проблема?"
    h "Нет. Просто не похоже на тебя — делать столько работы."
    show anima surprised with dissolve
    a "Эй, я тоже могу работать!"
    h "Кроме того, что ты работаешь только половину времени."
    show anima angry with dissolve
    a "Заткнись."
    hide anima angry with dissolve

################
#День 5 - Пятница
################
    scene bg classroom with fade
    "Мы проходим ещё один школьный день."
    "На некоторых уроках у нас снова было время поработать."
    "Анима тоже была более продуктивной, что было странно."
    "У меня было такое чувство, будто я общаюсь с совершенно другой девушкой."
    "Пока не наступил конец дня, и она не вернулась в норму."
################################################################################
    scene bg dormroom with fade
    "Мы добираемся до нашей комнаты и продолжаем работать."
    "В смысле, я продолжаю работать."
    "Анима занимается... не работой."
    scene bg dormroomnight with dissolve
    "В итоге становится довольно поздно."
    "В этот момент Анима возвращается к работе."
    show anima normal with dissolve
    a "Мы почти закончили."
    h "У меня всё ещё чувство, что я сделал большую часть работы."
    show anima surprised with dissolve
    a "Эй, я тоже помогала."
    h "Хотелось бы, чтобы ты помогала больше."
    h "Ну, не так много работы нужно, чтобы подготовить нашу презентацию."
    show anima curious with dissolve
    a "Так мы почти закончили?"
    h "Ага."
    hide anima curious with dissolve

#################
#День 6 - Суббота
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Утро, а мой будильник не звонит."
    "Конечно, под будильником я имею в виду Аниму."
    "Это странно. Обычно она кричит на меня, чтобы я встал, с самого утра."
    "Я открываю глаза и обнаруживаю, что её нигде в комнате нет."
    "Думаю, мне стоит встать и одеться."
    "Медленно я поднимаюсь и встаю с кровати."
    "Думаю... пойду поем."
################################################################################
    scene bg cafeteria with fade
    show vivian normal with dissolve
    v "Анима не с тобой?"
    h "Нет. Не знаю, куда она делась."
    show vivian dirty with dissolve
    v "Разве она не должна быть с тобой?"
    h "Похоже на то, по-твоему?"
    hide vivian dirty with dissolve
    show scout surprised with dissolve
    s "Ч-что ты делаешь со своей едой?"
    hide scout surprised with dissolve
    show censoredplate with dissolve
    "Она снова под цензурой!"
    hide censoredplate with dissolve
    h "Да ладно, она в конце концов появится."
################################################################################
    scene bg neighborhood with fade
    stop music fadeout 1.0
    play music weekend
    play sound walkingoutside
    "Я оказываюсь на прогулке на улице."
    "Кажется, прошла целая вечность с тех пор, как я был за стенами школы."
    "Эта неделя определённо была странной."
    "Но... кажется, я завёл новых друзей, так что это хорошо, наверное."
    stop sound fadeout 1.0
    scene bg park with fade
    "Немного погодя, я сижу на скамейке в парке."
    "Здесь так спокойно."
    "И вот-вот... Анима прервёт меня, да?"
    "..."
    "Подождите."
    "Это значит, что я хочу, чтобы она появилась?"
    play sound walkingoutside
    "Я встаю и снова иду гулять."
################################################################################
    stop sound fadeout 1.0
    stop music fadeout 1.0
    scene bg lounge with fade
    "Я успеваю вернуться к ужину."
    "На выходных на удивление тихо."
    "Мне это нравится."
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "Вот ты где, [player_name]!"
    h "А я уж думал, что смогу насладиться тишиной..."
    show anima worried with dissolve
    a "Это значит, ты считаешь меня раздражающей?"
    h "Нет, не раздражающей. Просто громкой."
    show anima angry with dissolve
    a "Значит, ты всё-таки считаешь меня раздражающей!"
    h "Нет, я не это имел в виду."
    hide anima angry with dissolve
################################################################################
    scene bg cafeteria with fade
    show vivian smile with dissolve
    v "Вижу, ты нашёл свою девушку."
    h "Она мне не девушка."
    hide vivian smile with dissolve
    show anima surprised with dissolve
    a "Не девушка?"
    h "Почему ты удивлена?"
    show anima happy with dissolve
    a "Не удивлена~."
    h "Что с вами двумя не так?"
    hide anima happy with dissolve
    show scout pout with dissolve
    s "Можете быть потише?"
    show scout normal with dissolve
    s "Я пытаюсь сосредоточиться."
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "На чём?"
    hide anima surprised with dissolve
    show scout surprised with dissolve
    s "Если я буду неосторожна, оно взорвётся!"
    "Она говорит это, размахивая вилкой с горошиной."
    hide scout surprised with dissolve
    show anima curious with dissolve
    a "Можно потрогать?"
    hide anima curious with dissolve
    show scout pout with dissolve
    s "Нет, оно взорвётся!"
    "И я уж было подумал, что Скаут, может быть, нормальная."
    "Похоже, ни одна из этих девушек не нормальная."
    "Но... это делает их интереснее."
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music afterschool
    "Мы снова в нашей комнате."
    h "Ты та ещё заноза в заднице, ты в курсе?"
    show anima happy with dissolve
    a "Что, думаешь, не справишься со мной?"
    h "О, я справлюсь."
    show anima curious with dissolve
    a "Ты уверен?"
    h "Да."
    show anima happy with dissolve
    a "Ты точно уверен?"
    h "Да."
    show anima normal with dissolve
    a "Только дураки бывают уверены."
    h "...А ты уверена?"
    show anima happy with dissolve
    a "Уверена! ...Подожди."
    h "Ты такая странная."
    show anima normal with dissolve
    a "Спасибо, не за что."
    h "Итак, у тебя есть планы на завтра?"
    show anima curious with dissolve
    a "Нет, а что?"
    show anima happy with dissolve
    a "Хочешь пойти на свидание?"
    h "Я имел в виду не это... я просто подумал, может, мы можем чем-то заняться вместе."
    show anima normal with dissolve
    a "Мы можем проводить время вместе в любое время, [player_name]."
    hide anima normal with dissolve

################
#День 7 - Воскресенье
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "Доброе утро, [player_name]!"
    h "Так мой будильник и по воскресеньям не отдыхает?"
    show anima normal with dissolve
    a "Я просто хотела убедиться, что ты не забыл про наше свидание."
    h "Можешь не называть это так?"
    h "Мне неловко."
    show anima happy with dissolve
    a "Что? Тебе стыдно?"
    h "Э-э, н-нет!"
    h "Дай мне минуту одеться."
    hide anima happy with dissolve
################################################################################
    scene bg cafeteria with fade
    "Мы оба идём в столовую."
    show vivian normal with dissolve
    v "Хммм...."
    hide vivian normal with dissolve
    show anima curious with dissolve
    a "Что?"
    hide anima curious with dissolve
    show vivian smile with dissolve
    v "Не знаю. Но вы двое выглядите немного иначе."
    h "Немного иначе?"
    h "Что ты имеешь в виду?"
    show vivian normal with dissolve
    v "Мне кажется, я чувствовала... больше грусти от вас обоих до сегодняшнего дня."
    show vivian dirty with dissolve
    v "Сейчас вы выглядите счастливее."
    h "Правда?"
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Для меня вы выглядите так же."
    hide scout normal with dissolve
################################################################################
    scene bg neighborhood with fade
    stop music fadeout 1.0
    play music goingout
    "Похоже, сегодня я провожу время с Анимой."
    "Я оказался с ней на улице."
    show anima curious with dissolve
    a "Итак, куда хочешь пойти?"
    h "Не уверен."
    h "Я не очень хорошо знаком с этой местностью."
    show anima normal with dissolve
    a "Я тоже."
    "Это точно усложняет дело."
    hide anima normal with dissolve
    "Но всё же мне стоит выбрать, куда её повести, да?"

menu:

    "Пойти в парк":
        jump gotoparkwithanima

    "Пойти в кафе":
        jump gotocafewithanima

    "Пойти за покупками":
        jump goshoppingwithanima

    "Пойти в аркаду":
        jump gotoarcadewithanima

label gotoparkwithanima:
    h "Я заходил в парк вчера."
    h "Почему бы нам не пойти туда?"
    show anima normal with dissolve
    a "Хорошо."
    hide anima normal with dissolve
    scene bg park with fade
    stop music fadeout 1.0
    play music doingstuff
    "Мы вдвоём идём в парк, в который я заходил вчера."
    "Там почти никого не было."
    show anima curious with dissolve
    a "Итак... что мы сначала сделаем?"
    h "Я... честно говоря, не подумал об этом заранее."
    show anima worried with dissolve
    a "Что ж, это досадно."
    show anima curious with dissolve
    a "А как насчёт...?"
    show anima happy with dissolve
    a "Тебе меня не поймать!"
    hide anima happy with dissolve
    play sound running
    "Анима убегает!"
    h "Эй, подожди! Ты куда?"
    a "Подальше от тебя!"
    "Я оказываюсь бегущим за ней."
    "Она... на самом деле очень быстрая."
################################################################################
    scene bg park with fade
    "Мы вдвоём теперь сидим на скамейке."
    show anima happy with dissolve
    a "Что ж, это было весело."
    h "Было, пока ты не начала рассыпать шарики по земле."
    h "Мне пришлось извиняться перед семью людьми сегодня."
    show anima normal with dissolve
    a "Тебе не нужно было извиняться."
    h "Знаю! {i}Ты{/i} должна была!"
    show anima worried with dissolve
    a "Зачем ты портишь мне веселье...?"
    show anima normal with dissolve
    a "Что ж, думаю, пора возвращаться."
    h "Окей."
    hide anima normal with dissolve
    jump endofanimadate

label gotocafewithanima:
    h "Я видел неподалёку кафе."
    h "Почему бы нам не зайти перекусить?"
    show anima normal with dissolve
    a "Окей."
    hide anima normal with dissolve
################################################################################
    scene bg cafe with fade
    stop music fadeout 1.0
    play music bartheme
    "В кафе почти нет посетителей."
    h "Я не ожидал, что здесь будет так... пусто."
    h "Давай найдём, где сесть."
    "Мы вдвоём садимся за столик."
    h "Итак, эм..."
    show anima curious with dissolve
    a "Ты когда-нибудь думал о том, как легко можно украсть чей-то кошелёк, если знаешь как?"
    h "Что?"
    show anima happy with dissolve
    a "Вот так."
    "У неё мой кошелёк."
    h "Когда ты успела его взять!?"
    "Она бросает его обратно мне."
    show anima normal with dissolve
    a "Тебе стоит быть осторожнее со своими вещами."
    "Я вздыхаю."
################################################################################
    hide anima normal with dissolve
    "Мы получаем нашу еду и уходим, когда заканчиваем есть."
    jump endofanimadate

label goshoppingwithanima:
    h "Почему бы нам не пойти за покупками или чем-то таким?"
    show anima curious with dissolve
    a "Ты... увлекаешься таким?"
    h "Не особо."
    h "Но мы можем посмотреть, есть ли что-нибудь, что нам понравится."
    hide anima curious with dissolve
################################################################################
    scene bg mall with fade
    stop music fadeout 1.0
    play music shopping
    "Похоже, поблизости был торговый центр."
    show anima happy with dissolve
    a "Ого, это место такое большое!"
    h "Что ж, я ещё не видел торгового центра, который бы не был."
    show anima normal with dissolve
    a "Там, где я выросла, у нас не было ничего подобного."
    h "Понимаю."
    h "Что ж, давай осмотримся."
    hide anima normal with dissolve
    "Мы вдвоём ходим повсюду, ища что-нибудь, что могло бы нас заинтересовать."
    "Анима меня удивила."
    "Она хотела купить комикс..."
    "Последний выпуск серии, которая мне тоже была интересна."
    h "Этот только что вышел?"
    show anima normal with dissolve
    a "Думаю, вчера."
    show anima curious with dissolve
    a "Но у меня не было денег, так что я не могла его купить."
    h "Я давно хотел почитать этот..."
    show anima normal with dissolve
    a "Так мы можем его взять?"
    h "Ага."
    hide anima normal with dissolve
    "Я покупаю его, прежде чем мы уходим."
    jump endofanimadate

label gotoarcadewithanima:
    h "Думаю, я видел аркаду."
    h "Почему бы нам не зайти туда?"
    show anima normal with dissolve
    a "Могу гарантировать, что ты проиграешь, если будешь играть против меня."
    h "Это вызов?"
    show anima happy with dissolve
    a "Чёрт, да!"
    hide anima happy with dissolve
################################################################################
    scene bg arcade with fade
    stop music fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/game_center.mp3", loop=True)
    play music gaming
    "Мы вдвоём добираемся до аркады."
    show anima curious with dissolve
    a "Во что сначала поиграем?"
    h "Не знаю. Мне всё равно."
    show anima happy with dissolve
    a "Эй, как насчёт того!?"
    play sound runninginhall
    hide anima happy with dissolve
    h "Эй, не бегай!"
    stop sound fadeout 1.0
################################################################################
    scene bg arcade with fade
    "Мы оказываемся за игрой-головоломкой."
    "Я очень сосредоточен на своей стороне экрана."
    "Затем бросаю взгляд и вижу... Анима в этом очень хороша."
    "Чёрт."
    "Мне нужно сосредоточиться-"
    "Я проиграл."
    h "Я только начал."
    show anima curious with dissolve
    a "О?"
    h "Давай ещё раз!"
    hide anima curious with dissolve
################################################################################
    scene bg arcade with fade
    "Как я продолжаю проигрывать?"
    show anima happy with dissolve
    a "Готов сдаться?"
    h "Никогда!"
    h "Хотя... да."
    h "Думаю, у меня не хватит денег продолжать."
    hide anima with dissolve
################################################################################
    scene bg arcade with fade
    show anima normal with dissolve
    a "Давно я не надрала кому-то зад."
    h "...Я больше никогда не буду играть."
    show anima happy with dissolve
    a "О, не будь таким!"
    h "Что ж... пошли."
    hide anima happy with dissolve
    jump endofanimadate


label endofanimadate:
    scene bg waytoschoolrain with fade
    stop music fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    play music rainingtheme
    "Поздно днём начинается дождь."
    h "Чёрт. Я не взял зонт."
    show anima normal with dissolve
    a "Я никогда им не пользуюсь."
    h "Ты хотя бы носишь пальто?"
    hide anima happy with dissolve
    a "Нет!"
    h "Понимаю."
    h "Что ж, почему бы нам не пойти куда-нибудь, где можно укрыться от дождя?"
    show anima curious with dissolve
    a "Зачем? Но дождь же приятный."
    show anima happy with dissolve
    a "И если повезёт, мы сможем обрызгать людей."
    "Именно из-за таких слов я рад, что Вивиан не с нами."
    "Но всё же, Анима может быть занозой... но я действительно рад, что встретил её."
    play sound splash
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    "Пока я витаю в мыслях, кто-то обрызгивает меня водой."
    h "Эй!"
    show anima surprised with dissolve
    a "О! Ты живой!"
    h "Конечно, живой! Что это было?"
    show anima curious with dissolve
    a "Я подумала, что тебе, возможно, нужно, чтобы кто-то тебя разбудил."
    h "Я и так бодрствующий и живой, так что можешь не беспокоиться об этом."
    show anima normal with dissolve
    a "Что ж, даже если бы ты умер, я бы нашла способ достать твоего призрака."
    show anima happy with dissolve
    a "Ты был бы слишком раздражён, чтобы меня преследовать!"
    h "Ага..."
    hide anima happy with dissolve
################################################################################
    stop sound fadeout 1.0
    scene bg lounge with fade
    stop music fadeout 1.0
    play music raincleared
    "К тому времени, как мы добираемся до школы, дождь прекращается."
    "Конечно, мы оба промокли насквозь."
    show vivian normal with dissolve
    v "Что с вами двумя случилось?"
    hide vivian normal with dissolve
    show anima happy with dissolve
    a "Я промочила [player_name]!"
    h "Эй, не говори так!"
    hide anima happy with dissolve
    show vivian smile with dissolve
    v "Хе-хе."
    h "Почему бы тебе не пойти переодеться?"
    show vivian dirty with dissolve
    v "А ты будешь на неё смотреть?"
    h "Нет!"
    hide vivian dirty with dissolve
################################################################################
    scene bg cafeteria with fade
    "Мы вчетвером снова ужинаем вместе."
    "И девушки такие же шумные, как всегда."
################################################################################
    scene dormroom with fade
    "Когда мы заканчиваем, я иду обратно в нашу комнату."
    "Что до Анимы... понятия не имею, чем она занимается."
    "Ну, чем бы она ни занималась... надеюсь, она не доставляет слишком много хлопот."
################################################################################
    play sound knocking
    "В дверь стучат."
    "Я иду и открываю — там наш учитель и Анима."
    stop music fadeout 1.0
    play music planning
    show anima worried with dissolve
    t "Полагаю, это твоя."
    hide anima worried with dissolve
    h "Ну, она мне не принадлежит."
    t "Пока она твой партнёр, её действия — частично и твоя ответственность."
    h "Эй, не говори мне, что я получаю неприятности за то, что она сделала!"
    h "Это чушь!"
    t "Успокойся."
    h "А ты, что ты, чёрт возьми, натворила?"
    show anima curious with dissolve
    a "Я подумала, что пол было бы неплохо облить льдом."
    h "Что? Почему?"
    show anima happy with dissolve
    a "Потому что это смешно!"
    t "Смешно не было бы, если бы ты была той, кто ушиблась!"
    show anima normal with dissolve
    a "Хе-хе. Он сказал «задница»."
    t "Вы двое поможете нам с подготовкой к школьному фестивалю завтра, поняли?"
    show anima happy with dissolve
    a "Есть, сэр!"
    hide anima happy with dissolve
    t "И ничего не сломайте!"
    h "Ладно... я присмотрю за ней."

################
#День 8 - Понедельник
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music badfeeling
    "Отлично. Меня затащили помогать с подготовкой к школьному фестивалю только потому, что Анима решила быть... ну, самой собой."
    "Не могу не волноваться, что она что-нибудь испортит."
    "Из-за неё я в этой передряге."
    "Честно говоря, хотелось бы, чтобы она повзрослела... хоть немного."
    "Я открываю глаза."
    "Куда она делась?"
    h "Это странно. Мой будильник не звонит."
    "Ещё страннее, что я теперь считаю её своим будильником."
    h "Что ж, думаю, мне всё равно стоит встать."
    "Медленно я поднимаюсь с кровати, одеваюсь и иду в столовую."
################################################################################
    scene bg cafeteria with fade
    "Анимы нигде не видно."
    show vivian normal with dissolve
    v "Вы двое поссорились вчера?"
    h "Не уверен, почему ты думаешь, что тебе нужно в это лезть."
    show vivian smile with dissolve
    v "Ну, что-нибудь случилось?"
    h "Я ничего не делал."
    show vivian normal with dissolve
    v "Я не говорила, что ты что-то делал."
    show vivian dirty with dissolve
    v "Я хотела узнать, что сделала твоя девушка."
    h "Сколько раз мне нужно повторять, что она мне не девушка?"
    show vivian smile with dissolve
    v "Но вы же вчера ходили на свидание, да?"
    h "Мы просто друзья. Хватит."
    show vivian normal with dissolve
    v "...Ты ведь не собираешься рассказывать мне, что случилось?"
    h "Знаешь, где она?"
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "Кажется, я видела, как она портила стенды в туалете..."
    h "Отлично. Что бы ни случилось, приятно знать, что она продолжает доставлять нам всем неприятности."
    hide scout normal with dissolve
################################################################################
    stop music fadeout 1.0
    play music cloudy
    scene bg schoolside with fade
    "Я на улице, помогаю с подготовкой к школьному фестивалю."
    "Анимы нигде не видно."
    "Почему я вообще не удивлён?"
    t "Похоже, твоя партнёрша не появилась."
    h "Нет. Ожидаемо."
    t "Честно говоря, я надеялся, что ты сможешь удержать её от неприятностей."
    h "Боюсь, это невозможно."
    h "Этой девушке нужен поводок."
    t "Ну, раз уж мы всё ещё говорим о ней, мне стоит спросить..."
    t "У тебя есть какие-нибудь проблемы с тем, что она твоя соседка по комнате?"

menu:
    "Совсем нет":
        jump notatall

    "Иногда":
        jump sometimesido

    "Ненавижу это":
        jump ihatehavingherasaroommate

label notatall:
    $ AnimaPoints += 1
    h "Совсем нет."
    h "Она может и создаёт проблемы, но она всё равно хороший друг."
    t "Что ж, похоже, всё может наладиться в конце концов..."
    h "О чём ты?"
    jump teacheraskedaboutanimawhilesettingup

label sometimesido:
    h "Что ж... иногда."
    h "С ней бывает весело, но она постоянно доставляет всем неприятности."
    t "Да, я слышал, что многим её учителям было трудно её контролировать."
    jump teacheraskedaboutanimawhilesettingup

label ihatehavingherasaroommate:
    $ AnimaBadPoints += 1
    h "Ненавижу."
    h "Она постоянно доставляет всем неприятности."
    h "А что ещё хуже, я должен жить с ней в одной комнате."
    t "Понимаю."
    jump teacheraskedaboutanimawhilesettingup

label teacheraskedaboutanimawhilesettingup:
    t "Что ж, это всё, что мне нужно было знать."
    t "Продолжай работать."
    t "Я пойду искать твоего партнёра."
    h "Спасибо."
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music animatheme
    show anima angry with dissolve
    a "Нет! Но я не хочу!"
    t "Я и не спрашивал, хочешь ли ты!"
    show anima worried with dissolve
    a "Хмф."
    t "Ты здесь только потому, что вчера набедокурила."
    show anima happy with dissolve
    a "Почему ты так злишься? Ты же не тот, кто упал на свою задницу."
    t "Это не делает это нормальным!"
    t "А теперь, ты работаешь."
    h "Анима, мне бы пригодилась твоя помощь здесь."
    h "О, и пожалуйста... не роняй ничего."
    show anima worried with dissolve
    a "Ой, но всё выглядит таким разрушаемым."
    t "Прекрати, иначе будут последствия."
    t "Я запишу тебя в один из наших клубов, нравится тебе это или нет."
    show anima curious with dissolve
    a "А тебе вообще разрешено так делать?"
    t "Да."
    show anima normal with dissolve
    a "Подожди... в какой клуб меня вообще запишут?"
    t "Думаю, в литературном клубе ещё есть места."
    show anima happy with dissolve
    a "Нет уж, спасибо. Не хочу быть удалённой!"
    t "Понятия не имею, о чём ты."
    h "Анима. Работай."
    show anima normal with dissolve
    a "Иду, иду. Боже."
    hide anima normal with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Я полностью измотан, когда мы возвращаемся в нашу комнату."
    show anima normal with dissolve
    a "Это было много работы."
    h "Работы было бы меньше, если бы ты не утаскивала наши материалы."
    h "Начинаю волноваться, что мы не закончим вовремя."
    show anima happy with dissolve
    a "Ты слишком волнуешься."
    h "Да, правда?"
    h "И могу я спросить, что ты сделала с клеем?"
    show anima normal with dissolve
    a "Я его съела."
    h "Гадость!"
    show anima happy with dissolve
    a "Шучу."
    show anima curious with dissolve
    a "Я вылила его на несколько стульев в нескольких классах."
    h "Это должно прекратиться."
    play sound knocking
    "Снова стук в дверь."
    h "Наверное, наш учитель снова пришёл жаловаться на тебя."
    show anima worried with dissolve
    a "Скажи ему, что меня нет!"
    hide anima worried with dissolve
    "Она прячется под мою кровать."
    h "Если уж прятаться, то под своей!"

#################
#День 9 - Вторник
#################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music calm
    "Небо очистилось, и мы оба всё ещё готовимся к фестивалю."
    h "Молоток."
    "Анима подаёт мне молоток."
    h "Почему ты не работаешь?"
    show anima curious with dissolve
    a "Я думала, это твоя работа."
    h "Ты тоже должна помогать."
    h "В конце концов, именно из-за твоего поведения мы в этой передряге."
    show anima normal with dissolve
    a "Да, наверное."
    show anima happy with dissolve
    a "Но я ленивая."
    h "Я заметил."
    show anima normal with dissolve
    a "Я не люблю работать."
    h "Я заметил."
    show anima curious with dissolve
    a "Ты в этом намного лучше меня."
    h "Я заметил."
    show anima surprised with dissolve
    a "Ты прекратишь?"
    h "А ты поможешь?"
    show anima normal with dissolve
    a "Ладно."
    "К сожалению, мы многого не добились."
    hide anima normal with dissolve

###################
#День 10 - Среда
###################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music daytheme
    h "Сегодня последний день, который у нас есть."
    show anima curious with dissolve
    a "Правда?"
    h "...Фестиваль буквально завтра."
    show anima surprised with dissolve
    a "Правда?"
    h "Ты безнадёжна."
    hide anima surprised with dissolve
    show vivian normal with dissolve
    v "Эй, вам нужна какая-нибудь помощь?"
    h "Что вы двое здесь делаете?"
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "..."
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Ну, Скаут тут решила поохотиться на призраков."
    show vivian laugh with dissolve
    v "...И в итоге разбила кучу стекла."
    show vivian normal with dissolve
    v "И раз грехи твоего партнёра ложатся и на тебя, я тоже здесь."
    h "Ты и так была очень грешной."
    show vivian annoyed with dissolve
    v "Как ты смеешь!"
    hide vivian annoyed with dissolve
    "Мы все четверо берёмся за работу."
    "Работая вместе, мы действительно смогли закончить."
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music afterschool
    show vivian smile with dissolve
    v "Мы наконец-то закончили."
    h "Я думал, мы никогда не закончим, пока здесь Анима."
    hide vivian smile with dissolve
    show anima angry with dissolve
    a "Эй!"
    hide anima angry with dissolve
    show vivian normal with dissolve
    v "Ну, ты действительно продолжала утаскивать наше оборудование."
    h "А {i}ты{/i} продолжала отпускать грязные шуточки про наше оборудование."
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "..."
    h "А {i}ты{/i} продолжала играть с нашим оборудованием."
    show scout smile with dissolve
    s "Ага..."
    "Она даже не отрицает."
    "Это даже мило."
    hide scout smile with dissolve
    show vivian dirty with dissolve
    v "Что это за выражение у тебя на лице?"
    h "О, ничего."
    show vivian smile with dissolve
    v "Раз мы закончили, ты ведь будешь праздновать, да?"
    h "Не особо."
    show vivian dirty with dissolve
    v "Хммм... я думала, ты из тех парней, которые любят стучать по столам."
    h "Даже не знаю, что это значит."
    hide vivian dirty with dissolve
################################################################################
    scene bg cafeteria with dissolve
    stop music fadeout 1.0
    play music restaurant
    "Снова время ужина."
    "Каждый раз, когда я смотрю на еду Вивиан, она выглядит как... что-то, что нельзя показывать по ТВ."
    show anima curious with dissolve
    a "На что вы ребята будете смотреть завтра?"
    hide anima curious with dissolve
    show vivian dirty with dissolve
    v "Я собираюсь ходить повсюду и заставлять парней чувствовать себя неловко."
    hide vivian dirty with dissolve
    show scout smile with dissolve
    s "...Я буду охотиться на призраков."
    hide scout smile with dissolve
    show vivian normal with dissolve
    v "Думаю, тебе не стоит... Помнишь, что только что случилось?"
    hide vivian normal with dissolve
    show scout pout with dissolve
    s "Но призраки..."
    hide scout pout with dissolve
    show vivian normal with dissolve
    v "Всё будет хорошо..."
    hide vivian normal with dissolve
    show anima happy with dissolve
    a "А я-"
    h "Будешь снова доставлять всем неприятности?"
    show anima normal with dissolve
    a "Нет."
    h "Тогда что?"
    show anima curious with dissolve
    a "Я собираюсь всё осмотреть."
    show anima happy with dissolve
    a "А потом, когда всё закончится, мы сможем всё сломать!"
    h "Только не ломай ничего посреди фестиваля."
    show anima worried with dissolve
    a "Я похожа на девушку, которая способна на такое?"
    h "Я знаю, что ты из тех девушек, которые способны на такое."
    hide anima worried with dissolve

##################
#День 11 - Четверг
##################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "Доброе утро! Доброе утро!"
    h "Ты ужасно справляешься с ролью моего будильника."
    show anima curious with dissolve
    a "Это как? Я же бужу тебя каждый раз."
    h "Да, но... тебя не всегда там, чтобы разбудить меня."
    show anima surprised with dissolve
    a "О боже."
    show anima curious with dissolve
    a "Ты что, так сильно от меня зависишь?"
    h "Не особо."
    h "Но если ты продолжишь, я привыкну."
    h "Меня это ужасает."
    hide anima curious with dissolve
################################################################################
    scene bg cafeteria with fade
    "Теперь мы все завтракаем."
    "Фестиваль будет длиться весь день и продолжится завтра."
    "Рад, что у нас нет уроков."
    "Но это значит, что в понедельник нам нужно вернуться в класс."
    show anima normal with dissolve
    a "О чём задумался, [player_name]?"
    hide anima normal with dissolve
    show vivian dirty with dissolve
    v "О твоей груди, наверное."
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "...Разве это не {i}о чём{/i} ты думаешь?"
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Хмф."
    hide vivian normal with dissolve
    show anima curious with dissolve
    a "Ну, о чём ты думаешь, если не о моей груди, [player_name]?"
    hide anima curious with dissolve
    h "О фестивале."
    h "В смысле, нам пришлось почти всё устанавливать."
    h "Просто немного волнуюсь, как всё пройдёт."
    show anima normal with dissolve
    a "Как я и говорила, ты слишком волнуешься."
    h "Ага..."
    show anima curious with dissolve
    a "Что ж, мы сможем делать, что хотим, так что... хочешь осмотреть фестиваль со мной?"
    h "Всё равно мне нечего делать."
    hide anima curious with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/Japanese_festival1.mp3", loop=True)
    play music schoolevent
    show anima happy with dissolve
    a "А потом мы входили и выходили из телевизора, чтобы спасать людей."
    show anima surprised with dissolve
    a "И если бы мы не успели их вовремя, они бы погибли!"
    h "Понятия не имею, о чём ты."
    show anima normal with dissolve
    a "О сне, который мне снился прошлой ночью."
    show anima angry with dissolve
    a "Чёрт. Будь внимательнее."
    h "Я постараюсь."
    h "Итак, куда пойдём сначала?"
    show anima happy with dissolve
    a "О, давай туда!"
    hide anima happy with dissolve
    "Анима в итоге таскает меня по всей территории школы."
    "Мы посещаем разные стенды и играем в некоторые игры."
    stop sound fadeout 1.0
    scene bg schoolsidebenchnight with fade
    "Не успеваю оглянуться, как становится темно, и мы вдвоём остаёмся одни."
    stop music fadeout 1.0
    play music want_to_be_together
    show anima normal with dissolve
    a "Я очень рада, что встретила тебя."
    h "О-откуда это?"
    show anima worried with dissolve
    a "До того, как я пошла сюда учиться, у меня не было друзей."
    show anima happy with dissolve
    a "Ну, ни у кого из нас не было."
    show anima worried with dissolve
    a "Но... это всё потому, что все считали меня слишком большой обузой."
    show anima normal with dissolve
    a "Но ты, Скаут и Вивиан... все терпели меня."
    show anima happy with dissolve
    a "За это... спасибо."
    h "Я не делал ничего особенного, если честно."
    h "Ты просто оказалась тем, с кем я могу поговорить."
    h "...Я всю жизнь боролся с тем, чтобы заводить друзей."
    h "Начальная школа, средняя школа, старшая школа..."
    h "Я был один во всех них."
    h "Даже после выпуска у меня не было друзей."
    h "Но... потом я встретил тебя и других девушек."
    h "Благодаря вам троим мне ни разу не было скучно."
    show anima curious with dissolve
    a "Тогда скажи мне, я тебе нравлюсь?"
    h "Ч-что?"
    h "Что ты имеешь в виду под «нравишься»?"
    show anima normal with dissolve
    a "Нравишься как человек. Не делай из этого ничего странного."
    h "А, точно."

menu:
    "Я рад, что мы друзья":
        jump iamgladwearefriends

    "Ты мне очень нравишься":
        jump ireallylikeyou

    "Думаю, да":
        jump ithinkido

label iamgladwearefriends:
    $ AnimaPoints += 1
    h "Я рад, что мы друзья."
    show anima happy with dissolve
    a "Я тоже."
    jump theimportantanimaquestion

label ireallylikeyou:
    $ AnimaPoints += 1
    h "Ты мне очень нравишься, Анима."
    show anima curious with dissolve
    a "Хмм..."
    show anima happy with dissolve
    a "Что ж, спасибо."
    jump theimportantanimaquestion

label ithinkido:
    "Думаю, да."
    "Да?"
    h "Э-э, да, конечно."
    show anima surprised with dissolve
    a "Что ж... спасибо, наверное."
    jump theimportantanimaquestion

label theimportantanimaquestion:
    show anima curious with dissolve
    a "Тебе нравится эта школа?"
    h "Школа есть школа, так что не знаю."
    show anima happy with dissolve
    a "Ага, мне тоже школа не нравится."
    hide anima happy with dissolve
    "Часть меня хочет, чтобы такие моменты длились вечно."
    "По крайней мере, надеюсь, мы всё ещё будем друзьями, когда выйдем отсюда."
    "Ведь в этом и смысл этой школы, да?"
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Мы снова в нашей комнате."
    show anima normal with dissolve
    a "Я устала."
    h "Я тоже."
    h "Лучше не опускай мою руку в чашку с тёплой водой сегодня ночью."
    show anima happy with dissolve
    a "Не подсказывай мне идеи."
    h "Меня как раз и беспокоит, что ты хотя бы рассматриваешь это."
    show anima normal with dissolve
    a "Что ж, спокойной ночи."
    h "Спокойной ночи."
    hide anima normal with dissolve


################
#День 12 - Пятница
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "Пора вставать, [player_name]!"
    h "...Доброе утро."
    show anima angry with dissolve
    a "Эх, я надеялась тебя напугать."
    h "Что ж, ты не страшная."
    show anima surprised with dissolve
    a "..."
    show anima curious with dissolve
    a "Что ж, ты встанешь?"
    h "Да."
    h "Дай мне минуту."
    hide anima curious with dissolve
################################################################################
    scene bg cafeteria with fade
    show vivian smile with dissolve
    v "Ты, кажется, в хорошем настроении."
    hide vivian smile with dissolve
    show anima normal with dissolve
    a "Наверное."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "Это ты разорвала бумагу и забросала ей коридоры?"
    hide scout pout with dissolve
    show anima happy with dissolve
    a "Нет~."
    h "Полагаю, это значит, что ты это сделала."
    show anima surprised with dissolve
    a "Почему все всегда думают, что это я делаю плохие вещи?"
    h "Потому что обычно это ты делаешь плохие вещи."
    show anima angry with dissolve
    a "Не делаю."
    h "Определённо делаешь!"
    hide anima angry with dissolve
    show scout surprised with dissolve
    s "...Так она это сделала?"
    hide scout surprised with dissolve
    show anima happy with dissolve
    a "Не я~!"
    hide anima happy with dissolve
    show scout normal with dissolve
    s "А, значит, не делала."
    h "Не ведись на это."
    show scout sad with dissolve
    s "Так, это была ложь?"
    hide scout sad with dissolve
    show anima normal with dissolve
    a "Нет, не ложь."
    show anima happy with dissolve
    a "Я бы когда-нибудь тебе соврала, Скаут?"
    hide anima happy with dissolve
    show scout normal with dissolve
    s "..."
    show scout pout with dissolve
    s "...Наверное."
    hide scout pout with dissolve
    show anima surprised with dissolve
    a "И ты, Скаут!?"
    hide anima surprised with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    $renpy.sound.play("audio/sfx/Taira Komori/Japanese_festival1.mp3", loop=True)
    play music schoolevent
    "Раз мы закончили с едой, думаю, мы можем делать, что хотим."
    h "Что ты хочешь делать сегодня?"
    show anima happy with dissolve
    a "Сюда, [player_name]!"
    hide anima happy with dissolve
    "Что за!? Когда она успела добежать туда?"
    play sound running
    h "Подожди!"
    stop sound fadeout 1.0
################################################################################
    scene bg schoolside with fade
    h "Не забывай. Нам потом придётся помогать со всем разбирать."
    show anima curious with dissolve
    a "Не хочу."
    h "О, да ладно."
    h "Я думал, ты была в восторге от идеи всё сломать?"
    show anima normal with dissolve
    a "Но если это пойдёт на пользу школе, в этом нет веселья."
    h "Тебя бы это убило — повзрослеть хоть немного?"
    show anima angry with dissolve
    a "Но я не хочу."
    h "Я тоже никогда не хотел, но... так должно быть."
    show anima happy with dissolve
    a "О, гляди, вон там!"
    hide anima happy with dissolve
    play sound running
    "Она снова убегает."
    h "Эй! Перестань убегать так!"
################################################################################
    scene bg schoolsidenight with fade
    "Я провёл большую часть дня, бегая за ней."
    "Но всё же, кажется, я хорошо провёл время."
    "Всё было хорошо, пока-"
    h "Анима? Ты притихла."
    stop music fadeout 1.0
    play music weak
    show anima worried with dissolve
    a "Почему? ...Почему вы здесь?"
    ma "Мы пришли тебя навестить. Что-то не так с тем, что мы захотели?"
    wo "Так сколько неприятностей ты на этот раз доставила всем?"
    show anima angry with dissolve
    a "Держитесь... подальше!"
    hide anima angry with dissolve
    play sound running
    "Она начинает убегать."
    h "Эй, ты куда?"
    "Не успеваю опомниться, как она полностью исчезает из виду."
    h "Что это было?"
    ma "Наша дочь доставила тебе неприятности?"
    "О, так это её родители..."
    "Похоже, они не ладят."
    "Не могу сказать, что не видел этого."
    h "Она та ещё заноза, если мягко выражаться."
    a_d "Что ж, понимаю..."
    a_d "Жаль беднягу, с которым она живёт."
    h "Э-э..."
    a_d "Это же не ты, да?"
    a_m "Как обычно."
    a_m "Она всегда куда-то сбегает, доставляя неприятности другим, а потом убегает, когда у неё неприятности."
    h "Как давно она такая?"
    a_m "Хмм... не помню, когда это началось."
    a_m "Она просто однажды начала выходить из себя."
    a_m "Честно говоря, хотелось бы, чтобы она была больше похожа на своего брата."
    h "А он какой?"
    a_d "Он почти никогда не доставлял неприятностей."
    a_d "Этот мальчик ещё и был умным. Всегда получал хорошие оценки."
    "Вот в чём дело... У неё, должно быть, комплекс неполноценности."
    "Не могу же я сказать это её родителям."
    h "Что ж... я пойду искать её."
    a_d "Хмф. Не то чтобы нас это волновало."
    play sound running
    "Я убегаю и начинаю искать Аниму."
################################################################################
    scene bg schoolsidebenchnight with fade
    stop music fadeout 1.0
    play music problem
    "Я бегаю по всей территории кампуса, пытаясь найти Аниму."
    "Её нигде нет."
    h "Анима... где ты!?"
    h "Чёрт... куда она могла пойти?"
    play sound running
    "Я продолжаю бегать."
    "Но куда бы я ни побежал, я не могу её найти."
    t "Что за беготня?"
    stop sound fadeout 1.0
    h "Это из-за Анимы."
    h "Я не могу её найти."
    t "Она снова что-то натворила?"
    h "Не то, чтобы я знал."
    t "Так что случилось?"
    h "Не уверен. Она просто убежала, когда появились её родители."
    t "Знаешь, может, тебе лучше просто оставить её в покое..."
    h "Ты правда думаешь, что это хорошая идея?"
    t "Кто знает?"
    t "Каждому иногда нужно время для себя."
    h "Спасибо."
    t "Увидимся позже."
    "После того как он исчезает, я осматриваюсь."
    "Я хочу её найти."
    "Но стоит ли?"
    "Он был прав?"
    "Стоит ли просто дать ей немного пространства?"

menu:

    "Продолжить искать Аниму":
        jump keeplookingforanima

    "Оставить Аниму в покое":
        jump leave_anima_alone

label keeplookingforanima:
    $ AnimaPoints += 1
    "Нет. Я должен её найти."
    "Мысль о том, что она одна... меня беспокоит."
    "Мне не нравится это чувство, когда я не знаю, где она!"
    play sound running
    stop music fadeout 1.0
    play music outatnight
    "Я не могу перестать бегать повсюду."
    "Но куда бы я ни побежал, я всё ещё не могу её найти."
    show vivian normal with dissolve
    v "Что ты бегаешь, ёжик?"
    h "Почему ты зовёшь меня ёжиком?"
    show vivian smile with dissolve
    v "Не важно. Почему бы тебе не рассказать мне, что ты делаешь?"
    h "Это из-за Анимы."
    h "Я не могу её найти."
    show vivian laugh with dissolve
    v "Ну, у неё есть привычка убегать."
    h "Только в этот раз она была действительно расстроена."
    hide vivian laugh with dissolve
    show scout pout with dissolve
    s "Что ты с ней сделал?"
    h "Ай! Не появляйся ниоткуда так!"
    show scout surprised with dissolve
    s "Так ты что-то сделал?"
    h "Нет. Это не я!"
    h "Скажите. Есть идеи, где мне искать?"
    show scout normal with dissolve
    s "Она, наверное, делает что-то, чего не должна."
    show scout surprised with dissolve
    s "В смысле, она всегда нарушает правила."
    h "Да, но никогда не знаешь, чем она занимается."
    hide scout surprised with dissolve
    show vivian normal with dissolve
    v "Почему бы тебе не попробовать крышу?"
    show vivian sad with dissolve
    v "Я слышала, что туда обычно идут студенты, когда что-то не так."
    h "Понял. Спасибо."
    play sound running
    "Я убегаю к зданию."
    show vivian smile with dissolve
    v "Похоже, он правда её любит, да?"
    hide vivian smile with dissolve
    show scout normal with dissolve
    s "Любит?"
    hide scout normal with dissolve
################################################################################
    stop sound fadeout 1.0
    scene bg schoolroofnight with fade
    stop music fadeout 1.0
    play music happytohavethings
    "Я бегу на крышу."
    h "Анима, где ты!?"
    show anima curious with dissolve
    a "А?"
    show anima surprised with dissolve
    a "[player_name]?"
    play sound running
    "Я подбегаю к ней."
    h "Ты знаешь, как я волновался о тебе?"
    show anima worried with dissolve
    a "Прости."
    h "Почему бы нам не поговорить?"
    show anima normal with dissolve
    a "Позже."
    show anima worried with dissolve
    a "Я бы хотела немного времени для себя."
    h "Значит, мне не стоило приходить..."
    show anima normal with dissolve
    a "Я этого не говорила."
    show anima happy with dissolve
    a "Мне приятно, что ты волнуешься обо мне."
    show anima worried with dissolve
    a "Но... я не готова говорить."
    hide anima worried with dissolve
    "Следующие несколько минут мы молчим."
    h "Пожалуйста, больше так не убегай."
    h "Увидимся, когда вернёшься."
    jump decisiontofindanima

label leave_anima_alone:
    "Думаю, он был прав."
    "Мне стоит просто сдаться."
################################################################################
    scene bg schoolsidebenchnight with fade
    play sound festivalconvos
    stop music fadeout 1.0
    play music outatnight
    "Людей вокруг определённо много."
    "Я так увлёкся поисками Анимы, что даже не заметил, сколько их."
    stop sound fadeout 1.0
    show vivian normal with dissolve
    v "Что ты стоишь, ботан?"
    h "Почему ты зовёшь меня ботаном?"
    show vivian smile with dissolve
    v "Не важно. Почему бы тебе не рассказать мне, что ты делаешь?"
    h "Да, в общем-то, ничего."
    show vivian normal with dissolve
    v "Почему ты не с Анимой?"
    h "Я же говорил. Она мне не девушка."
    show vivian laugh with dissolve
    v "Я не говорила, что она."
    h "О, точно."
    h "Она вроде как убежала."
    hide vivian laugh with dissolve
    show scout pout with dissolve
    s "Что ты с ней сделал?"
    h "Ай! Не появляйся ниоткуда так!"
    show scout surprised with dissolve
    s "Так ты что-то сделал?"
    h "Нет. Это не я!"
    h "Она расстроилась, и я подумал, что мне стоит дать ей немного пространства."
    show scout normal with dissolve
    s "Ты уверен, что она хотела быть одна?"
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Ну, раз в месяц бывает такое время-"
    h "Не думаю, что дело в этом."
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Как ты можешь говорить о таких вещах, как будто это ничего?"
    hide scout pout with dissolve
    show vivian normal with dissolve
    v "Ну, зная Аниму, она, скорее всего, в конце концов появится."
    show vivian smile with dissolve
    v "Так почему бы тебе пока не провести время с нами?"
    h "Хорошо."
    hide vivian smile with dissolve
    stop sound fadeout 1.0
################################################################################
    scene bg schoolsidenight with fade
    "В итоге меня таскают по разным стендам с Вивиан и Скаут."
    "Без Анимы не совсем то же самое, но я всё равно хорошо провёл время."
    show vivian normal with dissolve
    v "Тебя что-то беспокоит?"
    h "А тебя?"
    h "Ты не ведёшь себя как обычно, как большой извращенец."
    show vivian annoyed with dissolve
    v "Почему ты предполагаешь, что я всё время возбуждена?"
    hide vivian annoyed with dissolve
    show scout normal with dissolve
    s "Я думала, это твоя единственная черта характера?"
    hide scout normal with dissolve
    show vivian annoyed with dissolve
    v "Что с вами двумя не так?"
    show vivian normal with dissolve
    v "Я делаю другие вещи в жизни!"
    hide vivian normal with dissolve
    show scout pout with dissolve
    s "Ты делаешь вещи, которые не связаны с мастурбацией?"
    hide scout pout with dissolve
    show vivian annoyed with dissolve
    v "Заткнись, ты!"
    h "В любом случае, спасибо, что провели со мной время."
    show vivian normal with dissolve
    v "А, да. Без проблем."
    show vivian smile with dissolve
    v "Что касается Анимы, уверена, она заговорит с тобой, когда будет готова."
    h "Ты, наверное, права."
    h "Что ж, увидимся позже."
    hide vivian smile with dissolve
    show scout smile with dissolve
    s "Пока."
    hide scout smile with dissolve
    jump decisiontofindanima

label decisiontofindanima:
    stop music fadeout 1.0
    scene bg dormroomnight with fade
    "У меня ушло какое-то время, чтобы вернуться в нашу комнату."
    "Так как Аниму и меня наказали раньше, мне пришлось убираться."
    "Вивиан и Скаут тоже."
    "Однако Анима вообще не появлялась."
    "Ведь она убежала и всё такое."
    "Но теперь мы с ней одни в нашей комнате."
    stop music fadeout 1.0
    play music past
    show anima worried with dissolve
    a "Прости."
    h "За что ты извиняешься?"
    show anima curious with dissolve
    a "Ну, я вроде как убежала."
    show anima worried with dissolve
    a "Я даже не помогала вам с уборкой."
    h "Всё в порядке. Ты была расстроена."
    show anima angry with dissolve
    a "Ты, наверное, догадался, но я не лажу со своими родителями."
    show anima worried with dissolve
    a "Вообще."
    h "Это как-то связано с твоим братом?"
    show anima normal with dissolve
    a "Так они тебе рассказали...?"
    h "Немного."
    show anima worried with dissolve
    a "Я их второй и младший ребёнок."
    show anima angry with dissolve
    a "Мой брат всегда был во всём лучше меня."
    show anima worried with dissolve
    a "Из-за этого все надо мной издевались."
    show anima angry with dissolve
    a "Они всегда спрашивали, почему я не такая хорошая, как он."
    show anima surprised with dissolve
    a "Их ожидания от меня были очень высокими, но я никогда не могла им соответствовать."
    show anima normal with dissolve
    a "Мой брат был очень умным, поэтому он получал высокие оценки и попадал в продвинутые классы."
    show anima worried with dissolve
    a "Я была далеко не такой умной, как он."
    h "Какие у тебя отношения с братом?"
    show anima surprised with dissolve
    a "Ну, он... нормальный."
    h "Что ты имеешь в виду?"
    show anima normal with dissolve
    a "В смысле, мы не так уж близки... он просто единственный в моей семье, кто меня не критикует."
    show anima worried with dissolve
    a "Я на самом деле мало с ним разговаривала."
    show anima normal with dissolve
    a "Я знала, что никогда не смогу быть своим братом."
    show anima worried with dissolve
    a "Но все хотели, чтобы я была больше похожа на него."
    show anima angry with dissolve
    a "Раз я не могла соответствовать их ожиданиям, я начала бунтовать."
    show anima happy with dissolve
    a "Я пыталась сделать их жизнь адом."
    show anima worried with dissolve
    a "Но, думаю, в каком-то смысле мой план сработал наоборот."
    show anima normal with dissolve
    a "На самом деле это не сработало."
    show anima worried with dissolve
    a "И я не могла выбросить всё это из головы."
    show anima normal with dissolve
    a "Мне не было весело, если я не причиняла кому-то боль."
    show anima worried with dissolve
    a "...Я просто хотела бы... чтобы всё могло быть нормальным."
    "После того как она всё это мне рассказала, повисла неловкая тишина."
    h "Звучит так, будто тебе было тяжело, но всё будет хорошо."
    show anima surprised with dissolve
    a "Ты уверен?"
    h "Обещаю, всё будет хорошо."
    h "Не забывай. Теперь я с тобой."
    show anima normal with dissolve
    a "Спасибо, [player_name]."
    hide anima normal with dissolve

#################
#День 13 - Суббота
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music movingon
    "Когда я просыпаюсь, моего будильника нигде нет."
    "Я не настолько от неё завишу, да?"
    "Думаю, мне просто нужно встать."
    "Может, она всё ещё расстроена."
    "Надеюсь, я смогу её найти."
################################################################################
    scene bg cafeteria with fade
    "Завтрак проходит довольно тихо."
    show vivian normal with dissolve
    v "Не похоже на тебя, что ты такой тихий."
    h "Это так?"
    h "Я думал, это Анима создаёт весь шум."
    show vivian smile with dissolve
    v "Похоже, она снова сбежала, да?"
    hide vivian smile with dissolve
    show scout pout with dissolve
    s "Вы двое поссорились?"
    h "Нет, не ссорились."
    show scout normal with dissolve
    s "Тогда что случилось?"
    h "Не уверен."
    h "Я думал, всё было хорошо, но она, должно быть, всё ещё расстроена."
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Это... или она просто планирует свою следующую шалость."
    h "Очень надеюсь, что она прекратит всё это."
    h "Меня ведь тоже за это наказывают, знаешь?"
    show vivian normal with dissolve
    v "Да, потому что что бы твой партнёр ни делал, это становится твоей ответственностью."
    show vivian annoyed with dissolve
    v "Это действительно отстой, и я хочу надрать зад тому, кто это придумал!"
    h "Похоже, мне больше никто не завидует..."
    h "Думаю, все просто не хотят связываться с Анимой."
    show vivian smile with dissolve
    v "Ты правда о ней заботишься, да?"
    h "Допустим."
    hide vivian smile with dissolve
    show scout normal with dissolve
    s "..."
    "Скаут гладит меня по голове."
    "Это даже мило."
    hide scout normal with dissolve
################################################################################
    stop music fadeout 1.0
    scene bg hallway with fade
    "Коридоры пусты."
    "Мне не удалось найти Аниму."
    "Думаю, мне просто нужно вернуться в нашу комнату."
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music animatheme
    a "Я говорю тебе, меня подставили!"
    "По дороге в нашу комнату я слышу её голос."
    "О, что происходит?"
    play sound runninginhall
    "Как только она видит меня, она бежит за мою спину."
    stop sound fadeout 1.0
    h "Значит, ты сбежала, чтобы натворить дел?"
    show anima angry with dissolve
    a "Я ничего не делала в этот раз!"
    h "Не делала?"
    t "Ты правда веришь ей?"

menu:
    "Поверить Аниме":
        jump trustanima

    "Сомневаться в Аниме":
        jump doubtanima

    "Я не могу решить":
        jump cannotdecideifshedidit

label trustanima:
    $ AnimaPoints += 1
    h "Конечно, я поверю тебе на этот раз."
    t "Ты же понимаешь, что больше некому это сделать."
    show anima worried with dissolve
    a "Я говорю тебе, я этого не делала!"
    t "Но ты единственная, кто мог бы сделать что-то подобное!"
    show anima angry with dissolve
    a "Невежливо тыкать пальцем!"
    t "Я просто говорю-"
    h "Ты уверен, что не нужно расследовать это тщательнее?"
    t "Ты учишь меня делать мою работу?"
    h "А, нет. Я не это имел в виду."
    jump totrustornot

label doubtanima:
    $ AnimaBadPoints += 1
    h "Почему я должен тебе верить?"
    show anima surprised with dissolve
    a "Что?"
    a "Как ты можешь быть таким жестоким, [player_name]?"
    h "Прости, но у тебя есть история."
    show anima happy with dissolve
    a "А {i}у тебя{/i} есть история браузера."
    h "Оставь меня в покое."
    show anima normal with dissolve
    a "Я не могу оставить своего партнёра в покое от моих проделок."
    h "Поверь мне. Это то, от чего я бы предпочёл быть в стороне."
    t "Вы двое закончили?"
    jump totrustornot

label cannotdecideifshedidit:
    "Это не то, чтобы я на самом деле видел, как она это делает... так что я не уверен."
    h "Я... не знаю."
    t "Разве это не очевидно, впрочем?"
    h "У меня недостаточно деталей."
    h "У неё есть история, так что, возможно, она это сделала..."
    h "Но она может быть невиновна в кои-то веки."
    h "...Думаю."
    t "Что ж, я не думаю, что это мог быть кто-то другой, кроме неё."
    jump totrustornot

label totrustornot:
    h "Итак... что именно случилось?"
    t "Твоя подруга там ходила и отрезала волосы другому учителю."
    show anima worried with dissolve
    a "Я похожа на человека с ножницами?"
    t "Ты, наверное, просто оставила их."
    h "Скажи мне. Ты разговаривала с этим другим учителем?"
    t "Ну, нет. Он спал."
    h "Как давно он спит?"
    t "Думаю, он отключился после того, как его навестили жена и малыш."
    hide anima worried with dissolve
    play sound walkinginside
    "Секундой позже мы видим малыша, идущего с ножницами."
    h "Думаю, мы нашли виновника."
    "Я присаживаюсь."
    stop sound fadeout 1.0
    h "Эй, привет. Что ты сделал с этими ножницами?"
    "Он смотрит на меня с большой улыбкой."
    k "Я подстриг папу!"
    "Я встаю."
    h "Похоже, ты сделал поспешные выводы."
    t "Э-э... прости за это."
    t "Тебе правда не стоит играть с ножницами так."
    t "Давай, пойдём найдём твою маму."
    k "Хорошо!"
    "Он и ребёнок уходят."
    show anima normal with dissolve
    a "Спасибо, [player_name]."
    show anima curious with dissolve
    a "Не знаю, что бы я делала без тебя."
    hide anima curious with dissolve
################################################################################
    scene bg dormroomnight
    stop music fadeout 1.0
    play music dormtheme
    h "Так тебя сегодня ничего не расстроило?"
    show anima normal with dissolve
    a "Совсем нет."
    show anima happy with dissolve
    a "Я почувствовала себя лучше после нашего вчерашнего разговора."
    show anima curious with dissolve
    a "Думаю."
    h "Не волнуйся о том, что думают твои родители."
    h "Ты, может, и не такая умная, как твой брат, но это не значит, что с тобой что-то не так."
    show anima worried with dissolve
    a "И всё же, когда я вижу этих двоих... я просто..."
    show anima angry with dissolve
    a "Они так меня бесят!"
    h "Да, я понимаю."
    h "Но я с тобой, так что всё будет хорошо."
    show anima worried with dissolve
    a "Надеюсь, ты прав."
    h "Что ж, уже поздно."
    h "Почему бы нам не лечь спать?"
    hide anima worried with dissolve

################
#День 14 - Воскресенье
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    "Утро наступает довольно быстро."
    "Думаю, мне стоит встать-"

    if AnimaPoints >= 13:
        jump anima_romance_ending
    elif AnimaBadPoints >= 4:
        jump anima_bad_ending
    else:
        jump anima_friendship_ending

label anima_romance_ending:
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "П-п-pora вставать, [player_name]."
    h "О, точно."
    show anima normal with dissolve
    a "Итак... ты встанешь?"
    h "Да. Ты будешь смотреть на меня весь день?"
    show anima curious with dissolve
    a "..."
    show anima happy with dissolve
    a "Что ж, тебе не хочется, чтобы я это делала?"
    h "Я бы предпочёл, чтобы нет."
    show anima curious with dissolve
    a "[player_name]?"
    h "Я всё ещё жив, если ты это имела в виду."
    show anima surprised with dissolve
    a "О, хорошо. Я думала, ты мог умереть."
    h "Что с тобой?"
    show anima happy with dissolve
    a "Что ж, думаю, я позволю тебе встать."
    h "Когда ты перестанешь смотреть на меня..."
    show anima normal with dissolve
    a "Ладно, я ухожу."
    h "Спасибо."
    hide anima normal with dissolve
################################################################################
    scene bg cafeteria with fade
    show vivian smile with dissolve
    v "Приятно видеть, что вы двое ладите."
    show vivian dirty with dissolve
    v "Мне даже немного завидно."
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Почему тебе достался [player_name] только для себя?"
    hide scout pout with dissolve
    show anima happy with dissolve
    a "Потому что он мой!"
    h "Эй, я не чей-то."
    hide anima happy with dissolve
    "Девушки шумят за завтраком, как всегда."
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music problems_solved
    "Я один на улице с Анимой."
    show anima normal with dissolve
    a "С начала школы столько всего произошло."
    h "Ага."
    show anima happy with dissolve
    a "Но я правда рада, что встретила тебя."
    h "Я тоже."
    show anima normal with dissolve
    a "Ты был таким хорошим другом для меня."
    show anima curious with dissolve
    a "Но... у меня появились чувства."
    h "Подожди, что?"
    show anima normal with dissolve
    a "Ты... мне нравишься, [player_name]."
    show anima happy with dissolve
    a "Я в тебя влюбилась."
    h "Это слишком быстро."
    show anima worried with dissolve
    a "Ты ведь не разобьёшь мне сердце, да?"
    h "Э-э... нет."
    h "Я просто немного удивлён."
    h "Я думал, мои чувства будут безответными."
    show anima surprised with dissolve
    a "Так ты-"
    h "Да, ты мне давно нравишься."
    show anima normal with dissolve
    a "Давай останемся вместе... навсегда."
    h "Обещаю. Я никогда тебя не оставлю."
    hide anima normal with dissolve
    "И прежде чем я это осознал, у меня появилась девушка."
    "Пожалуйста, Боже. Пусть это продлится."
    "Потому что... я безумно в неё влюблён."
    "И я никогда не перестану её любить."
    $ achievement.grant("Anima_Romance")
    "КОНЦОВКА-РОМАНТИКА - Анима"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/LoveCredits.webm", delay=121, loops=0, stop_music=True)
    return

label anima_friendship_ending:
    stop music fadeout 1.0
    play music animatheme
    show anima happy with dissolve
    a "Пора вставать, [player_name]!"
    h "Я проснулся. Я проснулся."
    show anima curious with dissolve
    a "О, правда?"
    h "Да."
    show anima normal with dissolve
    a "..."
    show anima curious with dissolve
    a "А сейчас?"
    h "Да, всё ещё не сплю."
    show anima normal with dissolve
    a "[player_name]?"
    h "Это всё ещё моё имя."
    show anima curious with dissolve
    a "Ты встанешь?"
    h "Через минуту."
    show anima happy with dissolve
    a "[player_name]?"
    h "Это всё ещё моё имя."
    show anima curious with dissolve
    a "Ты встанешь?"
    h "Я же сказал, что встану."
    hide anima curious with dissolve
################################################################################
    scene bg cafeteria with fade
    show vivian smile with dissolve
    v "Приятно видеть, что вы двое ладите."
    show vivian dirty with dissolve
    v "Мне даже немного завидно."
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Почему тебе достался [player_name] только для себя?"
    hide scout pout with dissolve
    show anima happy with dissolve
    a "Потому что он мой!"
    h "Эй, я не чей-то."
    hide anima happy with dissolve
    "Девушки шумят за завтраком, как всегда."
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music happytohavethings
    "Я один на улице с Анимой."
    show anima normal with dissolve
    a "С начала школы столько всего произошло."
    h "Ага."
    show anima happy with dissolve
    a "Но я рада, что ты был здесь со мной."
    h "Честно говоря, если бы тебя не было, я бы, наверное, не был таким, как сейчас."
    h "Я всегда ненавидел одиночество."
    show anima normal with dissolve
    a "Что ж, теперь ни одному из нас не придётся быть одинокими."
    h "Пожалуйста, только прекрати попадать в неприятности."
    show anima surprised with dissolve
    a "Я постараюсь."
    show anima normal with dissolve
    a "Ты правда важен для меня."
    h "Я чувствую то же самое."
    show anima happy with dissolve
    a "Спасибо, что ты мой лучший друг."
    h "Без проблем."
    h "И... я всегда буду рядом."
    show anima normal with dissolve
    a "Я убью тебя, если ты врёшь."
    h "Будто я бы соврал о чём-то подобном."
    show anima happy with dissolve
    a "Пожалуйста, Боже. Пусть наша дружба продлится вечно."
    hide anima happy with dissolve
    "Прошло всего пара недель."
    "Чтобы снова стать счастливым, потребовалось так мало времени."
    "Всего пару недель назад я был одинок и подавлен."
    "Теперь у меня есть несколько очень хороших друзей."
    "Я тоже хочу, чтобы всё это длилось вечно."
    $ achievement.grant("Anima_Friendship")
    "КОНЦОВКА-ДРУЖБА - Анима"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/FriendCredits.webm", delay=121, loops=0, stop_music=True)
    return

label anima_bad_ending:
    stop music fadeout 1.0
    play music despair
    "Анимы здесь нет."
    "Я думал, ей стало лучше."
    "Она ушла, чтобы снова натворить дел?"
    play sound knocking
    "В дверь внезапно стучат."
    "Я быстро накидываю одежду и открываю."
    t "Прости."
    h "Прости за что? Что случилось?"
    t "Фриманы решили, что не хотят, чтобы Анима оставалась здесь."
    h "Что? Но она взрослая. Разве она не может принимать собственные решения?"
    t "Эти двое не видят свою дочь как взрослую."
    t "В их глазах она просто ребёнок."
    t "В смысле, она ведь доставила тебе кучу неприятностей с тех пор, как вы вместе, да?"
    h "Допустим, но-"
    t "Что ж, может быть, я смогу достать тебе нового партнёра-"
    h "Я не хочу."
    t "А?"
    t "...Понятно. Понимаю."
################################################################################
    scene bg classroom with fade
    "Остаток года тянется мучительно медленно."
    "Без Анимы мне не хватает мотивации."
    "Всё, что я могу делать, это думать о ней."
    "К сожалению, мне так и не удалось найти способ связаться с ней."
    "Это действительно худшее чувство."
    "Не знать, где она и как с ней связаться."
    "Со временем я отдаляюсь от Скаут и Вивиан."
    "В итоге я провёл остаток времени в этой дурацкой школе в одиночку."
    $ achievement.grant("Anima_Gone")
    "ПЛОХАЯ КОНЦОВКА - Анима ушла"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/BadCredits.webm", delay=144, loops=0, stop_music=True)
    return
