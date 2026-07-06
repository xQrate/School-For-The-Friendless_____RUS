label scoutpartner:
    stop music fadeout 1.0
    play music scout_theme
    $ achievement.grant("Scout_Roommate")
    t "Ты будешь жить в одной комнате со Скаут Сегрети."
    "Я правильно услышал?"
    "Я буду жить в комнате... со Скаут?"
    "Как это вообще получилось?"
    show scout normal with dissolve
    s "..."
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "О, боже. Интересно, какими извращёнными вещами вы будете заниматься наедине...?"
    h "Эй, я не собираюсь-"
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Ты опасный?"
    h "Нет. Конечно нет."
    hide scout pout with dissolve
    show vivian smile with dissolve
    v "Он врёт."
    hide vivian smile with dissolve
    show scout surprised with dissolve
    s "О, так ты врёшь?"
    h "Нет, это Вивиан врёт!"
    show scout sad with dissolve
    s "Так она врала?"
    hide scout sad with dissolve
    show vivian dirty with dissolve
    v "Нет, я не врала!"
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Я не понимаю."
    show scout surprised with dissolve
    s "Так кто тогда врёт?"
    h "Просто не верь ничему, что выходит из рта Вивиан."
    hide scout surprised with dissolve
    show anima angry with dissolve
    a "Это нечестно!"
    show anima worried with dissolve
    a "Я тоже хочу играть с [player_name]!"
    h "Эй, почему бы нам не пойти в нашу комнату?"
    h "Чувствую, что все на нас пялятся..."
    hide anima worried with dissolve
    show scout normal with dissolve
    s "Хорошо."
    hide scout normal with dissolve
################################################################################
    play sound enteringdoor
    scene bg dormroom with fade
    "Мы вдвоём идём в нашу комнату."
    stop sound fadeout 1.0
    h "Она намного больше, чем я думал."
    show scout surprised with dissolve
    s "Она больше, чем мой дом."
    h "О, мне жаль..."
    show scout normal with dissolve
    s "Почему тебе жаль?"
    h "Неважно. Давай просто распакуем вещи."
    show scout sad with dissolve
    s "Ты не собираешься ничего со мной сделать?"
    h "Обещаю, что не буду."
    hide scout sad with dissolve
    play sound unpacking
    "Она не очень разговорчива, но мне удаётся немного поговорить с ней, пока мы распаковываем вещи."
    "Честно говоря, я не знаю, что я должен чувствовать по поводу всего этого."
    stop sound fadeout 1.0

################
#День 2 - Вторник
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Наконец-то утро."
    "Если подумать, я почти уверен, что это мой первый раз, когда я остаюсь в школе на ночь."
    "К этому нужно будет привыкнуть."
    "Я медленно поднимаюсь и встаю с кровати."
    "Скаут всё ещё спит."
    "Ах, точно."
    "Я чуть не забыл о ней."
    "Когда я смотрю на неё так, она выглядит довольно мило..."
    "Стоит ли её разбудить?"

menu:
    "Разбудить Скаут":
        jump wakescoutup

    "Не будить Скаут":
        jump donotwakescoutup

label wakescoutup:
    $ ScoutPoints += 1
    "Может, мне стоит...?"
    h "Эй, Скаут... уже утро."
    s "Ещё пять часов, пожалуйста..."
    h "Прости, но тебе нужно встать."
    s "...[player_name]?"
    s "КОГДА Я СЮДА ПОПАЛА И ЧТО ТЫ ДЕЛАЕШЬ В МОЕЙ КОМНАТЕ!?"
    h "Ты забыла? Это {i}наша{/i} комната."
    s "Наша?"
    s "А, точно."
    s "Ты делал что-нибудь со мной, пока я спала?"
    h "Нет."
    s "Хорошо."
    jump wakeherupquestion

label donotwakescoutup:
    "Не, наверное, мне лучше оставить её в покое."
    "Она, наверное, сама встанет."
    s "ИИСУС ХРИСТОС! ГДЕ Я?"
    h "Нет, я не Иисус..."
    s "ЧТО ТЫ ДЕЛАЕШЬ В МОЕЙ КОМНАТЕ!?"
    h "Ты ведь не забыла?"
    h "Это {i}наша{/i} комната."
    s "А, точно."
    s "Ты... делал что-нибудь со мной, пока я спала?"
    h "О, я просто нарисовал на твоём лице, и всё."
    s "Что ты нарисовал?"
    h "Это была шутка."
    h "Я ничего не рисовал."
    s "О."
    s "Так это была ложь?"
    h "Эй, просто не думай об этом."
    h "Ты встаёшь или нет?"
    s "Ага..."
    jump wakeherupquestion

label wakeherupquestion:
    hide scout normal with dissolve
    "Мы оба встали и собираемся выходить."
    "Вместе мы направляемся в столовую."
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    "После того как мы взяли еду, садимся с Анимой и Вивиан."
    show vivian smile with dissolve
    v "Итак, как прошла прошлая ночь?"
    hide vivian smile with dissolve
    show anima happy with dissolve
    a "Да, нам нужны подробности!"
    h "Пожалуйста, не говорите мне, что твой разум уже повреждён Вивиан."
    h "Мы не делали ничего странного, если вы об этом подумали."
    hide anima happy with dissolve
    show scout normal with dissolve
    s "...Он ничего со мной не делал."
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Откуда ты знаешь, что он не врёт?"
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "А, так он врёт?"
    show scout sad with dissolve
    s "Почему ты мне соврал, [player_name]?"
    "Скажите мне, что вы не настолько доверчивы, Скаут."
    h "Вивиан снова врёт. Опять."
    hide scout sad with dissolve
    show vivian laugh with dissolve
    v "Эй, дай мне повеселиться."
    h "Что насчёт вас двоих?"
    h "Кто ваши партнёры?"
    show vivian normal with dissolve
    v "Мы вместе."
    hide vivian normal with dissolve
    show anima normal with dissolve
    a "К сожалению."
    hide anima normal with dissolve
    show vivian annoyed with dissolve
    v "Эй!"
    show vivian normal with dissolve
    v "Что ты имеешь в виду?"
    hide vivian normal with dissolve
    show anima happy with dissolve
    a "Ничего. Просто подкалываю тебя, Вив."
    hide anima happy with dissolve
    show vivian normal with dissolve
    v "Пожалуйста, не говори такое."
    show vivian smile with dissolve
    v "Это ранит мои чувства."
    hide vivian smile with dissolve
    show anima happy with dissolve
    a "А потом ты просто пойдёшь и сделаешь это пальцем, и всё будет нормально."
    hide anima happy with dissolve
    show vivian annoyed with dissolve
    v "Как ты смеешь!"
    hide vivian annoyed with dissolve
    show anima curious with dissolve
    a "Я просто честна."
    hide anima curious with dissolve
    show scout surprised with dissolve
    s "[player_name]?"
    h "Да, Скаут?"
    show scout normal with dissolve
    s "Они странные."
    h "Да, они такие."
    hide scout normal with dissolve
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music startingschool
    "Пока мы идём по коридору, мне кажется, что все на нас пялятся."
    "Скаут, кажется, не замечает, но меня это правда начинает беспокоить."
    scene bg classroom with fade
    "Мы добираемся до класса, и он такой же скучный, как я и думал."
    "Я смотрю в окно, пока учитель говорит."
    "Он упоминает что-то о наших партнёрах, говоря, что мы будем нести ответственность за действия друг друга."
    "Это может быть проблемой, учитывая, что Вивиан и Анима такие, какие они есть."
    "Но почему я должен о них беспокоиться?"
    "Моя партнёрша — Скаут."
################################################################################
    scene bg classroom with fade
    "После уроков Скаут продолжает подходить к моей парте."
    "Она в основном молчит, так что я правда не знаю, о чём мне говорить."
    h "Итак, эм... хорошая погода."
    show scout surprised with dissolve
    s "Хорошая?"
    h "Не знаю."
    h "Я не сильно разбираюсь в погоде."
    show scout normal with dissolve
    s "..."
    show scout smile with dissolve
    s "Тебе нравятся призраки?"
    h "Ну... у меня нет к ним никаких чувств."
    show scout pout with dissolve
    s "Понятно."
    show scout normal with dissolve
    s "Ты будешь искать призраков со мной?"
    h "Я подумаю."
    show scout smile with dissolve
    s "Хорошо."
    hide scout smile with dissolve
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music afterschool
    "Это заняло целую вечность, но день наконец-то закончился."
    show scout normal with dissolve
    s "Уроки закончились, [player_name]."
    h "Я знаю."
    show scout smile with dissolve
    s "Я просто хотела увидеть тебя."
    h "Я в порядке."
    h "Почему бы тебе не пойти вперёд?"
    h "Я догоню позже."
    show scout pout with dissolve
    s "Но... я хочу пойти с тобой."
    h "Тогда можешь подождать снаружи."
    show scout smile with dissolve
    s "Хорошо."
    hide scout smile with dissolve
    play sound footsteps
    "Затем она выходит из комнаты."
    play sound walkinginside
    "После того как она уходит, к нам подходит учитель."
    t "Итак, как тебе школа?"
    h "Школа есть школа."
    t "Что ж, я ожидал подобного ответа."
    t "Но что ты думаешь о Скаут?"
    h "Что я... думаю?"
    t "Ей действительно нужен друг, так что надеюсь, ты будешь рядом с ней."
    h "Ты что-то знаешь о ней?"
    t "Рассказать тебе об этом — это к ней."
    t "Не буду врать. Я за неё переживаю."
    h "Почему?"
    t "...Она моя племянница; могу сказать хотя бы это."
    "Я не ожидал такого поворота."
    h "А."
    t "Так могу я на тебя рассчитывать?"

menu:
    "Сделаю всё возможное":
        jump iwilldomybest

    "Может быть...":
        jump maybeiwilltry

    "Не думаю":
        jump i_do_not_think_so

label iwilldomybest:
    $ ScoutPoints += 1
    h "Сделаю всё возможное."
    t "Хорошо."
    jump teacheraskedaboutscout

label maybeiwilltry:
    h "Я... постараюсь."
    t "Сделай всё, чтобы её не расстраивать."
    jump teacheraskedaboutscout

label i_do_not_think_so:
    $ ScoutBadPoints += 1
    "Я правда не думаю, что смогу это сделать."
    h "Эм... может быть... я думаю."
    t "Хмм..."
    t "Что ж, рассчитываю, что ты будешь присматривать за ней."
    jump teacheraskedaboutscout

label teacheraskedaboutscout:
    t "Это всё, что мне нужно было знать."
    t "Лучше иди."
    t "Она же ждёт тебя снаружи, да?"
    h "Ты подслушивал?"
    t "Нет. Просто догадался, что она там."
    h "Что ж, увидимся позже."
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    "Я выхожу в коридор и нахожу Скаут."
    "Она... действительно меня ждала."
    h "Прости за это."
    h "Пойдём."
    show scout normal with dissolve
    s "О чём вы говорили?"
    h "О, ничего важного."
    show scout sad with dissolve
    s "Это было... обо мне?"
    h "Не волнуйся."
    hide scout sad with dissolve
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    show censoredplate with dissolve
    h "Даже не знаю, что это должно быть."
    hide censoredplate with dissolve
    show vivian normal with dissolve
    v "Не узнаёшь?"
    show vivian dirty with dissolve
    v "Это милый, большой, волосатый [[ЦЕНЗУРА]."
    h "Ого, не думаю, что кто-то хочет, чтобы я услышал это предложение."
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Я думала, это для того, кто это читает."
    hide scout normal with dissolve
    show anima curious with dissolve
    a "Ты правда говоришь некоторые из самых странных вещей, да?"
    hide anima curious with dissolve
    show scout normal with dissolve
    s "Это было странно?"
    h "Да."
    h "Не думаю, что кто-либо из нас знает, о чём ты."
    h "Итак, Анима... каково это — жить в одной комнате с Вивиан?"
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "О, ты бы не поверил, сколько всего она напихала под кровать."
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "Какого рода вещей?"
    hide scout normal with dissolve
    show vivian annoyed with dissolve
    v "Эй, почему ты рассказываешь такого рода информацию?"
    hide vivian annoyed with dissolve
    show anima happy with dissolve
    a "Не думаю, что смогу что-то сказать без цензуры."
    h "Настолько плохо?"
    hide anima happy with dissolve
    show scout normal with dissolve
    s "О чём они говорят?"
    h "Узнаешь, когда подрастёшь."
    show scout pout with dissolve
    s "Но мы одного возраста."
    hide scout pout with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Мы снова в нашей комнате."
    h "Боже... не знаю, сколько ещё взглядов я выдержу..."
    show scout normal with dissolve
    s "Взглядов? Каких взглядов?"
    h "Ты не чувствовала, что кто-то на тебя смотрит?"
    show scout sad with dissolve
    s "Нет."
    h "Ну, все смотрели на нас весь день."
    show scout surprised with dissolve
    s "Зачем бы им это делать?"
    h "Думаю, они завидуют или что-то в этом роде."
    show scout normal with dissolve
    s "Зачем им завидовать...?"
    h "Ну, я парень... ты девушка..."
    h "Мы делим комнату..."
    show scout sad with dissolve
    s "..."
    show scout normal with dissolve
    s "Я не понимаю."
    h "Что ж, как мне тогда это объяснить?"
    show scout sad with dissolve
    s "..."
    show scout surprised with dissolve
    s "...А!"
    show scout smile with dissolve
    s "Я поняла."
    show scout pout with dissolve
    s "Ты ведь ничего со мной не делал прошлой ночью, пока я спала?"
    h "Почему мне кажется, что мы уже не о том говорим?"

