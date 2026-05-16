# -------------------------------
# ПЕРСОНАЖИ
# -------------------------------

define e = Character("Элизабет")
define m = Character("Маргарет")
define r = Character("Ричард")
define c = Character("Мадам Коко")
define l = Character("Лизи")

# -------------------------------
# ИЗОБРАЖЕНИЯ
# -------------------------------

#screen countdown():
    # timer время_в_секундах action Действие()
    #timer 5.0 action Jump("time_is_up")

screen timer_screen():

    bar:
        value AnimatedValue(1.0, 0.0, 5.0)
        xalign 0.5
        yalign 0.1
        xmaximum 400

init:
    $ timer_range = 0
    $ timer_jump = 0

screen countdown:
    timer 0.01 repeat True action If(time > 0, true=SetVariable('time', time - 0.01), false=[Hide('countdown'), Jump(timer_jump)])
    bar value time range timer_range xalign 0.5 yalign 0.9 xmaximum 300 at alpha_dissolve # Это  вертикальная черта таймера.

transform alpha_dissolve:
    alpha 0.0
    linear 0.5 alpha 1.0
    on hide:
        linear 0.5 alpha 0

transform bg_full:
    size (1920, 1080)

init:
    transform red_blink:
        alpha 0.0
        linear 0.2 alpha 0.5
        linear 0.2 alpha 0.0
        pause 0.2
        repeat

    transform blue_blink:
        alpha 0.0
        pause 0.2
        linear 0.2 alpha 0.5
        linear 0.2 alpha 0.0
        repeat
init:
    transform dizzy:
        zoom 1.0
        linear 0.3 zoom 1.03
        linear 0.3 zoom 0.98
        linear 0.3 zoom 1.02
        linear 0.3 zoom 1.0

image red_flash = Solid("#ff0000")
image blue_flash = Solid("#0000ff")

image lizi normal = im.Scale("images/lizi_normal.png", 600, 900)
image lizi sad = im.Scale("images/lizi_sad.png", 600, 900)
image lizi scared = im.Scale("images/lizi_scared.png", 600, 900)
image lizi angry = im.Scale("images/lizi_angry.png", 600, 900)
image lizi small = im.Scale("images/lizi_small.png", 600, 900)

image thomas = "images/black.png"
image coco = im.Scale("images/coco.png", 550, 850)

image richard normal = im.Scale("richard_normal.png", 700, 1000)
image richard cold = im.Scale("richard_cold.png", 700, 1000)
image richard tense = im.Scale("richard_tense.png", 700, 1000)
image richard cute = im.Scale("richard_cute.png", 700, 1000)
image richard smirk = im.Scale("richard_smirk.png", 700, 1000)

image margaret normal = im.Scale("margaret_normal.png", 600, 900)
image margaret disturbing = im.Scale("margaret_disturbing.png", 600, 900)
image margaret madness = im.Scale("margaret_madness.png", 600, 900)

image lizi_home = "images/lizi_home.jpg"
image flashback = "images/flashback.jpg"
image lizibath_day = "images/lizibath_day.jpg"
image cafe = "images/cafe.jpg"
image street_dark = "street_dark.jpg"
image koko_house = "koko_house.jpg"
image bathroom_grey = "bathroom_grey.webp"
image house_inside = "house_inside.jpg"

default love_points = 0


# -------------------------------
# СТАРТ
# -------------------------------

label start:
    jump scene_1_home
    #jump test


# -------------------------------
# СЦЕНА 1 — ПРИЕЗД
# -------------------------------

label scene_1_home:

    play music "audio/calm.mp3"

    scene black
    with fade

    "Баумвилл."
    "Маленький город, в котором почти ничего не меняется."
    "Кроме людей."

    scene lizi_home at bg_full
    with fade

    pause 0.5

    show lizi normal at center
    with dissolve

    e "Фух..."
    e "Наконец-то я доехала."

    e "Шесть часов в автобусе с каким-то вонючим дедом..."
    e "Это было испытание."
    e "Я думала, не выживу."
    e "Ладно..."
    e "Сначала разберу вещи."

    hide lizi
    with dissolve


    # ВХОД МАРГАРЕТ

    show lizi normal at left
    with dissolve

    show margaret normal at right
    with dissolve

    m "Ты уже приехала?"

    e "Ага."
    e "Только что добралась."

    m "Я рада, что ты смогла приехать."
    m "Я как раз собиралась в больницу."
    m "Нужно пройти обследование."

    pause 0.3

    e "Сейчас?"

    m "Да, ненадолго."

    m "Не переживай, я быстро."

    pause 0.5

    show lizi sad at left
    with dissolve

    e "..."

    e "Я правда соскучилась по тебе."

    e "И мне очень стыдно, что я не приезжала..."

    e "Целых два года."

    m "Главное, что ты сейчас здесь."

    hide margaret
    with dissolve

    pause 0.5

    stop music

    # -------------------------------
    # ВАННАЯ → ФЛЭШБЕК
    # -------------------------------

    play sound "audio/water.mp3"

    scene lizibath_day at bg_full
    with fade

    pause 0.5

    show lizi normal at left
    with dissolve

    e "..."

    e "Надо умыться."

    e "Дорога меня просто убила."

    show lizi sad
    with dissolve

    e "..."

    e "Странно."

    e "Здесь всё осталось таким же."



    # НАЧАЛО ФЛЭШБЕКА

    stop sound

    play music "audio/siren2.mp3"

    scene black
    with dissolve

    pause 0.2

    scene flashback at bg_full
    with fade

    show red_flash at bg_full, red_blink
    show blue_flash at bg_full, blue_blink

    pause 0.3

    "Сирены."
    "Красный свет."
    "Синий свет."
    "Они отражаются в зеркале."
    "Слишком ярко."
    "Слишком громко."
    "Мне как будто снова четырнадцать..."

    hide red_flash
    hide blue_flash

    show lizi small at center
    with dissolve

    show red_flash at bg_full, red_blink
    show blue_flash at bg_full, blue_blink

    "Я стою в коридоре."
    "И не могу пошевелиться."
    "Ванная."
    "Дверь открыта."
    "И там..."
    "..."
    play sound "audio/cry.mp3"
    "Плач."
    "Громкий. Срывающийся."
    "Тётя Маргарет."
    "Она плачет по своей сестре."
    "И по её мужу."

    pause 0.5

    hide red_flash
    hide blue_flash

    stop music
    stop sound

    # ВЫХОД ИЗ ФЛЭШБЕКА

    play sound "audio/water.mp3"

    scene black
    with fade

    pause 0.3

    scene lizibath_day at bg_full
    with dissolve

    pause 0.3

    show lizi scared at center
    with dissolve

    e "..."
    e "Чёрт..."

    e "Опять."

    pause 0.5

    show lizi sad
    with dissolve

    e "Мне нужно проветриться."

    e "Слишком много мыслей."

    pause 0.5

    show lizi normal
    with dissolve

    e "Схожу в кофейню."

    pause 0.5

    hide lizi
    with dissolve

    scene black
    with fade

    pause 0.5

    stop sound

    jump scene_2_cafe

