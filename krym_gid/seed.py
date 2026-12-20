from extensions import db
from models import Attraction, Category

CATEGORIES_DATA = [
    ("Природные", "nature"),
    ("Исторические", "history"),
    ("Архитектурные", "architecture"),
]

ATTRACTIONS_DATA = [
    {
        "name": "Ласточкино гнездо",
        "category_slug": "architecture",
        "region": "Ялта (Гаспра)",
        "access_type": "Платный",
        "work_hours": "10:00 – 19:00",
        "latitude": 44.4307,
        "longitude": 34.1283,
        "wiki_title": "Ласточкино гнездо",
        "keywords": "замок, скала, море, гаспра, ялта, юбк, символ крыма",
        "short_description": "Готический замок на отвесной 40-метровой Аврориной скале мыса Ай-Тодор — главная визитная карточка Крыма.",
    },
    {
        "name": "Херсонес Таврический",
        "category_slug": "history",
        "region": "Севастополь",
        "access_type": "Платный",
        "work_hours": "09:00 – 20:00",
        "latitude": 44.6112,
        "longitude": 33.4915,
        "wiki_title": "Херсонес Таврический",
        "keywords": "античность, руины, древняя греция, музей, колокол, севастополь, юнеско",
        "short_description": "Древнегреческий полис, основанный более 2400 лет назад, и крупнейший историко-археологический музей-заповедник.",
    },
    {
        "name": "Гора Ай-Петри",
        "category_slug": "nature",
        "region": "Ялта",
        "access_type": "Платный",
        "work_hours": "Круглосуточно (канатная дорога 09:00 – 18:00)",
        "latitude": 44.4486,
        "longitude": 34.0570,
        "wiki_title": "Ай-Петри",
        "keywords": "горы, зубцы, плато, панорама, подвесной мост, канатная дорога, ялта",
        "short_description": "Живописная горная вершина высотой 1234 метра со знаменитыми каменными зубцами и видом на всё побережье ЮБК.",
    },
    {
        "name": "Ливадийский дворец",
        "category_slug": "architecture",
        "region": "Ялта (Ливадия)",
        "access_type": "Платный",
        "work_hours": "10:00 – 18:00 (выходной — понедельник)",
        "latitude": 44.4685,
        "longitude": 34.1436,
        "wiki_title": "Ливадийский дворец",
        "keywords": "дворец, романовы, император, парк, конференция, ливадия, ялта",
        "short_description": "Белоснежная южная резиденция российских императоров и место проведения исторической Ялтинской конференции 1945 года.",
    },
    {
        "name": "Балаклавская бухта",
        "category_slug": "nature",
        "region": "Севастополь (Балаклава)",
        "access_type": "Бесплатный",
        "work_hours": "Круглосуточно",
        "latitude": 44.5008,
        "longitude": 33.5987,
        "wiki_title": "Балаклавская бухта",
        "keywords": "бухта, набережная, яхты, море, скалы, балаклава, прогулка",
        "short_description": "Узкая извилистая скалистая бухта, защищённая от штормов со всех сторон и не видная с открытого моря.",
    },
    {
        "name": "Воронцовский дворец",
        "category_slug": "architecture",
        "region": "Ялта (Алупка)",
        "access_type": "Платный",
        "work_hours": "09:00 – 18:00",
        "latitude": 44.4197,
        "longitude": 34.0558,
        "wiki_title": "Воронцовский дворец (Алупка)",
        "keywords": "дворец, львы, парк, алупка, английский стиль, диабаз, воронцов",
        "short_description": "Величественный дворец XIX века у подножия Ай-Петри, сочетающий английскую неоготику и восточную архитектуру.",
    },
    {
        "name": "Судакская крепость",
        "category_slug": "history",
        "region": "Судак",
        "access_type": "Платный",
        "work_hours": "08:00 – 20:00",
        "latitude": 44.8427,
        "longitude": 34.9583,
        "wiki_title": "Генуэзская крепость (Судак)",
        "keywords": "крепость, башни, средневековье, генуэзцы, судак, рыцари",
        "short_description": "Средневековая генуэзская твердыня XIV–XV веков с мощными зубчатыми стенами и башнями на Крепостной горе.",
    },
    {
        "name": "Пещерный город Чуфут-Кале",
        "category_slug": "history",
        "region": "Бахчисарай",
        "access_type": "Платный",
        "work_hours": "09:00 – 18:00",
        "latitude": 44.7411,
        "longitude": 33.9228,
        "wiki_title": "Чуфут-Кале",
        "keywords": "пещерный город, бахчисарай, караимы, скалы, крепость, древность",
        "short_description": "Древний средневековый город-крепость на высоком горном плато с высеченными прямо в скалах помещениями.",
    },
    {
        "name": "Бахчисарайский ханский дворец",
        "category_slug": "architecture",
        "region": "Бахчисарай",
        "access_type": "Платный",
        "work_hours": "09:00 – 17:30 (выходной — вторник)",
        "latitude": 44.7486,
        "longitude": 33.8819,
        "wiki_title": "Ханский дворец (Бахчисарай)",
        "keywords": "ханский дворец, фонтан слёз, пушкин, восток, бахчисарай",
        "short_description": "Бывшая резиденция крымских ханов XVI века, прославленная А. С. Пушкиным благодаря знаменитому «Фонтану слёз».",
    },
    {
        "name": "Долина Привидений (Демерджи)",
        "category_slug": "nature",
        "region": "Алушта",
        "access_type": "Платный",
        "work_hours": "Световой день",
        "latitude": 44.7580,
        "longitude": 34.4060,
        "wiki_title": "Долина Привидений",
        "keywords": "демерджи, каменные столбы, треккинг, горы, алушта, природа",
        "short_description": "Склон горы Южная Демерджи с сотнями причудливых каменных фигур выветривания, меняющих очертания от освещения.",
    },
    {
        "name": "Мраморная пещера",
        "category_slug": "nature",
        "region": "Симферопольский район (Чатыр-Даг)",
        "access_type": "Платный",
        "work_hours": "09:00 – 19:00",
        "latitude": 44.7972,
        "longitude": 34.2794,
        "wiki_title": "Мраморная пещера (Крым)",
        "keywords": "пещера, сталактиты, чатыр-даг, подземелье, экскурсия",
        "short_description": "Одна из самых красивых оборудованных пещер Европы с огромными подземными залами на плато Чатыр-Даг.",
    },
    {
        "name": "Мыс Фиолент",
        "category_slug": "nature",
        "region": "Севастополь",
        "access_type": "Бесплатный",
        "work_hours": "Круглосуточно",
        "latitude": 44.5003,
        "longitude": 33.4892,
        "wiki_title": "Фиолент",
        "keywords": "мыс, яшмовый пляж, скалы, бирюзовое море, вулкан, севастополь",
        "short_description": "Древний вулканический мыс с обрывистыми золотистыми скалами, кристально чистой водой и Яшмовым пляжем.",
    },
    {
        "name": "Белая скала (Ак-Кая)",
        "category_slug": "nature",
        "region": "Белогорск",
        "access_type": "Бесплатный",
        "work_hours": "Круглосуточно",
        "latitude": 45.1072,
        "longitude": 34.6231,
        "wiki_title": "Белая скала (Крым)",
        "keywords": "ак-кая, скала, степь, белогорск, фотосессия, вестерн",
        "short_description": "Отвесная меловая стена высотой более 100 метров над долиной реки Биюк-Карасу — природный памятник Крыма.",
    },
    {
        "name": "Генуэзская крепость Кафа",
        "category_slug": "history",
        "region": "Феодосия",
        "access_type": "Бесплатный",
        "work_hours": "Круглосуточно",
        "latitude": 45.0273,
        "longitude": 35.3811,
        "wiki_title": "Генуэзская крепость (Феодосия)",
        "keywords": "крепость, кафа, феодосия, башня константина, история, восточный крым",
        "short_description": "Сохранившиеся башни и крепостные стены средневековой Кафы — крупнейшего портового города Северного Причерноморья XIV века.",
    },
    {
        "name": "Массандровский дворец",
        "category_slug": "architecture",
        "region": "Ялта (Массандра)",
        "access_type": "Платный",
        "work_hours": "09:00 – 18:00 (выходной — понедельник)",
        "latitude": 44.5175,
        "longitude": 34.2025,
        "wiki_title": "Массандровский дворец",
        "keywords": "дворец, александр III, замок, французский стиль, парк, массандра",
        "short_description": "Сказочный дворец императора Александра III в стиле французских замков эпохи Возрождения среди горного леса.",
    },
]


def seed_database() -> None:
    if Category.query.count() > 0:
        return

    slug_to_category = {}
    for cat_name, cat_slug in CATEGORIES_DATA:
        category = Category(name=cat_name, slug=cat_slug)
        db.session.add(category)
        slug_to_category[cat_slug] = category

    db.session.flush()

    for item in ATTRACTIONS_DATA:
        category = slug_to_category[item["category_slug"]]
        attraction = Attraction(
            name=item["name"],
            region=item["region"],
            access_type=item["access_type"],
            work_hours=item["work_hours"],
            latitude=item["latitude"],
            longitude=item["longitude"],
            wiki_title=item["wiki_title"],
            keywords=item["keywords"],
            short_description=item["short_description"],
            category_id=category.id,
        )
        db.session.add(attraction)

    db.session.commit()