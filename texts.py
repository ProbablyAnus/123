from config import (CHANNEL_EXISTS, CHANNEL_URL, DISCOUNT_ACTIVE_HOURS,
                    PROJECT_NAME, REFERRAL_BONUS_PERCENTAGES, RENEWAL_PRICES,
                    SUPPORT_CHAT_URL, USERNAME_BOT)
## new file
PAYMENT_OPTIONS = [{'text': f'{price} RUB', 'callback_data': f'amount|{price}'} for price in RENEWAL_PRICES.values()]  #устар.

# Текст главного меню
WELCOME_TEXT = (
    f"<b>{{emoji:5776233299424843260}} Добро пожаловать в свободный интернет с {PROJECT_NAME}</b>\n\n"
    "<blockquote>"
    "<b>Для использования сервиса Вам не нужно нигде регистрироваться, просто подключите подписку и начните пользоваться VPN.</b>\n"
    "</blockquote>\n"
    "<i>Попробуй наш VPN совершенно бесплатно 👇</i>"
)

# Описание сервиса
def get_about_vpn(bot_version: str):
    return (
        "<b>{emoji:5220053623211305785} Почему стоит выбрать именно наш VPN?</b>\n\n"

        "{emoji:5258079378159453410} <b>Скорость</b>\n"
        "Обеспечиваем стабильное и быстрое соединение для комфортного использования.\n\n"

        "{emoji:5348239232852836489} <b>Простая настройка</b>\n"
        "У нас есть подробные инструкции и поддержка для быстрого подключения на различных устройствах.\n\n"

        "{emoji:5454310635707853545} <b>Лучшие условия</b>\n"
        "У нас есть различные тарифные планы, чтобы вы могли выбрать оптимальный вариант для своих нужд.\n\n"

        "{emoji:5453965363286925977} <b>Поддержка устройств</b>\n"
        "Вы можете подключать несколько устройств одновременно без дополнительных затрат и использовать VPN на Windows, macOS, Linux, iOS, Android, а также на телевизорах.\n\n"
    )

# Инструкции по подключению
CHOOSE_DEVICE_TEXT = "📲💻📺 <b>Выберите устройство, которое хотите подключить:</b>"
INSTRUCTION_PC = (
    "<b>🖥 Инструкция по подключению Windows:</b>\n\n"
    "1. Скачайте и установите приложение по кнопке ниже\n"
    "2. Нажмите кнопку «Подключить» и откройте через приложение\n"
    "3. Наслаждайтесь безопасным интернетом 🌐"
)

INSTRUCTION_MACOS = (
    "<b>🖥 Инструкция по подключению MacOS:</b>\n\n"
    "1. Скачайте и установите приложение по кнопке ниже\n"
    "2. Нажмите кнопку «Подключить» и откройте через приложение\n"
    "3. Наслаждайтесь безопасным интернетом 🌐"
)

INSTRUCTIONS = (
    "📋 <b>Инструкции по использованию вашей подписки:</b>\n\n"
    "1. 📱 <b>Скачайте приложение для вашего устройства:</b>\n"
    "   - 🤖 <b>Для Android:</b> <a href='https://play.google.com/store/apps/details?id=com.v2raytun.android&hl=ru'>V2RayTun</a>\n"
    "   - 🍎 <b>Для iPhone:</b> <a href='https://apps.apple.com/ru/app/v2raytun/id6476628951'>V2RayTun</a>\n"
    "   - 💻 <b>Для Windows:</b> <a href='https://github.com/hiddify/hiddify-next/releases/download/v2.5.7/Hiddify-Windows-Setup-x64.exe'>Hiddify Next</a>\n\n"
    "2. 🔑 <b>Скопируйте предоставленную ссылку</b>, которую вы получили ранее.\n\n"
    "3. 📲 <b>Откройте приложение и нажмите на плюсик сверху справа.</b>\n\n"
    "4. 📋 <b>Выберите 'Вставить из буфера обмена' для добавления подписки.</b>\n\n"
    f"💬 Если у вас возникнут вопросы, не стесняйтесь обращаться в <a href='{SUPPORT_CHAT_URL}'>поддержку</a>."
)

SUBSCRIPTION_DESCRIPTION = """\
<b>Ваша подписка:</b>
<code>{key_link}</code>

<b>Подключите свое мобильное устройство в несколько простых шагов</b>
🍏 <b>Для iPhone:</b>
<blockquote>
- Нажмите кнопку 🍏Cкачать
- Скачайте наше приложение, установите его
- Вернитесь в бота, нажмите кнопку 🍏Подключить
- Ваша подписка добавится в приложение, включите
Приятного пользования!
</blockquote>
🤖 <b>Для Android:</b>
<blockquote>
- Нажмите кнопку 🤖Cкачать
- Скачайте наше приложение, установите его
- Вернитесь в бота, нажмите кнопку 🤖Подключить
- Ваша подписка добавится в приложение, включите
Приятного пользования!
</blockquote>
"""

