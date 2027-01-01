"""The questions to visitors, written in all three languages into the main pages and into the forms of GitHub.

On a page they are one numbered list with the mail above it; the number is what an answer needs. The form has them all
written out and a place under each, so that everything is answered at once. An answered question gives its place to
another, in all three languages.

    python3 tools/questions.py           write the three READMEs and the three forms
    python3 tools/questions.py --check   exit 1 if one differs
"""

import os
import sys
import textwrap
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEGIN, END = "<!-- the questions: tools/questions.py -->", "<!-- the questions end -->"
NAME, MAIL = "NIC-Lampyris", "n.i.c.laboratories@gmail.com"
FORM = f"https://github.com/Project-NIC/{NAME}/issues/new?template="
PAGES = {  # the page: its form, the words above the questions, the form's name and what it is for, the title, the words in it
    "README.md": (
        "questions.md",
        "**Write to [{mail}]({mailto}),** or fill in [one form on GitHub]({form}), where all the questions are already "
        "written out. The number of a question and a few words are enough, and only for the ones you care about. One mail or one "
        "form for all of them. You do not have to read the design for it.",
        ("Answers to the questions", "All the questions of the main page in one form", "Answers"),
        "Write under any question that you care about and leave the others as they are.",
    ),
    "README.cs.md": (
        "questions.cs.md",
        "**Napište na [{mail}]({mailto}),** nebo vyplňte [jeden formulář na GitHubu]({form}), kde už jsou všechny otázky "
        "vypsané. Stačí číslo otázky a pár slov, a klidně jen u těch, které vás zajímají. Na všechno jeden mail nebo jeden "
        "formulář. Návrh kvůli tomu nikdo číst nemusí.",
        ("Odpovědi na otázky", "Všechny otázky z hlavní stránky v jednom formuláři", "Odpovědi"),
        "Pište pod otázky, které vás zajímají, ostatní nechte být.",
    ),
    "README.ru.md": (
        "questions.ru.md",
        "**Напишите на [{mail}]({mailto})** или заполните [одну форму на GitHub]({form}), где все вопросы уже выписаны. "
        "Достаточно номера вопроса и пары слов, и только о том, что вам интересно. На всё одно письмо или одна форма. Читать "
        "проект для этого не нужно.",
        ("Ответы на вопросы", "Все вопросы главной страницы в одной форме", "Ответы"),
        "Пишите под теми вопросами, которые вам интересны, остальные оставьте как есть.",
    ),
}
ALL = [  # who is asked, then the questions; each in English, in Czech, in Russian
    (
        ("Do you play?", "Hrajete?", "Вы играете?"),
        [
            (
                "Would you enjoy a game that knows who hit you and at least roughly where, in an arm, a leg or the head?",
                "Bavilo by vás hrát tak, že hra pozná, kdo vás trefil a aspoň zhruba kam, třeba do ruky, do nohy nebo do hlavy?",
                "Понравилась бы вам игра, которая знает, кто в вас попал и хотя бы примерно куда: в руку, в ногу или в голову?",
            ),
            (
                "Would you like a suit that you put together yourselves, from a vest up to the whole body, with the rest only a matter of settings?",
                "Chtěli byste oblek, který si poskládáte sami, od vesty až po celé tělo, a zbytek se jen nastaví?",
                "Хотели бы вы костюм, который собираете сами, от жилета до всего тела, а остальное только настраивается?",
            ),
            (
                "From how far away do you really shoot? We count on 1 to 20 metres.",
                "Z jaké dálky opravdu střílíte? Počítáme s 1 až 20 metry.",
                "С какого расстояния вы на самом деле стреляете? Мы рассчитываем на 1–20 метров.",
            ),
            (
                "Should every gun hit differently, or are they all the same to you?",
                "Má každá zbraň trefovat jinak, nebo je jedna jako druhá?",
                "Должно ли каждое оружие попадать по-своему или всё равно, какое?",
            ),
            (
                "What should a hit do: put you out for a few seconds, take a life, or put you out until the end?",
                "Co má zásah udělat: vyřadit na pár vteřin, ubrat život, nebo vyřadit do konce?",
                "Что должно делать попадание: выводить на несколько секунд, отнимать жизнь или выводить до конца?",
            ),
            (
                "Which guns and explosives would you really use? Those will be built first.",
                "Které zbraně a výbušniny byste opravdu používali? Ty se postaví nejdřív.",
                "Каким оружием и какой взрывчаткой вы бы действительно пользовались? Их сделаем первыми.",
            ),
            (
                "Which games do you play: all against all, teams, flags, bombs, something else?",
                "Jaké hry hrajete: každý proti každému, týmy, vlajky, bomby, nebo něco jiného?",
                "В какие игры вы играете: каждый за себя, команды, флаги, бомбы или что-то другое?",
            ),
            ("Do you play with a gun in each hand, and how often?", "Hrajete se zbraní v každé ruce, a jak často?", "Вы играете с оружием в каждой руке, и часто ли?"),
            (
                "What do you want to feel or hear when you shoot and when you are hit? So far the gun and the suit vibrate, and only the explosives beep.",
                "Co chcete cítit nebo slyšet při výstřelu a při zásahu? Zatím vibruje zbraň i oblek a pípají jen výbušniny.",
                "Что вы хотите чувствовать или слышать при выстреле и при попадании? Пока вибрируют оружие и костюм, а пищит только взрывчатка.",
            ),
            (
                "What bothers you most about the suit and the gun you play with now: the weight, the heat, the cables, the size?",
                "Co vám na dnešním obleku a zbrani vadí nejvíc: váha, teplo, kabely, velikost?",
                "Что вас больше всего раздражает в нынешних костюме и оружии: вес, жара, провода, размер?",
            ),
            ("How long does one game last, and how many games are there in a day?", "Jak dlouho trvá jedna hra a kolik jich je za den?", "Сколько длится одна игра и сколько их за день?"),
        ],
    ),
    (
        ("Do you run an arena?", "Máte arénu?", "Вы держите арену?"),
        [
            (
                "How big is the hall, how high is the ceiling, and what are the partitions made of?",
                "Jak velká je hala, jak vysoký má strop a z čeho jsou přepážky?",
                "Какого размера зал, какой высоты потолок и из чего перегородки?",
            ),
            ("How many people play at once at most? Ours can take 56.", "Kolik lidí hraje najednou nejvíc? Naše hra jich unese 56.", "Сколько человек самое большее играет сразу? Наша игра выдержит 56."),
            (
                "What lights your hall, fluorescent or ultraviolet lamps, and is there smoke or a strobe?",
                "Čím se u vás svítí, zářivkami, ultrafialovým světlem, a bývá tam kouř nebo stroboskop?",
                "Чем освещён ваш зал: люминесцентными лампами, ультрафиолетом, бывает ли дым или стробоскоп?",
            ),
            (
                "Is there Wi-Fi at 2.4 GHz in your hall, and can it be moved to 5 GHz?",
                "Máte v hale Wi-Fi na 2,4 GHz a dá se přepnout na 5 GHz?",
                "Есть ли в зале Wi-Fi на 2,4 ГГц и можно ли перевести его на 5 ГГц?",
            ),
            (
                "Could cables be run along your ceiling, and where would a small server stand?",
                "Dají se u vás natáhnout kabely po stropě a kde by stál malý server?",
                "Можно ли проложить кабели по вашему потолку и где бы стоял небольшой сервер?",
            ),
            ("Do you lend helmets, and how do you clean the things between two players?", "Půjčujete helmy a jak věci mezi dvěma hráči čistíte?", "Вы выдаёте шлемы? Как вы чистите снаряжение после каждого игрока?"),
            ("When do you charge, and how much time is there for it?", "Kdy nabíjíte a kolik je na to času?", "Когда вы заряжаете и сколько на это есть времени?"),
            ("What breaks most often? That is exactly what we want to avoid.", "Co se rozbíjí nejčastěji? Přesně tomu se chceme vyhnout.", "Что ломается чаще всего? Именно этого мы хотим избежать."),
            (
                "What does your system do today, and should ours connect to it: points, screens, booking, entrance?",
                "Co umí váš dnešní systém a má se s ním náš spojit, třeba body, obrazovky, rezervace, vstup?",
                "Что умеет ваша нынешняя система и должна ли наша с ней соединяться: очки, экраны, бронирование, вход?",
            ),
            ("What did your set cost, and what do repairs cost you in a year?", "Kolik stála vaše sada a kolik stojí opravy za rok?", "Сколько стоил ваш комплект и во сколько обходится ремонт за год?"),
        ],
    ),
    (
        ("Do you build electronics?", "Stavíte elektroniku?", "Вы собираете электронику?"),
        [
            (
                "How well do UWB anchors keep one clock by radio alone, with a DW3000 or a QM33110, and with people in between?",
                "Jak dobře drží UWB Anchory společný čas jen rádiem, s DW3000 nebo QM33110 a s lidmi mezi nimi?",
                "Насколько хорошо якоря UWB держат общее время только по радио, на DW3000 или QM33110 и с людьми между ними?",
            ),
            (
                "Can a DW3000 listen first and send only when nobody else is talking? Have you tried it?",
                "Umí DW3000 nejdřív poslouchat a vyslat, jen když nikdo jiný nemluví? Zkoušeli jste to?",
                "Может ли DW3000 сначала слушать эфир и передавать, только когда все молчат? Вы это пробовали?",
            ),
            (
                "Have you run a BQ40Z50 with LiFePO4 cells, and did you get TI's table for them into it without TI's program and adapter?",
                "Provozovali jste BQ40Z50 s články LiFePO4 a dostali jste do něj jejich tabulku od TI bez programu a adaptéru TI?",
                "Вы применяли BQ40Z50 с элементами LiFePO4 и удалось ли записать в неё таблицу TI для них без программы и адаптера TI?",
            ),
            (
                "Which black or camouflage paint for clear acrylic lets 940 nm through and does not crack it?",
                "Která černá nebo maskáčová barva na čiré plexi pustí 940 nm a plexi po ní nepopraská?",
                "Какая чёрная или маскировочная краска для прозрачного акрила пропускает 940 нм и не даёт трещин?",
            ),
            (
                "Have you lit a matt sheet from its edges? How evenly did acrylic 5 mm thick and 12 cm wide shine?",
                "Svítili jste do matné desky z hran? Jak rovnoměrně svítilo plexi silné 5 mm a široké 12 cm?",
                "Вы подсвечивали матовую пластину с торцов? Насколько ровно светился акрил толщиной 5 мм и шириной 12 см?",
            ),
            (
                "Have you read a TSDP34156, or a sensor like it, at 9 600 Bd? How much do its edges jitter?",
                "Četli jste TSDP34156 nebo podobné čidlo na 9 600 Bd? Jak moc mu poskakují hrany?",
                "Вы читали TSDP34156 или похожий приёмник на 9 600 бод? Насколько дрожат его фронты?",
            ),
            (
                "Do you know a shop with plastic lenses, 40 mm in diameter with a focal length of 120 mm, and 20 mm with 70 mm?",
                "Víte o obchodě s plastovými čočkami, průměr 40 mm s ohniskem 120 a 20 mm s ohniskem 70?",
                "Знаете магазин с пластиковыми линзами диаметром 40 мм с фокусом 120 и 20 мм с фокусом 70?",
            ),
            (
                "Have you found a mistake on these pages? On which page, and what should it say?",
                "Našli jste na těchhle stránkách chybu? Na které stránce a co by tam mělo být?",
                "Нашли ошибку на этих страницах? На какой странице и что там должно быть?",
            ),
        ],
    ),
]