##################
#День 3 - Среда
##################
    stop music fadeout 1.0
    scene bg dormroom with fade
    "Время для очередного утра в этой школе."
    "Как и вчера, я встаю первым."
    "Совсем немного времени нужно, чтобы Скаут тоже поднялась."
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    "Снова время завтрака."
    "Как-то мы с ней пришли раньше Вивиан и Анимы."
    "Смотрю на Скаут, которая играет со своей едой."
    "...Такая милая."
    "В смысле, что?"
    "Я качаю головой."
    show scout surprised with dissolve
    s "Что-то не так, [player_name]?"
    h "А, нет. Ничего."
    show scout normal with dissolve
    s "Где остальные?"
    h "Не знаю."
    "Как по команде, появляются Анима и Вивиан."
    hide scout normal with dissolve
    show anima happy with dissolve
    a "Мы здесь."
    h "Вы опоздали."
    show anima curious with dissolve
    a "Я не знала, что есть правило о том, когда мы должны сюда приходить?"
    h "Не бери в голову. Просто хотела тебя поддеть."
    show anima worried with dissolve
    a "Что ж, не надо."
    show anima happy with dissolve
    a "В любом случае, если хочешь знать, почему мы опоздали, это потому что Вив не спала всю ночь [[ЦЕНЗУРА]."
    h "Даже не буду спрашивать, что это было..."
    hide anima happy with dissolve
    show vivian annoyed with dissolve
    v "Эй, у тебя есть проблемы с тем, что я [[ЦЕНЗУРА]? Я могу [[ЦЕНЗУРА] когда захочу, хорошо?"
    a "Боже. Не нужно так защищаться."
    hide vivian annoyed with dissolve
    show scout normal with dissolve
    s "Почему они такие странные?"
    h "На этот вопрос наука не может ответить."
    hide scout normal with dissolve
    show anima surprised with dissolve
    a "Эй!"
    hide anima surprised with dissolve
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music teacher
    t "Хорошо, все."
    t "У меня особое задание для всех."
    t "Надеюсь, вы поладили со своими партнёрами, раз у вас было время узнать друг друга."
    t "Для этого задания вы будете работать со своим партнёром."
    t "А для идиота, которому нужно повторять — это значит с твоим назначенным партнёром."
    t "Понятно?"
    t "Хорошо."
    t "Теперь вы все возьмёте одну из тем на доске."
    t "Все они были предложены разными студентами."
    t "И только две из них были отклонены."
    t "Так что... мы не будем обсуждать, каких учителей проще всего «ударить»."
    t "...И мы не будем изучать ничего сексуального."
    show anima angry with dissolve
    a "Это чушь!"
    hide anima angry with dissolve
    show vivian annoyed with dissolve
    v "Какого чёрта!?"
    hide vivian annoyed with dissolve
    t "Закройте рты, пожалуйста."
################################################################################
    scene bg classroom with fade
    stop music fadeout 1.0
    play music scout_theme
    show scout normal with dissolve
    s "Что ты хочешь делать?"
    h "Не знаю."
    h "А что тебя интересует?"
    show scout pout with dissolve
    s "Ни одна из тем не была о призраках."
    show scout sad with dissolve
    s "Я разочарована."
    h "Почему ты так интересуешься призраками?"
    show scout smile with dissolve
    s "Потому что они такие классные."
    h "Но что если они тебя преследуют?"
    h "Что если призраки совсем не добрые?"
    show scout normal with dissolve
    s "..."
    show scout surprised with dissolve
    s "...Ты правда думаешь, что они могут так поступить?"
    h "В большинстве историй, которые я слышу, призраки не очень добрые."
    show scout normal with dissolve
    s "..."
    show scout surprised with dissolve
    s "...А что если где-то есть добрый призрак?"
    h "Ты уверена, что призраки вообще реальны?"
    show scout pout with dissolve
    s "Они реальны, [player_name]."
    h "Что ж, быстро."
    h "Эм... наверное, есть похожая тема, которую мы можем выбрать."
    h "Давай возьмём что-то такое."
    hide scout pout with dissolve
################################################################################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music dormtheme
    "Мы вдвоём в нашей комнате, делаем исследование."
    show scout smile with dissolve
    s "Это звучит интересно."
    h "Эй, сосредоточься."
    h "Это даже не то, что мы исследуем."
    show scout sad with dissolve
    s "Но... призраки..."
    h "Я не хочу, чтобы мы провалили задание, ладно?"
    show scout pout with dissolve
    s "Но... призраки..."
    h "Как-нибудь в другой раз, ладно?"
    show scout normal with dissolve
    s "..."
    show scout pout with dissolve
    s "Ладно."
    h "Пожалуйста, отнесись к этому серьёзно."
    show scout normal with dissolve
    s "Я отношусь к этому серьёзно!"
    h "Поверю, когда увижу."
    scene bg dormroomnight with fade
    hide scout normal with dissolve
    "В итоге мы засиделись допоздна за работой."

#################
#День 4 - Четверг
#################

    scene bg dormroom with fade
    "Когда наступает утро, я снова встаю раньше Скаут."
    "Мы оба одеваемся и идём в столовую."
################################################################################
    scene bg cafeteria with fade
    show anima normal with dissolve
    a "Доброе утро."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "Утро?"
    hide scout normal with dissolve
    show anima curious with dissolve
    a "Вы вчера спали?"
    hide anima curious with dissolve
    show scout normal with dissolve
    s "Это была шутка."
    hide scout normal with dissolve
    show anima worried with dissolve
    a "Знаешь, с тобой иногда сложно понять."
    h "А что насчёт тебя, Анима?"
    h "Ты тоже не выглядишь выспавшейся..."
    show anima happy with dissolve
    a "О, ты даже не хочешь знать, чем занималась Вивиан..."
    h "О, уверен, что не хочу."
    hide anima happy with dissolve
################################################################################
    stop music fadeout 1.0
    scene bg classroom with fade
    "Мы со Скаут провели большую часть дня за работой над проектом."
    "Немного сложно удерживать её внимание."
    "Но... сегодня мы сделали хороший прогресс."

################
#День 5 - Пятница
################
    scene bg classroom with fade
    "Наступает следующий день, и снова я встаю раньше Скаут."
    "На протяжении уроков мы работаем над проектом, когда есть возможность."
    "Удивительно, но сегодня Скаут действительно вовлечена в процесс."
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Мы снова в нашей комнате, пытаемся закончить проект."
    h "Думаю, мы почти закончили."
    show scout normal with dissolve
    s "Не думаю, что когда-либо так усердно работала."
    h "Да, это было немного сложнее, чем то, к чему я привык."
    "После нескольких часов работы над проектом мы наконец-то заканчиваем."
    show scout smile with dissolve
    s "Мы закончили?"
    h "Да, закончили."
    show scout normal with dissolve
    s "Я была полезной?"

menu:
    "Ты была очень полезна":
        jump youwereveryhelpful

    "Ты, наверное, была полезна":
        jump youwereprobablyhelpful

    "Ты не была полезной":
        jump youwerenothelpful

label youwereveryhelpful:
    $ ScoutPoints += 1
    h "Ты была очень полезна."
    show scout smile with dissolve
    s "Ура..."
    jump was_scout_helpful

label youwereprobablyhelpful:
    h "Наверное."
    show scout smile with dissolve
    s "..."
    jump was_scout_helpful

label youwerenothelpful:
    $ ScoutBadPoints += 1
    h "..."
    "Не особо."
    show scout pout with dissolve
    s "..."
    h "Эм, у тебя неплохо получилось."
    jump was_scout_helpful

label was_scout_helpful:
    h "Не знаю как ты, но я реально устал."
    h "Почему бы нам не лечь спать?"
    show scout normal with dissolve
    s "Х-хорошо."
    "Внезапно она перестаёт двигаться."
    hide scout normal with dissolve
    h "Эм, Скаут?"
    "Никакого ответа."
    "Я подхожу к ней."
    "Она спит? Стоя???"
    h "Давай уложим тебя в кровать."
    s "..."
    s "Спокойной ночи, [player_name]."

#################
#День 6 - Суббота
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music weekend
    "Наконец-то. Выходные."
    "Казалось, наши уроки никогда не закончатся."
    "Ну, я особо не могу снова уснуть, так что, думаю, встану."
    "Я встаю с кровати и накидываю одежду."
    "Смотрю на Скаут, которая всё ещё спит."
    "Может, мне дать ей поспать...?"
    s "[player_name]?"
    h "О, ты не спишь."
    s "Ты ведь не уйдёшь без меня, да?"
    "А я не должен был?"
    h "О, конечно нет."
    h "Как я мог бросить тебя?"
################################################################################
    scene bg cafeteria with fade
    show vivian dirty with dissolve
    v "Так что вы, голубки, планируете на выходные?"
    h "Мы не встречаемся и всё такое."
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Я просто хочу быть с [player_name]."
    h "Э-э-эй! Как ты можешь такое говорить с невозмутимым лицом?"
    show scout sad with dissolve
    s "Я что-то не так сделала?"
    hide scout sad with dissolve
    show anima happy with dissolve
    a "Нет, конечно нет!"
    "Анима гладит её по голове."
    hide anima happy with dissolve
    show scout pout with dissolve
    s "Я не кошка."
    hide scout pout with dissolve
    show anima surprised with dissolve
    a "Не кошка?"
    hide anima surprised with dissolve
    show scout surprised with dissolve
    s "Подожди... это значит, что я кошка?"
    h "Нет, ты не кошка, Скаут."
    show scout sad with dissolve
    s "Оу. Как разочаровывает."
    "Она... это серьёзно, да?"
    hide scout sad with dissolve
    show vivian normal with dissolve
    v "Шутки в сторону, вы двое закончили проект, да?"
    h "Да. Еле-еле."
    hide vivian normal with dissolve
    show scout smile with dissolve
    s "Я помогала."
    hide scout smile with dissolve
    show vivian normal with dissolve
    v "Я... уверена, что помогала."
    hide vivian normal with dissolve
################################################################################
    scene bg lounge with fade
    stop music fadeout 1.0
    play music goingout
    show scout smile with dissolve
    s "Итак, что ты хочешь делать сегодня?"
    h "Не знаю. А ты что хочешь делать?"
    show scout normal with dissolve
    s "Давай куда-нибудь сходим."
    h "Но куда?"
    show scout surprised with dissolve
    s "Эм... не знаю."
    h "Почему бы нам просто не выйти на улицу и не посмотреть, что там есть?"
    show scout normal with dissolve
    s "Хорошо."
    hide scout normal with dissolve
################################################################################
    scene bg neighborhood with fade
    play sound walkingoutside
    "Мы вдвоём гуляем по городу."
    "Скаут не говорит ни слова."
    stop sound fadeout 1.0
    h "Эм..."
    show scout surprised with dissolve
    s "...?"
    h "Э-э..."
    show scout normal with dissolve
    s "Что-то не так?"
    h "Ничего."
    h "Просто иногда не умею вести разговоры."
    show scout surprised with dissolve
    s "Ты впервые в городе?"
    h "Да. У меня никогда не было возможности выйти."
    h "Думаю, ты тоже впервые?"
    h "Ты не выглядишь как человек, который часто выходит."
    show scout normal with dissolve
    s "Это было заметно?"
    "..."
    hide scout normal with dissolve
################################################################################
    scene bg neighborhood with fade
    play sound walkingoutside
    "Мы просто прогуливаемся и разговариваем какое-то время."
    "Она немного рассказывает о себе, а я — о себе."
    "В основном она говорит о своей одержимости призраками."
    "Пока мы гуляли, мы прошли мимо нескольких мест."
    "Может, она захочет пойти в одно из них...?"
    stop sound fadeout 1.0
    h "Эй, Скаут... хочешь где-нибудь остановиться?"
    show scout normal with dissolve
    s "Куда ты хочешь пойти?"

menu:

    "Пойти в парк":
        jump gototheparkwithscout

    "Пойти в кафе":
        jump gotoacafewithscout

    "Пойти за покупками":
        jump goshoppingwithscout

    "Пойти в аркаду":
        jump gotoarcadewithscout

label gototheparkwithscout:
    h "Есть парк недалеко отсюда."
    h "Хочешь пойти туда?"
    show scout smile with dissolve
    s "Конечно."
    hide scout smile with dissolve
    stop music fadeout 1.0
    play music doingstuff
    play sound walkingoutside
    scene bg park with fade
    "Мы оба идём в ближайший парк."
    "Здесь не так много людей."
    stop sound fadeout 1.0
    show scout normal with dissolve
    s "Хочешь поиграть в игру?"
    h "Эм, во что ты хочешь поиграть?"
    show scout smile with dissolve
    s "Давай сыграем в прятки!"
    "Мы не слишком взрослые для этого...?"
    show scout sad with dissolve
    s "Пожалуйста...?"
    h "А, ладно."
    h "Почему бы и нет?"
    show scout smile with dissolve
    s "Я буду прятаться первой!"
    hide scout smile with dissolve
    play sound running
    "Она быстро убегает!"
    h "Подожди-"
    h "Хех."
    h "Что ж, тогда начну считать."
    stop sound fadeout 1.0
################################################################################
    scene bg park with fade
    play sound running
    "Я бегаю по всему парку, ища Скаут."
    "Чёрт. Куда она вообще спряталась?"
    "Не хочу сдаваться, так что буду продолжать искать."
    "Я продолжаю бегать по всему парку."
    stop sound fadeout 1.0
################################################################################
    scene bg park with fade
    show scout smile with dissolve
    s "Я победила!"
    h "Определённо."
    "Я глажу её по голове, и она улыбается в ответ."
    h "Я устал."
    hide scout smile with dissolve
    jump endofscoutdate