CONNECT_TV_TEXT = (
    "<b>1.</b> Скачайте приложение из Google Play на ваш телевизор: \n"
    "<a href='https://play.google.com/store/apps/details?id=com.vpn4tv.hiddify'>VPN4TV</a>\n"
    "<b>Или</b> скачайте файл напрямую: \n"
    "<a href='https://vpn4tv.com/download/vpn4tv.apk'>VPN4TV APK</a>, чтобы установить приложение с флешки.\n\n"
    "<b>2.</b> Установите приложение.\n\n"
    "<i>После установки приложения, нажмите кнопку 'Продолжить' ниже 👇</i>"
)

SUBSCRIPTION_DETAILS_TEXT = (
    "<b>1.</b> Откройте приложение <b>VPN4TV</b> на вашем устройстве.\n"
    "<b>2.</b> Используйте камеру вашего телефона для сканирования QR-кода, который вы получили.\n"
    "<b>3.</b> Отправьте ссылку вашей подписки в бота.\n\n"
    "🔗 <b>Ваша ссылка:\n\n</b> <code>{subscription_link}</code>\n\n"
    "<i>Для более подробной инструкции воспользуйтесь кнопкой ниже:</i>"
)

IOS_DESCRIPTION_TEMPLATE = (
    "🔑 <b>Ваша подписка:</b>\n\n"
    "<code>{key_link}</code>\n\n"
    "📲 <b>Инструкция по подключению (iPhone):</b>\n\n"
    "1. Скачайте приложение по кнопке ниже\n"
    "2. Нажмите кнопку «Подключить» и откройте через приложение\n"
    "3. Наслаждайтесь безопасным интернетом 🌐"
)

ANDROID_DESCRIPTION_TEMPLATE = (
    "🔑 <b>Ваша подписка:</b>\n\n"
    "<code>{key_link}</code>\n\n"
    "🤖 <b>Инструкция по подключению (Android):</b>\n\n"
    "1. Установите приложение по кнопке ниже\n"
    "2. Нажмите кнопку «Подключить»\n"
    "3. Наслаждайтесь безопасным интернетом 🌐"
)


# Тексты профилей
def profile_message_send(username, tg_id, balance_txt, key_count):
    profile_message = (
        f"{{emoji:5904630315946611415}} <b>Ваш ID:</b> <code>{tg_id}</code>\n"
        f"{{emoji:5769126056262898415}} <b>Баланс:</b> {balance_txt}\n\n"
    )

    return profile_message


ADD_SUBSCRIPTION_HINT = (
    "{emoji:6032742198179532882} Нажмите кнопку Купить подписку, "
    "чтобы настроить VPN-подключение"
)

# Тексты оплаты

PLAN_SELECTION_MSG = (
    "{{emoji:5776233299424843260}} <b>Выбор тарифа для подключения к Gross VPN</b>\n\n"
    "{{emoji:5938539885907415367}} Без ограничений по скорости\n\n"
    "{{emoji:5776233299424843260}} <b>Доступные страны:</b>\n"
    "├ 🇳🇱 Нидерланды\n"
    "├ 🇫🇮 Финляндия\n"
    "├ 🇵🇱 Польша\n"
    "├ 🇮🇹 Италия\n"
    "├ 🇩🇪 Германия\n"
    "├ 🇸🇪 Швеция\n"
    "├ 🇬🇧 Великобритания\n"
    "└ 🇯🇵 Япония\n"
)
PAYMENT_SUCCESS_MESSAGE = "Ваш баланс успешно пополнен на {amount} .{cashback_text} Спасибо за оплату!"
AMOUNT_TEXT = "Выберите сумму пополнения:"
PAYMENT_METHODS_MSG = (
    "💸 <b>Выберите удобный способ пополнения баланса:</b>\n"
    "<blockquote>"
    "• Быстро и безопасно\n"
    "• Поддержка разных платежных систем\n"
    "• Моментальное зачисление средств 🚀\n"
    "</blockquote>"
)
BALANCE_MANAGEMENT_TEXT = "<b>Управление вашим балансом 💰</b>\n\nВаш баланс: {balance}"
BALANCE_HISTORY_HEADER = "📊 <b>Последние 3 операции с балансом:</b>\n\n"
DEFAULT_PAYMENT_MESSAGE = "Вы выбрали пополнение на {amount} . Перейдите по ссылке для оплаты:"
DEFAULT_PAYMENT_TITLE = "Пополнение баланса"
ENTER_SUM = "Пожалуйста, введите сумму пополнения."
YOOMONEY_FAST_PAY_MSG = "💳 Для оплаты подписки на сумму <b>{amount}</b> нажмите кнопку ниже:"
CRYPTOBOT_DESCRIPTION = "Пополнение на {amount}"
WATA_RU_DESCRIPTION = "💳 Оплата через WATA (карты РФ). Быстрое и безопасное пополнение баланса."
WATA_SBP_DESCRIPTION = "🏦 Оплата через WATA (СБП). Моментальное зачисление через Систему Быстрых Платежей."
WATA_INT_DESCRIPTION = "🌍 Оплата через WATA (международные карты). Для пользователей за пределами РФ."