# -------------------------------
# СЦЕНА 3 — КОФЕЙНЯ
# -------------------------------

label scene_2_cafe:

    play music "audio/caffe.mp3"

    scene black
    with fade

    "Кофейня была почти пустой."

    "Слишком пустой для этого времени дня."

    pause 0.5

    scene cafe at bg_full
    with fade

    pause 0.5

    play sound "audio/dingdong.mp3"

    "Колокольчик над дверью тихо звякнул."

    show lizi normal at left
    with dissolve

    e "..."

    e "Странно."

    e "Это всегда было местом скопления всех подростков этого города."

    "Элизабет подошла к стойке заказа и перекинулась посмотреть может там кто прячется."

    show richard normal at right
    with dissolve

    r "Тебе заняться нечем?"

    show lizi scared
    with dissolve

    e "Ой."

    e "Я не знала, что здесь кто-то есть."

    show lizi angry
    with dissolve

    e "Вообще это не клиентоориентированно такое спрашивать у посетителей."

    r "Могу ещё раз спросить, тебе что надо? Мы закрыты."

    e "У вас на табличке написано до 10"

    r "На заборе тоже много чего написано."

    e "Эта кофейня всю жизнь работала до 10, а по выходным могла вообще всю ночь, пока все не разойдутся. Дядя Стен ещё управляющий тут? В моё время он такое баристам не позволял"

    r "Дядя заболел и передал управление мне. И теперь я решаю когда кофейня открыта, а когда закрыта."

    show lizi normal
    with dissolve

    pause 0.7

    e "Подожди-ка, ты тот самый племянник дяди Стена, который поехал покорять большой город и грозился никогда больше не вернуться в эту помойку? Как тебя там... Райан... Роберт..."

    r "Ричард."

    e "Точно, Ричард! И что, город не покорился?"

    r "Дядя Стен заболел, я вернулся приглядывать за ним. А потом объявился маньяк и я решил остаться присмотреть ещё и за братом."

    pause 0.7

    e "..."

    e "Маньяк?.."

    e "Это какая-то шутка?"

    r "А ты смотрю в подробности жизни города не вдавалась."

    e "Я просто приехала к тёте. Она сильно заболела."

    r "Маргарет."

    e "Да. Откуда ты знаешь её имя?"

    r "В Баумвилле все друг друга знают. Это же твоих родителей нашли убитыми в собственной ванной?"

    show lizi sad
    with dissolve

    pause 0.7

    e "Да..."

    r "Ну вот похоже маньяк вернулся и теперь взялся за остальную часть города."

    r "Теперь понятно почему ты удивилась пустой кофейне."

    r "Вся молодежь либо уехала, либо была убита."

    r "Маньяк убил уже 10 подростков и похоже не собирается останавливаться"



    show lizi normal
    with dissolve

    e "А что полиция?"

    r "Хз, они никак не связывают все происшествия, но дураку понятно, что связь есть."

    r "Все тела находят в ванной, но при разных обстоятельствах. Кто-то уронил фен в ванную. Кто-то повесился. Кто-то поскользнулся и расшиб себе голову об тумбочку."

    show lizi sad
    with dissolve

    pause 0.7

    e "Прямо как мои родители..."

    pause 0.5

    show lizi normal
    with dissolve

    e "Короче я поняла. Кофе мне тут не нальют, а по темноте идти домой желания особого нет после твоих рассказов. Давай, чао"

    r "Тебя проводить?"

menu:
    "Да, давай":
        $ love_points += 1
        jump walk_with_richard

    "Нет, сама справлюсь":
        jump walk_alone

label walk_with_richard:

    stop music

    play music "audio/street.mp3"

    scene street_dark at bg_full
    with fade

    show lizi normal at left
    show richard normal at right

    pause 0.5

    "Они идут по тёмной улице."

    r "Странно, что мы не общались раньше."

    e "Мне было пятнадцать, когда умерли родители."

    e "Ты старше на три года."

    e "И ты уехал почти сразу после этого."

    e "Да и вообще..."

    e "Ты мне всегда казался странным."

    e "Заносчивым. И каким-то... асоциальным."

    pause 0.5

    show richard smirk
    with dissolve

    e "Поговаривали, что ты не просто так так быстро слинял."

    pause 0.5

    show richard tense
    with dissolve

    r "Я просто..."

    play sound "audio/scream.mp3"

    pause 0.3

    # КРИК

    "Крик разрезает тишину."

    e "Ты это слышал?!"

    r "Бежим!"

    stop music

    jump koko_scene_with_richard


