from config import (CHANNEL_EXISTS, CHANNEL_URL, DISCOUNT_ACTIVE_HOURS,
                    PROJECT_NAME, REFERRAL_BONUS_PERCENTAGES, RENEWAL_PRICES,
                    SITE_URL, SUPPORT_CHAT_URL, USERNAME_BOT)
## new file
PAYMENT_OPTIONS = [{'text': f'{price} RUB', 'callback_data': f'amount|{price}'} for price in RENEWAL_PRICES.values()]  #устар.

# Текст главного меню
WELCOME_TEXT = (
    f"<b>🎉 {PROJECT_NAME}  {{emoji:5404519582356480056}}  {{emoji:5404519582356480056}}—твой доступ в свободный интернет! 🌐✨</b>\n\n"
    "<blockquote>"
    "🚀 <b>Высокая скорость</b>\n"
    "🔄 <b>Стабильность</b>\n"
    "🌍 <b>Смена локаций</b>\n"
    "💬 <b>Отзывчивая поддержка</b>\n"
    "📱💻 <b>Для телефонов, компьютеров и планшетов</b>\n"
    f"💰 <b>Реферальная программа: {len(REFERRAL_BONUS_PERCENTAGES.keys())}-уровневая</b>\n"
    "</blockquote>\n\n"
    "<i>Попробуй наш VPN совершенно бесплатно 👇</i>"
)