WATA_PAYMENT_MESSAGE = "Вы выбрали пополнение на {amount} рублей через WATA. Перейдите по ссылке для оплаты:"
WATA_PAYMENT_TITLE = "Пополнение баланса через WATA"
WATA_PAYMENT_SUCCESS = "Ваш баланс успешно пополнен через WATA на {amount} руб. Спасибо за оплату!"
WATA_PAYMENT_DECLINED = "❌ Оплата через WATA не прошла. Попробуйте другой способ или обратитесь в поддержку."
WATA_PAYMENT_PENDING = "⏳ Ожидание подтверждения оплаты через WATA..."
WATA_PAYMENT_ERROR = "Произошла ошибка при создании платежа через WATA. Попробуйте позже."

FAST_PAY_NOT_ENOUGH = "💳 К оплате {amount}"
FAST_PAY_CHOOSE_CURRENCY = "Выберите валюту платежа:"
FAST_PAY_CHOOSE_PROVIDER = "Выберите платёжную систему:"

# KassaAI
KASSAI_CARDS_DESCRIPTION = "💳 Оплата картами РФ через KassaAI"
KASSAI_SBP_DESCRIPTION = "🏦 Оплата через СБП (Система быстрых платежей) KassaAI"
KASSAI_PAYMENT_MESSAGE = "💰 К оплате: {amount}\n\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате"
KASSAI_PAYMENT_TITLE = "Пополнение баланса VPN"


# Heleket
HELEKET_CRYPTO_DESCRIPTION = "₿ Оплата криптовалютами через Heleket"
HELEKET_PAYMENT_MESSAGE = "💰 К оплате: {amount} \n\n₿ Оплата криптовалютой через Heleket\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате"
HELEKET_PAYMENT_TITLE = "Пополнение баланса VPN"



# Тексты управления ключами
CREATING_CONNECTION_MSG = ( "{emoji:5891211339170326418} Пожалуйста, подождите, создаем вам подключение..."
)
SELECT_TARIFF_PLAN_MSG = (
"{emoji:5776233299424843260} <b>Выбор тарифа для подключения к Gross VPN</b>\n\n"
"{emoji:5938539885907415367} Без ограничений по скорости\n\n"
"{emoji:5776233299424843260} <b>Доступные страны:</b>\n"
"├ 🇳🇱 Нидерланды\n"
"├ 🇫🇮 Финляндия\n"
"├ 🇵🇱 Польша\n"
"├ 🇮🇹 Италия\n"
"├ 🇩🇪 Германия\n"
"├ 🇸🇪 Швеция\n"
"├ 🇬🇧 Великобритания\n"
"└ 🇯🇵 Япония\n"
)

INSUFFICIENT_FUNDS_MSG = "💳 Недостаточно средств. Для продолжения необходимо пополнить баланс на {required_amount}."
SELECT_COUNTRY_MSG = "🌍 Пожалуйста, выберите страну для вашего ключа:"
NO_SUBSCRIPTIONS_MSG = "<b>🔑 У вас пока нет подписок.</b>\n\nВы можете создать новую подписку для подключения устройств."
FROZEN_SUBSCRIPTION_MSG = "Подписка заморожена.\nДата истечения будет обновлена после разморозки."
UNFREEZE_SUBSCRIPTION_CONFIRM_MSG = "Хотите включить (разморозить) подписку?\n\nПосле включения доступа трафик и время снова начнут расходоваться."
SUBSCRIPTION_UNFROZEN_MSG = "✅ Подписка успешно включена.\n\nТеперь трафик и время подписки будут расходоваться."
FREEZE_SUBSCRIPTION_CONFIRM_MSG = "Вы можете заморозить (отключить) свою подписку на любой удобный срок, если временно не будете пользоваться VPN. Включить обратно можно будет в этом же меню.\n\n<b>Вы уверены, что хотите заморозить подписку?</b>"
SUBSCRIPTION_FROZEN_MSG = "✅ Подписка успешно заморожена.\n\nЧтобы включить обратно, зайдите в меню ключа и нажмите «Включить подписку»."
DELETE_KEY_CONFIRM_MSG = "<b>Вы уверены, что хотите удалить ключ?</b>"
KEY_DELETED_MSG_SIMPLE = "Ключ успешно удален."
INSUFFICIENT_FUNDS_RENEWAL_MSG = "💳 Недостаточно средств. Пополните баланс на {required_amount}."
SUBSCRIPTION_INFO_TEXT = "📄 Подписка: {email} — {time_left}"
HAPP_ANNOUNCE = "↖️Бот | {subscription_info} | Поддержка↗️"
V2RAYTUN_ANNOUNCE = "🔑 Выберите сервер ⬇️ | 💬 Поддержка ➡️"
HIDDIFY_PROFILE_TITLE = "{project_name}\n📄 Подписка: {key_info}"
KEYS_HEADER = "<b>🔑 Список ваших подписок:</b>\n\n<blockquote>"
KEYS_FOOTER = "</blockquote>\n\n<i>Нажмите на ✏️, чтобы переименовать подписку.</i>"
RENAME_KEY_PROMPT = "✏️ Введите новое имя подписки (до 10 символов):"
DAYS_LEFT_MESSAGE = "<b>🕒 Статус подписки:</b>\n🔴 Истекла"