label walk_alone:

    play music "audio/street.mp3"

    scene street_dark at bg_full
    with fade

    show lizi normal at center
    with dissolve

    "Улица кажется слишком тихой."

    pause 0.5

    show lizi sad
    with dissolve

    e "..."

    e "Зря я отказалась."

    play sound "audio/scream.mp3"

    # КРИК

    "Вдруг раздаётся крик."

    e "Что это было?!"

    "Сердце начинает биться быстрее."

    e "Это оттуда..."

    stop music

    jump koko_scene_alone

label koko_scene_with_richard:

    scene koko_house at bg_full
    with fade

    show lizi scared at left
    show richard tense at right
    show coco at center
    with dissolve

    play music "audio/crycoco.mp3"

    e "Мадам Коко! Что случилось?!"

    "Женщина не может связать слова."

    "Она дрожит."

    "Её губы шепчут одно и то же."

    c "Томас..."

    c "Мой мальчик..."

    r "Ванная."

    r "Пойдём."

    stop music

    jump bathroom_scene_richard

label koko_scene_alone:

    scene koko_house at bg_full
    with fade

    show lizi scared at left
    show coco at right
    with dissolve

    play music "audio/crycoco.mp3"

    e "Мадам Коко! Что случилось?!"

    "Женщина задыхается от слёз."

    "Она не может говорить."

    c "Томас..."

    c "Мой мальчик..."

    e "..."

    e "Ванная..."

    e "Он говорил про ванную..."

    stop music

    jump bathroom_scene_alone

label bathroom_scene_alone:

    play music "audio/scary.mp3"

    scene bathroom_grey at bg_full, dizzy
    with fade

    "Тело лежит на полу."

    show thomas at right
    with dissolve

    "Кровь."

    "Слишком много крови."

    show lizi scared at left
    with dissolve

    e "..."

    e "Нет..."

    play sound "audio/heart.mp3"

    "Перед глазами вспыхивают воспоминания."

    e "..."

    "Мир начинает плыть."

    show lizi scared at dizzy
    with dissolve

    pause 0.3

    hide lizi
    with dissolve

    play sound "audio/fall.mp3"

    scene black
    with hpunch

    "Она теряет сознание."

    stop music

    jump hospital_alone

label bathroom_scene_richard:

    play music "audio/scary.mp3"

    scene bathroom_grey at bg_full, dizzy
    with fade

    "Тело лежит на полу."

    show thomas at center
    with dissolve

    "Кровь."

    "Слишком много крови."

    show lizi scared at left
    show richard cold at right
    with dissolve

    e "..."

    e "Нет..."

    play sound "audio/heart.mp3"

    "Перед глазами вспыхивают воспоминания."

    e "..."

    "Мир начинает плыть."

    show lizi scared at dizzy
    with dissolve

    hide lizi
    with dissolve

    play sound "audio/fall.mp3"

    scene black
    with hpunch

    "Она теряет сознание."

    stop music

    jump hospital_richard

label hospital_richard:

    play music "audio/hospital.mp3"

    scene hospital at bg_full
    with fade

    "..."

    show lizi sad at left
    with dissolve

    "Лизи медленно открывает глаза."

    pause 0.5

    show richard smirk at right
    with dissolve
    jump hospital

label hospital_alone:

    play music "audio/hospital.mp3"

    scene hospital at bg_full
    with fade

    "..."

    show lizi sad at left
    with dissolve

    "Лизи медленно открывает глаза."

    pause 0.5

    show richard normal at right
    with dissolve

    e "Ричард?"
    e "Ты что тут делаешь?"

    r "Сижу"

    show lizi angry
    with dissolve

    e "Это я вижу!"
    e "Почему ты тут сидишь?"
    e "Откуда ты узнал что я здесь?"
    e "Ты за мной следил???"

    r "Заняться мне нечем."
    r "Я шел домой и услышал крик, побежал на него и увидел ревущую бабулю Коко."
    r "Она сказала что Томас мертв и ты без сознания."
    r "Ну я и вызвал скорую, а потом поехал с тобой."

    e "Но я услышала крик буквально как вышла из кофейни, тебя на улице явно не было когда он раздался."
    e "И мадам Коко не могла и двух слов связать когда я её нашла, как она тебе могла так внятно объяснить ситуацию??"

    r "Откуда я знаю?"
    r "Мне нужно оправдываться за то, что спас тебя?"
    r "Извини, что я вызвал скорую, объяснил им всю ситуацию, поехал с тобой и ждал пока ты очнешься."

    e "Ладно, я перегнула, извини"

    "Повисла неловкая пауза"

    pause 0.7

    jump hospital

label hospital:

    r "Слабачка."

    e "Чего?"

    r "Говорю, ты слабачка."

    show lizi angry
    with dissolve

    e "Ты видел сколько там было крови?"

    e "Томас…"

    e "Он…"

    e "На нём не было живого места…"

    show richard tense
    with dissolve

    r "Да, я видел. Это очень грустно."

    r "Томас хотел уехать через неделю. Он получил грант на обучение."

    show richard cold
    with dissolve

    r "Видимо не стоило ему так сильно этим гордиться…"

    show lizi angry
    with dissolve

    e "О чем ты говоришь?!"

    e "Он прав, что хочет отсюда свалить!"

    show lizi sad
    with dissolve

    e "Точнее хотел…"

    show richard tense
    with dissolve

    r "Может и так."

    r "Но из-за таких как он город через несколько лет совсем опустеет."

    e "В городе орудует маньяк!"

    e "Если люди не уедут, их всех поубивают по одному!!"

    e "Ты говоришь так, как будто согласен с этим психопатом!"

    show richard cold
    with dissolve

    r "Не то чтобы согласен…"

    show richard normal
    with dissolve

    r "Короче, проехали."

    r "Ты как себя чувствуешь? Не сильно ударилась?"

    show lizi normal
    with dissolve

    e "Нет, со мной всё нормально."

    e "Нам нужно вернуться в дом мадам Коко."

    r "Решила в детективов поиграть? Очень умно."

    r "Там уже полиция. Даже если бы я был с тобой согласен — нас туда не пустят."

    r "Никаких улик. Маньяк работает аккуратно."

    show lizi angry
    with dissolve

    e "Даже у полицейских рабочий день не бесконечный."

    e "Сегодня вечером я пойду туда. Если хочешь — пойдём со мной. Если нет — я справлюсь сама."

    show richard tense
    with dissolve

    r "Ладно. Пойду я с тобой."

    show richard smirk
    with dissolve

    r "А то опять потеряешь сознание. И где тебя потом искать."

    menu:
        "Съязвить":
            jump rude_reply

        "Поблагодарить":
            $ love_points += 1
            jump kind_reply

