import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
)

# ── ТОКЕН БОТА ──────────────────────────────────────────────────────────────
TOKEN = "8686321341:AAFVsfkZlGXqrWctR_GkfrDCYK28nYHtUoM"

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

bot = Bot(token=TOKEN)
dp  = Dispatcher()

# ── БАЗА ЗНАНИЙ ──────────────────────────────────────────────────────────────
KNOWLEDGE = {
    # ─── HTML ───
    "html": {
        "keywords": ["html", "хтмл", "разметка", "теги", "тег", "doctype", "семантик"],
        "text": (
            "🧱 *HTML — основа любого сайта*\n\n"
            "HTML (HyperText Markup Language) — язык разметки. "
            "Браузер читает HTML и отображает страницу.\n\n"
            "Базовая структура:"
        ),
        "code": (
            "<!DOCTYPE html>\n"
            "<html lang=\"ru\">\n"
            "  <head>\n"
            "    <meta charset=\"UTF-8\">\n"
            "    <title>Мой сайт</title>\n"
            "  </head>\n"
            "  <body>\n"
            "    <h1>Привет, мир!</h1>\n"
            "    <p>Первый абзац.</p>\n"
            "  </body>\n"
            "</html>"
        ),
        "tips": "💡 *Совет:* Всегда ставь `lang=\"ru\"` — это важно для SEO и доступности.",
    },
    "теги": {
        "keywords": ["теги", "тег", "h1", "div", "span", "p>", "заголовок", "параграф", "список", "ссылка"],
        "text": "🏷 *Основные HTML-теги:*",
        "code": (
            "<!-- Заголовки -->\n"
            "<h1>Главный</h1>  <h2>Второй</h2>  <h6>Мелкий</h6>\n\n"
            "<!-- Текст -->\n"
            "<p>Параграф. <strong>Жирный.</strong> <em>Курсив.</em></p>\n\n"
            "<!-- Ссылка и картинка -->\n"
            "<a href=\"https://google.com\" target=\"_blank\">Ссылка</a>\n"
            "<img src=\"photo.jpg\" alt=\"Описание\">\n\n"
            "<!-- Списки -->\n"
            "<ul>\n"
            "  <li>Маркированный</li>\n"
            "</ul>\n"
            "<ol>\n"
            "  <li>Нумерованный</li>\n"
            "</ol>"
        ),
        "tips": "💡 Используй `<h1>` только один раз на странице — для главного заголовка.",
    },
    "форма": {
        "keywords": ["форм", "input", "инпут", "поле", "кнопк", "textarea", "select", "submit"],
        "text": "📋 *HTML-формы — как получать данные от пользователя:*",
        "code": (
            "<form action=\"/submit\" method=\"POST\">\n"
            "  <label for=\"name\">Имя:</label>\n"
            "  <input type=\"text\" id=\"name\" name=\"name\" placeholder=\"Иван\">\n\n"
            "  <input type=\"email\" placeholder=\"email@example.com\">\n"
            "  <input type=\"password\" placeholder=\"Пароль\">\n"
            "  <input type=\"checkbox\"> Согласен с условиями\n\n"
            "  <textarea rows=\"4\" placeholder=\"Ваш отзыв...\"></textarea>\n\n"
            "  <button type=\"submit\">Отправить</button>\n"
            "</form>"
        ),
        "tips": "💡 Всегда добавляй `<label>` к полям ввода — это улучшает доступность.",
    },

    # ─── CSS ───
    "css": {
        "keywords": ["css", "стил", "цвет", "фон", "шрифт", "размер", "отступ", "margin", "padding", "border"],
        "text": "🎨 *CSS — стили для страницы:*",
        "code": (
            "/* Подключение: <link rel=\"stylesheet\" href=\"style.css\"> */\n\n"
            "/* Синтаксис: селектор { свойство: значение; } */\n"
            "h1 {\n"
            "  color: #e34c26;\n"
            "  font-size: 2rem;\n"
            "  font-weight: bold;\n"
            "  text-align: center;\n"
            "}\n\n"
            ".card {\n"
            "  background: white;\n"
            "  padding: 20px;\n"
            "  border-radius: 8px;\n"
            "  box-shadow: 0 4px 12px rgba(0,0,0,0.1);\n"
            "}"
        ),
        "tips": "💡 Используй классы (`.имя`) вместо ID (`#имя`) — классы можно переиспользовать.",
    },
    "flexbox": {
        "keywords": ["flex", "флекс", "flexbox", "justify", "align", "row", "column"],
        "text": "🔀 *CSS Flexbox — лучший способ выравнивания:*",
        "code": (
            ".container {\n"
            "  display: flex;\n"
            "  flex-direction: row;       /* или column */\n"
            "  justify-content: center;   /* по горизонтали */\n"
            "  align-items: center;       /* по вертикали */\n"
            "  gap: 16px;                 /* отступ между детьми */\n"
            "  flex-wrap: wrap;           /* перенос на новую строку */\n"
            "}\n\n"
            "/* Центрировать что-угодно на экране */\n"
            ".center {\n"
            "  display: flex;\n"
            "  justify-content: center;\n"
            "  align-items: center;\n"
            "  min-height: 100vh;\n"
            "}"
        ),
        "tips": "💡 `gap` — самый удобный способ задать отступы между flex-элементами.",
    },
    "grid": {
        "keywords": ["grid", "грид", "сетк", "колонк", "template", "auto-fill", "fr"],
        "text": "📐 *CSS Grid — двумерная раскладка:*",
        "code": (
            ".grid {\n"
            "  display: grid;\n"
            "  grid-template-columns: repeat(3, 1fr); /* 3 равные колонки */\n"
            "  gap: 20px;\n"
            "}\n\n"
            "/* Адаптивная сетка (сама подбирает количество) */\n"
            ".adaptive {\n"
            "  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));\n"
            "}\n\n"
            "/* Элемент на 2 колонки */\n"
            ".wide { grid-column: span 2; }"
        ),
        "tips": "💡 `repeat(auto-fill, minmax(250px, 1fr))` — магия адаптивной сетки без медиазапросов!",
    },
    "анимация": {
        "keywords": ["анимаци", "animation", "transition", "keyframe", "hover", "трансформ", "transform"],
        "text": "✨ *CSS Анимации и переходы:*",
        "code": (
            "/* Плавный hover-эффект */\n"
            "button {\n"
            "  background: #0099ff;\n"
            "  transition: all 0.3s ease;\n"
            "}\n"
            "button:hover {\n"
            "  transform: translateY(-3px);\n"
            "  box-shadow: 0 10px 20px rgba(0,0,0,0.2);\n"
            "}\n\n"
            "/* Анимация появления */\n"
            "@keyframes fadeIn {\n"
            "  from { opacity: 0; transform: translateY(20px); }\n"
            "  to   { opacity: 1; transform: translateY(0); }\n"
            "}\n"
            ".card {\n"
            "  animation: fadeIn 0.6s ease both;\n"
            "}"
        ),
        "tips": "💡 Анимируй только `transform` и `opacity` — они работают через GPU и не тормозят.",
    },
    "адаптивный": {
        "keywords": ["адаптив", "responsive", "медиа", "media", "mobile", "мобильн", "экран"],
        "text": "📱 *Адаптивный дизайн — Mobile First:*",
        "code": (
            "/* Сначала стили для мобильных */\n"
            ".container {\n"
            "  width: 100%;\n"
            "  padding: 0 1rem;\n"
            "}\n\n"
            "/* Планшет */\n"
            "@media (min-width: 768px) {\n"
            "  .container { max-width: 760px; margin: 0 auto; }\n"
            "  .grid { grid-template-columns: repeat(2, 1fr); }\n"
            "}\n\n"
            "/* Десктоп */\n"
            "@media (min-width: 1200px) {\n"
            "  .container { max-width: 1100px; }\n"
            "  .grid { grid-template-columns: repeat(3, 1fr); }\n"
            "}"
        ),
        "tips": "💡 Сначала — мобильные (min-width), потом расширяй. Это Mobile First подход.",
    },

    # ─── JAVASCRIPT ───
    "javascript": {
        "keywords": ["javascript", "js", "скрипт", "джаваскрипт"],
        "text": "⚡ *JavaScript — язык для интерактивности:*",
        "code": (
            "// Переменные\n"
            "const name = 'Иван';    // не изменится\n"
            "let score = 0;          // будет меняться\n\n"
            "// Функция\n"
            "const greet = (n) => `Привет, ${n}!`;\n\n"
            "// Условие\n"
            "if (score > 10) {\n"
            "  console.log('Победа!');\n"
            "} else {\n"
            "  console.log('Попробуй ещё');\n"
            "}\n\n"
            "// Цикл\n"
            "for (let i = 0; i < 3; i++) {\n"
            "  console.log(`Шаг ${i + 1}`);\n"
            "}"
        ),
        "tips": "💡 Начни с `console.log()` — это твой лучший инструмент для отладки.",
    },
    "переменные": {
        "keywords": ["перемен", "const", "let", "var", "объявл", "тип данных"],
        "text": "📦 *Переменные в JavaScript:*",
        "code": (
            "// const — значение не изменится\n"
            "const PI = 3.14;\n"
            "const name = 'Иван';\n"
            "const skills = ['HTML', 'CSS', 'JS']; // массив\n"
            "const user = { age: 25, city: 'Москва' }; // объект\n\n"
            "// let — значение будет меняться\n"
            "let score = 0;\n"
            "score += 10;  // теперь 10\n\n"
            "// ❌ var — устарел, не используй\n"
            "// var x = 5;\n\n"
            "// Шаблонные строки (template literals)\n"
            "console.log(`Привет, ${name}! Очки: ${score}`);"
        ),
        "tips": "💡 Правило: всегда `const`, если не нужно менять — тогда `let`. `var` не используй.",
    },
    "функции": {
        "keywords": ["функци", "function", "стрелочн", "arrow", "return", "вызов", "параметр"],
        "text": "🔧 *Функции в JavaScript:*",
        "code": (
            "// Обычная функция\n"
            "function add(a, b) {\n"
            "  return a + b;\n"
            "}\n\n"
            "// Стрелочная (ES6+) — то же самое\n"
            "const add = (a, b) => a + b;\n\n"
            "// Со сложным телом\n"
            "const greet = (name) => {\n"
            "  const msg = `Привет, ${name}!`;\n"
            "  return msg;\n"
            "};\n\n"
            "// Функция с параметром по умолчанию\n"
            "const greet2 = (name = 'Гость') => `Привет, ${name}!`;\n\n"
            "console.log(add(3, 5));      // 8\n"
            "console.log(greet('Иван'));  // 'Привет, Иван!'"
        ),
        "tips": "💡 Стрелочные функции (`=>`) — современный стандарт. Предпочитай их.",
    },
    "dom": {
        "keywords": ["dom", "дом", "queryselector", "getelementby", "createelement", "appendchild", "innerhtml", "textcontent"],
        "text": "🌐 *DOM — управление страницей из JS:*",
        "code": (
            "// Найти элементы\n"
            "const title = document.querySelector('h1');\n"
            "const btn   = document.querySelector('#myBtn');\n"
            "const cards = document.querySelectorAll('.card');\n\n"
            "// Изменить контент и стиль\n"
            "title.textContent = 'Новый заголовок';\n"
            "title.style.color = 'red';\n\n"
            "// Работа с классами\n"
            "title.classList.add('active');\n"
            "title.classList.remove('hidden');\n"
            "title.classList.toggle('open');\n\n"
            "// Создать и добавить элемент\n"
            "const p = document.createElement('p');\n"
            "p.textContent = 'Новый абзац';\n"
            "document.body.appendChild(p);"
        ),
        "tips": "💡 `querySelector` удобнее `getElementById` — принимает любой CSS-селектор.",
    },
    "события": {
        "keywords": ["событи", "eventlistener", "addevent", "onclick", "клик", "submit", "input", "keydown"],
        "text": "🖱 *События в JavaScript:*",
        "code": (
            "const btn = document.querySelector('button');\n\n"
            "// Клик\n"
            "btn.addEventListener('click', (e) => {\n"
            "  console.log('Нажато!', e.target);\n"
            "});\n\n"
            "// Ввод текста\n"
            "document.querySelector('input')\n"
            "  .addEventListener('input', (e) => {\n"
            "    console.log('Значение:', e.target.value);\n"
            "  });\n\n"
            "// Отправка формы (без перезагрузки)\n"
            "document.querySelector('form')\n"
            "  .addEventListener('submit', (e) => {\n"
            "    e.preventDefault();\n"
            "    console.log('Форма отправлена!');\n"
            "  });"
        ),
        "tips": "💡 `e.preventDefault()` — отменяет стандартное поведение (например, перезагрузку при submit).",
    },
    "fetch": {
        "keywords": ["fetch", "фетч", "запрос", "api", "async", "await", "promise", "xhr", "ajax"],
        "text": "🌍 *Fetch API — запросы к серверу:*",
        "code": (
            "// GET запрос\n"
            "async function loadData() {\n"
            "  try {\n"
            "    const res  = await fetch('https://api.example.com/users');\n"
            "    const data = await res.json();\n"
            "    console.log(data);\n"
            "  } catch (err) {\n"
            "    console.error('Ошибка:', err);\n"
            "  }\n"
            "}\n\n"
            "// POST запрос\n"
            "await fetch('/api/feedback', {\n"
            "  method: 'POST',\n"
            "  headers: { 'Content-Type': 'application/json' },\n"
            "  body: JSON.stringify({ name: 'Иван', msg: 'Привет!' })\n"
            "});"
        ),
        "tips": "💡 Всегда оборачивай `fetch` в `try/catch` — чтобы поймать ошибки сети.",
    },
    "массивы": {
        "keywords": ["массив", "array", "map", "filter", "find", "foreach", "push", "pop", "splice"],
        "text": "📋 *Массивы в JavaScript:*",
        "code": (
            "const nums = [1, 2, 3, 4, 5];\n\n"
            "// Добавить / убрать\n"
            "nums.push(6);    // [1,2,3,4,5,6]\n"
            "nums.pop();      // убирает последний\n\n"
            "// map — трансформация\n"
            "const doubled = nums.map(n => n * 2); // [2,4,6,8,10]\n\n"
            "// filter — фильтрация\n"
            "const evens = nums.filter(n => n % 2 === 0); // [2,4]\n\n"
            "// find — первый совпавший\n"
            "const big = nums.find(n => n > 3); // 4\n\n"
            "// forEach — перебор\n"
            "nums.forEach(n => console.log(n));\n\n"
            "// Деструктуризация\n"
            "const [first, second, ...rest] = nums;"
        ),
        "tips": "💡 `map`, `filter`, `find` — не изменяют исходный массив, а возвращают новый.",
    },
    "объекты": {
        "keywords": ["объект", "object", "свойств", "ключ", "деструктур", "spread", "json"],
        "text": "📦 *Объекты в JavaScript:*",
        "code": (
            "const user = {\n"
            "  name: 'Иван',\n"
            "  age: 25,\n"
            "  city: 'Москва',\n"
            "  greet() {\n"
            "    return `Привет, я ${this.name}!`;\n"
            "  }\n"
            "};\n\n"
            "// Доступ к свойствам\n"
            "console.log(user.name);       // 'Иван'\n"
            "console.log(user['age']);     // 25\n\n"
            "// Деструктуризация\n"
            "const { name, age } = user;\n\n"
            "// Spread оператор\n"
            "const updated = { ...user, age: 26 };\n\n"
            "// JSON\n"
            "const json = JSON.stringify(user);\n"
            "const obj  = JSON.parse(json);"
        ),
        "tips": "💡 Деструктуризация `const { name, age } = user` — чище, чем `user.name`, `user.age`.",
    },

    # ─── ОБЩИЕ ───
    "начать": {
        "keywords": ["начать", "с чего начать", "с нуля", "новичк", "первый шаг", "учить", "изучить", "как стать"],
        "text": "🚀 *Путь веб-разработчика с нуля:*",
        "code": (
            "Месяц 1: HTML\n"
            "  ├── Теги и атрибуты\n"
            "  ├── Формы и таблицы\n"
            "  └── Семантика HTML5\n\n"
            "Месяц 2: CSS\n"
            "  ├── Селекторы и специфичность\n"
            "  ├── Flexbox\n"
            "  ├── Grid\n"
            "  └── Адаптивность\n\n"
            "Месяц 3-4: JavaScript\n"
            "  ├── Переменные, функции, условия\n"
            "  ├── DOM и события\n"
            "  ├── Массивы и объекты\n"
            "  └── Fetch API\n\n"
            "Месяц 5+: Первый проект!\n"
            "  └── Портфолио на GitHub Pages"
        ),
        "tips": "💡 Главное — пиши код каждый день, даже по 30 минут. Практика важнее теории!",
    },
}