# Описание сервиса
def get_about_vpn(bot_version: str):
    return (
        "<b>🌐 О VPN</b>\n\n"
        "<b>🚀 Высокоскоростные серверы</b>\n"
        "🌍 Мы используем высокоскоростные серверы в различных локациях для обеспечения стабильного и быстрого соединения.\n\n"
        "<b>🔐 Безопасность данных</b>\n"
        "🛡️ Для защиты ваших данных мы применяем новейшие протоколы шифрования, которые гарантируют вашу конфиденциальность.\n\n"
        "<b>🔑 Ваш ключ — ваша безопасность!</b>\n"
        "⚠️ Не передавайте своё шифрование сторонним лицам, чтобы избежать рисков.\n\n"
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

    if CHANNEL_EXISTS:
        profile_message = (
            f"👤 <b>Профиль: {username}</b>\n\n"
            f"<blockquote>"
            f"—— <b>ID, {{emoji:5404519582356480056}}:</b> <code>{tg_id}</code>\n"
            f"—— <b>Баланс:</b> {balance_txt}\n"
            f"—— <b>К-во подписок:</b> {key_count}\n"
            f"</blockquote>\n"
            f"👉 <a href='{CHANNEL_URL}'>Наш канал</a> 👈"
        )
    else:
        profile_message = (
            f"👤 <b>Профиль: {username}</b>\n\n"
            f"<blockquote>"
            f"—— <b>ID:</b> <code>{tg_id}</code>\n"
            f"—— <b>Баланс:</b> {balance_txt}\n"
            f"—— <b>К-во подписок:</b> {key_count}\n"
            f"</blockquote>"
        )

    return profile_message


ADD_SUBSCRIPTION_HINT = "\n<blockquote>🔧 <i>Нажмите кнопку ➕ Добавить новую подписку, чтобы настроить VPN-подключение</i></blockquote>"

# Тексты оплаты

PLAN_SELECTION_MSG = "📋 <b>Выберите план продления:</b>\n\n💰 <b>Баланс:</b> {balance} .\n\n📅 <b>Текущая дата истечения подписки:</b> {expiry_date} 🔑"
ADDON_RESET_PLAN_WARNING = "\n\n⚠️ <b>У вас докуплено:</b> {addons}\nПосле продления условия будут соответствовать выбранному тарифу."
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
BALANCE_HISTORY_HEADER = "📊 <b>Последние операции с балансом:</b>\n\n"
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

FAST_PAY_NOT_ENOUGH = "💳 Для оплаты не хватает {amount}"
FAST_PAY_CHOOSE_CURRENCY = "Выберите валюту платежа:"
FAST_PAY_CHOOSE_PROVIDER = "Выберите платёжную систему:"

# KassaAI
KASSAI_CARDS_DESCRIPTION = "💳 Оплата картами РФ через KassaAI"
KASSAI_SBP_DESCRIPTION = "🏦 Оплата через СБП (Система быстрых платежей) KassaAI"
KASSAI_PAYMENT_MESSAGE = "💰 К оплате: {amount}\n\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате"
KASSAI_PAYMENT_TITLE = "Пополнение баланса VPN"

# ParityPay
PARITYPAY_SBP_DESCRIPTION = "🏦 Оплата через СБП (Система быстрых платежей) ParityPay"
PARITYPAY_PAYMENT_MESSAGE = "💰 К оплате: {amount}\n\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате"


# Heleket
HELEKET_CRYPTO_DESCRIPTION = "₿ Оплата криптовалютами через Heleket"
HELEKET_PAYMENT_MESSAGE = "💰 К оплате: {amount} \n\n₿ Оплата криптовалютой через Heleket\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате"
HELEKET_PAYMENT_TITLE = "Пополнение баланса VPN"

# WATA
WATA_RU_DESCRIPTION = "💳 Оплата через WATA (карты РФ / СБП). Быстрое и безопасное пополнение баланса."
WATA_INT_DESCRIPTION = "🌍 Оплата через WATA (международные карты). Для пользователей за пределами РФ."
WATA_PAYMENT_MESSAGE = "💰 К оплате: {amount}\n\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате через WATA"
WATA_PAYMENT_TITLE = "Пополнение баланса VPN"


# Тексты управления ключами
CREATING_CONNECTION_MSG = "⏳ Пожалуйста, подождите, создаем вам подключение..."
SELECT_TARIFF_PLAN_MSG = "💳 Выберите тарифный план для создания нового ключа:"
INSUFFICIENT_FUNDS_MSG = "💳 Недостаточно средств. Для продолжения необходимо пополнить баланс на {required_amount}."
SELECT_COUNTRY_MSG = "🌍 Пожалуйста, выберите страну для вашего ключа:"
NO_SUBSCRIPTIONS_MSG = "<b>🔑 У вас пока нет подписок.</b>\n\nВы можете создать новую подписку для подключения устройств."
FROZEN_SUBSCRIPTION_MSG = "Подписка отключена администратором.\nДля повторного включения обратитесь к администратору."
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


def key_message_success(connection_link, tariff_name: str = "", traffic_limit: int = 0, device_limit: int = 0, subgroup_title: str = ""):
    is_crypto_link = len(connection_link) > 200
    
    if is_crypto_link:
        key_message = "✅ Подписка успешно создана! 🎉\n\n"
    else:
        key_message = (
            "✅ Подписка успешно создана: 🎉\n\n"
            f"<code>{connection_link}</code>\n\n"
        )
    tariff_lines = []
    if subgroup_title and subgroup_title.strip():
        tariff_lines.append(f"📁 Группа: {subgroup_title}")
    if tariff_name:
        tariff_lines.append(f"🕒 Тариф: {tariff_name}")
    if traffic_limit is not None and traffic_limit > 0:
        tariff_lines.append(f"📊 Трафик: {traffic_limit} ГБ")
    if device_limit is not None and device_limit > 0:
        tariff_lines.append(f"📱 Лимит устройств: {device_limit}")
    if tariff_lines:
        key_message += "📦 Информация о тарифе:" + "<blockquote>" + "\n".join(tariff_lines) + "\n</blockquote>\n"
    key_message += "<i>Добавьте подписку в приложение — это просто:</i>\n\n"
    key_message += f"{INSTRUCTIONS_TRIAL}"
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


def single_subscription_profile_text(
    username,
    tg_id,
    balance,
    key,
    subgroup_title="",
    tariff_name="",
    traffic_limit=0,
    used_traffic_gb=None,
    device_limit=0,
    base_device_limit=0,
    hwid_info="",
    expiry_date="",
    is_expired=False,
):
    text = (
        f"👤 <b>Профиль:</b>\n"
        f"<blockquote>"
        f"📝 <b>Имя:</b> {username}\n"
        f"🆔 <code>{tg_id}</code>\n"
        f"💳 <b>Баланс:</b> {balance}\n"
        f"</blockquote>\n"
        f"🔑 <b>Ваша подписка:</b>\n"
        f"<code>{key}</code>\n\n"
    )

    if subgroup_title or tariff_name or traffic_limit or device_limit:
        text += "📦 <b>Информация о тарифе:</b>\n<blockquote>"
        if subgroup_title and subgroup_title.strip():
            text += f"📁 <b>Группа:</b> {subgroup_title}\n"
        if tariff_name:
            text += f"💎 <b>Тариф:</b> {tariff_name}\n"
        if traffic_limit and traffic_limit > 0:
            if used_traffic_gb is not None:
                text += f"📊 <b>Трафик:</b> {used_traffic_gb} / {traffic_limit} ГБ\n"
            else:
                text += f"📊 <b>Трафик:</b> {traffic_limit} ГБ\n"
        if device_limit and device_limit > 0:
            if base_device_limit and device_limit > base_device_limit:
                extra = device_limit - base_device_limit
                text += f"📱 <b>Лимит устройств:</b> {base_device_limit} + {extra} докуплено\n"
            else:
                text += f"📱 <b>Лимит устройств:</b> {device_limit}\n"
        if hwid_info and not is_expired:
            text += f"{hwid_info}\n"
        text += "</blockquote>\n"

    text += f"📅 <b>Срок действия:</b> {expiry_date}\n\n"

    if is_expired:
        text += "⚠️ <i>Подписка истекла. Продлите её для продолжения использования</i>"
    else:
        text += "💡 <i>Используйте кнопки ниже для управления подпиской</i>"

    return text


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

def get_renewal_message(tariff_name: str = "", traffic_limit: int = 0, device_limit: int = 0, expiry_date: str = "", subgroup_title: str = "") -> str:
    response_message = "✅ Ваша подписка была успешно продлена"
    
    tariff_lines = []
    if subgroup_title and subgroup_title.strip():
        tariff_lines.append(f"📁 Группа: {subgroup_title}")
    if tariff_name:
        tariff_lines.append(f"🕒 Тариф: {tariff_name}")
    if traffic_limit is not None and traffic_limit > 0:
        tariff_lines.append(f"📊 Трафик: {traffic_limit} ГБ")
    if device_limit is not None and device_limit > 0:
        tariff_lines.append(f"📱 Лимит устройств: {device_limit}")
    
    if tariff_lines:
        response_message += "\n\n📦 Информация о тарифе:" + "<blockquote>" + "\n".join(tariff_lines) + "\n</blockquote>"
    
    if expiry_date and expiry_date.strip():
        response_message += f"\n📅 Подписка продлена до <b>{expiry_date}</b>"
    
    return response_message


# Уведомления о канале и подписке
SUBSCRIPTION_REQUIRED_MSG = f"Для использования бота, пожалуйста, подпишитесь на наш канал: {CHANNEL_URL}"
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
    "🤖 <b>Я пока не умею отвечать на такие сообщения</b>\n\n"
    "<b>❓ У вас вопрос или возникли сложности?</b>\n"
    "Свяжитесь с нашей поддержкой — мы поможем как можно скорее.\n\n"
    "<b>🔐 Управление подпиской</b>\n"
    "Всё, что касается вашего VPN — тарифы, продления, подключение — доступно в <b>личном кабинете</b> 👇"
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
def get_telegram_gift_link(gift_id):
    return f"https://t.me/{USERNAME_BOT}?start=gift_{gift_id}"


def get_site_gift_link(gift_id):
    base = SITE_URL.rstrip('/') if SITE_URL else ""
    return f"{base}/gift/{gift_id}"


def get_gift_link(user_id, gift_id):
    return get_telegram_gift_link(gift_id)

SHARE_TEXT_TEMPLATE = (
    "🎁 Вам подарили VPN на <b>{months_text}</b>!\n\n"
    "📅 Доступно до: {expiry_time}\n\n"
    "🌐 <a href='{site_gift_link}'>Получить на сайте</a>\n"
    "🤖 <a href='{gift_link}'>Получить через Telegram</a>"
)

SHARE_TEXT_TEMPLATE_NOT_INLINE = (
    "🎁 Дарю тебе VPN на {months_text}!\n\n"
    "📅 Доступно до: {expiry_time}\n\n"
    "🌐 На сайте: {site_gift_link}\n"
    "🤖 Через Telegram: {gift_link}"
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
    "<blockquote>🌐 Сайт: {site_gift_link}\n🤖 Telegram: {gift_link}</blockquote>\n\n"
)

MY_GIFT_MENU = "<b>Ваши подарки:</b>\n\n"

GIFTS_ABOUT = "<b>Дарите подарки и следите, чтобы они дошли до адресата! 🎄</b>"

GIFT_ALREADY_USED_OR_NOT_EXISTS_MSG = "Этот подарок уже был использован или не существует."

NO_GIFTS = "У вас нет подарков."

GIFT_DELETE = "Подарок удалён."
GIFT_ACTIVATED_TEXT = "🎉 Ваш подарок на {months} {months_text} активирован!"

GIFT_ACTIVATION_CHOICE = (
    "🎁 <b>Вам подарок!</b>\n"
    "Тариф: <b>{tariff_name}</b> · {duration_text}\n\n"
    "У вас уже есть активная подписка. Что сделать с подарком?\n\n"
    "• <b>Новая подписка</b> — создать отдельную подписку из подарка.\n"
    "• <b>Продлить</b> — сменить тариф выбранной подписки на подарочный, остаток текущей пересчитается в дни."
)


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

# Горячие лиды
# Рассылка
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

HOT_LEAD_LOST_OPPORTUNITY = (
    "💨 <b>Срок действия скидки истёк</b>\n\n"
    "Похоже, вы немного опоздали — специальное предложение больше недоступно.\n"
    "Но не стоит расстраиваться! 🎯 Мы регулярно готовим новые акции и бонусы специально для вас.\n\n"
    "📲 Следите за обновлениями в боте — в следующий раз вы точно успеете!"
)

# Оффер в сообщении
def get_discount_offer_message(time_left: str) -> str:
    return (
        "🎯 <b>ЭКСКЛЮЗИВНОЕ ПРЕДЛОЖЕНИЕ!</b>\n\n<blockquote>"
        "💎 <b>Специальные тарифы</b> — доступные только для вас!\n"
        "🚀 <b>Получите максимум возможностей</b> по выгодной цене!\n"
        "</blockquote>\n"
        f"⏰ <b>Предложение действует всего: {time_left} — не упустите свой шанс!</b>"
    )


def get_discount_offer_final_message(time_left: str) -> str:
    return (
        "🎯 <b>УНИКАЛЬНОЕ ФИНАЛЬНОЕ ПРЕДЛОЖЕНИЕ!</b>\n\n<blockquote>"
        "💎 <b>Доступ к тарифам с МАКСИМАЛЬНОЙ выгодой</b> — только для вас!\n"
        "🚀 <b>Уникальные условия</b> — получите максимум преимуществ по минимальной цене!\n"
        "</blockquote>\n"
        f"⏰ <b>Время ограничено: {time_left} — не упустите шанс!</b>"
    )


# Оффер при продлении/покупке со скидкой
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

# Заголовки выбора тарифов
DISCOUNT_TARIFF = "<b>🔥 Выберите тариф со скидкой:</b>"
DISCOUNT_TARIFF_MAX = "⚡ <b>Выберите тариф с максимальной скидкой:</b>"

# Служебные статусы
DISCOUNT_UNAVAILABLE = "❌ Скидка недоступна."
DISCOUNT_EXPIRED = "⏳ Срок действия скидки истёк."
DISCOUNT_FINAL_EXPIRED = "⏳ Срок действия финальной скидки истёк."
DISCOUNT_TARIFFS_UNAVAILABLE = "❌ Тарифы временно недоступны."

# Холодные лиды
# Рассылка
COLD_LEAD_MESSAGE = (
    "👋 <b>Вы пробовали наш сервис, но так и не оформили подписку.</b>\n\n"
    "Стабильное и быстрое подключение всё ещё ждёт вас — без ограничений по скорости и с поддержкой всех устройств.\n\n"
    "🚀 Оформите подписку прямо сейчас и снова будьте на связи без преград 👇"
)

COLD_LEAD_FINAL_MESSAGE = (
    "💡 <b>Напоминаем о себе в последний раз.</b>\n\n"
    "Если передумаете — мы всегда рядом: подключение занимает меньше минуты, "
    "а тарифы есть на любой бюджет.\n\n"
    "👉 Возвращайтесь, когда будет удобно — кнопка ниже всегда активна."
)

# Оффер в сообщении
def get_cold_discount_offer_message(time_left: str) -> str:
    return (
        "🎯 <b>ЭКСКЛЮЗИВНОЕ ПРЕДЛОЖЕНИЕ!</b>\n\n<blockquote>"
        "💎 <b>Специальные тарифы</b> — доступные только для вас!\n"
        "🚀 <b>Получите максимум возможностей</b> по выгодной цене!\n"
        "</blockquote>\n"
        f"⏰ <b>Предложение действует всего: {time_left} — не упустите свой шанс!</b>"
    )


def get_cold_discount_offer_final_message(time_left: str) -> str:
    return (
        "🎯 <b>УНИКАЛЬНОЕ ФИНАЛЬНОЕ ПРЕДЛОЖЕНИЕ!</b>\n\n<blockquote>"
        "💎 <b>Доступ к тарифам с МАКСИМАЛЬНОЙ выгодой</b> — только для вас!\n"
        "🚀 <b>Уникальные условия</b> — получите максимум преимуществ по минимальной цене!\n"
        "</blockquote>\n"
        f"⏰ <b>Время ограничено: {time_left} — не упустите шанс!</b>"
    )


# Заголовки выбора тарифов
COLD_DISCOUNT_TARIFF = "<b>🔥 Выберите тариф со скидкой:</b>"
COLD_DISCOUNT_TARIFF_MAX = "⚡ <b>Выберите тариф с максимальной скидкой:</b>"

# Служебные статусы
COLD_DISCOUNT_UNAVAILABLE = "❌ Скидка недоступна."
COLD_DISCOUNT_EXPIRED = "⏳ Срок действия скидки истёк."
COLD_DISCOUNT_FINAL_EXPIRED = "⏳ Срок действия финальной скидки истёк."
COLD_DISCOUNT_TARIFFS_UNAVAILABLE = "❌ Тарифы временно недоступны."

# Общие
# Единый обработчик выбора скидочного тарифа
DISCOUNT_TARIFF_SELECT_ERROR = "❌ Произошла ошибка при выборе тарифа."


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
    "{addon_warning}"
    "💰 К оплате: <b>{price}</b>\n\n"
    "При необходимости измените параметры ниже и подтвердите оплату."
)
ADDON_RESET_CONFIG_WARNING = "\n⚠️ Сейчас у вас докуплено: {addons} — после продления они сбросятся.\n\n"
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