label rude_reply:

    show lizi angry
    with dissolve

    e "Меня не нужно спасать. Я девочка уже не маленькая."

    e "Ещё посмотрим, кто из нас больше испугается при виде маньяка."

    jump hospital_end

label kind_reply:

    show lizi sad
    with dissolve

    e "Спасибо. Твоя помощь мне пригодится."

    jump hospital_end

label hospital_end:

    show lizi normal
    with dissolve

    e "Тогда встречаемся около дома Коко. В 21:00."

    scene black
    with fade

    stop music

    jump koko_house_night

label koko_house_night:

    play music "audio/scary.mp3"

    scene house_inside at bg_full
    with fade

    "Темно."

    "В воздухе чувствуется запах крови."

    "И чего-то ещё."

    "Разложения."

    "Становится холодно."

    show lizi normal at left
    show richard smirk at right
    with dissolve

    r "И что ты хочешь тут найти?"

    r "Ботинок убийцы с его инициалами?"

    r "Или нож с надписью: «Я такой-то такой-то убил Томаса этим ножом»?"

    e "Я знала мадам Коко всю жизнь. А Томаса — с самого его рождения."

    e "Любая странная вещь в этом доме привлечёт моё внимание."

    e "А вот полицейские могут её не заметить."

    show richard tense
    with dissolve

    r "Мне кажется это бессмысленно. Маньяк орудует очень аккуратно. И не оставляет следов."

    show lizi angry
    with dissolve

    e "Знаешь что. У меня такое чувство, что ты по нему фанатеешь."

    e "Ты каждый раз отстаиваешь его точку зрения. Каждый раз защищаешь его."

    e "И каждый раз как будто восхищаешься его работой!"

    show richard cold
    with dissolve

    r "Если хочешь поймать маньяка — думай как маньяк."

    r "Он тоже человек. И у него есть причины. Я пытаюсь понять эти причины. Чтобы понять, кто он на самом деле."

    show richard tense
    with dissolve

    r "И заметь. Я пошёл с тобой искать улики."

    r "А не отговорил тебя, чтобы прикрыть его."

    menu:
        "Съязвить":
            jump koko_rude

        "Успокоить":
            $ love_points += 1
            jump koko_kind

label koko_rude:

    show lizi angry
    with dissolve

    e "Не зря мы не общались в школе."

    e "Ты каким был, таким и остался."

    jump koko_continue

label koko_kind:

    show lizi sad
    with dissolve

    e "Ладно... Я погорячилась. Извини. Просто..."

    e "Когда я захожу сюда... Я снова вспоминаю ту ночь. И своих родителей..."

    jump koko_continue

label koko_continue:

    show lizi normal
    with dissolve

    e "Я осмотрю кухню. А ты иди в ванную."

    hide richard
    with dissolve

    # -------------------------------
    # КУХНЯ
    # -------------------------------

    "Лизи осматривает кухню."

    "Ничего необычного."

    play sound "audio/wow.mp3"

    "..."

    "Стоп."

    show lizi scared at center
    with dissolve

    "На столе лежит бумажный пакет."

    "Из кофейни."

    e "..."

    "Она подходит ближе."

    "Открывает его."

    "Внутри — нетронутый пончик."

    "И чек."

    "18:23."

    show lizi scared
    with dissolve

    e "..."

    play sound "audio/steps.mp3"

    "Шаги."

    show richard tense at right
    with dissolve

    r "В ванной ничего. Только кровь. И куча следов обуви полицейских."

    r "Ты что-то нашла?"

    stop sound

    show lizi normal
    with dissolve

    e "Я…"

    e "Эм…"

    e "Нет…"

    "Лизи делает шаг вперёд, закрывая пакет собой."

    e "Я думаю, мы ничего не найдём."

    e "Это была глупая идея."

    e "Может… Пойдём в кофейню?"

    show richard smirk
    with dissolve

    r "Так быстро сдалась? Странно. Ну, пойдём."

    scene black
    with fade

    stop music

    jump cafe_night

label cafe_night:

    play music "audio/caffe.mp3"

    scene cafe at bg_full
    with fade

    show lizi normal at left
    show richard cute at right
    with dissolve

    e "У вас тут есть выпечка?"

    e "В моё время пончики были просто суперские. Они ещё остались?"

    r "Нуу… вообще есть. Но не сейчас."

    r "Вчера вечером забрали последний. А нового завоза ещё не было."

    show lizi normal
    with dissolve

    e "Кто забрал?"

    show richard normal
    with dissolve

    r "Эмм…"

    r "Не помню."

    r "Посетителей было много."

    show richard smirk
    with dissolve

    r "У нас не только пончики."

    r "С этого года есть маффины, сочники… И даже сэндвичи."

    e "Понятно…"

    e "А Томас…"

    e "Он не заходил к вам вчера?"

    show richard tense
    with dissolve

    r "…"

    r "Вроде заходил. Не помню, если честно."

    show richard cold
    with dissolve

    r "Ты снова за своё?"

    r "Ты что, подозреваешь меня? Или я что-то не понимаю?"

    menu:
        "Признаться в подозрениях и наехать":
            jump accuse_richard

        "Сгладить углы":
            $ love_points += 1
            jump trust_richard