label gotoacafewithscout:
    h "Мы проходили мимо кафе раньше."
    h "Хочешь перекусить?"
    show scout smile with dissolve
    s "Конечно."
    hide scout smile with dissolve
################################################################################
    scene bg cafe with fade
    stop music fadeout 1.0
    play music bartheme
    "Кафе почти пустое."
    h "Ого, здесь почти никого нет..."
    h "Что ж... давай сядем где-нибудь."
    "Мы вдвоём садимся за столик."
    h "Итак, эм, что ты думаешь о школе?"
    show scout surprised with dissolve
    s "Ты знал, что в подвале могут быть призраки?"
    h "Что?"
    show scout normal with dissolve
    s "В подвале могут быть призраки."
    "Точно. У неё эта странная одержимость призраками..."
    h "Тогда будь осторожна."
    show scout smile with dissolve
    s "Буду."
    show scout surprised with dissolve
    s "Наверное."
    h "Очень на это надеюсь."
    h "Я правда не хочу, чтобы ты попала в неприятности."
    hide scout surprised with dissolve
################################################################################
    "Мы получаем еду и уходим после того, как поедим."
    jump endofscoutdate

label goshoppingwithscout:
    h "Давай пойдём за покупками."
    show scout surprised with dissolve
    s "Тебе нравится шоппинг?"
    h "Не особо."
    h "Но мы можем найти что-то, что понравится хотя бы одному из нас."
    hide scout surprised with dissolve
################################################################################
    scene bg mall with fade
    stop music fadeout 1.0
    play music shopping
    "Похоже, поблизости есть торговый центр."
    show scout surprised with dissolve
    s "..."
    h "Что-то не так?"
    show scout smile with dissolve
    s "Он большой."
    "Она хватает меня за руку."
    h "Ч-что ты делаешь?"
    show scout pout with dissolve
    s "Я не хочу потеряться."
    h "О... ладно."
    hide scout pout with dissolve
    "Люди точно неправильно поймут."
    "Но всё же то, что она хочет держать меня за руку... это мило."
    "Мы вдвоём ходим по всему торговому центру."
    "В конце концов Скаут находит что-то, что хочет."
    "Это брелок-призрак."
    show scout normal with dissolve
    s "Можем купить этот?"
    h "Конечно."
    show scout smile with dissolve
    s "Разве он не милый?"
    h "Конечно."
    show scout normal with dissolve
    s "Ты правда так думаешь?"
    h "Э-э... да."
    hide scout normal with dissolve
    "Прежде чем мы уходим из торгового центра, я покупаю его для неё."
    jump endofscoutdate

label gotoarcadewithscout:
    h "А как насчёт аркады?"
    h "Думаю, мы проходили мимо одной не так давно."
    show scout normal with dissolve
    s "Ты хорошо играешь?"
    h "Нормально."
    show scout smile with dissolve
    s "Тогда пойдём."
    hide scout smile with dissolve
################################################################################
    scene bg arcade with fade
    $renpy.sound.play("audio/sfx/Taira Komori/game_center.mp3", loop=True)
    stop music fadeout 1.0
    play music gaming
    "Мы оба заходим в аркаду."
    show scout surprised with dissolve
    s "Тут темно."
    "Она хватает меня за руку."
    h "Ч-что ты делаешь?"
    show scout normal with dissolve
    s "..."
    h "Только не говори мне, что ты боишься темноты...?"
    show scout pout with dissolve
    s "...Не боюсь!"
    "Тут даже не так уж темно..."
    hide scout pout with dissolve
    stop sound fadeout 1.0
################################################################################
    scene bg arcade with fade
    "Мы оказываемся за игрой-головоломкой."
    "Я очень сосредоточен на своей стороне экрана."
    "Затем бросаю взгляд и вижу... Скаут не очень в этом хороша."
    "Тем не менее, я вижу, что она действительно сосредоточена."
    "Может, мне стоит быть с ней помягче...?"
    "Я победил."
    show scout normal with dissolve
    s "Можем сыграть ещё раз?"
    h "Конечно."
    hide scout normal with dissolve
################################################################################
    scene bg arcade with fade
    "Я начинаю чувствовать себя плохо, потому что продолжал побеждать."
    show scout surprised with dissolve
    s "Ты в этом хорош."
    "Чувствую, что я более средний, чем что-либо..."
    h "Э-э, да... наверное."
    hide scout surprised with dissolve
################################################################################
    scene bg arcade with fade
    show scout smile with dissolve
    s "Это было весело."
    show scout normal with dissolve
    s "Можем сыграть ещё как-нибудь?"
    h "Да. Я как-нибудь снова приведу тебя сюда."
    show scout smile with dissolve
    s "Хорошо."
    h "Что ж... думаю, нам пора идти."
    hide scout smile with dissolve
    jump endofscoutdate

label endofscoutdate:
    scene bg waytoschoolrain with fade
    stop music fadeout 1.0
    play music rainingtheme
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    "Начался дождь."
    show scout normal with dissolve
    s "Идёт дождь."
    h "Да."
    h "Нам, наверное, стоит зайти внутрь-"
    hide scout normal with dissolve
    play sound splash
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    "Не успеваю я договорить, как она начинает прыгать по луже."
    h "Эй, ты же меня всю обольёшь!"
    "Она останавливается на секунду, а затем снова прыгает."
    "Я вздыхаю в ответ."
    h "Знаешь, нам правда пора идти..."
    h "Не хочу, чтобы ты простудилась."
    show scout pout with dissolve
    s "Но я хочу поиграть под дождём..."
    "Чтобы дойти до общежития, понадобится вечность, да?"
    hide scout pout with dissolve
################################################################################
    scene bg waytoschoolrain with fade
    play sound splash
    $renpy.sound.play("audio/sfx/Taira Komori/rain_loop.mp3", loop=True)
    "Скаут прыгает по каждой луже, которую видит."
    "Сначала это было мило, но теперь начинает немного раздражать."
    "Но несмотря на это, я рад, что она такая."
    "Не думаю, что когда-либо встречал кого-то настолько игривого."
    "Что ж... может, есть Анима, но она... ну, Анима."
    show scout normal with dissolve
    s "О чём ты думаешь, [player_name]?"
    h "О... ни о чём."
    show scout surprised with dissolve
    s "Может быть... ты в меня влюбился?"
    h "Продолжай мечтать."
    hide scout surprised with dissolve
################################################################################
    stop sound fadeout 1.0
    scene bg lounge with fade
    stop music fadeout 1.0
    play music raincleared
    "Когда мы вернулись в общежития, мы промокли насквозь."
    show vivian dirty with dissolve
    v "Что ты с ней сделал?"
    h "Ничего."
    show vivian smile with dissolve
    v "Почему она вся мокрая?"
    show vivian dirty with dissolve
    v "Только не говори мне, что ты-"
    hide vivian dirty with dissolve
    show scout smile with dissolve
    s "Я промочила [player_name]!"
    h "Эй, не говори так!"
    hide scout smile with dissolve
    show vivian smile with dissolve
    v "Ого, я и не знала, что ты на такое способен..."
    hide vivian smile with dissolve
    show anima normal with dissolve
    a "Эй, Вив. Что происходит?"
    show anima surprised with dissolve
    a "...Ого, вы оба мокрые."
    h "Ну, кому-то здесь пришлось прыгать в каждую лужу, которую мы видели."
    hide anima surprised with dissolve
    show scout smile with dissolve
    s "Я ни о чём не жалею."
    hide scout smile with dissolve
################################################################################
    scene bg cafeteria with fade
    "Мы снова в столовой."
    show anima surprised with dissolve
    a "Куда ты всё это деваешь?"
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "Что деваю?"
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Просто поражена тем, сколько ты можешь съесть."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "Почему?"
    hide scout normal with dissolve
    show anima normal with dissolve
    a "Ну... большинство людей столько не съедают."
    hide anima normal with dissolve
    show scout surprised with dissolve
    s "Это ненормально?"
    show scout normal with dissolve
    s "..."
    show scout smile with dissolve
    s "Ещё."
    hide scout smile with dissolve
    show anima curious with dissolve
    a "...?"
    hide anima curious with dissolve
    show scout normal with dissolve
    s "Нужно ещё еды."
    hide scout normal with dissolve
    "Она встаёт из-за стола."
    show vivian normal with dissolve
    v "Не думаю, что когда-либо встречала кого-то, кто ест так много, как она."
    h "Я раньше много ел, но далеко не так много, как Скаут."
    h "Её аппетит — как у пятнадцати подростков вместе взятых."
    hide vivian normal with dissolve
    show anima normal with dissolve
    a "Ты ревнуешь?"
    h "Не особо."
    hide anima normal with dissolve
    show scout smile with dissolve
    s "Я вернулась."
    "Скаут садится обратно с вдвое большим количеством еды, чем раньше."
    "..."
    "Как она вообще это делает?"
    hide scout smile with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music cloudy
    "Мы снова в нашей комнате."
    "Глядя в окно, мы видим, что дождь полностью прекратился."
    "За окном только серое небо."
    "Смотрю на Скаут."
    "...Она спит."
    "Я... должен уложить её в кровать."
    "Подхожу к ней и несу её в кровать."
    h "Спокойной ночи, Скаут."
    "Прежде чем я успеваю встать, она обнимает меня."
    s "Спокойной ночи, [player_name]."
    h "Э-э, да... но ты не могла бы меня отпустить?"
    "Она меня не отпускает."
    s "Давай поспим... вместе."
    h "Пожалуйста... отпусти меня."
    h "Это было бы совсем не к месту."
    "Сколько бы я ни протестовал, она меня не отпускает."
    "Не успеваю оглянуться, как засыпаю."

################
#День 7 - Воскресенье
################
    scene bg dormroom with fade
    stop music fadeout 1.0
    "Как долго я спал?"
    "И что произошло прошлой ночью?"
    "А, точно. Скаут не отпускала меня."
    "Есть ли способ выбраться из её хватки, не разбудив её?"
    s "[player_name]?"
    "Чёрт."
    stop music fadeout 1.0
    play music suspicious_scout
    s "Что ты делаешь?"
    h "Э-э... это не то, что выглядит."
    s "Ты чувствовал себя одиноко...?"
    h "А?"
    s "Это потому что ты не хотел спать один...?"
    h "Это был несчастный случай, клянусь!"
    s "Что ты делал прошлой ночью?"
    h "Ты уснула, так что я отнёс тебя в кровать."
    h "Я собирался вернуться в свою, но ты обняла меня и не отпускала."
    s "Это то, что произошло?"
    h "Да."
    s "Значит, ты спал со мной?"
    h "..."
    s "Ты делал что-нибудь со мной?"
    h "Кроме как пытаться вырваться и пойти в свою кровать, нет."
    s "О... ладно."
    s "Но... если тебе одиноко или страшно, ты можешь... поспать со мной."
    h "Мы правда не должны."
    s "Почему нет?"
    h "Потому что это может быть проблемой."
    s "...Я не понимаю."
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music scout_theme
    show vivian normal with dissolve
    v "Вы двое выглядите отдохнувшими."
    h "Допустим."
    show vivian dirty with dissolve
    v "Прошлой ночью случилось что-то хорошее?"
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Мы спали вместе."
    "..."
    "Почему? Почему ты только что это сказала?"
    hide scout normal with dissolve
    show vivian smile with dissolve
    v "О?"
    show vivian normal with dissolve
    v "Будь осторожна, Скаут."
    show vivian dirty with dissolve
    v "Парни могут быть довольно похотливыми."
    hide vivian dirty with dissolve
    show anima happy with dissolve
    a "Не думаю, что [player_name] хоть наполовину такой же похотливый, как ты."
    hide anima happy with dissolve
    show vivian annoyed with dissolve
    v "С чего ты взяла, что я похотливая?"
    hide vivian annoyed with dissolve
    show anima normal with dissolve
    a "Просто тот факт, что ты [[ЦЕНЗУРА] всю ночь."
    hide anima normal with dissolve
    show vivian annoyed with dissolve
    v "...Хмф."
    "Я так рад, что Вивиан не моя соседка."
    hide vivian annoyed with dissolve
    show scout sad with dissolve
    s "Мы сделали что-то плохое?"
    h "Нет, ничего плохого не случилось."
    hide scout sad with dissolve
    show anima curious with dissolve
    a "Я запуталась."
    show anima surprised with dissolve
    a "Разве она не сказала, что вы двое спали вместе?"
    h "Мы не делали ничего неподобающего."
    "Я объясняю им, что произошло."
    hide anima surprised with dissolve
    show vivian normal with dissolve
    v "Отстой."
    h "А чего ты разочарована?"
    show vivian smile with dissolve
    v "Это просто значит, что ты слаб."
    h "Ну, прости, что я не такой непристойный, как ты."
    show vivian dirty with dissolve
    v "Разве непристойность не в природе парней...?"
    h "Это просто стереотип..."
    hide vivian dirty with dissolve
    show scout pout with dissolve
    s "Он ничего со мной не делал."
    hide scout pout with dissolve
    show anima normal with dissolve
    a "Эм. Мы знаем."
    show anima happy with dissolve
    a "Нам просто нравится подкалывать [player_name]."
    "И это называется друзья..."
    hide anima happy with dissolve
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music planning
    "После того как мы поели, Скаут исчезает."
    "Боже... интересно, куда эта девушка могла пойти...?"
    t "А, [player_name]."
    t "Чем занимаешься?"
    h "Эм... ты не видел мою партнёршу?"
    t "Так она снова сбежала, да?"
    t "Что ж, она так делает иногда."
    t "Лучше попробуй найти её, пока она не попала в неприятности."
    t "Потому что тебе тоже достанется."
    h "О, да."
    h "Хотел спросить: почему это правило?"
    h "Почему мы получаем наказание за действия партнёра?"
    t "Ну, я не устанавливаю правила."
    t "Но подумай об этом так: когда вам назначают партнёра, вы вместе как одно целое."
    t "Или что-то в этом роде."
    t "Думаю, в этом была логика."
    h "Это звучит действительно глупо."
    t "Не знаю, что тебе сказать."
    t "Я же сказал, что не устанавливаю правила."
    h "Что ж, раз ты её дядя и всё такое, есть идеи, куда она могла уйти?"
    t "Она всё ещё одержима призраками?"
    h "Да. Она о них много говорит."
    t "Раньше ходили слухи о призраках в подвале."
    t "Который, кстати, закрыт для посещения."
    t "Так что тебе стоит поймать её, пока что-нибудь не случилось."
    h "Понял. Спасибо."
    t "Без проблем."
    play sound runninginhall
    "Я убегаю и направляюсь в сторону подвала."
    scene bg stairsdown with fade
    stop sound fadeout 1.0
    "На лестнице я нахожу Скаут."
    h "Вот ты где."
    show scout smile with dissolve
    s "Ты меня искал?"
    h "Итак, что ты делаешь?"
    stop music fadeout 1.0
    play music conspiracy
    show scout normal with dissolve
    s "Я ищу призраков."
    show scout smile with dissolve
    s "Ты знал, что в подвале есть призраки?"
    h "Эм... мне сказали, что ходили слухи."
    h "Ты ведь знаешь, что призраки опасны, да?"
    show scout pout with dissolve
    s "Мы этого не знаем."
    show scout smile with dissolve
    s "Они могут быть добрыми призраками."
    h "Но откуда ты вообще знаешь, что призраки реальны?"
    show scout pout with dissolve
    s "Скажи мне, [player_name]."
    show scout normal with dissolve
    s "Ты когда-нибудь видел призрака?"
    h "Нет."
    h "Но раз никто их не видел, разве это не значит, что их не существует?"
    show scout pout with dissolve
    s "То, что их никто не видел, не значит, что их не существует."
    show scout sad with dissolve
    s "Ты правда думаешь, что их не существует?"
    h "Ну, я не видел ничего, что заставило бы меня поверить, что они реальны."
    h "А если они реальны, что если они опасны?"
    show scout normal with dissolve
    s "[player_name]... ты обо мне беспокоишься?"
    h "Чёрт возьми, конечно да!"
    h "Так что пожалуйста... не делай этого."
    show scout pout with dissolve
    s "Но я хочу это сделать."
    h "Ты не обязана."
    show scout normal with dissolve
    s "Но я хочу."
    show scout smile with dissolve
    s "Если ты так обо мне беспокоишься, почему бы тебе не пойти со мной?"

