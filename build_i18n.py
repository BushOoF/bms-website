#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate index-uz.html and index-en.html from index.html (the Russian source of
truth) by applying ordered, exact-string replacements. Re-run after editing
index.html so the translated pages stay structurally identical:

    PYTHONIOENCODING=utf-8 python build_i18n.py
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "index.html"), "r", encoding="utf-8") as fh:
    SRC = fh.read()

# Shared head blocks (multi-line) ------------------------------------------- #
OG_LOCALE_RU = (
    '  <meta property="og:locale" content="ru_RU" />\n'
    '  <meta property="og:locale:alternate" content="uz_UZ" />\n'
    '  <meta property="og:locale:alternate" content="en_US" />'
)
OG_LOCALE_UZ = (
    '  <meta property="og:locale" content="uz_UZ" />\n'
    '  <meta property="og:locale:alternate" content="ru_RU" />\n'
    '  <meta property="og:locale:alternate" content="en_US" />'
)
OG_LOCALE_EN = (
    '  <meta property="og:locale" content="en_US" />\n'
    '  <meta property="og:locale:alternate" content="ru_RU" />\n'
    '  <meta property="og:locale:alternate" content="uz_UZ" />'
)

UZ = [
    # ---- head / meta ----
    ('<html lang="ru">', '<html lang="uz">'),
    ('<title>Умный дом в Ташкенте и Узбекистане | BMS Smart Home</title>',
     '<title>Toshkentda va O‘zbekistonda aqlli uy | BMS Smart Home</title>'),
    ('<meta name="description" content="BMS Smart Home — установка умного дома под ключ в Ташкенте и по Узбекистану. Управление светом, климатом, безопасностью и техникой голосом и в приложении. Бесплатный расчёт: +998 50 577 77 57." />',
     '<meta name="description" content="BMS Smart Home — Toshkent va butun O‘zbekiston bo‘ylab aqlli uy tizimlarini tayyor o‘rnatish. Yorug‘lik, iqlim, xavfsizlik va texnikani ovoz va ilova orqali boshqaring. Bepul hisob-kitob: +998 50 577 77 57." />'),
    ('<meta name="keywords" content="умный дом, умный дом Ташкент, умный дом Узбекистан, smart home Uzbekistan, smart home Tashkent, aqlli uy, BMS Smart Home, автоматизация дома, видеонаблюдение Ташкент" />',
     '<meta name="keywords" content="aqlli uy, aqlli uy Toshkent, aqlli uy O‘zbekiston, smart home Uzbekistan, BMS Smart Home, uy avtomatlashtirish, videokuzatuv Toshkent, умный дом" />'),
    ('<link rel="canonical" href="https://bmssmart.uz/" />',
     '<link rel="canonical" href="https://bmssmart.uz/uz" />'),
    ('<meta property="og:title" content="Умный дом в Ташкенте и Узбекистане — BMS Smart Home" />',
     '<meta property="og:title" content="Toshkent va O‘zbekistonda aqlli uy — BMS Smart Home" />'),
    ('<meta property="og:description" content="Установка умного дома под ключ. Свет, климат, безопасность и техника — голосом и в приложении. Бесплатный расчёт." />',
     '<meta property="og:description" content="Aqlli uyni tayyor o‘rnatish. Yorug‘lik, iqlim, xavfsizlik va texnika — ovoz va ilova orqali. Bepul hisob-kitob." />'),
    ('<meta property="og:url" content="https://bmssmart.uz/" />',
     '<meta property="og:url" content="https://bmssmart.uz/uz" />'),
    (OG_LOCALE_RU, OG_LOCALE_UZ),
    ('<meta name="twitter:title" content="Умный дом в Ташкенте — BMS Smart Home" />',
     '<meta name="twitter:title" content="Toshkentda aqlli uy — BMS Smart Home" />'),
    ('<meta name="twitter:description" content="Установка умного дома под ключ в Узбекистане. Бесплатный расчёт: +998 50 577 77 57." />',
     '<meta name="twitter:description" content="O‘zbekistonda aqlli uyni tayyor o‘rnatish. Bepul hisob-kitob: +998 50 577 77 57." />'),
    ('    "description": "Установка систем умного дома под ключ в Ташкенте и по Узбекистану: свет, климат, безопасность, видеонаблюдение и техника.",',
     '    "description": "Toshkent va butun O‘zbekiston bo‘ylab aqlli uy tizimlarini tayyor o‘rnatish: yorug‘lik, iqlim, xavfsizlik, videokuzatuv va texnika.",'),
    # ---- language switcher active state ----
    ('<a class="lang-switch__link is-active" href="/" hreflang="ru">RU</a>',
     '<a class="lang-switch__link" href="/" hreflang="ru">RU</a>'),
    ('<a class="lang-switch__link" href="/uz" hreflang="uz">UZ</a>',
     '<a class="lang-switch__link is-active" href="/uz" hreflang="uz">UZ</a>'),
    ('<a href="/" class="mobile-menu__lang is-active" hreflang="ru">RU</a>',
     '<a href="/" class="mobile-menu__lang" hreflang="ru">RU</a>'),
    ('<a href="/uz" class="mobile-menu__lang" hreflang="uz">UZ</a>',
     '<a href="/uz" class="mobile-menu__lang is-active" hreflang="uz">UZ</a>'),
    # ---- aria labels ----
    ('aria-label="Открыть меню"', 'aria-label="Menyuni ochish"'),
    ('aria-label="Позвонить"', 'aria-label="Qo‘ng‘iroq qilish"'),
    ('aria-label="Закрыть"', 'aria-label="Yopish"'),
    ('alt="Приложение умного дома BMS и подключённые устройства"', 'alt="BMS aqlli uy ilovasi va ulangan qurilmalar"'),
    # ---- intro ----
    ('Ваш дом становится&nbsp;<span class="grad">умным</span>',
     'Uyingiz&nbsp;<span class="grad">aqlli</span>&nbsp;bo‘ladi'),
    ('Управляйте светом, климатом и безопасностью — голосом,',
     'Yorug‘lik, iqlim va xavfsizlikni boshqaring — ovoz bilan,'),
    ('в&nbsp;приложении и&nbsp;по&nbsp;автоматическим сценариям.',
     'ilova orqali va&nbsp;avtomatik&nbsp;ssenariylar bo‘yicha.'),
    ('>Войти на сайт</button>', '>Saytga kirish</button>'),
    ('Записаться на консультацию', 'Konsultatsiyaga yozilish'),
    ('<span class="intro__scroll-label">Листайте вниз</span>',
     '<span class="intro__scroll-label">Pastga suring</span>'),
    # ---- hero ----
    ('<span class="hero__badge">Умный дом под ключ</span>',
     '<span class="hero__badge">Tayyor aqlli uy</span>'),
    ('<h2 class="hero__title">Умный дом</h2>', '<h2 class="hero__title">Aqlli uy</h2>'),
    ('Управляйте в приложении или голосом.', 'Ilova yoki ovoz orqali boshqaring.'),
    ('Создавайте автоматические сценарии', 'O‘z qulayligingiz uchun avtomatik'),
    ('для собственного комфорта.', 'ssenariylar yarating.'),
    # ---- products ----
    ('Продукты Умного Дома', 'Aqlli uy mahsulotlari'),
    ('Ваш дом — ваше будущее: инновации, созданные', 'Sizning uyingiz — kelajagingiz: qulaylik uchun'),
    ('для комфорта!', 'yaratilgan innovatsiyalar!'),
    ('<h3 class="prod-card__title">Выключатели</h3>', '<h3 class="prod-card__title">Kalitlar</h3>'),
    ('<p class="prod-card__sub">Управляйте светом</p>', '<p class="prod-card__sub">Yorug‘likni boshqaring</p>'),
    ('<h3 class="prod-card__title">Датчики</h3>', '<h3 class="prod-card__title">Sensorlar</h3>'),
    ('<p class="prod-card__sub">Контролируйте дом</p>', '<p class="prod-card__sub">Uyni nazorat qiling</p>'),
    ('<h3 class="prod-card__title">Безопасность</h3>', '<h3 class="prod-card__title">Xavfsizlik</h3>'),
    ('<p class="prod-card__sub">Видеонаблюдение</p>', '<p class="prod-card__sub">Videokuzatuv</p>'),
    ('<h3 class="prod-card__title">Техника</h3>', '<h3 class="prod-card__title">Texnika</h3>'),
    ('<p class="prod-card__sub">Умные девайсы</p>', '<p class="prod-card__sub">Aqlli qurilmalar</p>'),
    ('<h3 class="prod-card__title">Свет</h3>', '<h3 class="prod-card__title">Yorug‘lik</h3>'),
    ('<p class="prod-card__sub">Умное освещение</p>', '<p class="prod-card__sub">Aqlli yoritish</p>'),
    ('<h3 class="prod-card__title">Прочее</h3>', '<h3 class="prod-card__title">Boshqa</h3>'),
    ('<p class="prod-card__sub">Умные устройства</p>', '<p class="prod-card__sub">Aqlli uskunalar</p>'),
    # ---- FAQ ----
    ('Самые важные вопросы и<br />ответы на них', 'Eng muhim savollar va<br />ularga javoblar'),
    ('Сколько стоит установка системы умного дома?', 'Aqlli uy tizimini o‘rnatish qancha turadi?'),
    ('Стоимость установки рассчитывается индивидуально и зависит от площади помещения, количества устройств и выбранных сценариев. Оставьте заявку — наши специалисты бесплатно составят план и рассчитают точную стоимость.',
     'O‘rnatish narxi har bir holatda alohida hisoblanadi va xona maydoni, qurilmalar soni hamda tanlangan ssenariylarga bog‘liq. Ariza qoldiring — mutaxassislarimiz bepul reja tuzib, aniq narxni hisoblab beradi.'),
    ('Могу ли я использовать свои устройства для интеграции в систему умного дома?',
     'O‘z qurilmalarimni aqlli uy tizimiga ulay olamanmi?'),
    ('Да, наша система совместима с большинством популярных устройств. Мы поддерживаем интеграцию с Yandex Алиса, Apple Home и многими другими экосистемами.',
     'Ha, tizimimiz ko‘pchilik mashhur qurilmalar bilan mos keladi. Biz Yandex Alisa, Apple Home va boshqa ko‘plab ekotizimlar bilan integratsiyani qo‘llab-quvvatlaymiz.'),
    ('Какие преимущества предоставляет система умного дома?', 'Aqlli uy tizimi qanday afzalliklar beradi?'),
    ('Удобство, безопасность и экономия. Управление светом, климатом и техникой со смартфона, автоматизация повседневных сценариев, до 10 раз больше экономии электричества и круглосуточный контроль над домом.',
     'Qulaylik, xavfsizlik va tejamkorlik. Yorug‘lik, iqlim va texnikani smartfondan boshqarish, kundalik ssenariylarni avtomatlashtirish, elektr energiyasini 10 barobargacha tejash va uy ustidan tunu-kun nazorat.'),
    # ---- contact ----
    ('Рассчитайте стоимость&nbsp;<span class="grad">установки</span>',
     'O‘rnatish narxini&nbsp;<span class="grad">hisoblang</span>'),
    ('Оставьте номер — наши специалисты свяжутся с вами, бесплатно составят',
     'Raqamingizni qoldiring — mutaxassislarimiz siz bilan bog‘lanib, bepul reja'),
    ('план и рассчитают точную стоимость умного дома под ваш бюджет.',
     'tuzadi va aqlli uyning aniq narxini byudjetingizga moslab hisoblaydi.'),
    ('<span class="contact__channel-label">Позвоните нам</span>',
     '<span class="contact__channel-label">Bizga qo‘ng‘iroq qiling</span>'),
    ('Бесплатная консультация и расчёт — перезвоним в течение рабочего дня.',
     'Bepul konsultatsiya va hisob-kitob — ish kuni davomida qo‘ng‘iroq qilamiz.'),
    ('Заполните форму — и мы свяжемся с вами в ближайшее время.',
     'Formani to‘ldiring — va biz tez orada siz bilan bog‘lanamiz.'),
    ('>Отправить заявку</button>', '>Arizani yuborish</button>'),
    # ---- footer ----
    ('Умный дом под ключ: свет, климат, безопасность и техника — в одном приложении и голосом.',
     'Tayyor aqlli uy: yorug‘lik, iqlim, xavfsizlik va texnika — bitta ilovada va ovoz orqali.'),
    ('<h4 class="footer__heading">Навигация</h4>', '<h4 class="footer__heading">Navigatsiya</h4>'),
    ('© 2025 BMS Smart Home. Все права защищены.', '© 2025 BMS Smart Home. Barcha huquqlar himoyalangan.'),
    ('Умный дом · Узбекистан', 'Aqlli uy · O‘zbekiston'),
    # ---- modal ----
    ('Оставьте свои данные — мы свяжемся с вами в ближайшее время.',
     'Ma’lumotlaringizni qoldiring — biz tez orada siz bilan bog‘lanamiz.'),
    ('>Отправить</button>', '>Yuborish</button>'),
    # ---- shared words (forms + nav). Order: after longer phrases above. ----
    ('Оставить заявку', 'Ariza qoldirish'),
    ('<span class="form__label">Ваше имя</span>', '<span class="form__label">Ismingiz</span>'),
    ('<span class="form__label">Телефон</span>', '<span class="form__label">Telefon</span>'),
    ('placeholder="Иван"', 'placeholder="Aziz"'),
    ('>О Нас<', '>Biz haqimizda<'),
    ('>О нас<', '>Biz haqimizda<'),
    ('>Продукты<', '>Mahsulotlar<'),
    ('>Вопросы<', '>Savollar<'),
    ('>Контакты<', '>Kontaktlar<'),
]

