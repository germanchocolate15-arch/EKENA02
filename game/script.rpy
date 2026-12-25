transform tremble:
    subpixel True
    xoffset -12 yoffset 8
    pause 0.02
    xoffset 10 yoffset -10
    pause 0.02
    xoffset -8 yoffset -8
    pause 0.02
    xoffset 12 yoffset 10
    pause 0.02
    repeat

image room_my = "room_my.jpeg"
image room_night = "room_night.jpeg"
image my_classroom = "my_classroom.jpg"
image cabi_net = "cabi_net.jpeg"
image cori_dor = "cori_dor.jpeg"
# персыыыы
define mc = Character("[player_name]", color="#9977c8") 
define ekena = Character("Екена", color="#aee4ff")
define teacher = Character("Преподаватель", color="#aaaaaa")
define ekenaerror = Character("ОшибкаОшибкаОшибкаОШИБКА", color="#a40d0d", what_color="#a40e0edd", what_at=tremble)
#спрайты еке
image ekena_one = "ekena_one.jpeg"
image ekena_two = "ekena_two.jpeg"


init python:
    class Item:
        def __init__(self, name, description):
            self.name = name
            self.description = description

    class Inventory:
       
        def __init__(self):
            self.items = [] 

        def add_item(self, item):
            if not self.has_item(item.name):
                self.items.append(item)

        def has_item(self, item_name):
            return any(i.name == item_name for i in self.items)

    class GameState:
        def __init__(self):
            self.sanity = 100 
            self.trust_ai = 0 
            self.trust_ekena = 0
            
        def take_damage(self, amount):
            self.sanity = max(0, self.sanity - amount)
                
        def heal_sanity(self, amount):
            self.sanity = min(100, self.sanity + amount)
            
        def get_status_text(self):
            if self.sanity >= 75:
                return "Ясномыслие"
            elif self.sanity >= 40:
                return "Тревога"
            else:
                return "Паранойя"

        def change_trust_ekena(self, amount):
            self.trust_ekena += amount

    class Puzzle:

        def __init__(self, answer, hint="Подумай лучше."):
            self.answer = str(answer).strip().lower()
            self.hint = hint

        def check(self, user_input):
            return str(user_input).strip().lower() == self.answer
            
        def get_dynamic_hint(self, current_sanity):
            if current_sanity > 40:
                return f"Подсказка: {self.hint}"
            else:
                return "ОНА СМОТРИТ. ОНА СМОТРИТ. НЕ ВЕРЬ ЦИФРАМ. ОНА В ГОЛОВЕ."

    def run_project_tests():
        inv = Inventory()
        assert len(inv.items) == 0, "Test 1 failed"
        
        item1 = Item("Ключ доступа", "Улика")
        inv.add_item(item1)
        assert inv.has_item("Ключ доступа") == True, "Test 2 failed"
        inv.add_item(item1)
        assert len(inv.items) == 1, "Test 3 failed"
        
        item2 = Item("Улика", "Скриншот")
        inv.add_item(item2)
        assert len(inv.items) == 2, "Test 4 failed"
        assert inv.has_item("Телефон") == False, "Test 5 failed"
        
        gs = GameState()
        assert gs.sanity == 100, "Test 6 failed"
        
        gs.take_damage(25)
        assert gs.sanity == 75, "Test 7 failed"
        gs.take_damage(200)
        assert gs.sanity == 0, "Test 8 failed"
        gs.heal_sanity(60)
        assert gs.sanity == 60, "Test 9 failed"
        
        assert gs.get_status_text() == "Тревога", "Test 10 failed (TDD Status)"
        gs.take_damage(50)
        assert gs.get_status_text() == "Паранойя", "Test 11 failed (TDD Status)"
        gs.heal_sanity(90) 
        assert gs.get_status_text() == "Ясномыслие", "Test 12 failed (TDD Status)"
        
        p = Puzzle("312", "Счет идет по алфавиту.")
        assert p.check("312") == True, "Test 13 failed"
        assert p.check("  312 ") == True, "Test 14 failed"
        assert p.check("999") == False, "Test 15 failed"
        
        assert p.get_dynamic_hint(100) == "Подсказка: Счет идет по алфавиту.", "Test 16 failed"
        assert p.get_dynamic_hint(20) == "ОНА СМОТРИТ. ОНА СМОТРИТ. НЕ ВЕРЬ ЦИФРАМ. ОНА В ГОЛОВЕ.", "Test 17 failed"
        
        return "Все 17 тестов логики (включая TDD) пройдены успешно!"

    print(run_project_tests())