# Тексты подписок и ключей
KEY_MESSAGE = "📋 <b>Ваша подписка:\n\n</b> <code>{}</code>\n\n"

INSTRUCTIONS_TRIAL = (
    "📲 <b>Подключите устройство</b> через кнопку ниже — выберите вашу платформу (телефон, ТВ, ПК и т.д.) и следуйте простой инструкции.\n\n"
    "💬 Если у вас возникнут вопросы, не стесняйтесь обращаться в <a href='{SUPPORT_CHAT_URL}'>поддержку</a>."
)


def key_message_success(
    connection_link,
    tariff_name: str = "",
    traffic_limit: int = 0,
    device_limit: int = 0,
    subgroup_title: str = "",
):
    key_message = (
        "{emoji:5341350410252723241} <b>Подписка успешно создана</b>\n\n"
        "{emoji:6028171274939797252} <b>Ваш ключ:</b>\n"
        f"<code>{connection_link}</code>\n\n"
    )

    tariff_lines = []

    if subgroup_title and subgroup_title.strip():
        tariff_lines.append(
            f"{{emoji:5257969839313526622}} Группа: {subgroup_title}"
        )

    if tariff_name:
        tariff_lines.append(
            f"{{emoji:5258419835922030550}} Тариф: {tariff_name}"
        )

    if traffic_limit is not None and traffic_limit > 0:
        tariff_lines.append(
            f"{{emoji:5258330865674494479}} Трафик: {traffic_limit} ГБ"
        )

    if device_limit is not None and device_limit > 0:
        tariff_lines.append(
            f"{{emoji:5776424837786374634}} Лимит устройств: {device_limit}"
        )

    if tariff_lines:
        key_message += (
            "{emoji:5884479287171485878} <b>Тариф подписки:</b>\n"
            "<blockquote>"
            + "\n".join(tariff_lines)
            + "\n</blockquote>\n\n"
        )

    key_message += (
        "{emoji:5258096772776991776} Подключите VPN по кнопке ниже.\n"
        "Выберите вашу платформу и следуйте инструкции.\n\n"
        '{emoji:6034831751308644168} Если возникнут вопросы, '
        'напишите в поддержку <a href="https://t.me/grosshelper">GrossHelper</a>.'
    )

    return key_message



def key_message(
    key,
    formatted_expiry_date,
    days_left_message,
    server_name,
    country=None,
    hwid_count: int = 0,
    tariff_name: str = "",
    traffic_limit: int = 0,
    device_limit: int = 0,
    subgroup_title: str = "",
    is_remnawave: bool = False,
    remna_used_gb: float | None = None
):
    response_message = (
        f"🔑 <b>Ваша подписка:</b>\n\n"
        f"<code>{key}</code>\n\n"
    )

    response_message += (
        f"<blockquote>{days_left_message}\n"
        f"Истекает: {formatted_expiry_date}</blockquote>\n\n"
    )

    if country:
        response_message += f"🌍 <b>Локация:</b> {country}\n"

    if device_limit is not None and device_limit > 0 and hwid_count > 0:
        response_message += f"\n📱 <b>Вы подключили:</b> {hwid_count}\n\n"

    tariff_lines = []
    if subgroup_title and subgroup_title.strip():
        tariff_lines.append(f"📁 Группа: {subgroup_title}")
    if tariff_name:
        tariff_lines.append(f"🕒 Тариф: {tariff_name}")
    traffic = traffic_limit if traffic_limit is not None else 0
    devices = device_limit if device_limit is not None else 0
    if traffic > 0:
        tariff_lines.append(f"📊 Трафик: {traffic} ГБ")
    if is_remnawave and traffic > 0 and remna_used_gb is not None:
        tariff_lines.append(f"📉 Израсходовано: {remna_used_gb} ГБ / {traffic} ГБ")
    if devices > 0:
        tariff_lines.append(f"📱 Лимит устройств: {devices}")
    if tariff_lines:
        response_message += "📦 Тариф подписки:" + "<blockquote>" + "\n".join(tariff_lines) + "\n</blockquote>\n"

    response_message += "\n<i>Подключите свое устройство по кнопкам ниже👇</i>"
    return response_message


ROUTER_MESSAGE = (
    "🔑 <b>Ваш ключ для роутера:</b>\n\n"
    "{subscription_link}\n\n"
    "📡 Подключите роутер по следующей инструкции."
)