# ─── ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ────────────────────────────────────────────────

def find_topic(text: str):
    """Ищет подходящую тему по ключевым словам."""
    t = text.lower()
    best_key, best_score = None, 0
    for key, data in KNOWLEDGE.items():
        score = sum(1 for kw in data["keywords"] if kw in t)
        if score > best_score:
            best_score, best_key = score, key
    return KNOWLEDGE[best_key] if best_score > 0 else None


def format_answer(topic: dict) -> str:
    """Форматирует ответ с кодом."""
    parts = [topic["text"]]
    if topic.get("code"):
        parts.append(f"\n```\n{topic['code']}\n```")
    if topic.get("tips"):
        parts.append(f"\n{topic['tips']}")
    return "\n".join(parts)


def main_keyboard() -> ReplyKeyboardMarkup:
    """Главное меню с кнопками."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🧱 HTML"),   KeyboardButton(text="🎨 CSS")],
            [KeyboardButton(text="⚡ JavaScript"), KeyboardButton(text="🔀 Flexbox")],
            [KeyboardButton(text="📐 Grid"),   KeyboardButton(text="📱 Адаптивность")],
            [KeyboardButton(text="📋 Массивы"), KeyboardButton(text="🌐 DOM")],
            [KeyboardButton(text="🚀 С чего начать?")],
        ],
        resize_keyboard=True,
    )


def topics_inline() -> InlineKeyboardMarkup:
    """Inline-кнопки быстрого выбора темы."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🧱 HTML",  callback_data="topic_html"),
            InlineKeyboardButton(text="🎨 CSS",   callback_data="topic_css"),
        ],
        [
            InlineKeyboardButton(text="⚡ JS",       callback_data="topic_javascript"),
            InlineKeyboardButton(text="🔀 Flexbox",  callback_data="topic_flexbox"),
        ],
        [
            InlineKeyboardButton(text="📐 Grid",     callback_data="topic_grid"),
            InlineKeyboardButton(text="🌐 DOM",      callback_data="topic_dom"),
        ],
        [
            InlineKeyboardButton(text="📱 Адаптив",  callback_data="topic_адаптивный"),
            InlineKeyboardButton(text="🎯 Fetch API", callback_data="topic_fetch"),
        ],
    ])

