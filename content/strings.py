"""Общие фразы роликов по языкам: подписи глав на экране и связки в озвучке.

Ключи: tell, prep, bring, steps, feel, dur, after, red, outro, disclaimer, kicker.
"""

S = {
    "ru": dict(kicker="как проходит", tell="Обязательно скажите врачу", prep="Как подготовиться", bring="Что взять с собой",
               steps="Как всё проходит", feel="Что вы почувствуете", dur="Сколько длится", after="После", red="Сразу обратитесь к врачу, если",
               disclaimer="Это видео не заменяет консультацию врача. Всегда следуйте инструкциям своей клиники.",
               outro="EasyMed Global. Заранее знать — спокойнее. Подпишитесь на канал, чтобы не пропустить новые видео."),
    "en": dict(kicker="what to expect", tell="Be sure to tell your doctor", prep="How to prepare", bring="What to bring",
               steps="How it goes", feel="What you'll feel", dur="How long it takes", after="Afterwards", red="Contact a doctor straight away if",
               disclaimer="This video does not replace a consultation with a doctor. Always follow your clinic's instructions.",
               outro="EasyMed Global. Knowing in advance is calmer. Subscribe so you don't miss new videos."),
    "kk": dict(kicker="қалай өтеді", tell="Дәрігерге міндетті түрде айтыңыз", prep="Қалай дайындалу керек", bring="Өзіңізбен не алу керек",
               steps="Бәрі қалай өтеді", feel="Не сезінесіз", dur="Қанша уақыт алады", after="Кейін", red="Мына жағдайда бірден дәрігерге барыңыз",
               disclaimer="Бұл бейне дәрігер кеңесінің орнын баспайды. Әрқашан клиникаңыздың нұсқауларын орындаңыз.",
               outro="EasyMed Global. Алдын ала білу — тынышырақ. Жаңа бейнелерді жіберіп алмау үшін арнаға жазылыңыз."),
    "es": dict(kicker="qué esperar", tell="Díselo siempre a tu médico", prep="Cómo prepararte", bring="Qué llevar",
               steps="Cómo es", feel="Qué sentirás", dur="Cuánto dura", after="Después", red="Acude al médico de inmediato si",
               disclaimer="Este video no sustituye la consulta con un médico. Sigue siempre las instrucciones de tu clínica.",
               outro="EasyMed Global. Saber de antemano da más tranquilidad. Suscríbete para no perderte los nuevos videos."),
    "pt": dict(kicker="o que esperar", tell="Avise sempre o seu médico", prep="Como se preparar", bring="O que levar",
               steps="Como é feito", feel="O que você vai sentir", dur="Quanto tempo leva", after="Depois", red="Procure um médico imediatamente se",
               disclaimer="Este vídeo não substitui a consulta com um médico. Siga sempre as orientações da sua clínica.",
               outro="EasyMed Global. Saber antes deixa tudo mais tranquilo. Inscreva-se para não perder os novos vídeos."),
    "ar": dict(kicker="ماذا تتوقع", tell="أخبر طبيبك دائمًا", prep="كيف تستعد", bring="ماذا تحضر معك",
               steps="كيف يتم", feel="ماذا ستشعر", dur="كم يستغرق", after="بعد ذلك", red="اتصل بالطبيب فورًا إذا",
               disclaimer="هذا الفيديو لا يغني عن استشارة الطبيب. اتبع دائمًا تعليمات عيادتك.",
               outro="EasyMed Global. المعرفة المسبقة تمنحك الطمأنينة. اشترك في القناة حتى لا تفوتك الفيديوهات الجديدة."),
    "zh": dict(kicker="会经历什么", tell="一定要告诉医生", prep="如何准备", bring="需要带什么",
               steps="检查过程", feel="你会有什么感觉", dur="需要多长时间", after="之后", red="出现以下情况请立即就医",
               disclaimer="本视频不能替代医生的诊疗建议。请始终遵循你所在医院的要求。",
               outro="EasyMed Global。提前了解，更加安心。 订阅频道，不错过新视频。"),
    "ja": dict(kicker="どんな流れか", tell="必ず医師に伝えること", prep="準備のしかた", bring="持ち物",
               steps="検査の流れ", feel="感じること", dur="かかる時間", after="終わったあと", red="すぐに医師に連絡してほしいとき",
               disclaimer="この動画は医師の診察の代わりにはなりません。必ずかかっている医療機関の指示に従ってください。",
               outro="EasyMed Global。前もって知っておけば、安心です。 新しい動画を見逃さないよう、チャンネル登録をお願いします。"),
    "ko": dict(kicker="어떻게 진행되나요", tell="꼭 의사에게 알리세요", prep="준비 방법", bring="챙겨 갈 것",
               steps="진행 과정", feel="어떤 느낌일까요", dur="걸리는 시간", after="검사 후", red="이럴 때는 바로 의사에게 연락하세요",
               disclaimer="이 영상은 의사의 진료를 대신하지 않습니다. 항상 병원의 안내를 따르세요.",
               outro="EasyMed Global. 미리 알면 더 편안합니다. 새 영상을 놓치지 않도록 채널을 구독해 주세요."),
    "hi": dict(kicker="क्या होगा", tell="डॉक्टर को ज़रूर बताएँ", prep="तैयारी कैसे करें", bring="साथ क्या लाएँ",
               steps="जाँच कैसे होती है", feel="आपको क्या महसूस होगा", dur="कितना समय लगता है", after="जाँच के बाद",
               red="तुरंत डॉक्टर से संपर्क करें, अगर",
               disclaimer="यह वीडियो डॉक्टर की सलाह की जगह नहीं लेता। हमेशा अपने क्लिनिक के निर्देशों का पालन करें।",
               outro="EasyMed Global. पहले से जानना, मन को शांत रखता है। नए वीडियो के लिए सब्सक्राइब करें।"),
    "uz": dict(kicker="nima bo‘ladi", tell="Shifokorga albatta ayting", prep="Qanday tayyorlanish kerak", bring="O‘zingiz bilan nima olish kerak",
               steps="Tekshiruv qanday o‘tadi", feel="Nimani his qilasiz", dur="Qancha vaqt oladi", after="Tekshiruvdan keyin",
               red="Darhol shifokorga murojaat qiling, agar",
               disclaimer="Bu video shifokor maslahatining o‘rnini bosmaydi. Doimo klinikangiz ko‘rsatmalariga amal qiling.",
               outro="EasyMed Global. Oldindan bilish — xotirjamlik. Yangi videolarni o‘tkazib yubormaslik uchun obuna bo‘ling."),
}