def block(page, n):
    form, above, (_, _, title), _ = PAGES[page]
    links = {"mail": MAIL, "mailto": f"mailto:{MAIL}?subject={quote(f'{NAME}: {title}', safe='')}", "form": FORM + form}
    words = [w.replace("\x00", " ") for w in textwrap.wrap(_keep(above).format(**links), 100, break_long_words=False, break_on_hyphens=False)]
    out, i = ["\n".join(words)], 0
    for who, questions in ALL:
        out.append(f"\n**{who[n]}**\n")
        for q in questions:
            i += 1
            first = f"{i}. "
            out += textwrap.wrap(q[n], 100, initial_indent=first, subsequent_indent=" " * len(first), break_long_words=False, break_on_hyphens=False)
    return "\n".join(out)


def _keep(s):  # the words of a link stay on one line
    parts = s.split("[")
    return "[".join([parts[0], *(p.replace(" ", "\x00", p.split("]")[0].count(" ")) for p in parts[1:])])


def form(page, n):
    _, _, (name, about, title), inside = PAGES[page]
    out, i = ["---", f'name: "{name}"', f'about: "{about}"', f'title: "{title}"', "---", "", inside], 0
    for who, questions in ALL:
        out += ["", f"## {who[n]}"]
        for q in questions:
            i += 1
            out += ["", f"**{i}. {q[n]}**", "", ""]
    return "\n".join(out).rstrip("\n") + "\n"


if __name__ == "__main__":
    files = {}
    for n, page in enumerate(PAGES):
        old = open(os.path.join(ROOT, page), encoding="utf-8").read()
        if old.count(BEGIN) != 1 or old.count(END) != 1:
            sys.exit(f"{page}: {BEGIN} is missing, or its end")
        head, rest = old.split(BEGIN)
        files[page] = f"{head}{BEGIN}\n\n{block(page, n)}\n\n{END}{rest.split(END)[1]}"
        files[f".github/ISSUE_TEMPLATE/{PAGES[page][0]}"] = form(page, n)
    bad = False
    for name, new in files.items():
        path = os.path.join(ROOT, name)
        if "--check" in sys.argv:
            if not os.path.exists(path) or open(path, encoding="utf-8").read() != new:
                print(f"{name} differs from tools/questions.py")
                bad = True
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8").write(new)
    sys.exit(1 if bad else 0)