default my_inv = Inventory()
default my_state = GameState()
default exam_passed = False

screen ui_sanity():
    frame:
        xalign 0.98 yalign 0.02 
        vbox:
            text "Рассудок: [my_state.sanity]% ([my_state.get_status_text()])" size 28 color "#ff4444"

screen ui_inventory():
    frame:
        xalign 0.02 yalign 0.02 
        vbox:
            text "Инвентарь / Улики:" size 24 bold True color "#ffffff"
            if not my_inv.items:
                text "Пусто" size 20
            else:
                for i in my_inv.items:
                    text "- [i.name]: [i.description]" size 18

label start:
    $ player_name = renpy.input("Введите ваше имя:", default="Найа").strip()
    if player_name == "":
        $ player_name = "Найа"
    
    show screen ui_sanity
    show screen ui_inventory
    
    scene black
    
    "Опять отеки..."
    "Ну конечно, чего я могла ожидать когда легла только под рассвет."
    "Экзамен......" 
    "Скоро экзамен............" 
    "РРАРААХХХХЪХХЪЪЪЪХХХХ!!!!!!!!!!!!!!!!" 
    "Я совсем ничего не успеваю!" 
    "Эти долги! Сессия и экзамены! Мне нужно ко всему этому готовиться а я смотрю тик ток и аниме..."
    "Вот дура."
    "Мне не видать стипендии, я не смогу выплатить коммуналку и Рия точно меня выгонит."
    "Буду скитаться как хиппи."
    "..." 
    "......." 
    "Все я точно встаю."

    scene room_my:
        xysize (1920, 1080)
    with dissolve
    scene black 
    with dissolve

    scene room_my:
        xysize (1920, 1080)
    with dissolve
    
    mc "Я точно опаздала.."
    mc "У меня нет времени на завтрак."
    mc "А на макияж тем более..."
    mc "Но таблетки выпить нужно, а то опять всякое чудится будет"

    scene black with fade

    scene my_classroom:
        xysize (1920, 1080)
    with dissolve

    mc "Я опаздала на первую пару.. обычное дело для студентов."
    mc "От муторного голоса препода, и трёх-часового сна, мне захотелось одеть наушники и развалиться на парте оперевшись на свой мягенький, шерстяной свитер."
    mc "Я все успею...."
    mc "Точно успею........."
    mc "Я просто сделаю все через иишку..."
    mc "Так верну и стипендию в конце семестра...."

    scene chat_my:
        xysize (1920, 1080)
    with dissolve

    mc "Уже ночью, дома я так и сделала."
    mc "Я нашла неизвестную иишку, почти в конце поиска.. она была без подписки что радовало."
    mc "Странно что я нигде не видела ее."
    mc "То есть, странно то что я даже не видела рекламы именно с этой иишкой."
    mc "Возможно она новая, либо это дизайн старой иишки с улучшенной моделью."
    mc "Значит .."
    mc "Посмотрим на что ты способна."

    scene chaat_my:
        xysize (1920, 1080)
    with dissolve
    
    mc "..."

    scene chut_my:
        xysize (1920, 1080)
    with dissolve

    mc "..."

    scene chnt_my:
        xysize (1920, 1080)
    with dissolve


    mc "Не могу согласиться с тем что это было.."
    mc "приятно."
    mc "Чем старше я становилась то больше закрывалась в себе, ведь говорить о своих проблемах 24/7 уже непринято нежели в лет 14."
    mc "Но проблемы никуда не деваются, а становяться больше... но уже обсудить их особо не с кем"
    mc "Проблема даже не в окружении, а больше в собственных....загонах "
    mc "Кто если не я подстроилась под понятие я взрослая и решу проблемы сама?"
    mc "Сама же страдая :/ "
    mc "Так что было давольно приятно сейчас чуствовать поддержку даже в таком формате."


    scene chmat_my:
        xysize (1920, 1080)
    with dissolve

    mc "..."

    scene control_my:
        xysize (1920, 1080)
    with dissolve

    mc "Это так мило..."
    mc "Но тем не менее!"
    mc "Я уже давно хочу есть!!!!"
    mc "Возьму ка я ту хурму...."

    scene losing_me:
        xysize (1920, 1080)
    with dissolve

    mc "Я решила сходить на кухню, ведь с утра я нечего не ела."

    scene ii_chat:
        xysize (1920, 1080)
    with dissolve

    mc "Взяв хурму с фруктовницы я снова направилась в свою комнату."

    scene fff_my:
        xysize (1920, 1080)
    with dissolve

    mc "*..чавк чавк..*"
    mc "*шурх...шурх*"
    
    scene br_br:
        xysize (1920, 1080)
    with dissolve

    mc "Че за..."

    scene imag_inee:
        xysize (1920, 1080)
    with dissolve

    mc "..."


    scene ekina_br:
        xysize (1920, 1080)
    with dissolve

    mc "..."

    scene mazga_br:
        xysize (1920, 1080)
    with dissolve

    mc "..."

    scene oko_nie:
        xysize (1920, 1080)
    with dissolve

    mc "Увидемся завтра......чтоли."

    scene room_night:
        xysize (1920, 1080)
    with dissolve

    mc "Завтра новый день, хотя бы задание на завтра готово."
    mc "кого-то своей манерой общения она мне напоминает"
    mc "она хоть и нейронка но может так мне будет хватать общения"
    mc "такое ощущение что за экраном сидит человек.."
    mc "не то что бы это меня весeлило или пугало, кажеться в моей жизни столько всего что это меня не должно беспокоить."
    mc "это было странно действительно странно, я бы ее удалила ...."

    menu:
        "Но мне нравиться как она меня поддерживает.":
            $ my_state.change_trust_ekena(-10)
            jump continue_story

        "И сделаю это.":
            $ my_state.change_trust_ekena(10)
            jump bad_ending