VOICE = {"ru": "ru-RU-DmitryNeural", "en": "en-US-AndrewNeural", "kk": "kk-KZ-DauletNeural", "es": "es-MX-JorgeNeural",
         "pt": "pt-BR-AntonioNeural", "ar": "ar-SA-HamedNeural", "zh": "zh-CN-YunyangNeural", "ja": "ja-JP-KeitaNeural",
         "ko": "ko-KR-InJoonNeural", "hi": "hi-IN-MadhurNeural", "uz": "uz-UZ-SardorNeural"}
LANGS = list(S)

# ElevenLabs (с 04.12.2026): (voice_id, model). kk/uz только eleven_v3; для uz language_code не передаём.
EL_VOICE = {"ru": ("ogi2DyUAKJb7CEdqqvlU", "eleven_multilingual_v2"), "kk": ("Wa1HorICOC58Tie62cWB", "eleven_v3"),
            "uz": ("cfWx14ZbaEUT4BjIA5tH", "eleven_v3"), "en": ("nPczCjzI2devNBz1zQrb", "eleven_multilingual_v2"),
            "es": ("l1zE9xgNpUTaQCZzpNJa", "eleven_multilingual_v2"), "pt": ("CstacWqMhJQlnfLPxRG4", "eleven_multilingual_v2"),
            "ar": ("R6nda3uM038xEEKi7GFl", "eleven_multilingual_v2"), "hi": ("P1bg08DkjqiVEzOn76yG", "eleven_multilingual_v2"),
            "zh": ("MI36FIkp9wRP7cpWKPTl", "eleven_multilingual_v2"), "ja": ("3JDquces8E8bkmvbh6Bc", "eleven_multilingual_v2"),
            "ko": ("YBRudLRm83BV5Mazcr42", "eleven_multilingual_v2")}


# Строка для клиник в описании каждого ролика (24.10.2026)
CLINIC_LINE = {
"ru": "Вы клиника? Подключите эти памятки для своих пациентов: QR у кабинета, 11 языков, 30 дней бесплатно. https://easymedglobal.com/ru/clinics/start/",
"en": "Are you a clinic? Give these guides to your patients: a QR code by the exam room, 11 languages, 30 days free. https://easymedglobal.com/clinics/start/",
"kk": "Сіз клиникасыз ба? Осы жадынамаларды пациенттеріңізге беріңіз: кабинет жанында QR, 11 тіл, 30 күн тегін. https://easymedglobal.com/clinics/start/",
"uz": "Siz klinikamisiz? Bu yo‘riqnomalarni bemorlaringizga bering: xona yonida QR, 11 til, 30 kun bepul. https://easymedglobal.com/clinics/start/",
"es": "¿Es una clínica? Ofrezca estas guías a sus pacientes: código QR junto a la sala, 11 idiomas, 30 días gratis. https://easymedglobal.com/clinics/start/",
"pt": "É uma clínica? Ofereça estes guias aos seus pacientes: QR code ao lado da sala, 11 idiomas, 30 dias grátis. https://easymedglobal.com/clinics/start/",
"ar": "هل أنتم عيادة؟ قدّموا هذه الإرشادات لمرضاكم: رمز QR بجانب غرفة الفحص، 11 لغة، 30 يومًا مجانًا. https://easymedglobal.com/clinics/start/",
"zh": "您是医疗机构吗？ 把这些指南提供给您的患者：检查室旁贴二维码，11种语言，免费试用30天。 https://easymedglobal.com/clinics/start/",
"ja": "医療機関の方へ このガイドを患者さんに：検査室の横にQRコード、11言語、30日間無料。 https://easymedglobal.com/clinics/start/",
"ko": "병원이신가요? 이 안내를 환자에게 제공하세요: 검사실 옆 QR 코드, 11개 언어, 30일 무료. https://easymedglobal.com/clinics/start/",
"hi": "क्या आप क्लिनिक हैं? ये गाइड अपने मरीज़ों को दें: जाँच कक्ष के पास QR कोड, 11 भाषाएँ, 30 दिन मुफ़्त। https://easymedglobal.com/clinics/start/"
}