menu:

    "Пойти со Скаут":
        jump gowithscout

    "Ты идиотка":
        jump youareanidiot

    "Я хочу, чтобы ты не попадала в неприятности":
        jump iwantyoutostayoutoftrouble

label gowithscout:
    $ WentWithScout = True
    $ ScoutPoints += 1
    $ achievement.grant("Basement_Go")
    h "Ладно. Я пойду."
    h "Но только потому, что я беспокоюсь о тебе."
    show scout normal with dissolve
    s "Спасибо."
    hide scout normal with dissolve
    play sound building_stairs
################################################################################
    scene bg basement with fade
    stop music fadeout 1.0
    play music creepy
    "Теперь мы в подвале."
    stop sound fadeout 1.0
    "Здесь почти нет света."
    "И почему-то Скаут чувствует, что ей нужно держать меня за руку."
    "Почему она такая милая?"
    h "Думаешь, мы что-нибудь найдём?"
    show scout normal with dissolve
    s "Не знаю."
    h "Ты боишься?"
    show scout sad with dissolve
    s "Н-нет."
    "Да... она боится."
    h "Я здесь с тобой."
    h "Всё будет хорошо."
    show scout pout with dissolve
    s "Я не ребёнок, знаешь ли?"
    h "Верно."
    hide scout pout with dissolve
################################################################################
    scene bg basement2 with fade
    "Мы исследовали подвал больше часа, но ничего не нашли."
    h "Всё ещё ничего."
    h "Ты будешь продолжать искать?"
    show scout pout with dissolve
    s "Мы ещё не закончили!"
    h "Как скажешь..."
    hide scout pout with dissolve
    "Чем больше времени мы проводим в подвале, тем жутковатее мне становится."
    play sound building_stairs
    "Не успеваем оглянуться, как слышим звук шагов."
    show scout surprised with dissolve
    s "...!"
    stop sound fadeout 1.0
    "Она дёргает меня за руку и тащит прочь."
    h "Ого, Скаут, помедленнее!"
    show scout pout with dissolve
    s "Ты же сказал, что призраки могут быть опасны..."
    h "Я думал, ты не переживаешь об этом..."
    h "Ты же сама говорила, что они могут быть не такими."
    show scout normal with dissolve
    s "Это было тогда, а это сейчас."
    h "Ага..."
    play sound thudlight
    "Мы продолжаем бежать, и тогда Скаут спотыкается."
    stop sound fadeout 1.0
    hide scout normal with dissolve
    "Я приземлился на неё сверху."
    play sound building_stairs
    "Пытаюсь встать, пока шаги приближаются."
    "Но... уже слишком поздно."
    stop sound fadeout 1.0
    t "Так вот чем вы, дети, тут занимаетесь?"
    h "Эм... я могу объяснить."
    show scout surprised with dissolve
    s "Ты никогда не возьмёшь меня живой!"
    play sound runninginhall
    hide scout surprised with dissolve
    "Скаут убегает."
    stop sound fadeout 1.0
    "Куда она делась?"
    t "Я же сказал, что подвал закрыт для посещения."
    h "Верно."
    h "Простите, сэр."
    t "Извинишься позже. Нам нужно вытащить Скаут отсюда."
    t "После этого ты сможешь объяснить мне то, что я только что видел, как вы делали."
    "Чёрт."
################################################################################
    scene bg hallway with fade
    stop music fadeout 1.0
    play music problem
    "Мы с ней в коридоре, и нас отчитывает наш учитель."
    t "Я ожидал большего от вас обоих."
    t "Ты должен был попытаться остановить её, [player_name]."
    h "..."
    t "А что касается тебя, Скаут... Твоё безрассудное поведение доставило неприятности твоему другу."
    t "Не делай больше ничего подобного..."
    show scout sad with dissolve
    s "Да, дядя..."
    t "Я ожидаю, что вы оба завтра поможете с подготовкой к школьному фестивалю."
    h "Понял."
    hide scout sad with dissolve
    jump wentwithscout

label youareanidiot:
    $ CalledScoutAnIdiot = True
    $ ScoutBadPoints += 1
    h "Ты идиотка."
    show scout sad with dissolve
    s "За что ты называешь меня идиоткой?"
    h "Эта твоя тупая одержимость — тупая."
    show scout pout with dissolve
    s "Нет, это ты тупой!"
    h "Прости, что вообще беспокоился о тебе."
    h "Но, думаю, я не могу удержать тебя от неприятностей, что бы я ни говорил!"
    show scout normal with dissolve
    s "Если не хочешь идти со мной, можешь просто уйти."
    h "Твой дядя сказал мне, что подвал закрыт для посещения."
    h "Он также сказал мне остановить тебя от любых глупостей."
    show scout sad with dissolve
    s "..."
    show scout pout with dissolve
    s "Он может не лезть не в своё дело."
    show scout normal with dissolve
    s "Потому что это то, что я должна сделать!"
    play sound building_stairs
    hide scout normal with dissolve
    "Не успеваю отреагировать, как она убегает!"
    "Вот чёрт."
    stop sound fadeout 1.0
################################################################################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music problem
    "Я сижу один в нашей комнате."
    "Может, я был немного резок...?"
    "Но всё же... это не меняет того факта, что она сделала что-то неправильное."
    jump didnotgowithscout

label iwantyoutostayoutoftrouble:
    h "Я не хочу, чтобы ты это делала."
    show scout sad with dissolve
    s "Почему?"
    h "Я же говорил, я беспокоюсь о тебе."
    show scout smile with dissolve
    s "Со мной всё будет в порядке."
    h "Дело не только в твоей безопасности."
    h "Я хочу, чтобы ты не попадала в неприятности."
    show scout pout with dissolve
    s "Какая-то проблема?"
    h "Ты же знаешь, что подвал закрыт для посещения, да?"
    h "Твой дядя мне это сказал."
    show scout normal with dissolve
    s "..."
    show scout smile with dissolve
    s "Я ценю твою заботу, [player_name]."
    show scout normal with dissolve
    s "Но это то, что я должна сделать!"
    hide scout normal with dissolve
    play sound building_stairs
    "Не успеваю отреагировать, как она убегает!"
    "Чёрт."
    stop sound fadeout 1.0
################################################################################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music problem
    "Я один в нашей комнате."
    "Я не смог её переубедить."
    "Думаю, она слишком увлеклась призраками, чтобы думать о последствиях..."
    jump didnotgowithscout

label didnotgowithscout:
    scene bg dormroom with fade
    "Я никогда не думал, что буду так сильно о ком-то беспокоиться."
    "И никогда не думал, что этим кем-то окажется девушка."
    "И никогда не думал, что мы станем соседями по комнате, но этот последний пункт сейчас не важен."
    "Думаю, всё, что я могу сейчас сделать — это ждать."
    "И тогда мы оба понесём последствия."
################################################################################
    scene bg dormroom with fade
    play sound knocking
    "Кто-то стучит в дверь."
    "Я вижу нашего учителя, когда открываю."
    "За ним прячется Скаут."
    h "Я не смог её остановить."
    h "Прости."
    t "Ничего не можем с этим поделать сейчас."
    t "Но... вы оба поможете с подготовкой к школьному фестивалю, ладно?"
    show scout sad with dissolve
    s "Д-да, сэр."
    t "Не хочу, чтобы ты снова устраивала такие выходки."
    t "Ты доставишь неприятности своему другу, если продолжишь."
    t "Понятно?"
    show scout normal with dissolve
    s "Да, дядя."
    t "Хорошо."
    "Он гладит её по голове и выходит из комнаты."
    show scout sad with dissolve
    s "Прости."

    if CalledScoutAnIdiot == True:
        jump haroldcalledscoutdumb
    else:
        jump didnotcallscoutdumb

label haroldcalledscoutdumb:
    h "Я тоже."
    h "Не стоило называть тебя идиоткой."
    show scout normal with dissolve
    s "Всё в порядке."
    jump continuefromidiot

label didnotcallscoutdumb:
    h "Не волнуйся об этом."
    h "Сейчас мы ничего не можем с этим поделать."
    jump continuefromidiot

label continuefromidiot:
    h "Давай сделаем всё возможное, когда будем готовить фестиваль завтра."
    show scout smile with dissolve
    s "Хорошо."
    hide scout smile with dissolve
    jump mondaystart

label wentwithscout:
    scene bg dormroomnight with fade
    "Мы теперь вместе в нашей комнате."
    "Я пытался её отговорить, но в итоге пошёл с ней."
    "И теперь мы оба должны понести последствия."
    show scout sad with dissolve
    s "Прости, что втянула тебя в неприятности."
    h "Не извиняйся."
    h "Я сам решил пойти с тобой."
    show scout pout with dissolve
    s "Но я же уговорила тебя пойти со мной."
    h "Эй, не переживай об этом."
    show scout sad with dissolve
    s "...Но я переживаю."
    h "Пожалуйста... просто прекрати."
    "Не думая, я начинаю её обнимать."
    show scout surprised with dissolve
    s "[player_name]...?"
    h "Ты мой лучший друг, ладно?"
    h "Ничто это не изменит."
    h "Неважно, доставляешь ли ты мне неприятности или нет."
    h "В смысле, я бы предпочёл, чтобы ты не доставляла, но всё же..."
    play sound sniffle
    "Глядя на неё... я вижу, что у неё наворачиваются слёзы."
    h "Пожалуйста... не плачь."
    h "...Давай немного поспим, ладно?"
    h "А завтра мы сделаем всё возможное для подготовки к школьному фестивалю."
    show scout normal with dissolve
    play sound sniffle
    s "Хорошо..."
    jump mondaystart

################
#День 8 - Понедельник
################
label mondaystart:
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music suspicious_scout
    "Утро."
    show scout normal with dissolve
    s "Эм... доброе утро, [player_name]."
    h "А, да. Доброе утро."
    h "Удивлён, что ты уже встала."
    show scout smile with dissolve
    s "Да. Давай сегодня сделаем всё возможное."
    hide scout smile with dissolve