# Platega.io
PLATEGA_SBP_DESCRIPTION = "🏦 Оплата через Platega.io (СБП). Моментальное зачисление через Систему Быстрых Платежей."
PLATEGA_CARDS_DESCRIPTION = "💳 Оплата через Platega.io (карты РФ). Быстрое и безопасное пополнение баланса."
PLATEGA_INT_DESCRIPTION = "🌍 Оплата через Platega.io (международные карты). Для пользователей за пределами РФ."
PLATEGA_CRYPTO_DESCRIPTION = "₿ Оплата через Platega.io криптовалютой."
PLATEGA_PAYMENT_MESSAGE = "💰 К оплате: {amount}\n\n🔗 Нажмите кнопку \"Оплатить\" для перехода к оплате через Platega"
PLATEGA_PAYMENT_TITLE = "Пополнение баланса VPN"


## Опросник поддержки (триаж)
TRIAGE_ROOT_TEXT = (
    "🧭 <b>Давайте разберёмся вместе</b>\n\n"
    "Выберите, что вас беспокоит — подскажу решение по шагам."
)

TRIAGE_FAIL_TEXT = (
    "🤝 <b>Не получилось решить самостоятельно?</b>\n\n"
    "Ничего страшного — наша поддержка на связи и поможет как можно скорее.\n\n"
    "Опишите, что происходит и что вы уже пробовали из подсказок выше — так мы решим вопрос быстрее."
)