# Уведомления о подписках и ключах
KEY_NOT_FOUND_MSG = "🔍 Подписка не найдена."
KEY_DELETED_MSG = (
    "Ваша подписка {email} была удалена, так как вы не продлили её действие.\n\n"
    "Перейдите в личный кабинет и получите новую!"
)
KEY_EXPIRED_DELAY_MSG = (
    "⚠️ Ваша подписка {email} истекла.\n\n"
    "Если вы не продлите её, она будет удалена через {time_formatted}."
)
KEY_EXPIRED_NO_DELAY_MSG = (
    "⚠ Ваша подписка {email} истекла!\n\n"
    "Продлите доступ, чтобы возобновить услуги."
)

KEY_CANNOT_RENEW_CURRENT = (
    "<b>Уведомление по подписке {email}:</b>\n\n"
    "⚠️ <b>Ваш индивидуальный или пробный тариф скоро закончится.</b>\n"
    "Выберите актуальный тариф, чтобы продолжить использование сервиса.\n\n"
    "Статус подписки:\n"
    "<blockquote>{hours_left_formatted}\n"
    "Дата окончания: {formatted_expiry_date}</blockquote>\n"
    "Тариф:\n"
    "<blockquote><b>{tariff_name}</b>{tariff_details}</blockquote>\n\n"
    "<i>Успейте продлить выгодно, при истечении подписки доступ прекратится 👇</i>"
)

KEY_EXPIRY = (
    "<b>Уведомление по подписке {email}:</b>\n\n"
    "Статус подписки:\n"
    "<blockquote>{hours_left_formatted}\n"
    "Дата окончания: {formatted_expiry_date}</blockquote>\n"
    "Тариф:\n"
    "<blockquote><b>{tariff_name}</b>{tariff_details}</blockquote>\n\n"
    "<i>Успейте продлить выгодно, при истечении подписки доступ прекратится 👇</i>"
)


def get_renewal_message(
    tariff_name: str = "",
    traffic_limit: int = 0,
    device_limit: int = 0,
    expiry_date: str = "",
    subgroup_title: str = "",
) -> str:
    response_message = (
        "{emoji:6023940002008799618} Ваша подписка была успешно продлена"
    )

    tariff_lines = []

    if subgroup_title and subgroup_title.strip():
        tariff_lines.append(
            f"{{emoji:5257969839313526622}} Группа: {subgroup_title}"
        )

    if tariff_name:
        tariff_lines.append(
            f"{{emoji:5258419835922030550}} Тариф: {tariff_name}"
        )

    if traffic_limit is not None and traffic_limit > 0:
        tariff_lines.append(
            f"{{emoji:5776424837786374634}} Трафик: {traffic_limit} ГБ"
        )

    if device_limit is not None and device_limit > 0:
        tariff_lines.append(
            f"{{emoji:5776424837786374634}} Лимит устройств: {device_limit}"
        )

    if tariff_lines:
        response_message += (
            "\n\n{emoji:5258105663359294787} Информация о тарифе:"
            "<blockquote>"
            + "\n".join(tariff_lines)
            + "\n</blockquote>"
        )

    if expiry_date:
        response_message += (
            f"\n\n{{emoji:5258419835922030550}} Подписка продлена до {expiry_date}"
        )

    return response_message
        


# Уведомления о канале и подписке
SUBSCRIPTION_REQUIRED_MSG = f"Пожалуйста, подпишитесь на обязательные каналы и нажмите кнопку ниже."
NOT_SUBSCRIBED_YET_MSG = "Вы еще не подписаны на канал!"
SUBSCRIPTION_CONFIRMED_MSG = "Подписка подтверждена!"
SUBSCRIPTION_CHECK_ERROR_MSG = "Ошибка проверки подписки, повторите попытку"

# Специальные уведомления
TRIAL_INACTIVE_FIRST_MSG = (
    "👋 <b>Привет, {display_name}!</b>\n\n"
    "<blockquote>"
    "🎉 У тебя есть бесплатный пробный период на {trial_time_formatted}!\n"
    "Не упусти возможность попробовать наш VPN прямо сейчас.\n"
    "</blockquote>"
    "Нажми на кнопку ниже, чтобы активировать пробный доступ! 👇"
)
TRIAL_INACTIVE_BONUS_MSG = (
    "<b>{display_name}</b>, у нас для тебя подарок! 🎁\n\n"
    "<blockquote>"
    "Мы добавили тебе +{extra_days_formatted} к пробному периоду!\n"
    "Теперь у тебя есть еще шанс протестировать наш VPN целых {total_days_formatted}!\n"
    "</blockquote>"
    "Нажми на кнопку ниже, чтобы активировать доступ с бонусом +{extra_days_formatted}! 👇"
)
ZERO_TRAFFIC_MSG = (
    "⚠ <b>Ваша VPN-подписка {email} активна, но трафик не используется.</b>\n\n"
    "<blockquote>Если у вас возникли сложности с подключением, "
    "нажмите кнопку ниже, чтобы связаться с поддержкой.</blockquote>\n\n"
    "🛠 Мы поможем вам разобраться! 💡"
)