################################################################################
    scene bg cafeteria with fade
    "За завтраком никто не произносит ни слова."
    "Вроде удивлён."
    "Анима играет с едой, Скаут запихивает свою в лицо, а Вивиан лепит из своей что-то непристойное."
    "Другими словами, всё нормально."
    "Если не учитывать тот факт, что никто не разговаривает."
    "..."
    show vivian normal with dissolve
    v "Что-то не так?"
    h "Нет. Я в порядке."
    h "Всё в порядке."
    show vivian sad with dissolve
    v "Вы со Скаут поссорились?"
    h "Нет."
    hide vivian sad with dissolve
    show scout normal with dissolve
    s "Мы не ссорились."
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Я думала, может, ты проводишь время с другими парнями и оставляешь её в стороне."
    "У меня нет друзей-парней, впрочем."
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "Он бы так не поступил."
    hide scout normal with dissolve
    show anima curious with dissolve
    a "Почему ты так говоришь?"
    hide anima curious with dissolve
    show scout smile with dissolve
    s "У него нет других друзей."
    "В смысле, это правда, но ей не нужно было это говорить?"
    hide scout smile with dissolve
    show vivian dirty with dissolve
    v "Ты рад, что у тебя есть гарем?"
    h "Пожалуйста, не говори такое."
    hide vivian dirty with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music calm
    "Мы со Скаут готовимся к фестивалю вместе."
    "Она правда милая, когда серьёзно чем-то занята."
    play sound thudlight
    "Она роняет молоток, который держала."
    show scout surprised with dissolve
    s "Ах...!"
    h "Осторожнее."
    "Я поднимаю молоток для неё."
    show scout normal with dissolve
    s "С-спасибо."
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Что вы двое тут делаете?"
    h "Мы могли бы задать тебе тот же вопрос."
    show vivian smile with dissolve
    v "Ну, ты же знаешь Аниму."
    show vivian annoyed with dissolve
    v "Она решила кидаться камнями в окна."
    show vivian sad with dissolve
    v "И раз я её соседка, меня вытащили сюда вместе с ней."
    h "Эм, а где она?"
    show vivian normal with dissolve
    v "Ну, ты же знаешь Аниму."
    show vivian sad with dissolve
    v "У неё есть привычка убегать, когда у неё неприятности."
    hide vivian sad with dissolve
    show scout normal with dissolve
    s "..."
    show scout pout with dissolve
    s "Ей стоит помочь."
    hide scout pout with dissolve
    show vivian normal with dissolve
    v "Что ж, я не могу тратить время на её поиски прямо сейчас."
    show vivian smile with dissolve
    v "Так что я приступаю к работе."
    hide vivian smile with dissolve
################################################################################
    scene bg schoolside with fade
    "Мы втроём берёмся за работу."
    "Через час работы к нам подходят две знакомые фигуры."
    t "За работу."
    show anima angry with dissolve
    a "Но я не хочу!"
    t "Я не спрашивал, хочешь ли ты."
    t "Ты натворила дел, и это твоё наказание."
    hide anima angry with dissolve
    show scout pout with dissolve
    s "Анима. Работай."
    "...Такая милая."
    hide scout pout with dissolve
    show anima angry with dissolve
    a "...Ладно."
    t "Хорошо."
    t "Лучше не отлынивай."
    hide anima angry with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music afterschool
    "День подходит к концу."
    show scout normal with dissolve
    s "Я устала."
    h "Я тоже."
    h "Хочешь, я отведу тебя в нашу комнату?"
    show scout smile with dissolve
    s "Нет. Я могу идти сама."
    play sound walkingoutside
    hide scout smile with dissolve
    "Скаут и другие девушки уходят."
    stop sound fadeout 1.0
    t "Должен признать, вы четверо сделали сегодня больше, чем я думал."
    h "Ну, я не бездельник, как Анима."
    h "Или... не такой уж большой бездельник, как она."
    t "Это в сторону. Похоже, Скаут ты нравишься."
    t "Похоже, мы сделали правильный выбор, поселив вас вместе."
    t "Но я правда надеюсь, что вы двое больше не будете попадать в неприятности."
    t "Итак, что ты чувствуешь по поводу того, что она твоя соседка?"

menu:
    "Я рад, что она и есть та самая":
        jump iamgladsheistheone

    "Ничего особенного":
        jump itisnothingspecial

    "Она слишком странная":
        jump sheistooweird

label iamgladsheistheone:
    $ ScoutPoints += 1
    h "Я рад, что она моя соседка."
    h "На данный момент я бы не хотел, чтобы рядом был кто-то другой."
    t "Я рад, что вы двое ладите."
    jump teacheraskedaboutscoutwhilesettingup

label itisnothingspecial:
    h "У меня нет с этим проблем."
    h "Но мне не особо важно, с кем я делю комнату."
    t "Понятно."
    jump teacheraskedaboutscoutwhilesettingup

label sheistooweird:
    $ ScoutBadPoints += 1
    h "Эм..."
    "Она, честно говоря, слишком странная."
    h "Всё нормально, наверное."
    t "Хммм..."
    jump teacheraskedaboutscoutwhilesettingup

label teacheraskedaboutscoutwhilesettingup:
    t "Что ж, это всё, что мне нужно было знать."
    t "Пока кто-то есть рядом с ней, мне не о чем беспокоиться."
    h "Я тебя не подведу."
    t "Хорошо."
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Мы оба измотаны, когда возвращаемся в наше общежитие."
    h "Ты не спишь со мной сегодня ночью."
    show scout normal with dissolve
    s "..."
    h "Убедись, что ляжешь в свою кровать."
    show scout pout with dissolve
    s "Я всегда сплю в своей кровати."
    h "Что ж, просто постарайся не прилипать ко мне."
    show scout smile with dissolve
    s "Спокойной ночи, [player_name]."
    h "Спокойной ночи, Скаут."
    hide scout smile with dissolve

#################
#День 9 - Вторник
#################
    scene bg dormroom with fade
    "Утро наступает."
    "Впереди ещё много работы."
    show scout smile with dissolve
    s "Пора вставать, [player_name]!"
    h "Я не привык, что ты встаёшь раньше меня."
    h "Что тебя так мотивирует?"
    show scout normal with dissolve
    s "...Не знаю."
    h "Что ж, давай за работу."
    hide scout normal with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music daytheme
    "Мы снова все готовимся к фестивалю."
    "И когда я говорю «все», я имею в виду, что трое из нас работают."
    "Анима занята ерундой."
    show vivian sad with dissolve
    v "Хотелось бы, чтобы ты относилась к этому серьёзнее."
    hide vivian sad with dissolve
    show anima angry with dissolve
    a "Я {i}отношусь{/i} к этому серьёзно."
    show anima happy with dissolve
    a "Я серьёзно не собираюсь этим заниматься!"
    hide anima happy with dissolve
    show scout pout with dissolve
    s "Анима. Тебе нужно работать."
    hide scout pout with dissolve
    show anima angry with dissolve
    a "Ты мне не мама."
    hide anima angry with dissolve
    show scout surprised with dissolve
    s "...Можно я буду твоей мамой?"
    hide scout surprised with dissolve
    show anima surprised with dissolve
    a "..."
    show anima normal with dissolve
    a "Нет, ты просто будешь указывать мне, что делать!"
    hide anima normal with dissolve
    show vivian smile with dissolve
    v "Я могу быть твоей мамой, если хочешь."
    hide vivian smile with dissolve
    show anima angry with dissolve
    a "Нет, ты просто будешь указывать мне, что делать!"
    hide anima angry with dissolve
    show vivian normal with dissolve
    v "Что думаешь, [player_name]?"
    h "О чём?"
    show vivian smile with dissolve
    v "Кто была бы лучшей мамой?"
    h "Что за вопрос?"
    show vivian normal with dissolve
    v "Мне просто любопытно."
    h "Честно. Никто из нас не достаточно ответственен, чтобы заботиться о ребёнке."
    hide vivian normal with dissolve
    show scout pout with dissolve
    s "Так мы будем работать или нет?"
    hide scout pout with dissolve
################################################################################
    stop music fadeout 1.0
    scene bg schoolside with fade
    "Трое из нас, которые действительно работают, выполняют тяжёлую работу."
    "По какой-то причине, что бы мы ни делали, мы не можем заставить Аниму помочь."
    "Что ещё хуже, она продолжает убегать с нашими инструментами."
    show vivian annoyed with dissolve
    v "Клянусь, я размозжу ей голову молотком."
    h "Я помогу закопать тело."
    hide vivian annoyed with dissolve
    show scout smile with dissolve
    s "Я начну планировать похороны."
    t "Вижу, вы трое усердно работаете."
    h "Да. Только мы втроём."
    t "Боже мой. Куда эта девушка убежала?"
    hide scout smile with dissolve
    show vivian sad with dissolve
    v "Лучше найди её, пока она что-нибудь не натворила."
    t "Ты, наверное, права."
    hide vivian sad with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    "Сегодня был ещё один тяжёлый рабочий день."
    "Но у меня такое чувство, что наша нагрузка увеличилась, потому что Анима просто валяла дурака."
    show scout sad with dissolve
    s "Как думаешь, мы когда-нибудь закончим?"
    h "Надеюсь."
    h "Но Анима правда не помогает."
    show scout smile with dissolve
    s "Давай завтра поработаем усерднее."
    h "Если будем работать достаточно усердно, может, действительно закончим."
    show scout normal with dissolve
    s "Сколько у нас времени?"
    h "...Думаю, завтра последний день, так что нам действительно придётся поработать."
    show scout pout with dissolve
    s "...О."
    hide scout pout with dissolve

###################
#День 10 - Среда
###################
    scene bg dormroom with fade
    h "Уф... я всё ещё устал."
    show scout smile with dissolve
    s "У нас остался всего один день, [player_name]!"
    h "Я знаю. Я знаю."
    h "Дай мне немного времени, чтобы встать."
    show scout normal with dissolve
    s "Увидимся снаружи."
    h "Да... увидимся позже."
    hide scout normal with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music doingstuff
    "Мы всё ещё готовимся к фестивалю."
    "Удивительно, но Анима действительно работает."
    h "Кто ты и что ты сделала с Анимой?"
    show anima angry with dissolve
    a "Хмф. Очень смешно."
    hide anima angry with dissolve
    show vivian normal with dissolve
    v "Учителя поймали её за тем, что она кидала камни, и пригрозили отчислить её в этот раз."
    h "Ты не можешь постоянно попадать в неприятности."
    hide vivian normal with dissolve
    show anima worried with dissolve
    a "Ты мне не отец."
    h "Я не хочу быть твоим отцом."
    show anima normal with dissolve
    a "Хорошо. Он козёл."
    hide anima normal with dissolve
    show scout pout with dissolve
    s "...Хватит жаловаться и работай."
    hide scout pout with dissolve
    show anima normal with dissolve
    a "Как скажешь."
    hide anima normal with dissolve
################################################################################
    scene bg schoolside with fade
    "Мы действительно смогли закончить."
    "Не могу в это поверить."
    "Мы действительно закончили."
    h "Кто ты и что ты сделала с Анимой?"
    show anima worried with dissolve
    a "Это не смешно."
    hide anima worried with dissolve
    show vivian normal with dissolve
    v "Хорошо, что мы закончили."
    show vivian smile with dissolve
    v "Фестиваль начинается завтра."
    hide vivian smile with dissolve
    show anima surprised with dissolve
    a "Начинается?"
    hide anima surprised with dissolve
    show vivian normal with dissolve
    v "Мы это уже обсуждали."
    hide vivian normal with dissolve
    show anima surprised with dissolve
    a "Обсуждали?"
    hide anima surprised with dissolve
    show vivian normal with dissolve
    v "Да."
    hide vivian normal with dissolve
    show scout normal with dissolve
    s "Вам двоим стоит поцеловаться."
    hide scout normal with dissolve
    show vivian annoyed with dissolve
    v "Я не гей!"
    hide vivian annoyed with dissolve
    show anima angry with dissolve
    a "Ни за что!"
    hide anima angry with dissolve
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    "Мы вчетвером ужинаем и шумим, как всегда."
    show censoredplate with dissolve
    "Смотрю на еду Вивиан."
    h "Что это?"
    hide censoredplate with dissolve
    show vivian smile with dissolve
    v "Разве не видно?"
    h "Нет. Там цензурная плашка."
    hide censoredplate with dissolve
    show vivian dirty with dissolve
    v "Ну, это [[ЦЕНЗУРА]."
    h "Зачем я вообще спрашивал?"
    hide vivian dirty with dissolve
    show scout surprised with dissolve
    s "Так вот как выглядит [[ЦЕНЗУРА]?"
    show scout normal with dissolve
    s "У тебя так же выглядит, [player_name]?"
    h "Ч-что?"
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Может, однажды он тебе покажет."
    h "Эй, не говори такое!"
    hide vivian dirty with dissolve
    show anima normal with dissolve
    a "Не думаю, что её невинные глаза готовы к такому."
    show anima happy with dissolve
    a "Конечно, под этим я имею в виду настоящую вещь."
    h "Я переживаю, что ты лишишь Скаут её невинности."
    hide anima happy with dissolve
    show vivian normal with dissolve
    v "Ты ведь о ней много переживаешь, да?"
    h "В этом есть проблема?"
    show vivian smile with dissolve
    v "Не особо."
    show vivian normal with dissolve
    v "Просто кое-что, что я заметила."
    hide vivian normal with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music scout_theme
    "Мы вдвоём одни в нашей комнате."
    "Скаут ничего не говорит."
    "Похоже, она глубоко задумалась о чём-то."
    h "Ты ждёшь завтрашнего дня?"
    show scout surprised with dissolve
    s "А?"
    show scout normal with dissolve
    s "О, эм... да."
    h "...Что-то беспокоит?"
    show scout sad with dissolve
    s "Нет..."
    h "Ты можешь рассказать мне что угодно, Скаут."
    h "Мы ведь друзья."
    show scout normal with dissolve
    s "Эм... мы всегда будем друзьями?"

menu:
    "Конечно будем":
        jump ofcoursewewill

    "Очень на это надеюсь":
        jump isurehopeso

    "Не могу ничего обещать":
        jump cannotmakeanypromises

label ofcoursewewill:
    $ ScoutPoints += 1
    h "Конечно будем."
    h "Мы всегда будем лучшими друзьями."
    show scout pout with dissolve
    s "Лучше не ври."
    h "Я не вру."
    h "Что бы ни случилось, мы всегда будем друзьями."
    jump willharoldandscoutbefriends