label accuse_richard:

    show lizi angry
    with dissolve

    e "Знаешь, честно говоря — да."

    e "С момента как мы познакомились ты ведёшь себя странно."

    e "Ты недоговариваешь. Путаешься в фактах. И как будто… Преследуешь меня. Почему ты прицепился именно ко мне?!"

    jump cafe_continue

label trust_richard:

    show lizi normal
    with dissolve

    e "Конечно нет."

    e "Я просто пытаюсь составить полную картину."

    e "Единственное, что мне интересно… Почему ты ко мне так добр?"

    e "С момента как мы познакомились… Ты от меня не отходишь. Помогаешь…"

    jump cafe_continue

label cafe_continue:

    show richard tense
    with dissolve

    r "Я…"

    r "Просто…"

    show richard smirk
    with dissolve

    r "Ты кажешься мне прикольной."

    r "Ещё в школе я постоянно видел тебя на переменах."

    r "Мне тогда показалось, что ты классная."

    e "Классная?.."

    e "А почему ты никогда не подходил? Даже не знакомился?"

    show richard tense
    with dissolve

    r "Ты была яркой. Вокруг тебя всегда было много людей. Парни. Подруги."

    r "Ты сама сказала… Я был странным. Наверняка ты бы даже не посмотрела в мою сторону."

    show lizi sad
    with dissolve

    e "А сейчас… Мы сидим в кафе. И вместе расследуем убийство Томаса Коко."

    e "Со школы многое изменилось."

    show richard smirk
    with dissolve

    r "И твоё отношение ко мне тоже?.."

    jump love_choice

label love_choice:

    menu:
        "Признаться":
            $ love_points += 2
            jump love_yes

        "Отстраниться":
            jump love_no

label love_yes:

    show lizi sad
    with dissolve

    e "Ты мне не кажешься больше странным."

    e "Точнее… кажешься. Но теперь мне это… нравится."

    e "Может быть… Мы не просто так снова познакомились."

    jump cafe_end

label love_no:

    show lizi normal
    with dissolve

    e "Сейчас все кажутся подозрительными. И странными."

    e "Если раньше ты был просто странным ботаном. То сейчас речь идёт о жизнях людей."

    jump cafe_end

label cafe_end:

    pause 0.7

    "Повисло неловкое молчание."

    show lizi normal
    with dissolve

    e "Ладно…"

    e "Мы засиделись."

    e "У меня всё ещё побаливает голова."

    e "Нужно соблюдать постельный режим."

    e "Я пойду. Пока."

    show richard normal
    with dissolve

    r "Тебя проводить?"

    show lizi normal
    with dissolve

    e "Нет, спасибо. Хочу пройтись одна."

    scene black
    with fade

    stop music

    jump lizi_home_night

label lizi_home_night:

    play music "audio/calm.mp3"

    scene lizi_home at bg_full
    with fade

    pause 0.5

    show lizi normal at left
    with dissolve

    e "Тётушка Маргарет! Я дома!"

    pause 0.5

    show margaret normal at right
    with dissolve

    m "Лизи, родная, ты как?"

    m "Голова сильно болит?"

    m "Я навещала тебя в больнице, но ты была без сознания."

    e "Всё хорошо. Ты как?"

    e "Что сказали на обследовании?"

    m "Я весь день там пробыла…"

    m "Но точного ответа пока нет. Говорят, никаких видимых проблем."

    m "Сердце просто отказывается работать."

    show lizi sad
    with dissolve

    e "Это ужасно…"

    e "Я надеюсь, они как можно скорее найдут причину."

    e "После смерти родителей у меня осталась только ты."

    e "А я… как дура… не приезжала к тебе все эти два года…"

    m "Милая, я всё понимаю."

    m "В Баумвилле всё меньше молодёжи. Все рвутся покорять большие города."

    m "Карьерный рост… перспективы…"

    m "А мы…"

    m "Старики остаёмся доживать здесь. В полном одиночестве."

    show lizi scared
    with dissolve

    e "Не говори так!"

    e "Я боялась сюда вернуться…"

    e "Постоянно вижу флешбеки той ночи…"

    e "Но теперь я это переборола. И буду навещать тебя гораздо чаще."

    show margaret disturbing
    with dissolve

    m "Так ты… Не останешься?"

    show lizi sad
    with dissolve

    e "Тётушка… У меня там всё. Работа… учёба… Новые друзья…"

    e "А тут всё уже чужое. Всё, кроме тебя."

    pause 0.7

    m "..."

    show margaret normal
    with dissolve

    m "Ладно."

    m "Пора спать."

    m "Уже поздно."

    m "Завтра с утра у меня опять обследование."

    e "Хорошо…"

    e "Спокойной ночи."

    hide margaret
    with dissolve

    stop music

    play music "audio/calm.mp3"

    pause 0.7

    show lizi normal at center
    with dissolve

    "Тётушка Маргарет ушла спать."

    "Лизи осталась одна."

    e "На чеке из кофейни…"

    e "Было время 18:23."

    e "Я пришла туда около семи вечера…"

    e "Как Ричард мог не помнить, кто забрал последний пончик?.."

    e "Это было буквально за полчаса до моего прихода…"

    e "Значит Томас в 18:23 был ещё жив…"

    e "Надо по порядку…"

    e "Он пришёл в кофейню… Взял пончик… Они с Ричардом наверняка разговорились"

    e "Томас — болтушка. Он мог рассказать, что дома никого нет"

    show lizi scared
    with dissolve

    e "И что потом? Ричард предложил проводить его?"

    e "До дома — 10 минут. Обратно — ещё 10. Бегом — быстрее…"

    e "Сколько нужно, чтобы убить человека? 5 минут? 10?"

    e "Томас был изувечен. Это не было похоже на остальные убийства."

    e "Он торопился?"

    e "Боже…"

    e "Всё сходится…"

    e "Когда я пришла — его не было…"

    e "Он зашёл через чёрный вход…"

    e "Поэтому я не услышала дверь…"

    e "И этот дурацкий вопрос: «Тебе заняться нечем?»"

    e "Как будто придуманный на ходу…"

    show lizi angry
    with dissolve

    e "Но куда он дел нож?"

    e "На месте его не было, Значит он забрал его"

    e "Нужно срочно его найти. Иначе он перепрячет его. Это единственное доказательство."

    "Лизи поднимается наверх проверить спит ли тётушка."

    "В комнате Маргарет темно."

    "Она уже почти спускается обратно…"

    "Но замечает ступеньку."

    "Она чуть отходит."

    e "..."

    "Лизи наклоняется."

    play sound "audio/stair.mp3"

    "Поддевает её."

    "Ступенька снимается."

    "Внутри — свёрток ткани."

    "Она берёт его в руки."

    "Разворачивает."

    play sound "audio/wow.mp3"

    pause 0.3

    show lizi scared
    with dissolve

    "Кровь."

    pause 0.5

    e "Этого…"

    e "Этого не может быть…"

    e "Это нож, которым убили Томаса"

    play music "audio/scary.mp3"

    pause 0.7

    e "Тётушка Маргарет?.."

    e "Но почему?.."

    e "Что заставило её это сделать?.."

    e "А остальные убийства?.."

    e "Тоже она?.."

    e "А мои родители?.."

    show lizi angry
    with dissolve

    e "..."

    e "Нож нужно показать полиции."

    e "Получается…"

    e "Ричард не виноват?.."

    e "Нужно ли мне ему позвонить?.."

    e "И всё рассказать?.."

    jump phone_choice