FALLBACK_MESSAGE = (
    "🤖 <b>Я не понял команду.</b>\n\n"
    "<b>Откройте личный кабинет или напишите в поддержку.</b>"
)



## Капча
CAPTCHA_EMOJIS = {
    "🐶": "собакой",  # Собака
    "🐱": "кошкой",  # Кошка
    "🐭": "мышью",  # Мышь
    "🐹": "хомяком",  # Хомяк
    "🐰": "кроликом",  # Кролик
    "🦊": "лисой",  # Лиса
    "🐻": "медведем",  # Медведь
    "🐼": "пандой",  # Панда
    "🐨": "коалой",  # Коала
    "🐯": "тигром",  # Тигр
    "🦁": "львом",  # Лев
    "🐮": "коровой",  # Корова
    "🐷": "свиньей",  # Свинья
    "🐸": "лягушкой",  # Лягушка
    "🐵": "обезьяной",  # Обезьяна
}

# Тексты реферальной программы
def get_referral_link(user_id):
    return f"https://t.me/{USERNAME_BOT}?start=referral_{user_id}"

INVITE_TEXT_NON_INLINE = "\nПриглашаю тебя пользоваться действительно быстрым VPN вместе:\n\n{referral_link}"

INVITE_MESSAGE_TEMPLATE = (
    "👥 <b>Ваша реферальная ссылка:</b>\n\n"
    "<code>{referral_link}</code>\n\n"
    "🤝 <i>Приглашайте друзей и получайте крутые бонусы на каждом уровне! 💰</i>\n\n"
    "🏆 <b>Бонусы за приглашения:</b>\n"
    "<blockquote>{bonuses_block}\n</blockquote>\n"
    "📊 <b>Статистика приглашений:</b>\n"
    "👥 Всего приглашено: {total_referrals} человек\n\n"
    "📈 <b>Детальная статистика по уровням:</b>\n"
    "<blockquote>{details_block}\n</blockquote>\n"
    "💰 <b>Общий бонус от рефералов:</b> {total_referral_bonus}"
)

REFERRAL_SUCCESS_MSG = "Вы стали рефералом пользователя с ID {referrer_tg_id}"
NEW_REFERRAL_NOTIFICATION = "🎉 Ваш реферал {referred_id} успешно зарегистрировался!"

TOP_REFERRALS_TEXT = (
    "Здесь можно увидеть топ людей, которые пригласили наибольшее количество рефералов в сервис.\n\n"
    "<blockquote>{personal_block}</blockquote>\n\n"
    "<b>🏆 Топ-5 пригласивших:</b>\n\n"
    "<blockquote>{rows}</blockquote>"
)

REFERRAL_OFFERS = [
    {
        "title": "🎁 Бесплатный VPN на {trial_time_formatted}",
        "description": "✨ Надежный VPN сервис бесплатно для тебя!",
        "message": "✅ Попробуй наш VPN сервис бесплатно на {trial_time_formatted}!\n⚡️ Быстрое подключение\n🔒 Безопасный доступ",
    },
    {
        "title": "🚀 Быстрый и безопасный VPN",
        "description": "🛡 Безопасный доступ к любым сайтам и сервисам",
        "message": "🌐 Открой для себя безграничный доступ к любым сайтам!\n⭐️ Попробуй {trial_time_formatted} бесплатно",
    },
    {
        "title": "🔒 Защищенный интернет",
        "description": "🔐 Безопасный доступ к сети без ограничений и блокировок",
        "message": "🛡 Защити свои данные и получи свободный доступ к интернету!\n✨ {trial_time_formatted} бесплатного тестового периода",
    },
]

# Тексты подарков
def get_gift_link(user_id, gift_id):
    return f"https://t.me/{USERNAME_BOT}?start=gift_{gift_id}"

SHARE_TEXT_TEMPLATE = (
    "🎁 Вам подарили VPN на <b>{months_text}</b>!\n\n"
    "📅 Доступно до: {expiry_time}\n\n"
    "🔗 <a href='{gift_link}'>Получить подарок</a>"
)

SHARE_TEXT_TEMPLATE_NOT_INLINE = (
    "🎁 Дарю тебе VPN на {months_text}!\n\n"
    "📅 Доступно до: {expiry_time}\n\n"
    "🔗 Чтобы получить, перейди по этой ссылке: {gift_link}"
)

def get_gift_confirmation_text(duration_text: str, price: int) -> str:
    return (
        f"<b>Подтверждение подарка:</b>\n"
        f"Подписка на <b>{duration_text}</b>\n"
        f"Стоимость: <b>{price} рублей</b>\n\n"
        "Подтвердите дарение подписки."
    )

GIFT_CHOICE = "<b>Выберите срок подписки для подарка:</b>"

GIFT_ITEM_TEMPLATE = (
    "🎁 <b>Подарок на {months}.</b>\n"
    "🕓 Истекает: <code>{expiry_time}</code>\n"
    "👤 Получатель: {recipient}\n"
    "🕒 Тариф: {tariff_name}\n"
    "✅ Использован: {is_used}\n"
    "<blockquote>{gift_link}</blockquote>\n\n"
)