EN = [
    # ---- head / meta ----
    ('<html lang="ru">', '<html lang="en">'),
    ('<title>Умный дом в Ташкенте и Узбекистане | BMS Smart Home</title>',
     '<title>Smart Home in Tashkent and Uzbekistan | BMS Smart Home</title>'),
    ('<meta name="description" content="BMS Smart Home — установка умного дома под ключ в Ташкенте и по Узбекистану. Управление светом, климатом, безопасностью и техникой голосом и в приложении. Бесплатный расчёт: +998 50 577 77 57." />',
     '<meta name="description" content="BMS Smart Home — turnkey smart home installation in Tashkent and across Uzbekistan. Control lighting, climate, security and appliances by voice and app. Free quote: +998 50 577 77 57." />'),
    ('<meta name="keywords" content="умный дом, умный дом Ташкент, умный дом Узбекистан, smart home Uzbekistan, smart home Tashkent, aqlli uy, BMS Smart Home, автоматизация дома, видеонаблюдение Ташкент" />',
     '<meta name="keywords" content="smart home, smart home Tashkent, smart home Uzbekistan, aqlli uy, BMS Smart Home, home automation, CCTV Tashkent, умный дом" />'),
    ('<link rel="canonical" href="https://bmssmart.uz/" />',
     '<link rel="canonical" href="https://bmssmart.uz/en" />'),
    ('<meta property="og:title" content="Умный дом в Ташкенте и Узбекистане — BMS Smart Home" />',
     '<meta property="og:title" content="Smart Home in Tashkent and Uzbekistan — BMS Smart Home" />'),
    ('<meta property="og:description" content="Установка умного дома под ключ. Свет, климат, безопасность и техника — голосом и в приложении. Бесплатный расчёт." />',
     '<meta property="og:description" content="Turnkey smart home installation. Lighting, climate, security and appliances — by voice and app. Free quote." />'),
    ('<meta property="og:url" content="https://bmssmart.uz/" />',
     '<meta property="og:url" content="https://bmssmart.uz/en" />'),
    (OG_LOCALE_RU, OG_LOCALE_EN),
    ('<meta name="twitter:title" content="Умный дом в Ташкенте — BMS Smart Home" />',
     '<meta name="twitter:title" content="Smart Home in Tashkent — BMS Smart Home" />'),
    ('<meta name="twitter:description" content="Установка умного дома под ключ в Узбекистане. Бесплатный расчёт: +998 50 577 77 57." />',
     '<meta name="twitter:description" content="Turnkey smart home installation in Uzbekistan. Free quote: +998 50 577 77 57." />'),
    ('    "description": "Установка систем умного дома под ключ в Ташкенте и по Узбекистану: свет, климат, безопасность, видеонаблюдение и техника.",',
     '    "description": "Turnkey smart home installation in Tashkent and across Uzbekistan: lighting, climate, security, CCTV and appliances.",'),
    # ---- language switcher active state ----
    ('<a class="lang-switch__link is-active" href="/" hreflang="ru">RU</a>',
     '<a class="lang-switch__link" href="/" hreflang="ru">RU</a>'),
    ('<a class="lang-switch__link" href="/en" hreflang="en">EN</a>',
     '<a class="lang-switch__link is-active" href="/en" hreflang="en">EN</a>'),
    ('<a href="/" class="mobile-menu__lang is-active" hreflang="ru">RU</a>',
     '<a href="/" class="mobile-menu__lang" hreflang="ru">RU</a>'),
    ('<a href="/en" class="mobile-menu__lang" hreflang="en">EN</a>',
     '<a href="/en" class="mobile-menu__lang is-active" hreflang="en">EN</a>'),
    # ---- aria labels ----
    ('aria-label="Открыть меню"', 'aria-label="Open menu"'),
    ('aria-label="Позвонить"', 'aria-label="Call"'),
    ('aria-label="Закрыть"', 'aria-label="Close"'),
    ('alt="Приложение умного дома BMS и подключённые устройства"', 'alt="BMS smart home app and connected devices"'),
    # ---- intro ----
    ('Ваш дом становится&nbsp;<span class="grad">умным</span>',
     'Your home becomes&nbsp;<span class="grad">smart</span>'),
    ('Управляйте светом, климатом и безопасностью — голосом,',
     'Control lighting, climate and security — by voice,'),
    ('в&nbsp;приложении и&nbsp;по&nbsp;автоматическим сценариям.',
     'in the&nbsp;app and via&nbsp;automated&nbsp;scenarios.'),
    ('>Войти на сайт</button>', '>Enter the site</button>'),
    ('Записаться на консультацию', 'Book a consultation'),
    ('<span class="intro__scroll-label">Листайте вниз</span>',
     '<span class="intro__scroll-label">Scroll down</span>'),
    # ---- hero ----
    ('<span class="hero__badge">Умный дом под ключ</span>',
     '<span class="hero__badge">Turnkey smart home</span>'),
    ('<h2 class="hero__title">Умный дом</h2>', '<h2 class="hero__title">Smart Home</h2>'),
    ('Управляйте в приложении или голосом.', 'Control via the app or by voice.'),
    ('Создавайте автоматические сценарии', 'Create automated scenarios'),
    ('для собственного комфорта.', 'for your own comfort.'),
    # ---- products ----
    ('Продукты Умного Дома', 'Smart Home Products'),
    ('Ваш дом — ваше будущее: инновации, созданные', 'Your home is your future: innovations'),
    ('для комфорта!', 'created for your comfort!'),
    ('<h3 class="prod-card__title">Выключатели</h3>', '<h3 class="prod-card__title">Switches</h3>'),
    ('<p class="prod-card__sub">Управляйте светом</p>', '<p class="prod-card__sub">Control your lighting</p>'),
    ('<h3 class="prod-card__title">Датчики</h3>', '<h3 class="prod-card__title">Sensors</h3>'),
    ('<p class="prod-card__sub">Контролируйте дом</p>', '<p class="prod-card__sub">Monitor your home</p>'),
    ('<h3 class="prod-card__title">Безопасность</h3>', '<h3 class="prod-card__title">Security</h3>'),
    ('<p class="prod-card__sub">Видеонаблюдение</p>', '<p class="prod-card__sub">Video surveillance</p>'),
    ('<h3 class="prod-card__title">Техника</h3>', '<h3 class="prod-card__title">Appliances</h3>'),
    ('<p class="prod-card__sub">Умные девайсы</p>', '<p class="prod-card__sub">Smart devices</p>'),
    ('<h3 class="prod-card__title">Свет</h3>', '<h3 class="prod-card__title">Lighting</h3>'),
    ('<p class="prod-card__sub">Умное освещение</p>', '<p class="prod-card__sub">Smart lighting</p>'),
    ('<h3 class="prod-card__title">Прочее</h3>', '<h3 class="prod-card__title">More</h3>'),
    ('<p class="prod-card__sub">Умные устройства</p>', '<p class="prod-card__sub">Smart equipment</p>'),
    # ---- FAQ ----
    ('Самые важные вопросы и<br />ответы на них', 'The most important questions<br />and answers'),
    ('Сколько стоит установка системы умного дома?', 'How much does a smart home system cost?'),
    ('Стоимость установки рассчитывается индивидуально и зависит от площади помещения, количества устройств и выбранных сценариев. Оставьте заявку — наши специалисты бесплатно составят план и рассчитают точную стоимость.',
     'The installation cost is calculated individually and depends on the area, the number of devices and the chosen scenarios. Leave a request — our specialists will draw up a plan and calculate the exact cost for free.'),
    ('Могу ли я использовать свои устройства для интеграции в систему умного дома?',
     'Can I integrate my own devices into the smart home system?'),
    ('Да, наша система совместима с большинством популярных устройств. Мы поддерживаем интеграцию с Yandex Алиса, Apple Home и многими другими экосистемами.',
     'Yes, our system is compatible with most popular devices. We support integration with Yandex Alice, Apple Home and many other ecosystems.'),
    ('Какие преимущества предоставляет система умного дома?', 'What benefits does a smart home system provide?'),
    ('Удобство, безопасность и экономия. Управление светом, климатом и техникой со смартфона, автоматизация повседневных сценариев, до 10 раз больше экономии электричества и круглосуточный контроль над домом.',
     'Convenience, security and savings. Control lighting, climate and appliances from your smartphone, automate everyday scenarios, save up to 10× on electricity, and monitor your home around the clock.'),
    # ---- contact ----
    ('Рассчитайте стоимость&nbsp;<span class="grad">установки</span>',
     'Calculate the&nbsp;<span class="grad">installation cost</span>'),
    ('Оставьте номер — наши специалисты свяжутся с вами, бесплатно составят',
     'Leave your number — our specialists will contact you, draw up a plan'),
    ('план и рассчитают точную стоимость умного дома под ваш бюджет.',
     'and calculate the exact smart-home cost for your budget — for free.'),
    ('<span class="contact__channel-label">Позвоните нам</span>',
     '<span class="contact__channel-label">Call us</span>'),
    ('Бесплатная консультация и расчёт — перезвоним в течение рабочего дня.',
     'Free consultation and quote — we’ll call you back within a business day.'),
    ('Заполните форму — и мы свяжемся с вами в ближайшее время.',
     'Fill out the form — and we’ll get in touch shortly.'),
    ('>Отправить заявку</button>', '>Send request</button>'),
    # ---- footer ----
    ('Умный дом под ключ: свет, климат, безопасность и техника — в одном приложении и голосом.',
     'Turnkey smart home: lighting, climate, security and appliances — in one app and by voice.'),
    ('<h4 class="footer__heading">Навигация</h4>', '<h4 class="footer__heading">Navigation</h4>'),
    ('© 2025 BMS Smart Home. Все права защищены.', '© 2025 BMS Smart Home. All rights reserved.'),
    ('Умный дом · Узбекистан', 'Smart Home · Uzbekistan'),
    # ---- modal ----
    ('Оставьте свои данные — мы свяжемся с вами в ближайшее время.',
     'Leave your details — we’ll contact you shortly.'),
    ('>Отправить</button>', '>Send</button>'),
    # ---- shared words ----
    ('Оставить заявку', 'Leave a request'),
    ('<span class="form__label">Ваше имя</span>', '<span class="form__label">Your name</span>'),
    ('<span class="form__label">Телефон</span>', '<span class="form__label">Phone</span>'),
    ('placeholder="Иван"', 'placeholder="John"'),
    ('>О Нас<', '>About<'),
    ('>О нас<', '>About<'),
    ('>Продукты<', '>Products<'),
    ('>Вопросы<', '>FAQ<'),
    ('>Контакты<', '>Contacts<'),
]


def build(name, repl):
    out = SRC
    missing = 0
    for old, new in repl:
        if old not in out:
            missing += 1
            print(f"  [WARN] {name}: source string not found -> {old[:70]!r}")
        out = out.replace(old, new)
    with open(os.path.join(BASE, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    # crude leftover check: any obvious Cyrillic left in VISIBLE content?
    print(f"  {name}: written ({len(out)} bytes, {missing} missing replacements)")


build("index-uz.html", UZ)
build("index-en.html", EN)
print("build_i18n: done")