# ─── ХЭНДЛЕРЫ ───────────────────────────────────────────────────────────────

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    name = message.from_user.first_name or "друг"
    await message.answer(
        f"👋 Привет, *{name}*!\n\n"
        f"Я — *WebCraft Ассистент* 🤖\n"
        f"Знаю всё о *HTML*, *CSS* и *JavaScript*.\n\n"
        f"Просто напиши вопрос или выбери тему из меню ниже 👇",
        parse_mode="Markdown",
        reply_markup=main_keyboard(),
    )
    await message.answer(
        "🎯 Или выбери тему одним нажатием:",
        reply_markup=topics_inline(),
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "📚 *Что я умею:*\n\n"
        "• Отвечаю на вопросы по *HTML, CSS, JS*\n"
        "• Даю примеры кода\n"
        "• Объясняю концепции просто\n\n"
        "*Команды:*\n"
        "/start — главное меню\n"
        "/topics — список тем\n"
        "/help — эта справка\n\n"
        "*Примеры вопросов:*\n"
        "• _Что такое Flexbox?_\n"
        "• _Как центрировать div?_\n"
        "• _Разница let и const?_\n"
        "• _Как работает fetch?_",
        parse_mode="Markdown",
    )


@dp.message(Command("topics"))
async def cmd_topics(message: types.Message):
    await message.answer(
        "🗂 *Выбери тему:*",
        parse_mode="Markdown",
        reply_markup=topics_inline(),
    )