label phone_choice:

    menu:
        "Позвонить":
            play sound "audio/gudok.mp3"
            jump call_richard

        "Не звонить":
            jump not_call_richard

label call_richard:

    show lizi normal at left

    "Лизи набирает номер Ричарда."

    "Гудки."

    "Долгие гудки."

    e "Ну же, возьми трубку!"

    show richard smirk at right
    with dissolve

    stop sound

    r "2 часа ночи."

    r "Ты решила ещё в какой-нибудь дом вломиться?"

    e "Срочно приходи."

    e "Я нашла нож."

    e "Это Маргарет."

    play sound "audio/steps.mp3"

    "Шаги."

    hide richard

    show margaret normal at right
    with dissolve

    stop music

    play music "audio/madness.mp3"

    m "Милая… Элизабет."

    m "Ты почему ещё не спишь?"

    m "Тебе пора отдыхать. У тебя был тяжёлый день."

    "Маргарет стоит наверху лестницы."

    "Её взгляд опускается на нож."

    show lizi scared
    with dissolve

    e "Тётушка…"

    show lizi normal
    with dissolve

    e "Я… просто заметила, что лестница скрипит…"

    e "И тут нож… наверное от старых владельцев…"

    show margaret disturbing
    with dissolve

    m "Не строй из себя дуру."

    m "Ты всё поняла, ведь так?"

    show lizi angry
    with dissolve

    e "Почему ты это сделала?.."

    e "Почему ты убила Томаса?"

    e "А остальные?.."

    e "Это тоже была ты?"

    e "А мои родители?.."

    show margaret normal
    with dissolve

    m "Твои родители…"

    m "С них всё и началось."

    m "Я не хотела причинять им боль."

    m "Мы жили душа в душу."

    m "Ты, они… и я."

    m "Но твоя мать решила, что здесь нет перспектив."

    "Маргарет медленно спускается вниз."

    m "Однажды они уехали по делам."

    m "А потом вернулись и сказали, что переезжают в большой город."

    m "Представляешь?"

    m "Я жила с твоей матерью всю жизнь. А какой-то городской тип решил всё разрушить."

    m "Если бы не твой отец, то мы бы жили как раньше: я, ты и твоя мама"

    show lizi angry
    with dissolve

    e "Если бы не мой отец — меня бы не было."

    show margaret madness
    with dissolve

    m "МОЛЧАТЬ!"

    m "Твоему отцу никогда не нравился этот город!"

    m "Он хотел забрать вас у меня!"

    m "Мы стояли в ванной…"

    m "Я его толкнула. Он поскользнулся… Ударился о бортик ванны."

    m "Кровищи было…"

    m "А потом прибежала твоя мать. Начала кричать. Носиться тут как ошпаренная. "

    m "Меня это раздражало."

    m "Я просто ударила её. И она тоже упала. Также на бортик ванны."

    show lizi scared
    with dissolve

    e "Но ты плакала…"

    e "Я помню…"

    m "Ты помнишь только тот момент, когда приехала полиция."

    m "Конечно мне нужно было показать страдающую женщину. Иначе бы меня начали подозревать."

    m "Когда ты пришла, полиция уже подъехала и я играла роль. Идеально."

    show margaret disturbing
    with dissolve

    m "Амбиции. Они разрушают всё."

    m "Эти дети не знают, чего хотят."

    m "«Я уеду»… «Я стану кем-то»…"

    m "Да кому вы там нужны?"

    m "Я пыталась их остановить. Они не слушали. Пришлось заставить."

    show lizi angry
    with dissolve

    e "Поэтому ты убила Томаса…"

    m "Он бесил меня больше всех. Кричал про свой грант. Я была зла. И перестала играть в аккуратность."

    e "Ты не на обследование ходила…"

    e "Ты ходила убить его…"

    e "Ты попросила меня вернуться… чтобы закончить начатое?.."

    show margaret normal
    with dissolve

    m "Мне не нравился твой отъезд."

    m "Но я знала, что легко верну тебя."

    m "Видишь? Ты здесь."

    show lizi angry
    with dissolve

    stop music
    play music "audio/last.mp3"

    e "Я сдам тебя полиции. Это закончится."