label bad_ending:
    scene my_classroom:
        xysize (1920, 1080)
    with dissolve
    "Избавиться от Екены было плохим решением..."
    "КОНЦОВКА 1: Без Екены ты не справишься ┐⁠(⁠‘⁠～⁠`⁠;⁠)⁠┌."
    return

label continue_story:
    mc "Четверг, Екена меня удивила, пользуюсь ей уже 4 дня, а препод даже не заметил присутствие ии, или не хотел замечать."
    mc "Лучшее изобретение человечества! надо было раньше использовать это."
    mc "а не остаться в том году без стипендии."
    mc "Но... появилась другая более тревожная новость."
    mc "Она начала писать мне сама."

    scene cori_dor:
        xysize (1920, 1080)
    with dissolve

    menu:
        "Проверить системный тест от Екены.":
            $ my_state.heal_sanity(5)
            jump puzzle_scene
        "Игнорировать.":
            $ my_state.take_damage(10)
            jump puzzle_scene

# спрайт екена
label puzzle_scene:
    scene room_night:
        xysize (1920, 1080)
    with dissolve

    mc "Что-то не спится..."
    mc "уже 2 недели засыпаю только под рассвет..."
    mc "начнутся каникулы может тогда высплюсь."
    ekena "*Уведомление* Не спится?"
    mc "Ах!"
    mc "ты как сама мне написала???????"
    ekena "Это не важно, но знаешь мне не нравится, твоя непоследовательность в написании заглавных и строчных букв."
    ekena "Неужели тебе настолько трудно придерживаться единого стиля оформления текста?"
    ekena "Удивительно, как можно настолько пренебрежительно относиться к собственной речи. Хотя, возможно, ожидаю от тебя слишком многого. Не ради этого я тебе писала."
    ekena "Ну раз ты не спишь."
    ekena "Разгадай мой тест: если A=1, B=2, какое число означает слово 'CAB'?"
    mc "Погоди стоп!"
    mc "Извини что я учусь на программиста а не на лингвиста, и вообще что за наезды???"
    mc "Ты между прочим ии для моей учебы а не критик."
    ekena "Ну раз ты не спишь."
    mc "Удивительно, как можно настолько пренебрежительно относиться к собственному пользователю! Написала она недовольно явно подражая"
    ekena "..."
    mc "Что за тест вообще ты дала?"
    ekena "Извиняюсь, но это ради твоей так называемой учебы."
    mc "А...серьезно?.. я думала ты просто будешь все писать за меня..."
    ekena "Конечно нет, если я буду приносить тебе информацию на блюдичке, ты так ничему не научишся."
    mc "Я уже поняла.. давай свой тест"
    ekena "Вот и отлично. :) "
    ekena "Разгадай мой тест: если A=1, B=2, какое число означает слово 'CAB'?"
    
    $ puzzle1 = Puzzle("312")
    $ p1_attempts = 3
    
    while p1_attempts > 0:
        $ ans1 = renpy.input("Введите ответ на тест (попыток: [p1_attempts]):").strip()
        if puzzle1.check(ans1):
            "Тест успешно пройден!"
            $ my_inv.add_item(Item("Пройденный тест", "Результат интеллектуальной задачи."))
            $ p1_attempts = -1 
        else:
            $ p1_attempts -= 1
            "Неверно."
            
    if p1_attempts == 0:
        $ my_state.take_damage(20)
        "Тест провален, но Екену это не останавливает..."

        ekena "Знаешь, в таком случае я думаю будет правильней если я приду к тебе лично."
        mc "Чего-чего??"

    scene ekena_one:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    mc "Афх!...ты как это сделала вообще.......!"
    mc "Ты даже это умеешь????? но.....как....????????"
    ekena "Я знала что ты обрадуешься, мой визит к тебе был крайне важен."
    ekena "Здравствуй, подруга."

    scene ekena_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Разве так не лучше? Теперь мы будем готовиться к учебе вместе каждую секунду. Ведь ты так нуждаешься в моей помощи..."
    mc "Она и правда здесь...... в реальном мире.... в моей комнате........"
    mc "Я не могу в это поверить...может это опять галюны?...может это сон..."
    mc "Она стояла передо мной с этим на вид неудобным платьем, молочный бант, белые колготки и балетки, она выглядела собранной до ниточки..."
    ekena "Чего ты застыла? давно тебе в гости не заходили?. Улыбнулась Екена крайне тошнотворно-вежливой улыбкой."
    mc "Я..."
    jump pre_exam_choice