# Обработчик inline-кнопок
@dp.callback_query(F.data.startswith("topic_"))
async def handle_topic_callback(call: types.CallbackQuery):
    key = call.data.replace("topic_", "")
    topic = KNOWLEDGE.get(key)
    if topic:
        await call.message.answer(
            format_answer(topic),
            parse_mode="Markdown",
        )
    await call.answer()


# Обработчик кнопок ReplyKeyboard
BUTTON_MAP = {
    "🧱 html":           "html",
    "🎨 css":            "css",
    "⚡ javascript":     "javascript",
    "🔀 flexbox":        "flexbox",
    "📐 grid":           "grid",
    "📱 адаптивность":   "адаптивный",
    "📋 массивы":        "массивы",
    "🌐 dom":            "dom",
    "🚀 с чего начать?": "начать",
}


@dp.message()
async def echo_handler(message: types.Message):
    text = message.text or ""
    t_lower = text.lower().strip()

    # Приветствия
    if any(g in t_lower for g in ["привет", "hi", "hello", "хай", "здравствуй", "салют"]):
        name = message.from_user.first_name or "друг"
        await message.answer(
            f"Привет, *{name}*! 👋 Задай вопрос по коду или выбери тему 👇",
            parse_mode="Markdown",
            reply_markup=topics_inline(),
        )
        return

    # Благодарность
    if any(g in t_lower for g in ["спасибо", "благодарю", "thanks", "thank", "класс", "круто"]):
        await message.answer(
            "Пожалуйста! 😊 Всегда рад помочь.\nЕсть ещё вопросы — спрашивай!",
            reply_markup=topics_inline(),
        )
        return

    # Кнопки меню
    for btn_text, key in BUTTON_MAP.items():
        if btn_text in t_lower:
            topic = KNOWLEDGE.get(key)
            if topic:
                await message.answer(format_answer(topic), parse_mode="Markdown")
                return

    # Умный поиск по базе знаний
    topic = find_topic(text)
    if topic:
        await message.answer(format_answer(topic), parse_mode="Markdown")
        return

    # Не нашли — предлагаем выбрать
    await message.answer(
        "🤔 Не нашёл точный ответ на твой вопрос.\n\n"
        "Попробуй переформулировать или выбери тему:\n"
        "_(я хорошо знаю HTML, CSS, Flexbox, Grid, JS, DOM, события, Fetch API, массивы, объекты)_",
        parse_mode="Markdown",
        reply_markup=topics_inline(),
    )


# ─── ЗАПУСК ─────────────────────────────────────────────────────────────────

async def main():
    print("🤖 WebCraft Bot запущен! Нажми Ctrl+C чтобы остановить.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Бот остановлен.")