label isurehopeso:
    h "Очень на это надеюсь."
    h "Я тоже хочу, чтобы мы навсегда остались друзьями."
    show scout smile with dissolve
    s "Лучшими друзьями?"
    h "Да."
    jump willharoldandscoutbefriends

label cannotmakeanypromises:
    $ ScoutBadPoints += 1
    h "Я не могу ничего обещать."
    show scout sad with dissolve
    s "..."
    h "В смысле..."
    h "Надеюсь, мы навсегда останемся друзьями."
    show scout smile with dissolve
    s "...Ладно."
    jump willharoldandscoutbefriends

label willharoldandscoutbefriends:
    show scout normal with dissolve
    s "Давай завтра повеселимся."
    h "Да."
    h "Спокойной ночи."
    hide scout normal with dissolve

##################
#День 11 - Четверг
##################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music startingschool
    "Следующее утро наступает довольно быстро."
    show scout normal with dissolve
    s "[player_name]?"
    h "Доброе утро, Скаут."
    show scout smile with dissolve
    s "Ты встанешь?"
    h "Да."
    h "...Почему в последнее время ты встаёшь раньше?"
    show scout normal with dissolve
    s "Не знаю..."
    h "..."
    h "Что ж, давай позавтракаем."
    hide scout normal with dissolve
################################################################################
    scene bg cafeteria with fade
    show censoredplate with dissolve
    show scout surprised with dissolve
    s "Что это?"
    h "Ты, наверное, не хочешь знать."
    hide scout surprised with dissolve
    hide censoredplate with dissolve
    show vivian normal with dissolve
    v "Что? Это просто [[ЦЕНЗУРА]."
    h "Спасибо, что поделилась."
    show vivian sad with dissolve
    v "Какие-то проблемы?"
    h "С тобой, в смысле с тобой... да."
    show vivian annoyed with dissolve
    v "Не очень-то мило."
    "Скаут ничего не говорит."
    "Она просто продолжает есть."
    hide vivian annoyed with dissolve
    show scout normal with dissolve
    s "Ещё."
    h "Ты всё ещё голодна?"
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Лучше корми её, иначе она съест {i}тебя{/i} следующим."
    h "Пожалуйста, не говори такое."
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "Это отвратительно."
    hide scout normal with dissolve
    "Затем она встаёт, чтобы пойти за добавкой."
    show anima normal with dissolve
    a "Она выглядит намного счастливее, чем неделю назад."
    h "Думаю, я особо не обращал внимания."
    h "Мне она не кажется сильно изменившейся."
    show anima curious with dissolve
    a "...Знаешь, думаю, это из-за тебя."
    h "Но я ничего не делал."
    show anima normal with dissolve
    a "Ты стал её другом."
    h "Да, это правда."
    hide anima normal with dissolve
    show scout smile with dissolve
    s "Я вернулась."
    h "Ты уверена, что сможешь всё это доесть?"
    show scout surprised with dissolve
    s "Не знаю, хватит ли."
    hide scout surpried with dissolve
################################################################################
    scene bg schoolside with fade
    $renpy.sound.play("audio/sfx/Taira Komori/Japanese_festival1.mp3", loop=True)
    stop music fadeout 1.0
    play music schoolevent
    show scout sad with dissolve
    s "А потом ты меня бросил."
    h "О чём ты?"
    show scout normal with dissolve
    s "Мой сон прошлой ночью."
    show scout pout with dissolve
    s "Ты сказал, что пойдёшь с каким-то парнем на мужской пикник или что-то в этом роде."
    show scout normal with dissolve
    s "Мне стало грустно, что ты хочешь сделать что-то без меня."
    show scout sad with dissolve
    s "А потом, не успела я опомниться, твоё мёртвое тело лежало на земле."
    h "Э-э... не думаю, что тебе стоит беспокоиться о чём-то подобном."
    show scout normal with dissolve
    s "Обещаешь?"
    h "Я не оставлю тебя ни за что, ладно?"
    h "Так... куда пойдём сначала?"
    show scout smile with dissolve
    s "Как насчёт вон того?"
    hide scout smile with dissolve
    play sound walkingoutside
    "Скаут в итоге таскает меня по всей территории."
    "Мы посещаем разные стенды и играем в некоторые игры."
    stop sound fadeout 1.0
################################################################################
    scene bg schoolsidenight
    "Не успеваю оглянуться, как становится темно, и мы вдвоём остаёмся одни."
    stop music fadeout 1.0
    play music want_to_be_together
    show scout smile with dissolve
    s "Я рада, что мы друзья."
    h "Что ж, это прозвучало из ниоткуда."
    h "Но... я тоже."
    show scout normal with dissolve
    s "Я не хочу, чтобы наша дружба закончилась, [player_name]."
    h "...Я тоже не хочу, чтобы она заканчивалась."
    "Не успеваю оглянуться, как мы уже обнимаемся."
    show scout sad with dissolve
    s "До того, как я встретила тебя, мне не с кем было поговорить."
    show scout pout with dissolve
    s "Я была совсем одна."
    show scout normal with dissolve
    s "Все думали, что я слишком странная, но ты, Анима и Вивиан приняли меня."
    h "У меня тоже не было удачи с друзьями."
    h "Я был совсем один до сих пор."
    h "Каждый раз, когда я разговаривал с кем-то, мы не становились чем-то большим, чем знакомые."
    h "Я уже собирался сдаться."
    h "А потом я встретил вас троих."
    h "И благодаря этому я был счастливее, чем когда-либо."
    show scout smile with dissolve
    s "Я не хочу, чтобы этот момент заканчивался."

menu:
    "Продолжать обнимать её":
        jump keepholdingher

    "Погладить её по голове":
        jump patherhead

    "Отпустить её":
        jump lethergo

    "Оттолкнуть её":
        jump push_her_away

label keepholdingher:
    $ ScoutPoints += 1
    h "Я тоже не хочу, чтобы он заканчивался."
    h "Я не хочу потерять лучшего друга, которого обрёл."
    h "Ты очень важна для меня, Скаут."
    show scout normal with dissolve
    s "[player_name]..."
    jump huggingatfestival

label patherhead:
    $ ScoutPoints += 1
    "Я глажу её по голове."
    h "Мы будем вместе навсегда. Обещаю."
    h "Ты очень важна для меня."
    show scout normal with dissolve
    s "[player_name]..."
    jump huggingatfestival

label lethergo:
    "Я отпускаю её."
    h "Мы всегда будем друзьями, ладно?"
    show scout normal with dissolve
    s "Ладно."
    jump huggingatfestival

label push_her_away:
    $ ScoutBadPoints += 1
    "Я мягко отталкиваю её."
    h "...Я тоже не хочу, чтобы он заканчивался."
    "Но действительно ли это продлится?"
    "Теперь, когда мне везёт, судьба вмешается и всё испортит?"
    h "Я... надеюсь, что нет."
    show scout normal with dissolve
    s "[player_name]..."
    jump huggingatfestival

label huggingatfestival:
    show scout smile with dissolve
    s "Я рада, что мы смогли провести это время вместе."
    h "Это только начало года."
    h "У нас будет много времени, чтобы проводить его вместе."
    show scout normal with dissolve
    s "Да..."
    show scout smile with dissolve
    s "С нетерпением жду этого."
    hide scout smile with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    show scout normal with dissolve
    s "Я устала."
    h "Да, мы сегодня много бегали."
    show scout smile with dissolve
    s "Завтра мы сделаем это снова."
    h "Конечно."
    h "Дай мне только сначала отдохнуть."
    hide scout smile with dissolve
    "..."
    h "Скаут?"
    s "Хрррр..."
    "Она снова уснула стоя!?"
    "Я встаю и подхожу к ней."
    h "Давай, уложу тебя в кровать."
    h "И постарайся себя контролировать."
    h "Мы не будем спать вместе."

################
#День 12 - Пятница
################
    scene bg dormroom with fade
    show scout smile with dissolve
    s "Утро, [player_name]."
    h "Да?"
    show scout normal with dissolve
    s "Да."
    h "Так что мне стоит встать?"
    show scout pout with dissolve
    s "Ты обещал."
    h "Да, я знаю."
    h "Дай мне секунду."
    hide scout pout with dissolve
################################################################################
    scene bg cafeteria with fade
    stop music fadeout 1.0
    play music restaurant
    show anima curious with dissolve
    a "С тобой что-то случилось прошлой ночью?"
    h "Почему ты хочешь знать?"
    show anima normal with dissolve
    a "Ну, просто... вы оба сегодня выглядите очень счастливыми."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "Разве мы не всегда такие?"
    hide scout normal with dissolve
    show vivian dirty with dissolve
    v "Уверена, это потому, что они вчера целовались."
    hide vivian dirty with dissolve
    show scout normal with dissolve
    s "...Целовались?"
    h "Нет, мы ничего такого не делали."
    hide scout normal with dissolve
    show vivian normal with dissolve
    v "Тогда что я видела, как вы двое делали?"
    h "Ты уверена, что это были мы?"
    hide vivian normal with dissolve
    show anima surprised with dissolve
    a "Вы двое что-то делали?"
    show anima happy with dissolve
    a "Что это было? Мне нужны подробности!"
    h "Вивиан, ты ужасна."
    hide anima happy with dissolve
    show vivian sad with dissolve
    v "Что я такого сделала?"
    h "Мы просто обнялись."
    h "И всё."
    show vivian normal with dissolve
    v "В одежде?"
    h "Так нормальные люди и делают."
    show vivian laugh with dissolve
    v "Без одежды веселее."
    hide vivian laugh with dissolve
    show scout normal with dissolve
    s "...Почему?"
    h "Просто игнорируй её."
    h "Она странная."
    show scout smile with dissolve
    s "Хорошо."
    hide scout smile with dissolve
################################################################################
    scene bg schoolside with fade
    $renpy.sound.play("audio/sfx/Taira Komori/Japanese_festival1.mp3", loop=True)
    stop music fadeout 1.0
    play music schoolevent
    "Второй день фестиваля."
    "И Скаут таскает меня по всей территории."
    "Мы вдвоём хорошо проводим время."
    "Клянусь... я сделаю всё, что смогу, чтобы она была счастлива."
################################################################################
    scene bg schoolside with fade
    show scout smile with dissolve
    s "Сюда, [player_name]!"
    h "Иду. Помедленнее!"
    hide scout smile with dissolve
    play sound running
    "Она бежит."
    "Боже. Она быстрая."
    "Думаю, мне лучше пойти за ней."
    stop sound fadeout 1.0
################################################################################
    scene bg schoolsidebench with fade
    "Мы оба сидим на скамейке и едим мороженое."
    "Выдержит ли мой кошелёк?"
    "Боюсь, она захочет ещё семнадцать порций."
    "Она ничего не говорит. Мы оба молчим."
    "Даже если мы не разговариваем, я просто рад, что мы вместе."
    show scout normal with dissolve
    s "[player_name]?"
    h "Да?"
    show scout pout with dissolve
    s "Оно закончилось."
    h "Ты уже всё!?"
    show scout smile with dissolve
    s "Можно ещё одно?"
    hide scout smile with dissolve
################################################################################
    scene bg schoolsidebench with fade
    "Кажется, мой кошелёк почти мёртв."
    "Пожалуйста... хватит."
    show scout normal with dissolve
    s "В-вот."
    "Она протягивает мне немного денег."
    show scout pout with dissolve
    s "Тебе не нужно так много на меня тратить."
    h "Тебе не нужно возвращать мне деньги."
    show scout smile with dissolve
    s "Это меньшее, что я могу сделать."
    show scout normal with dissolve
    s "Твой кошелёк почти пуст, да?"
    h "Спасибо."
    hide scout normal with dissolve
################################################################################
    scene bg schoolsidenight with fade
    "Сегодня было весело."
    "..."
    "Куда делась Скаут?"
    "...Я её потерял."
    "Чёрт."
    stop music fadeout 1.0
    play music badfeeling
    r_s1 "Это её парень?"
    "А?"
    h "Кто вы?"
    r_s1 "Она опасная, знаешь ли?"
    h "О ком ты говоришь?"
    r_s2 "Не прикидывайся дурачком с нами!"
    r_s2 "Связываться с ней нехорошо!"
    h "...Понятия не имею, о чём вы двоите."
    r_s1 "Ты правда настолько тупой?"
    h "Ты, наверное, тоже довольно тупой, если думаешь, что я могу понять, о чём ты."
    r_s2 "Ты ведь был с этой странной девушкой, да?"
    h "Ты о Скаут?"
    r_s1 "Что она тебе?"
    r_s2 "Вы, типа, встречаетесь или что-то такое?"
    h "Нет. Мы не встречаемся."
    r_s1 "Она странная и опасная. Тебе стоит держаться от неё подальше."
    h "Слушай. Странную часть я понимаю."
    h "Но что ты имеешь в виду под «опасная»?"
    r_s1 "Если ты будешь с ней слишком долго, у тебя будут неприятности."
    h "Это не отвечает на мой вопрос."
    r_s2 "Хмф. Не говори, что мы тебя не предупреждали."
    h "В чём конкретно ваша проблема с ней?"
    r_s1 "Она причинила много боли и страданий."
    r_s1 "Ты правда думаешь, что тебе стоит быть рядом с кем-то подобным?"
    r_s2 "Почему бы тебе не найти других людей, с которыми можно проводить время?"

menu:
    "Я буду проводить время с кем захочу":
        jump icanhangoutwithwhoiwantto

    "Скаут мой лучший друг":
        jump scoutismybestfriend

    "Я подумаю":
        jump iwillconsider

    "Может, вы правы...":
        jump maybetheyareright

label icanhangoutwithwhoiwantto:
    $ ScoutPoints += 1
    h "Я буду проводить время с кем захочу!"
    h "Ты не имеешь права голоса, ясно?"
    r_s1 "Тч."
    r_s2 "Не вини нас, если с тобой что-то случится."
    jump dealwithtwoguys