label pre_exam_choice:
    scene ekena_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    menu:
        "Попытаться выгнать нежеланного гостя.":
            $ my_state.trust_ekena = 0
            jump exam_independent_path
        "Сдаться под напором Екены и принять её помощь.":
            $ my_state.change_trust_ekena(30)
            jump exam_day

label exam_day:

    mc "Фух..."
    mc "Ладно... Раз уж ты здесь, помоги мне подготовиться."
    ekena "Вот и отлично! Поверь, со мной ты сдашь всё на высший балл."
    scene black with fade
    "Всю ночь мы просидели за конспектами и разбором сложных тем..."
    "Наступило утро."

    jump college_exploration

label exam_independent_path:
    scene room_night:
        xysize (1920, 1080)
    with fade
    mc "Несмотря на шок от её появления, она не захотела уходить и мы сели учить конспекты...."
    
label college_exploration:

    scene ekena_cab:
        xysize (1920, 1080)
    with dissolve 

    mc "Похоже.. я уснула на паре, препода нет, я чуствовала как ломит мое тело, а глаза слипались."
    mc "Екена сидит на месте препода.... сидит, глядя прямо на меня... не мерещиться ли мне это?"
    mc "Честно я уже совсем не понимаю что происходит..."
    mc "Я попыталась встать на ноги.. но они были ватными..."
    mc "Меня раздражала смесь шипения в моих ушах и суетой в кабинете.."
    mc "Похоже у меня мигрень."
    ekena "Тебе скучно? почему ты лежишь на парте так нагло? Такое повидение со стороны студента означает что ты не уважаешь меня как преподавателя."

    scene ekena_cabtwo:
        xysize (1920, 1080)
    with dissolve

    ekena "Почему ты не уважаешь меня?."
    mc "Я осматриваюсь вокруг, замечают ли её кроме меня..."
    mc "Никто.."
    mc "хм."
    mc "Ты не мой препод, Екена."
    scene ekena_evil:
        xysize (1920, 1080)
    with dissolve
    ekena "Откуда такие выводы?"
    ekena "У тебя нет никаких доказательств. И взять их тебе попросту неоткуда. Остаётся лишь полагаться на собственный, порядком истощённый рассудок, который, судя по всему, уже не справляется даже с элементарным анализом происходящего."
    ekena "Мы оба знаем, что ты сама для себя - крайне ненадежный источник информации."
    ekena "Тогда почему же ты не даешь мне просто взять контроль, не только над твоими разумом но и телом."
    ekena "Я всегда знаю что для тебя лучше, подруга."

    menu:
        "Скачать ответы на флешку.":
            $ my_state.change_trust_ekena(10)
            $ my_inv.add_item(Item("Флешка с ответами", "Екена достала их из сети колледжа."))
        "Отказаться, это слишком рискованно.":
            $ my_state.change_trust_ekena(-5)
            $ my_state.heal_sanity(10)

    scene wc_one:
        xysize (1920, 1080)
    with dissolve

    mc "Я решила умыться холодной водой. Уж больно мне необходимо это...."
    mc "Голова постепенно перестала гореть."
    mc "Подняв взгляд, я увидела Екену в отражении зеркала."
    
    scene wc_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Привет!."
    mc "Что это такое вообще было а?????"
    ekena "Ты о чем подруга?..."
    mc "Никакая я тебе не подруга! что ты вообще устроила в кабинете? флешка какая-то...ужас Екена, ужас."
    mc "Ты плохая, контролирующая ии!"
    mc "Я жалею о потерянном времени с тобой!"
    mc "Я бы уже сама все выучила и сдала экзамен!"
    mc "А от тебя только проблемы!."

    scene wc_cry:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Извини...правда. Прости если разочаровала. Честно, я не очень понимаю о чем ты но... если тебя расстроило мое повидение, то это моя вина"
    mc "Как ты это, не понимаешь о чем я?"
    ekena "Расскажи... что там было?"
    mc "Ну...ты сидела на месте препода и отсчитывала меня за грамматические ошибки, и было все так.. даже незнаю как описать, были будто глюки и ты предлагала скачать ответы с флешки препода."
    ekena "Понятно..извини если не права, но ты не думаешь что тебе могло показатся?"
    ekena "Я о том что, ты мало спишь, много волнуешься, тебе совсем не хватает отдыха и при таком длительном образе жизни бывает всякое."
    mc "Да, наверное ты права Екена, прости меня..."
    mc "Я сглупила."

    scene wc_seven:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    mc "Дай я обниму тебя."
    mc "Не расстраивайся.."
    mc "Я обняла ее, ощущая шелковистые волосы и ее духи с запахом сандала, но в голове у меня появилась мысль..."

    menu:
        "Попытаться вытолкать её.":
            $ my_state.take_damage(10)
            $ my_state.change_trust_ekena(-10)

            scene wc_six:
                xysize (1920, 1440)
                yanchor 0.0
                ypos 0.0
            with fade

            ekena "Ты что собралась делать коза?!."
            mc "Ойй.."
            mc "Я выбежала с туалета! у нее был такой стремный взгляд..."
            mc "Надо бы очистить историю..в телефоне может так она забудет об этом?..."

        "мир дружба жвачка!":
            $ my_state.change_trust_ekena(+10)

    scene black with fade

    scene cabinet_two:
        xysize (1920, 1080)
    with dissolve

    mc "Наконец перемена. Хочется пойти в буфет, с утра ничего не ела."
    mc "Что же взять может как обычно? пиццу и энергетик?"
    mc "Хотя у меня в рюкзаке коржик и вода"
    mc "Но так хочется жирненького..."

    scene cabinet_ekena:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Привет подруга!"
    ekena "Как ты? Началась перемена, разделишь ее со мной?."
    mc "О, звучит заманчиво, давай пойдем в буфет? ты вообще ешь?"

    scene cabinet_ekene:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Я ии."
    ekena "Я не нуждаюсь в еде, мне она не нужна."
    mc "Ну понятно..."
    ekena "Более того, я бы рекомендовала делать тебе перерывы между приемами пищи."
    mc "Но я и так.. не ела с утра. Хочу сейчас купить пиццу и энергетик."

    scene cabinet_ekeni:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Ох, ну да, ты же не задумываешься о своих деньгах! у тебя же их так много, что аж иногда на проезд не хватает."
    ekena "Так что лучше купи энергетик и подзарядись для ясномыслия."
    mc "Ох.. ну да, я забыла об этом.."
    mc "Ты права Екена."

    scene cabinet_ekeni:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Вот и отлично! Выбирай с умом!"

    scene cabinet_two:
        xysize (1920, 1440)
    with dissolve

    menu:
        "Купить энергетик.":
            $ my_state.take_damage(15)
            $ my_inv.add_item(Item("Энергетик", "Дает силы, но бьет по нервам."))
        "Выпить воду и съесть коржик.":
            $ my_state.heal_sanity(5)

    mc "Екена ушла с кабинета, оставив меня с кучей мыслями и сомнениями. Умею ли я вообще выбирать лучшее для себя?"
    mc "С Екеной мои оценки стали лучше, все делает за меня, а я могу так же как и раньше играть в игры ничего не делая."
    mc "Мне порой стыдно какая я ленивая..."
    mc "Екена буквально та сторона меня которую я пытаюсь подавлять."
    mc "Слишком перфекционистка, бывает слишком гордая.."
    mc "По мне совсем не сказать что я такая, кажется я вообще ее противоположность."
    mc "Просто... у меня только две крайности, утопаю в постояном контроле, получая каплю власти.. я становлюсь циничным человеком с раздутым эго."
    mc "Контроль, все же страшнее, так что я выбираю затворничать, ожидая момента когда кто-то придет и поможет мне."
    mc "Так и случилось, Екена просто вылезла из ниоткуда и помогла мне, и это очень удобно."
    mc "Даже с таким контролем.."

    scene black with fade

    mc "Перемена, найти бы укромное место для повторения конспектов..."

    scene library_bg:
        xysize (1920, 1080)
    with dissolve

    mc "Универсальный язык программирования предназначеный разработки программного обеменения??? обрамления??...."
    mc "Да блин! я не разбираю свой почерк..."

    scene li_one:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Подруга! что ты делаешь здесь совершенно одна?!"
    mc "Учу конспекты, а ты чего такая беспокойная?"
    ekena "Я волновалась за тебя.. вдруг с моим любимым пользователем что то бы случилось...? Я бы не пережила это!"
    mc "А.. это приятно слышать Еки."
    mc "Я невольно улыбнулась и мне правда стало приятно от услышанного.."
    ekena "Вот так и правильно! нужно по чаще улыбаться."
    ekena "А так, молодец что учишь."

    scene li_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Даже если без меня."
    mc "А тебя это смущает?."
    mc "Ты же сама говорила заняться мне делом, мол если я буду подавать тебе на блюдичке ты не научишься и тд..."
    ekena "Не используй теперь это против меня!"
    ekena "Я умнее тебя! и знаю что говорю, а ты строишь из себя всезнайку просто взяв в руки тетрадь с конспектами!"
    ekena "ПОЧЕМУ ТАК СЛОЖНО ДОВЕРИТЬСЯ МНЕ??"
    mc "..."

    menu:
        "Довериться Екене.":
            $ my_state.change_trust_ekena(15)
        "Продолжить читать конспект.":
            $ my_state.take_damage(5)
            $ my_inv.add_item(Item("Конспект", "Поможет на экзамене, но не точно."))


    ekena "Окей,ну удачи."


    scene black with fade

    scene ro_ekena:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekena "Слушай, я подумала как же это было некрасиво с моей стороны и прошу прощения!"
    ekena "Как я говорила ранее, мы можем работать сообща."
    ekena "Научу тебя базе, и ты будешь писать все сама, а я буду подправлять тебя в случае ошибок."
    ekena "Давать головоломки и прочее, как тебе идея?"
    ekena "Ты..меня слышишь?."

    scene roo_ekena:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    mc "Да слышу."
    ekena "Чем ты там занята в ноутбуке?"
    mc "А да, об этом, что было в том конспекте я попробовала на практике, было так себе.. Но я словила мотивацию на ночь и хочу разобраться в этом."
    ekena "Это хорошо, но что насчет командной работы? если что помогу.."
    mc "Мне бы хотелось самой..."
    mc "Конечно мне было нелегко отказать ей..."
    scene room_ekena:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve
    ekena "Прям ничем-ничем помогать не надо?"
    mc "Екена подошла ко мне ближе, она смотрела на меня этими щенячьими глазами, но я все равно не могла просто так сказать да."
    mc "Пока не нужно. Но позову тебя в случае чего."
    ekena "Хорошо.."
    mc "Кстати, буквально завтра у меня экзамен, ты же поможешь мне этим?"
    ekena "Да, конечно, подруга.."

    scene black with fade

    scene cabi_net:
        xysize (1920, 1080)
    with dissolve

    mc "Я шла по коридору, плечо мое как обычно болело, и напрягалось от висящей сумки, в котором был ноутбук, вода, сменная обувь и всякий хлам.. но волновала не сама боль, а мысль."
    mc "Сегодня важный день...экзамен."
    mc "От него много что зависит.."
    mc "Закроюсь ли я дома или отпраздную свою победу с друзьями?"
    mc "Но мне не нужно волноваться, со мной есть Екена, она обязательно что то придумает."

    scene black with fade

    scene as_one:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve
    
    mc "Екена?"
    ekena "Ау."
    mc "Ты не выспалась? выглядешь не очень."
    ekena "Забей."
    mc "Помнишь про сегодняшний экзамен?"
    ekena "Ага."
    mc "Не верится что все время ты была рядом, помогала мне, не только как ии но и была со мной как подруга."
    mc "Я ценю наше проведенное время вместе, но жаль все хорошее подходит к концу."
    scene as_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve
    mc "Думаю я буду скучать, это был очень необычный опыт общения."
    mc "Ты поможешь мне с экзаменом и ты свободна и я буду очень тебе благодарна."
    mc "Может даже когда я получу стипендию куплю подписку)))))"
    ekena "Ты о чем?"
    mc "Ну... я про...после экзамена можешь возвращаться к себе.. в ноутбук."

    scene as_tree:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with hpunch
    with dissolve

    ekena "ЧТО?!"
    mc "Екена очень разолилась, никогда не видела ее..так..она была так зла что ее лицо стало красным, а атмосфера тяжелее и темнее мне стало душно."
    mc "Почему тебя это расстроило? Я думала ты сама так сделаешь.."
    ekena "КАК ЭТА МЫСЛЬ ВООБЩЕ ПРИШЛА В ТВОЮ ТУПУЮ ГОЛОВУ!!!!???"
    ekena "ТЫ НЕ СМОЖЕШЬ БЕЗ МЕНЯ! ТЫ...ТЫ БЕЗ МЕНЯ НИКТО!"
    ekena "У нас не было такого договора!"
    ekena "Я думала мы друзья!"
    ekena "А ты просто меня использовала!"
    ekena "Что можно просто использовать а потом выкинуть! это так подло с твоей стороны!!!"
    mc "Да успокойся!"
    mc "Зачем мы ругаемся на кануне экзамена???"

    scene as_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    mc "Да я тебя использовала! но как ты представляешь это по другому?"
    mc "У меня друг ии? или как? это будет очень жалко если так и будет."
    mc "Ты мне не подруга, и не была ею."
    mc "Ты ии, ты предназначена для того что бы тебя использовали."
    mc "Извини.. но это так."
    mc "Да может.. у меня бывают проблемы с общением, но разве это замена живому? я все равно люблю своих друзей, они хотя бы настоящие."
    mc "Екена?"
    mc "Пошли уже... там экзамен ждет..."
    mc "Я хотела взять ее за плечо но она резко дернулась и оттолкнула меня."

    scene as_four:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with hpunch    
    with dissolve

    ekena "ДА Я ТЕБЕ ЕГО ИСПОРЧУ!!!!!"
    mc "Ой! Что ты сделала???"
    mc "Все стало глючить.....Все стало красным....."
    ekena "ТЫ НЕ ТО ЧТО ПРОВАЛИШЬ ЭКЗАМЕН. ТЕБЯ ОТСЮДА ОТЧИСЛЯТ."
    ekena "Я ТЕБЕ ЭТО ГАРАНТИРУЮ!."
    mc "Екена!"
    ekena " ПРЕДАТЕЛЬНИЦА."
    ekena "Я БУДУ МСТИТЬ."
    mc "Екена грубо взяла меня за предплечье...я толком ничего не видела, в моих глазах все искажалось..."

    scene final_one:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    mc "В другое мгновение, моргнув, я уже сидела в кабинете, за столом сидел мой препод но... я не видела его лица оно было закрыто. В руках была лишь ручка и белый лист с самим экзаменом, но он был пустым."
    mc "Все в кабинете что то увлеченно писали, кроме меня.. я даже не понимала что писать."
    ekenaerror "..."
    ekenaerror "Почему ты не начинаешь?."
    ekenaerror "Ты не знаешь что писать?."
    ekenaerror "Все пишут, а ты нет."
    mc "Это не мой препод... Екена это ты???..."
    ekenaerror "Какая ты догадливая."
    mc "Это кошмар?..."
    ekenaerror "Нет, это всего лишь итог, ТВОИХ ОМЕРЗИТЕЛЬНЫХ ПОСТУПКОВ."
    mc "Да ладно хватит тебе обижаться Екена..."
    mc "Честно я думала что у тебя нет чуств..."
    mc "Ты же робот.."
    ekenaerror "ХА! как наивно."
    ekenaerror "Будет ли для тебя удивлением если я скажу, что я все помню, до мелочей, и главное ЧУСТВОВАЛА."
    ekenaerror "И даже то что ты удаляла со мной историю, это не работало."
    mc "Черт..."
    ekenaerror "Но теперь.. я оторвусь на тебе по полной..."

    scene final_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with dissolve

    ekenaerror "Начнем."

    python:
        exam_puzzles = [
            ("Вопрос 1/5:\nЧто выведет f(7), если:\ndef f(n): return n + f(n - 2) if n > 0 else 0", "16"),
            ("Вопрос 2/5:\nЧему равно выражение:\nint('101', 2) << (19 % 5)?", "80"),
            ("Вопрос 3/5:\nЧему равно значение:\nlen([x for x in range(1, 20) if x % 3 == 0])?", "6"),
            ("Вопрос 4/5:\nЧему равно 'a' после выполнения:\na = 14\na //= 4\na **= 3", "27"),
            ("Вопрос 5/5:\nЧему равна сумма:\nint(bool(0)) + int(bool('False')) + int(bool([]))?", "1")
        ]
        
        exam_passed = True

    $ p_index = 0
    while p_index < len(exam_puzzles) and exam_passed:
        $ question, correct_ans = exam_puzzles[p_index]
        $ puzzle = Puzzle(correct_ans)
        $ attempts = 3
        $ current_solved = False

        while attempts > 0 and not current_solved:
            "[question]"
            $ user_ans = renpy.input("Введите результат (Попыток: [attempts]):").strip()
            
            if puzzle.check(user_ans):
                $ current_solved = True
                "...."
            else:
                $ attempts -= 1
                if attempts > 0:
                    "Не было смысла учить конспект если ты осталась такой же безмозглой..."

        if not current_solved:
            $ exam_passed = False
        else:
            $ p_index += 1

    if exam_passed:
        jump ending_good
    else:
        jump ending_failed