TRIAGE_ITEMS = [
    {
        "id": "broken",
        "label": "🛠 Не работает",
        "text": (
            "🛠 <b>VPN не подключается или нет интернета</b>\n\n"
            "В большинстве случаев помогает одно из двух:\n\n"
            "1️⃣ <b>Смените локацию.</b> Выберите в приложении другой сервер и подключитесь заново.\n"
            "2️⃣ <b>Передобавьте подписку.</b> Удалите ключ в приложении и добавьте его снова — "
            "свежую ссылку всегда можно взять в «📱 Мои подписки».\n\n"
            "👇 Откройте свои подписки кнопкой ниже."
        ),
        "show_subs": True,
    },
    {
        "id": "second_device",
        "label": "📲 Второе устройство",
        "text": (
            "📲 <b>Подключение второго устройства</b>\n\n"
            "Подписка работает сразу на нескольких устройствах — добавьте её так же, как на первом.\n\n"
            "• <b>Устройство под рукой:</b> войдите на нём в свой аккаунт и добавьте подписку.\n"
            "• <b>Устройства рядом нет:</b> откройте «📱 Мои подписки», отправьте ссылку удобным "
            "способом на второе устройство и перейдите по ней уже там.\n\n"
            "👇 Откройте свои подписки кнопкой ниже."
        ),
        "show_subs": True,
    },
    {
        "id": "device_limit",
        "label": "🔢 Лимит устройств",
        "text": (
            "🔢 <b>Достигнут лимит устройств</b>\n\n"
            "Подписка уже используется на максимальном числе устройств.\n\n"
            "Откройте «📱 Мои подписки» → выберите подписку → «💻 Мои устройства». Там можно:\n"
            "• отвязать ненужные устройства и освободить место;\n"
            "• докупить дополнительные, если нужно больше.\n\n"
            "👇 Откройте свои подписки кнопкой ниже."
        ),
        "show_subs": True,
    },
]