MY_GIFT_MENU = "<b>Ваши подарки:</b>\n\n"

GIFTS_ABOUT = "<b>Дарите подарки и следите, чтобы они дошли до адресата! 🎄</b>"

GIFT_ALREADY_USED_OR_NOT_EXISTS_MSG = "Этот подарок уже был использован или не существует."

NO_GIFTS = "У вас нет подарков."

GIFT_DELETE = "Подарок удалён."
GIFT_ACTIVATED_TEXT = "🎉 Ваш подарок на {months} {months_text} активирован!"


# Тексты купонов
COUPON_INPUT_PROMPT = (
    "<b>🎫 Введите код купона:</b>\n\n"
    "📝 Пожалуйста, введите действующий код купона, который вы хотите активировать. 🔑"
)
COUPON_NOT_FOUND_MSG = (
    "<b>❌ Купон не найден</b> или его использование ограничено.\n🔒 Пожалуйста, проверьте код и попробуйте снова. 🔍"
)
COUPON_ALREADY_USED_MSG = (
    "<b>❌ Вы уже активировали этот купон.</b> 🚫 Купоны могут быть активированы только один раз. 🔒"
)
COUPONS_DAYS_MESSAGE = (
                "<b>🔑 Выберите подписку для продления:</b>\n\n<blockquote>"
            )

COUPON_DAYS_ACTIVATED_MSG = (
    "✅ Купон активирован, подписка <b>{alias}</b> продлена на {days}⏳ до {expiry}📆."
)

FASTFLOW_COUPON_APPLIED_TEMPLATE = (
    "✅ Купон <code>{code}</code> — <b>{percent}%</b>\n\n"
    "<blockquote>— Цена: <b>{old_price}</b>\n— Скидка: <b>{discount}</b>\n— Итог: <b>{new_price}</b></blockquote>"
)

# Тексты капчи
CAPTCHA_PROMPT_MSG = "🔒 Для подтверждения, что вы не робот, выберите кнопку с {correct_text}"


# Тексты рассылок горячих лидов
HOT_LEAD_MESSAGE = (
    "🔥 <b>«Хороший сервис не забывается.»</b>\n\n"
    "Вы уже были с нами — значит, знаете, как удобно и стабильно работает подключение.\n\n"
    "📉 Сейчас у вас нет активной подписки, но только для вас мы сохранили <b>специальные условия</b> — "
    "вернитесь и получите тариф со скидкой!\n\n"
    f"⏳ <b>Скидка действует {DISCOUNT_ACTIVE_HOURS} часов</b>. Повторное подключение — в один клик 👇"
)

HOT_LEAD_FINAL_MESSAGE = (
    "⚡️ <b>Последний шанс!</b>\n\n"
    "Вы так и не активировали подписку — поэтому мы приготовили для вас <b>ещё более выгодный тариф</b>.\n\n"
    f"🔥 <b>Эксклюзивная скидка доступна только {DISCOUNT_ACTIVE_HOURS} часов</b> с момента получения этого сообщения.\n\n"
    "👉 Нажмите ниже, чтобы воспользоваться последней возможностью со скидкой!"
)
DISCOUNT_TARIFF = "<b>🔥 Выберите тариф со скидкой:</b>"
DISCOUNT_TARIFF_MAX = "⚡ <b>Выберите тариф с максимальной скидкой:</b>"

HOT_LEAD_LOST_OPPORTUNITY = (
    "💨 <b>Срок действия скидки истёк</b>\n\n"
    "Похоже, вы немного опоздали — специальное предложение больше недоступно.\n"
    "Но не стоит расстраиваться! 🎯 Мы регулярно готовим новые акции и бонусы специально для вас.\n\n"
    "📲 Следите за обновлениями в боте — в следующий раз вы точно успеете!"
)

# Тексты скидочных тарифов
DISCOUNT_OFFER_MESSAGE = (
    "\n\n🎯 <b>Эксклюзивное предложение</b>\n\n"
    "<blockquote>"
    "{offer_text}"
    "</blockquote>\n"
    "⏳ <b>Предложение действительно только {time_left}</b>\n\n"
    "👉 Успейте воспользоваться специальными условиями прямо сейчас!"
)

DISCOUNT_OFFER_STEP2 = (
    "💎 <b>Специальные тарифы для вас</b>\n\n"
    "<blockquote>"
    "🚀 Доступ к эксклюзивным предложениям уже открыт!"
    "</blockquote>\n"
    "⏰ Не откладывайте — выгодные условия ограничены по времени."
)

DISCOUNT_OFFER_STEP3 = (
    "⚡️ <b>Максимально выгодные тарифы</b>\n\n"
    "<blockquote>"
    "🔥 Только для вас доступны VIP-предложения с максимальной скидкой."
    "</blockquote>\n"
    "👉 Выберите тариф и подключите его в один клик!"
)


## Текста конфигуратора тарифов