label scoutismybestfriend:
    $ ScoutPoints += 1
    h "Скаут мой лучший друг."
    h "Я не буду избегать её только из-за того, что какие-то случайные парни говорят мне."
    r_s1 "Тебе стоит лучше выбирать друзей."
    r_s2 "Если что-то случится, это твоя вина."
    jump dealwithtwoguys

label iwillconsider:
    h "Знаете что? Я подумаю."
    r_s1 "Мы хотим, чтобы ты сделал больше, чем просто подумал."
    r_s2 "Почему бы тебе просто не перестать с ней разговаривать, начиная с сегодняшнего дня?"
    h "Я подумаю."
    r_s1 "Что ж, приходи к решению быстрее, ладно?"
    jump dealwithtwoguys

label maybetheyareright:
    $ ScoutBadPoints += 1
    h "Знаете, может, вы правы..."
    h "Она невероятно странная, и она втянула меня в свои... занятия."
    r_s1 "Наконец-то пришёл в чувства?"
    r_s2 "Держись от неё подальше, пока можешь."
    jump dealwithtwoguys

label dealwithtwoguys:
    r_s1 "Думаю, это всё, что мы можем сейчас сказать."
    r_s2 "Да, думаю, в конечном счёте всё зависит от тебя."
    h "Да... спасибо, что побеспокоили."
    r_s1 "Мы пойдём."
    play sound walkingoutside
    "Затем они уходят."
    stop sound fadeout 1.0
    "Ох, слава Богу."
    "Итак, куда убежала Скаут?"
################################################################################
    scene bg schoolroofnight with fade
    "Я обегал всё и нашёл её на крыше."
    stop music fadeout 1.0
    play music happytohavethings
    h "Скаут!"
    "Я подбегаю к ней."
    show scout sad with dissolve
    s "О чём ты с ними разговаривал?"
    h "О чём ты?"
    show scout pout with dissolve
    s "Те парни, с которыми ты разговаривал."
    h "Так... ты это видела?"
    show scout sad with dissolve
    s "Я была слишком далеко, чтобы что-то услышать."
    h "Так ты знаешь этих парней?"
    show scout normal with dissolve
    s "Мы ходили в одну школу."
    show scout sad with dissolve
    s "Они убеждены, что я какой-то талисман несчастья."
    h "Почему?"
    show scout pout with dissolve
    s "Каждый раз, когда кто-то из нашего класса получал травму, я была рядом."
    show scout sad with dissolve
    s "На месте каждого несчастного случая."
    show scout normal with dissolve
    s "Это было просто совпадением, конечно, но они все верили, что это реально."
    show scout sad with dissolve
    s "Скажи мне, [player_name]. Ты веришь в это?"

menu:
    "Почему я должен в это верить?":
        jump whywouldibelieveanyofit

    "Возможно...":
        jump ipossiblybelieveit

label whywouldibelieveanyofit:
    $ ScoutPoints += 1
    h "Скаут... почему я должен в это верить?"
    h "Я знаю тебя."
    h "И я знаю, что всё, что они говорили, было полной чушью."
    show scout smile with dissolve
    s "Спасибо."
    jump didyoubelieveinscout

label ipossiblybelieveit:
    $ ScoutBadPoints += 1
    "Ну..."
    show scout sad with dissolve
    s "Так ты всё-таки в это веришь?"
    h "Прости."
    show scout normal with dissolve
    s "Не переживай об этом."
    jump didyoubelieveinscout

label didyoubelieveinscout:
    show scout sad with dissolve
    s "Я никогда ничего плохого не делала."
    show scout pout with dissolve
    s "Но они всегда говорили мне, что я делала."
    show scout sad with dissolve
    s "Все меня избегали."
    "Я начинаю её обнимать."
    h "Я никогда тебя не избегу."
    play sound sniffle
    "Она начинает плакать."
    play sound cryingfemale
    "Всё, что я могу сделать — это стоять неподвижно, держа её, пока падают её слёзы."
    h "Всё будет хорошо, Скаут."
    stop sound fadeout 1.0
################################################################################
    scene bg dormroomnight with fade
    "Мы засиделись допоздна, убираясь после фестиваля, прежде чем вернуться в нашу комнату."
    "Несколько минут никто из нас не произносит ни слова."
    show scout normal with dissolve
    s "Эм..."
    h "Что?"
    stop music fadeout 1.0
    play music past
    show scout smile with dissolve
    s "Спасибо, что всегда рядом со мной."
    h "Это то, что друзья должны делать."
    show scout normal with dissolve
    s "Да."
    h "Что-то на уме?"
    show scout sad with dissolve
    s "Не могла перестать думать о том, о чём вы с теми парнями разговаривали."
    h "Да, они сказали мне держаться от тебя подальше."
    h "Но... я никогда бы так не поступил."
    h "Мне сложно представить жизнь без тебя."
    show scout normal with dissolve
    s "Аналогично."
    show scout sad with dissolve
    s "Когда я росла, у меня было не так много друзей."
    show scout pout with dissolve
    s "Все думали, что я странная."
    show scout sad with dissolve
    s "Слишком странная."
    show scout pout with dissolve
    s "Каждый раз, когда я думала, что у меня появился друг, я просто отпугивала его."
    show scout normal with dissolve
    s "Но ты, Вивиан и Анима были первыми, кто не испугался меня."
    show scout pout with dissolve
    s "Даже большинство других в нашей школе, кажется, держатся от меня на расстоянии."
    h "...Кстати, я давно не чувствовал, что кто-то на меня пялится."
    show scout sad with dissolve
    s "Зачем кому-то завидовать тому, кто живёт в одной комнате с чудовищем вроде меня?"
    h "Ты не чудовище, Скаут."
    show scout normal with dissolve
    s "...Спасибо."
    show scout smile with dissolve
    s "Знаешь, у меня была одержимость призраками с детства."
    show scout normal with dissolve
    s "Мне всегда казалось, что они такие классные."
    show scout sad with dissolve
    s "Но никто не хотел идти со мной на охоту за призраками."
    show scout pout with dissolve
    s "Они всегда говорили, что это слишком страшно."
    show scout normal with dissolve
    s "Иногда они говорили, что я их тоже пугаю."
    show scout sad with dissolve
    s "В конце концов, мои одноклассники начали попадать в несчастные случаи."
    show scout pout with dissolve
    s "Каждый раз, когда они получали травму, я всегда была рядом."
    show scout sad with dissolve
    s "Я была свидетельницей всех их травм."
    show scout pout with dissolve
    s "И это заставило их думать, что я какое-то проклятие."
    show scout sad with dissolve
    s "Люди стали избегать меня ещё чаще."
    show scout normal with dissolve
    s "Конечно, это на самом деле не так."
    show scout pout with dissolve
    s "Я просто оказывалась не в том месте не в то время."
    h "У тебя правда было тяжело, да?"
    show scout normal with dissolve
    s "Сейчас я в порядке."
    show scout smile with dissolve
    s "Во всём этом только моя семья была добра ко мне."
    show scout normal with dissolve
    s "Особенно моя сестра."
    show scout sad with dissolve
    s "...Пока она не умерла."
    h "О, мне жаль."
    show scout pout with dissolve
    s "Не волнуйся. Это не твоя вина."
    show scout normal with dissolve
    s "[player_name]? ...У тебя есть братья или сёстры?"
    h "Нет."
    show scout sad with dissolve
    s "О."
    show scout normal with dissolve
    s "..."
    show scout smile with dissolve
    s "Спасибо, что выслушал."
    h "В любое время."
    show scout normal with dissolve
    s "Уже поздно. Нам пора спать."
    hide scout normal with dissolve

#################
#День 13 - Суббота
#################
    scene bg dormroom with fade
    stop music fadeout 1.0
    play music despair
    "Я, кажется, нормально поспал прошлой ночью."
    "Открываю глаза и обнаруживаю, что Скаут пропала."
    "Куда она могла деться?"
################################################################################
    scene bg cafeteria with fade
    h "Так вы её тоже не видели?"
    show anima happy with dissolve
    a "Нет!"
    h "Можешь не разговаривать с набитым ртом?"
    hide anima happy with dissolve
    show censoredplate with dissolve
    h "А {i}ты{/i}... как ты можешь делать [[ЦЕНЗУРА] в такое время!?"
    show vivian normal with dissolve
    v "Эм, прости?"
    hide vivian normal with dissolve
    hide censoredplate with dissolve
    show anima normal with dissolve
    a "Она, наверное, снова появится в какой-то момент, так что не волнуйся."
    hide anima normal with dissolve
    show vivian smile with dissolve
    v "Когда вы двое стали так близки?"
    h "...Не знаю."
    h "Вроде просто так получилось."
    h "Всё, что я точно знаю... я хочу, чтобы она была счастлива."
    show vivian dirty with dissolve
    v "Если бы я не знала наверняка, я бы подумала, что ты в неё влюблён."
    h "Дело не в этом."
    h "Думаю."
    hide vivian dirty with dissolve
    show anima normal with dissolve
    a "Нет смысла слишком волноваться."
    h "Думаешь?"
    show anima happy with dissolve
    a "Да. Она в конце концов вернётся."
    h "Надеюсь, ты права."
    hide anima happy with dissolve
################################################################################
    scene bg hallway with fade
    t "Так она снова сбежала?"
    t "Ты не видел, пыталась ли она снова спуститься в подвал?"
    h "Она не была возле лестницы, и я туда не ходил."
    t "Хочешь, я туда схожу за тебя?"
    h "Нет. Думаю, мы справимся."
    t "Как скажешь."
    t "...Кстати."
    t "Мой брат позвонил и сказал, что собирается навестить её."
    t "Почему бы тебе не поговорить с ним?"
    t "Он, наверное, зайдёт в вашу комнату."
    t "Он всегда переживал, что Скаут не заведёт друзей."
    h "Э-э, да. Я... сделаю это."
################################################################################
    scene bg outsidedorm
    stop music fadeout 1.0
    play music weekend
    "У моей комнаты стоят двое взрослых."
    h "Эй. Вам что-то нужно?"
    ma "Это комната Скаут Сегрети?"
    h "Вы её отец?"
    s_d "Да. А вы?"
    h "[player_name]. Я сосед Скаут."
    s_d "Вы ладите?"
    h "Да."
    s_d "Спасибо."
    h "А?"
    s_d "Я так переживал, что она не сможет завести друзей."
    wo "Ты знаешь, где она?"
    "Женщина, которая была с ним, заговорила."
    "Полагаю, это мать Скаут."
    s_m "Мы стучали, но ответа не было."
    h "Я её вообще не видел сегодня утром."
    s_m "Так она всё ещё сбегает, да?"
    s_d "Если найдёшь её, скажи, что мы её ждём, ладно?"
    h "Да."
################################################################################
    scene bg lounge with fade
    "Куда же Скаут могла убежать?"
    "Чувствую, что уже обыскал всё подряд."
    "...Забыл про крышу?"
################################################################################
    scene bg schoolroof with fade
    stop music fadeout 1.0
    play music newexperience
    h "Скаут?"
    show scout surprised with dissolve
    s "[player_name]?"
    "Я подбегаю к ней."
    h "Почему ты убежала?"
    h "Ты же знаешь, что я буду волноваться."
    show scout sad with dissolve
    s "Прости."
    show scout normal with dissolve
    s "Я просто... хотела побыть одна."
    h "Ты... в порядке?"
    show scout smile with dissolve
    s "Сейчас да."
    h "О, да. Твои родители здесь."
    show scout normal with dissolve
    s "...Как давно они ждут?"
    h "Не знаю."
    h "Думаю, они только что приехали."
    hide scout normal with dissolve
################################################################################
    scene bg outsidedorm with fade
    s_d "Итак, как дела?"
    show scout normal with dissolve
    s "У меня всё хорошо."
    s_d "Ты ведь не делала ничего странного?"
    show scout pout with dissolve
    s "Нет."
    s_d "Похоже, ты наконец-то завела друга."
    show scout smile with dissolve
    s "Да."
    s_d "Она всё ещё свободна, если тебе интересно, [player_name]."
    h "Что?"
    show scout normal with dissolve
    s "..."
    s_m "Не думаю, что я готова думать о внуках прямо сейчас."
    s_d "Мы стареем..."
    show scout pout with dissolve
    s "Пожалуйста, прекратите."
    s_d "В любом случае... надеюсь, ты всегда будешь хорошим другом для нашей дочери."
    h "Обещаю."
    s_d "Лучше не обижай её, ладно?"

menu:
    "Определённо нет":
        jump idefinitelywillnot

    "Наверное, нет":
        jump iprobablywillnot

    "Но я могу...":
        jump butimight

label idefinitelywillnot:
    $ ScoutPoints += 1
    h "Определённо нет."
    s_d "Хорошо."
    jump scoutdadquestion

label iprobablywillnot:
    h "Наверное, нет."
    s_d "Мы рассчитываем на тебя."
    jump scoutdadquestion

label butimight:
    $ ScoutBadPoints += 1
    "Никогда не знаешь."
    "Я могу обидеть её когда-нибудь."
    "Но мне, наверное, не стоит в этом признаваться."
    h "Не планирую."
    s_d "Хорошо."
    jump scoutdadquestion

label scoutdadquestion:
    s_d "Не забывай."
    s_d "Мы не против, если ты будешь отцом наших внуков..."
    show scout normal with dissolve
    s "Пап, мы просто друзья."
    s_d "..."
    s_d "Что ж, думаю, мне лучше оставить вас двоих."
    s_m "Пока, Скаут. Увидимся позже."
    show scout smile with dissolve
    s "Пока."
    hide scout smile with dissolve