ABANDONED_CHECKOUT_RENEWAL_TITLE = "Подписка ждёт продления"
ABANDONED_CHECKOUT_RENEWAL_BODY = "Вы начали продление, но не завершили оплату. Завершите — и доступ не прервётся."
ABANDONED_CHECKOUT_ADDONS_TITLE = "Незавершённая покупка"
ABANDONED_CHECKOUT_ADDONS_BODY = "Вы начали докупку к подписке, но не завершили оплату. Хотите завершить?"
ABANDONED_CHECKOUT_NEW_TITLE = "Незавершённое оформление"
ABANDONED_CHECKOUT_NEW_BODY = "Вы начали оформление подписки, но не завершили оплату. Завершить покупку?"

RESUME_CHECKOUT_EXPIRED = (
    "Похоже, это оформление уже завершено или больше неактуально.\n\n"
    "Откройте меню, чтобы продолжить."
)

RETURNING_MESSAGE = (
    "👋 Давно вас не было!\n\n"
    "С момента вашего последнего визита сервис стал ещё быстрее и стабильнее, "
    "а локаций и возможностей — больше. Будем рады видеть вас снова.\n\n"
    "Нажмите кнопку ниже, чтобы выбрать тариф и вернуться онлайн."
)

TARIFF_COOLDOWN_MESSAGE = "⏳ Этот тариф можно оформлять раз в {days} дн. Повторно — через {left}."