#label test:

    "До двери остаётся несколько шагов."



    play sound "audio/heart.mp3"





    "Надо что-то делать!"

    #show screen timer_screen
    
    # Показываем таймер


    $ time = 5
    $ timer_range = 5
    $ timer_jump = 'next_scene'

    show screen countdown
    
    menu:
        "К двери":
            # Скрываем таймер, если выбор сделан
            hide screen countdown
            jump choice_made

        "К Маргарет":
            # Скрываем таймер, если выбор сделан
            hide screen countdown
            jump choice_made
            

label choice_made:
    "Рывок."
    jump next_scene

label time_is_up:
    # Обязательно скрываем, если переход произошел по времени
    hide screen countdown
    "Слишком долго!"
    jump next_scene



label next_scene:

    scene black with hpunch

    play sound "audio/punch.mp3"

    scene lizi_home at bg_full

    show lizi scared at left
    show margaret madness at right

    "Маргарет толкает Лизи."

    play sound "audio/fall.mp3"

    "Нож падает."

    m "Похоже, придётся закончить начатое."

    m "Я хотела, чтобы мы остались вместе."

    m "Но ты всё испортила."

    "Маргарет хватает нож."

    "Лизи пытается отползти."

    scene black with hpunch

    play sound "audio/punch.mp3"

    "Удар."

    scene lizi_home at bg_full

    show lizi scared at left
    show margaret madness at right

    e "ААА!"

    "Нож вонзается в ногу."

    "Дверь распахивается."

    show richard cold at center
    with dissolve

    r "Отойди от неё!"

    "Ричард сбивает Маргарет."

    play sound "audio/fall.mp3"

    "Выбивает нож."

    "Заламывает ей руки."

    m "Ты меня переломаешь! Я старая женщина! Отпусти придурок! Я подам на тебя в суд!"

    r "Идиотка, ты только что призналась во всех своих убийствах и всадила нож в ногу собственной племяннице. Суд - последнее, куда тебе стоит обращаться."

    m "Ты ничего не докажешь!"

    r "А мне и не надо."

    r "Лизи позвонила мне перед тем как вы её застукали."

    r "И по великой случайности, забыла положить трубку."

    r "Всё, что ты тут наговорила, уже записано и передано в полицию."

    r "Она кстати с минуты на минуту будет. "

    scene black with fade

    play sound "audio/scoraya.mp3"

    "Скорая и полиция приезжают через несколько минут."

    "Маргарет забирают."

    "Лизи увозят в больницу."

    stop music

    jump hospital_final

label hospital_final:

    play music "audio/theend.mp3"

    scene hospital at bg_full
    with fade

    show lizi sad at left
    show richard smirk at right
    with dissolve

    r "Как ты?"

    e "Нога гудит. Но жить буду."

    if love_points >= 4:
        jump good_love_end
    else:
        jump bad_love_end

label bad_love_end:

    r "Ну супер. Рад, что с тобой всё хорошо."

    show richard tense
    with dissolve

    r "Я пойду. У меня много дел."

    e "Ричард…"

    r "…"

    e "Прости меня…"

    r "Забей."

    e "Нет, правда."

    e "Нет, правда. Я тебя подозревала, а ты всего лишь пытался помочь."

    e "Ты был добр ко мне, а я вела себя как идиотка."
    e "Если бы не ты, я не представляю что бы она со мной сделала."

    r "Я же сказал — забей. Ты была на нервах."

    r "Тем более я ещё со школы кажусь тебе странным. Просто сложила два плюс два."

    r "Но теперь всё закончилось и тебе больше не нужно быть вежливой со мной. Вернешься в город и будешь жить привычную жизнь."

    r "Прощай, Элизабет."

    e "Спасибо…"

    e "Прощай."

    scene black with fade

    return

label good_love_end:

    show richard cute
    with dissolve

    r "Я рад."

    r "Ты сильная. Столько всего пережила. И держишься."

    e "Ричард… Прости меня…"

    r "Да забей."

    e "Нет. Я вела себя как идиотка. Подозревала тебя… Этот пакет с пончиком…"

    show richard tense
    with dissolve

    r "Я знал, что ты его заметишь. Но не успел спрятать."

    r "Я видел Томаса последним. Он собирался уезжать."

    r "Я не сказал тебе… Потому что боялся."

    e "Это и стало главным доказательством…"

    e "Так ты не обижаешься?"

    r "Нет, конечно."

    "Ричард берёт её за руку и придвигается ближе."

    show richard cute
    with dissolve

    r "Для меня главное — что с тобой всё в порядке."

    scene black with fade

    return

label not_call_richard:

    show lizi angry at center

    e "Нет времени."

    e "Надо бежать в полицию."

    jump margaret_reveal_bad