UNLIMITED_DEVICES_LABEL = "безлимит устройств"
UNLIMITED_TRAFFIC_LABEL = "безлимит трафика"
DEFAULT_LIMIT_LABEL = "по умолчанию"

CONFIG_SCREEN_TEMPLATE = (
    "📌 <b>Настройка тарифа</b>\n\n"
    "<b>Базово:</b>\n"
    "<blockquote>{base}</blockquote>\n"
    "<b>Сейчас:</b>\n"
    "<blockquote>{choice}</blockquote>\n"
    "💰 К оплате: <b>{price}</b>\n\n"
    "При необходимости измените параметры ниже и подтвердите оплату."
)
DOWNGRADE_WARNING_TEXT = (
    "⚠️ Вы собираетесь понизить условия подписки.\n\n"
    "Тариф: <b>{tariff_name}</b>\n"
    "<blockquote>"
    "Текущие параметры: {current_devices_label}, {current_traffic_label}\n"
    "Новый набор: {new_devices_label}, {new_traffic_label}"
    "</blockquote>\n"
    "💳 Стоимость со следующего месяца: <b>{total_price_text}</b>\n\n"
    "Новые условия вступят в силу со следующего месяца.\n"
    "Подтвердить изменение?"
)

ADDONS_TITLE_TEMPLATE = "📌 <b>Расширение подписки</b>: {tariff_name}"
ADDONS_CURRENT_HEADER_TEXT = "<b>Текущие параметры:</b>"
ADDONS_NEW_CHOICE_BOTH_TEMPLATE = (
    "<b>Новый набор:</b>\n"
    "<blockquote>{new_devices_label}, {new_traffic_label}</blockquote>\n\n"
)
ADDONS_NEW_CHOICE_DEVICES_TEMPLATE = (
    "<b>Новый набор:</b>\n"
    "<blockquote>{new_devices_label}</blockquote>\n\n"
)
ADDONS_NEW_CHOICE_TRAFFIC_TEMPLATE = (
    "<b>Новый набор:</b>\n"
    "<blockquote>{new_traffic_label}</blockquote>\n\n"
)
ADDONS_PRICE_TOTAL_TEMPLATE = "💰 Стоимость нового набора: <b>{total_price_text}</b>"
ADDONS_PRICE_EXTRA_TEMPLATE = "➕ Доплата за расширение: <b>{extra_price_text}</b>"
ADDONS_HINT_BOTH_OPTIONS_TEXT = "Выберите нужные параметры и подтвердите покупку."
ADDONS_HINT_SINGLE_OPTION_TEXT = "Выберите нужный параметр и подтвердите покупку."

ADDONS_PACK_TITLE_TEMPLATE = "📌 <b>Расширение подписки «{tariff_name}»</b>"
ADDONS_PACK_CURRENT_DEVICES_TEMPLATE = "🧩 Текущий лимит устройств: <b>{value}</b>"
ADDONS_PACK_CURRENT_TRAFFIC_TEMPLATE = "📡 Текущий лимит трафика: <b>{value}</b>"
ADDONS_PACK_SELECTED_DEVICES_TEMPLATE = "👥 Дополнительные устройства: <b>{value}</b>"
ADDONS_PACK_SELECTED_TRAFFIC_TEMPLATE = "📦 Объём дополнительного трафика: <b>{value}</b>"
ADDONS_PACK_EXTRA_PRICE_TEMPLATE = "💰 Стоимость пакета: <b>{value}</b>"
ADDONS_PACK_TOTAL_DEVICES_TEMPLATE = "📈 Итоговый лимит устройств до конца срока: <b>{value}</b>"
ADDONS_PACK_TOTAL_TRAFFIC_TEMPLATE = "📈 Итоговый лимит трафика до конца срока: <b>{value}</b>"

ADDONS_PACK_HINT_BOTH = (
    "Выберите объём дополнительного трафика и количество устройств, затем подтвердите покупку."
)
ADDONS_PACK_HINT_TRAFFIC = "Выберите объём дополнительного трафика и подтвердите покупку."
ADDONS_PACK_HINT_DEVICES = "Выберите количество дополнительных устройств и подтвердите покупку."

ADDONS_PACK_SUCCESS_TEXT = "✅ Дополнительные параметры успешно добавлены."
ADDONS_NO_EXTRA_PAYMENT_TEXT = "Выбранный пакет не требует доплаты."

DOWNGRADE_INLINE_WARNING_TEXT = (
    "⚠️ Вы уменьшаете лимиты подписки.\n"
    "Если вы подтвердите, со следующего месяца стоимость будет "
    "<b>{total_price_text}</b> за {new_limits_desc}."
)
NO_EXTRA_PAYMENT_TEXT = "Выбранные параметры не требуют доплаты."
DOWNGRADE_SAVED_TEXT = (
    "✅ Новый набор параметров сохранён.\nНовые условия вступят в силу со следующего месяца."
)
ADDONS_APPLIED_TEXT = "✅ Параметры подписки обновлены."