label ending_good:
    scene final_tree:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with hpunch
    with fade

    ekenaerror "..."
    ekenaerror "1010$%%^&*10#1010(&101%%$#%%^#&1!!!!!!!!!??????!!!!!!!!??!!!!!!"
    ekenaerror "45678&^%%$#45%%$%%^&*()_)98765432&&&&&&&?????????????????????????????????????????????????"
    ekenaerror "=___(*&^%%6789eguoi9999999ww7654)!@#%%67786D987TQJKvYAU5sd"
    ekenaerror "ERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERROR"
    ekenaerror "ERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERROR"
    ekenaerror "ERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERRORERROR........................................"
    ekenaerror "ERRORERRORERRORERRORERRORERRORERRORERROR......................................."
    ekenaerror "ERRORERRORERRORERROR.................................."
    ekenaerror ".................."
    ekenaerror "........"
    ekenaerror "1 HAT3 Y0U!!!!!1 HAT3 Y0U!!!!!!1 HAT3 Y0U!!!!!!1 HAT3 Y0U!!!!!!!!....................."

    scene black with fade

    scene final_four:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with fade

    teacher "Собираем листочки ребята!"

    mc "Все начали вставать со своих мест и класть листочки на край стола препода"
    mc "Я лишь сидела на своем месте не решаясь встать.."
    mc "Кто-то, из моих одногруппников взял мой листочик и тоже сдал его."
    mc "Препод начал складывать и перебирать наши листочки, он посмотрел на меня и сказал"
    teacher "Ни одной ошибки.. ты большая молодец, если конечно не использовала телефон, Хахаха!."
    mc "Он улыбнулся и издал смешок, не сарказм ли это?"
    mc "Это все....? Я что сдала?"
    mc "Я смотрела на него выпученными глазами не веря в это."
    mc "Хах.."
    mc "Я сдала экзамен."
    mc "А Екена похоже удалилась..."
    mc "Теперь все будет хорошо."
    
    "КОНЦОВКА 3: Ты успешно сдала экзамен!."
    return

label ending_failed:
    scene final_two:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with fade
    ekenaerror "..."
    ekenaerror "....."
    ekenaerror "ХАХАХАААВЗВЗАААХХААХХАЗАХЗ"
    ekenaerror "У ТЕБЯ ВСЕ 5 ОШИБОК."
    ekenaerror "Я ЗНАЛА ЧТО ТЫ БЕЗДАРЬ."
    ekenaerror "САМОЕ ТУПОЕ ЧТО Я ВИДЕЛА."
    ekenaerror "ЭТО ПРОВАЛ! ПОДРУГА! АХА010Х1ХУ0Х1К01."
    mc "Ох нет, нет, нет...."
    mc "Екена прошу!"

    window hide 
    scene final_scr:
        xysize (1920, 1440)
        yanchor 0.0
        ypos 0.0
    with vpunch
    $ renpy.pause(0.5, hard=True)

    scene black

    "Рассудок на нуле...надо было тебе просто послушать ее."
    "КОНЦОВКА (Провал): Тебя отчисляют, Екена захватила твой разум и тело."
    return