BALANCE_HISTORY_GIFT_LINE = "🎁 Покупка подарка: {amount}\nДата: {date}"


def renewal_switch_text(
    *,
    old_label: str,
    new_label: str,
    net_cost_rub: int,
    credit_days: int = 0,
    credit_value_rub: int = 0,
    credit_rub: int = 0,
    refund_to_balance_rub: int = 0,
) -> str:
    from services.formatting import format_days

    if credit_days > 0:
        credit_line = (
            f"Остаток прежней подписки (<b>{credit_value_rub} ₽</b>) "
            f"конвертируем в <b>+{format_days(credit_days)}</b>."
        )
        pay_line = (
            f"💳 К оплате: <b>{net_cost_rub} ₽</b>" if net_cost_rub > 0 else "✅ Доплачивать не нужно"
        )
    else:
        credit_line = f"Остаток прежней подписки (<b>{credit_rub} ₽</b>) вернем на баланс."
        pay_line = (
            f"💳 К оплате: <b>{net_cost_rub} ₽</b>"
            if net_cost_rub > 0
            else f"✅ Доплачивать не нужно, на баланс вернется <b>{refund_to_balance_rub} ₽</b>"
        )

    return (
        "🔄 <b>Смена тарифа</b>\n\n"
        f"Было: <b>{old_label}</b>\n"
        f"Станет: <b>{new_label}</b>\n\n"
        f"{credit_line}\n\n"
        f"{pay_line}"
    )