label margaret_reveal_bad:

    show lizi angry at left
    show margaret normal at right
    with dissolve

    stop music

    play music "audio/madness.mp3"

    m "Милая… Элизабет."

    m "Ты почему ещё не спишь?"

    m "Тебе пора отдыхать. У тебя был тяжёлый день."

    "Маргарет стоит наверху лестницы."

    "Её взгляд опускается на нож."

    show lizi scared
    with dissolve

    e "Тётушка…"

    show lizi normal
    with dissolve

    e "Я… просто заметила, что лестница скрипит…"

    e "И тут нож… наверное от старых владельцев…"

    show margaret disturbing
    with dissolve

    m "Не строй из себя дуру."

    m "Ты всё поняла, ведь так?"

    show lizi scared
    with dissolve

    e "Почему ты это сделала?.."

    e "Почему ты убила Томаса?"

    e "А остальные?.."

    e "Это тоже была ты?"

    show lizi angry
    with dissolve

    e "А мои родители?.."

    show margaret normal
    with dissolve

    m "Твои родители…"

    m "С них всё и началось."

    m "Я не хотела причинять им боль."

    m "Мы жили душа в душу."

    m "Ты, они… и я."

    m "Но твоя мать решила, что здесь нет перспектив."

    "Маргарет медленно спускается вниз."

    m "Однажды они уехали по делам."

    m "А потом вернулись и сказали, что переезжают в большой город."

    m "Представляешь?"

    m "Я жила с твоей матерью всю жизнь. А какой-то городской тип решил всё разрушить."

    m "Если бы не твой отец, то мы бы жили как раньше: я, ты и твоя мама"

    e "Если бы не мой отец — меня бы не было."

    show margaret madness
    with dissolve

    m "МОЛЧАТЬ!"

    show lizi scared
    with dissolve

    m "Твоему отцу никогда не нравился этот город!"

    m "Он хотел забрать вас у меня!"

    m "Мы стояли в ванной…"

    m "Я его толкнула. Он поскользнулся… Ударился о бортик ванны."

    m "Кровищи было…"

    m "А потом прибежала твоя мать. Начала кричать. Носиться тут как ошпаренная. "

    m "Меня это раздражало."

    m "Я просто ударила её. И она тоже упала. Также на бортик ванны."

    e "Но ты плакала…"

    e "Я помню…"

    m "Ты помнишь только тот момент, когда приехала полиция."

    m "Конечно мне нужно было показать страдающую женщину. Иначе бы меня начали подозревать."

    m "Когда ты пришла, полиция уже подъехала и я играла роль. Идеально."

    show margaret disturbing
    with dissolve

    m "Амбиции. Они разрушают всё."

    m "Эти дети не знают, чего хотят."

    m "«Я уеду»… «Я стану кем-то»…"

    m "Да кому вы там нужны?"

    m "Я пыталась их остановить. Они не слушали. Пришлось заставить."

    show lizi angry
    with dissolve

    e "Поэтому ты убила Томаса…"

    m "Он бесил меня больше всех. Кричал про свой грант. Я была зла. И перестала играть в аккуратность."

    e "Ты не на обследование ходила…"

    e "Ты ходила убить его…"

    e "Ты попросила меня вернуться… чтобы закончить начатое?.."

    show margaret normal
    with dissolve

    m "Мне не нравился твой отъезд."

    m "Но я знала, что легко верну тебя."

    m "Видишь? Ты здесь."

    show lizi angry
    with dissolve

    e "Я сдам тебя полиции. Это закончится."

    stop music
    play music "audio/last.mp3"

    "До двери остаётся несколько шагов."

    scene black with hpunch

    play sound "audio/punch.mp3"

    "Рывок."

    scene lizi_home at bg_full

    show lizi scared at left
    show margaret madness at right

    "Маргарет толкает Лизи."

    play sound "audio/fall.mp3"

    "Нож падает."

    m "Похоже, придётся закончить начатое."

    m "Я хотела, чтобы мы остались вместе."

    m "Но ты всё испортила."

    "Маргарет хватает нож."

    "Лизи пытается отползти."

    scene black with hpunch

    "Удар."

    scene lizi_home at bg_full
    show lizi scared at left
    show margaret madness at right

    e "ААА!"

    if love_points >= 4:
        jump bad_end_richard_die
    else:
        jump bad_end_lizi_die

label bad_end_richard_die:

    "Дверь резко открывается."

    show richard cute at center
    with dissolve

    r "Элизабет, мне нужно тебе кое-что сказать—"

    show richard cold
    with dissolve

    "Он замирает."

    "Слишком поздно."

    scene black with hpunch

    "Маргарет бросается на Лизи."

    scene lizi_home at bg_full

    show lizi scared at left
    show margaret madness at right
    show richard cold at center

    "Ричард делает шаг вперёд."

    play sound "audio/punch.mp3"

    "Удар."

    e "Ричард, НЕТ!"

    "Лизи с силой отталкивает Маргарет."

    scene black with hpunch

    play sound "audio/fall.mp3"

    "Глухой удар."

    scene lizi_home at bg_full

    "Маргарет падает, ударяясь головой."

    show lizi angry at left
    show richard cold at right

    e "Так тебе и надо..."

    e "Сука..."

    "Тишина."

    r "Лизи…"

    show lizi scared
    with dissolve

    "Лизи оборачивается."

    "Ричард лежит на полу."

    "Нож вонзён прямо в сердце."

    e "Ричард… нет…"

    e "Ричард!"

    e "Ты меня слышишь?!"

    e "Не закрывай глаза!"

    e "Я сейчас вызову скорую!"

    r "Лизи…"

    e "Не отключайся!"

    r "Я люблю тебя…"

    e "НЕТ!!!"

    scene black with fade

    return

label bad_end_lizi_die:

    show lizi scared at left
    show margaret madness at right

    e "Тётушка, не надо! Прошу! Я пошутила! Никакой полиции!"

    e "Я останусь с тобой! Мы будем жить вместе! Никто никуда не уедет!"

    m "Хватит прикидываться! Думаешь я дура?!"

    scene black with hpunch

    play sound "audio/punch.mp3"

    "Удар."

    scene lizi_home at bg_full
    show lizi scared at left
    show margaret madness at right

    e "ААА!"

    "Нож врезается в руку."

    m "Это тебе за родителей!"

    scene black with hpunch

    play sound "audio/punch.mp3"

    "Ещё удар."

    scene lizi_home at bg_full
    show lizi scared at left
    show margaret madness at right

    "Лезвие задевает ногу."

    e "Прошу! Мне больно!"

    m "Это за то что уехала в университет!"

    scene black with hpunch

    play sound "audio/punch.mp3"

    "Последний удар."

    scene lizi_home at bg_full
    show lizi scared at left
    show margaret madness at right

    "Нож входит в грудь."

    pause 0.5

    show lizi sad

    m "А это за то, что суёшь свой нос куда не следует…"

    e "Тётушка… Не надо…"

    scene black with fade

    return