################################################################################
    scene bg dormroomnight with fade
    stop music fadeout 1.0
    play music dormtheme
    show scout normal with dissolve
    s "Я устала."
    h "Но ты сегодня особо ничего не делала."
    show scout smile with dissolve
    s "Знаю. Но они иногда меня утомляют."
    h "Думаю, я могу это понять."
    show scout normal with dissolve
    s "Ну, раз я теперь их единственная дочь, они стали уделять мне вдвое больше внимания, чем раньше."
    h "А, точно."
    show scout pout with dissolve
    s "Но я уже взрослая."
    show scout sad with dissolve
    s "Скоро я буду сама по себе."
    show scout smile with dissolve
    s "...То же самое касается и тебя."
    h "Да."
    show scout normal with dissolve
    s "Хочешь пожениться?"
    h "Что?"
    show scout smile with dissolve
    s "Шучу!"
    h "Как ты можешь такое говорить с невозмутимым лицом?"
    show scout normal with dissolve
    s "Не нужно додумывать всякое."
    h "Я додумываю большинство твоих слов."
    h "Любые слова, которые не: \"a\", \"and\", или \"the\"."
    show scout pout with dissolve
    s "..."
    show scout smile with dissolve
    s "Благодаря тебе я действительно счастливее всего в жизни."
    h "..."
    show scout normal with dissolve
    s "Я правда рада, что ты в моей жизни."
    h "Да."
    h "Я правда рад, что мы оба сюда попали."

################
#День 14 - Воскресенье
################
    stop music fadeout 1.0
    scene bg dormroom with fade
    "Утро уже наступило."
    "Думаю, мне стоит встать."

    if ScoutPoints >= 17:
        jump scout_love_ending
    elif ScoutBadPoints >= 8:
        jump scout_bad_ending
    else:
        jump scout_friendship_ending

label scout_love_ending:
    stop music fadeout 1.0
    play music scout_theme
    "Я встаю с кровати."
    "Похоже, Скаут всё ещё спит."
    "Так что она снова стала спать позже меня..."
    "Подхожу к её кровати."
    h "Доброе утро, Скаут."
    s "Доброе утро, [player_name]."
    stop music fadeout 1.0
    play music problems_solved
    "Прежде чем я успеваю отреагировать, она обнимает меня."
    h "Ах, в чём дело?"
    play sound kiss
    "Прежде чем я успеваю сказать что-то ещё, я чувствую что-то на своих губах."
    "...!"
    "Она меня поцеловала."
    "Это значит то, что я думаю?"
    s "Я люблю тебя, [player_name]."
    s "...Ты будешь со мной встречаться?"
    h "Ты так нечестно."
    s "...?"
    h "Что если я хотел сказать это первым?"
    s "Так это значит да?"
    h "Да."
    h "Я тоже тебя люблю, Скаут."
################################################################################
    scene bg cafeteria with fade
    show vivian normal with dissolve
    v "Что-то в вас двоих сегодня кажется другим."
    h "Да?"
    hide vivian normal with dissolve
    show anima happy with dissolve
    a "Итак, насколько далеко вы зашли?"
    hide anima happy with dissolve
    show scout smile with dissolve
    s "Мы поцеловались."
    hide scout smile with dissolve
    show anima surprised with dissolve
    a "Подожди, что? Я просто шутила."
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "[player_name] теперь мой парень."
    hide scout normal with dissolve
    show vivian smile with dissolve
    v "Вот что показалось другим."
    hide vivian smile with dissolve
    show anima surprised with dissolve
    a "Так вы правда поцеловались?"
    hide anima surprised with dissolve
    show scout normal with dissolve
    s "Думаешь, я вру?"
    hide scout normal with dissolve
    show anima curious with dissolve
    a "Зачем тебе врать?"
    show anima normal with dissolve
    a "Я просто удивлена. Вот и всё."
    hide anima normal with dissolve
    show scout normal with dissolve
    s "Вы с Вивиан уже [[ЦЕНЗУРА]?"
    hide scout normal with dissolve
    show vivian laugh with dissolve
    v "Ого, где ты научилась такому языку?"
    hide vivian laugh with dissolve
    show scout pout with dissolve
    s "Я того же возраста, что и вы все, знаете ли..."
    h "Что ж, и как ей не быть рядом с тобой всё время?"
    hide scout pout with dissolve
    show vivian sad with dissolve
    v "..."
    show vivian normal with dissolve
    v "Хорошая точка."
    h "...Обычно ты злишься, когда мы что-то говорим о твоей непристойности."
    show vivian sad with dissolve
    v "..."
    show vivian laugh with dissolve
    v "Что ж, я {i}правда{/i} грязная, так что мне нечего возразить..."
    hide vivian laugh with dissolve
    show anima surprised with dissolve
    a "Не похоже на тебя, чтобы признавать это..."
    hide anima surprised with dissolve
    show vivian laugh with dissolve
    v "Чёрт! Я извращенка, и я горжусь этим!"
    hide vivian laugh with dissolve
    show anima worried with dissolve
    a "Может, тебе не стоит говорить такое вслух..."
    hide anima worried with dissolve
################################################################################
    scene bg schoolside with fade
    "Мы со Скаут одни снаружи."
    show scout normal with dissolve
    s "За последние пару недель произошло много всего."
    h "Не могу сказать, что ожидал, что всё так обернётся."
    h "Не то чтобы я жаловался."
    show scout smile with dissolve
    s "Ты всегда будешь со мной, да?"
    h "Я всегда буду с тобой."
    show scout normal with dissolve
    s "Ты женишься на мне?"
    h "Это немного рановато... но да."
    h "Я хочу, чтобы ты была моей женой."
    hide scout normal with dissolve
    "И это история о том, как я встретил свою жену."
    "Не всё было идеально, конечно."
    "У нас определённо были трудности на пути."
    "И теперь, когда мы вместе, я могу сказать, что сдержал обещание."
    "Мы никогда не расстанемся."
    $ achievement.grant("Scout_Romance")
    "КОНЦОВКА-РОМАНТИКА - Скаут"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/LoveCredits.webm", delay=121, loops=0, stop_music=True)
    return

label scout_friendship_ending:
    stop music fadeout 1.0
    play music scout_theme
    "Я встаю с кровати."
    "Скаут всё ещё спит."
    "О, так она снова стала спать позже меня..."
    "Подхожу к её кровати."
    h "Доброе утро, Скаут."
    s "Доброе утро, [player_name]."
    h "Пора вставать."
    s "Уже?"
    h "Да."
    s "..."
    h "Ты встанешь?"
    s "Ты будешь смотреть, как я одеваюсь?"
    h "Не планирую."
    s "Я не против, если будешь."
    h "...Я дам тебе одеться."
    h "Я не буду смотреть."
    s "...Ладно."
################################################################################
    scene bg cafeteria with fade
    show vivian normal with dissolve
    v "Так ты её нашёл."
    h "Да."
    hide vivian normal with dissolve
    show anima curious with dissolve
    a "Итак, насколько далеко вы зашли?"
    h "Что ты имеешь в виду?"
    show anima normal with dissolve
    a "Ну, ты знаешь... ты парень и-"
    hide anima normal with dissolve
    show scout normal with dissolve
    s "[player_name] мой лучший друг."
    show scout smile with dissolve
    s "Мы не встречаемся."
    hide scout smile with dissolve
    show anima surprised with dissolve
    a "О."
    hide anima surprised with dissolve
    show scout pout with dissolve
    s "Почему ты звучишь разочарованно?"
    hide scout pout with dissolve
    show anima angry with dissolve
    a "Я не разочарована."
    show anima curious with dissolve
    a "Ты просто представляешь."
    hide anima curious with dissolve
    show scout normal with dissolve
    s "Вы с Вивиан уже [[ЦЕНЗУРА]?"
    hide scout normal with dissolve
    show vivian laugh with dissolve
    v "Ого, где ты научилась такому языку?"
    hide vivian laugh with dissolve
    show scout pout with dissolve
    s "Я того же возраста, что и вы все, знаете ли..."
    h "Что ж, и как ей не быть рядом с тобой всё время?"
    hide scout pout with dissolve
    show vivian sad with dissolve
    v "..."
    show vivian normal with dissolve
    v "Хорошая точка."
    h "...Обычно ты злишься, когда мы что-то говорим о твоей непристойности."
    show vivian sad with dissolve
    v "..."
    show vivian laugh with dissolve
    v "Что ж, я {i}правда{/i} грязная, так что мне нечего возразить..."
    hide vivian laugh with dissolve
    show anima surprised with dissolve
    a "Не похоже на тебя, чтобы признавать это..."
    hide anima surprised with dissolve
    show vivian laugh with dissolve
    v "Чёрт! Я извращенка, и я горжусь этим!"
    hide vivian laugh with dissolve
    show anima worried with dissolve
    a "Может, тебе не стоит говорить такое вслух..."
    hide anima worried with dissolve
################################################################################
    scene bg schoolside with fade
    stop music fadeout 1.0
    play music happytohavethings
    "Мы со Скаут одни снаружи."
    show scout normal with dissolve
    s "За последние пару недель произошло много всего."
    h "Да."
    h "Не всё было идеально, и мы, возможно, попадали в неприятности, но я рад, что всё это произошло."
    h "Я счастлив быть с тобой сейчас."
    show scout smile with dissolve
    s "Я буду счастлива, пока ты рядом."
    h "Что ж, я никуда не денусь."
    h "Я всегда буду рядом."
    h "Потому что... ты важна для меня, Скаут."
    h "Всегда будешь."
    h "Но, пожалуйста... постарайся не делать ничего, что приведёт к неприятностям."
    show scout normal with dissolve
    s "Я постараюсь."
    show scout smile with dissolve
    s "Пока мы вместе."
    h "Мы всегда будем вместе."
    "Мы обнимаемся."
    "Я в этой школе всего пару недель."
    "Не потребовалось много времени, чтобы снова стать счастливым."
    "Теперь, когда я встретил лучшего друга, я не хочу, чтобы эти чувства уходили."
    "Пожалуйста..."
    "Пожалуйста, пусть всё это длится вечно."
    $ achievement.grant("Scout_Friendship")
    "КОНЦОВКА-ДРУЖБА - Скаут"
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/FriendCredits.webm", delay=121, loops=0, stop_music=True)
    return

label scout_bad_ending:
    stop music fadeout 1.0
    play music despair
    "Комната снова пуста?"
    "Интересно... она снова пошла на крышу?"
################################################################################
    scene bg schoolroof with fade
    "Её там нет."
    "Куда она делась?"
################################################################################
    scene bg cafeteria with fade
    "Её нет в столовой."
    "Анима и Вивиан даже ничего не говорят."
    "Всё, что они говорят, это что они тоже не знают, где Скаут."
################################################################################
    scene bg stairsdown with fade
    "Куда бы я ни посмотрел, я не могу её найти."
    "Я даже попросил нашего учителя проверить подвал."
    t "Прости."
    t "Похоже, её там нет."
################################################################################
    scene bg outsidedorm with fade
    show vivian sad with dissolve
    v "Ты всё ещё не можешь её найти?"
    h "Нет."
    h "Её нет ни в одном из мест, о которых я мог подумать."
    hide vivian sad with dissolve
    show anima worried with dissolve
    a "...Зная её, она, наверное, скоро вернётся, да?"
    h "Очень на это надеюсь."
    hide anima worried with dissolve
################################################################################
    scene bg dormroomnight with fade
    "Уже поздняя ночь."
    "Я один в нашей комнате."
    "Куда же она, чёрт возьми, делась?"
    play sound knocking
    "Кто-то стучит в дверь."
    "Открываю дверь и вижу нашего учителя... и он выглядит расстроенным."
    stop music fadeout 1.0
    play music whatusedtobehad
    t "У меня... очень плохие новости."
    h "Что? Что случилось!?"
    t "Это касается Скаут."
    t "...Она мертва."
    h "...Что!?"
    t "Сегодня утром она попала под машину."
    t "Но, к сожалению, мы не смогли её спасти."
    "Внезапно становится труднее видеть."
    "Я... плачу."
    t "Я знаю, что она была твоим лучшим другом, поэтому счёл правильным рассказать тебе."
    "Это нечестно."
    "Почему реальность должна быть такой дерьмовой?"
    "Наконец-то у меня появился друг."
    "Очень близкий друг."
    "А потом... её забирают у меня."
    "Просто так."
    "Это правда нечестно!"
    "Боже, почему ты так меня ненавидишь?"
    "Что я тебе такого сделал!?"
    t "Завтра я не буду вести уроки."
    t "И... у тебя есть наше разрешение пропустить занятия."
    t "Потому что я знаю, как тебе тяжело."
    "Это последнее, что он мне говорит."
    "Он оставляет меня одного."
    $renpy.sound.play("audio/sfx/Sound Bible/sadmale.mp3", loop=True)
    "Но... я просто не могу перестать плакать."
    "Жизнь правда нечестна, да?"
    "Получаешь что-то хорошее, и это забирают у тебя так же быстро, как ты это получил."
    "А что насчёт Скаут?"
    "Она не заслуживала ничего из этого."
    "Всё, чего я хотел — чтобы она была счастлива."
    "Но теперь кажется... я её подвёл."
    "Я не смог сдержать своё обещание ей."
    $ achievement.grant("Scout_Gone")
    "ПЛОХАЯ КОНЦОВКА - Та, в которой Скаут умирает"
    stop sound fadeout 1.0
    stop music fadeout 1.0
    $ renpy.movie_cutscene("video/BadCredits.webm", delay=144, loops=0, stop_music=True)
    return
