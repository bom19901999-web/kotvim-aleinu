# -*- coding: utf-8 -*-
"""הגדרות האתר. כאן משנים שם, דומיין והגבלות עלות — בלי לגעת בשאר הקוד."""

# ---- זהות האתר ----
SITE_NAME = "כותבים עלינו"
SITE_TAGLINE = "כל מה שהתקשורת בעולם כותבת על ישראל, מתורגם לעברית"
# הקריאה לפעולה שמופיעה מתחת לתיאור בעמוד הראשי (ריק = לא מופיע)
SITE_CTA_TITLE = "העולם מדבר עלינו כל יום. עכשיו אתם יכולים לענות."
SITE_CTA_TEXT = "מצאו כותרת שמעוותת את המציאות, הגיבו בכתבה המקורית, והשפיעו. 5 דקות ביום, כולנו שגרירים 🇮🇱"
# הכתובת המלאה של האתר אחרי שיש דומיין, למשל "https://kotvim-aleinu.co.il"
SITE_URL = "https://kotvim-aleinu.com"
# הדומיין בלבד (בלי https), למשל "kotvim-aleinu.co.il". ריק = כתובת GitHub הרגילה
CUSTOM_DOMAIN = "kotvim-aleinu.com"
# מזהה Google AdSense (למשל "ca-pub-1234567890"). ריק = בלי פרסומות
ADSENSE_CLIENT = ""
# מונה מבקרים (goatcounter.com). ריק = בלי ספירה
GOATCOUNTER = "kotvim"
# מייל ליצירת קשר (מוצג באתר)
CONTACT_EMAIL = "kotvimaleinu@gmail.com"

# ---- תגובות (Cusdis) ----
# ה-App ID מ-cusdis.com. ריק = בלי כפתור תגובות
CUSDIS_APP_ID = ""

# ---- תרגום (Microsoft) ----
MICROSOFT_REGION = "swedencentral"

# ---- איסוף ----
# כמה זמן אחורה לחפש בכל ריצה. חפיפה בין ריצות לא מזיקה: כפילויות מסוננות.
TIMESPAN = "3h"
# שאילתות ל-GDELT. הראשונה כללית, השאר מבטיחות כיסוי בשפות חשובות.
_BASE = "(israel OR israeli OR netanyahu)"
# 4 שאילתות בלבד (GDELT מגביל פניות). כל אחת מכסה קבוצת שפות.
GDELT_QUERIES = [
    _BASE,
    _BASE + " (sourcelang:arabic OR sourcelang:persian OR sourcelang:turkish)",
    _BASE + " (sourcelang:french OR sourcelang:german OR sourcelang:spanish OR sourcelang:italian OR sourcelang:portuguese)",
    _BASE + " (sourcelang:russian OR sourcelang:ukrainian OR sourcelang:chinese OR sourcelang:japanese)",
]
# Google News: מקור כותרות שני, למקרה ש-GDELT נתקע.
# (חיפוש, hl, gl, ceid, שפה, מדינת ברירת מחדל)
GNEWS_FEEDS = [
    ("Israel", "en-US", "US", "US:en", "English", "United States"),
    ("Israel", "en-GB", "GB", "GB:en", "English", "United Kingdom"),
    ("Israël", "fr", "FR", "FR:fr", "French", "France"),
    ("Israel", "de", "DE", "DE:de", "German", "Germany"),
    ("Israel", "es-419", "MX", "MX:es-419", "Spanish", "Mexico"),
    ("Israele", "it", "IT", "IT:it", "Italian", "Italy"),
    ("إسرائيل", "ar", "EG", "EG:ar", "Arabic", "Egypt"),
    ("Израиль", "ru", "RU", "RU:ru", "Russian", "Russia"),
    ("İsrail", "tr", "TR", "TR:tr", "Turkish", "Turkey"),
]
GNEWS_MAX_AGE_HOURS = 6
# מהדורות נוספות של Google News, לגיוון המדינות. בכל ריצה נבדקות רק חלק מהן (בסבב),
# כדי לא להעמיס על גוגל; כל מהדורה נבדקת בערך פעם בשעה.
GNEWS_EXTRA = [
    # ערבית
    ("إسرائيل", "ar", "SA", "SA:ar", "Arabic", "Saudi Arabia"),
    ("إسرائيل", "ar", "AE", "AE:ar", "Arabic", "United Arab Emirates"),
    ("إسرائيل", "ar", "LB", "LB:ar", "Arabic", "Lebanon"),
    ("Israël", "fr", "MA", "MA:fr", "French", "Morocco"),
    # פורטוגזית
    ("Israel", "pt-BR", "BR", "BR:pt-419", "Portuguese", "Brazil"),
    ("Israel", "pt-PT", "PT", "PT:pt-150", "Portuguese", "Portugal"),
    # ספרדית
    ("Israel", "es", "ES", "ES:es", "Spanish", "Spain"),
    ("Israel", "es-419", "AR", "AR:es-419", "Spanish", "Argentina"),
    ("Israel", "es-419", "CO", "CO:es-419", "Spanish", "Colombia"),
    ("Israel", "es-419", "CL", "CL:es-419", "Spanish", "Chile"),
    # אנגלית: אפריקה, אסיה, אוקיאניה, אמריקה
    ("Israel", "en-ZA", "ZA", "ZA:en", "English", "South Africa"),
    ("Israel", "en-NG", "NG", "NG:en", "English", "Nigeria"),
    ("Israel", "en-KE", "KE", "KE:en", "English", "Kenya"),
    ("Israel", "en-GH", "GH", "GH:en", "English", "Ghana"),
    ("Israel", "en-IN", "IN", "IN:en", "English", "India"),
    ("Israel", "en-PK", "PK", "PK:en", "English", "Pakistan"),
    ("Israel", "en-AU", "AU", "AU:en", "English", "Australia"),
    ("Israel", "en-CA", "CA", "CA:en", "English", "Canada"),
    ("Israel", "en-IE", "IE", "IE:en", "English", "Ireland"),
    ("Israel", "en-SG", "SG", "SG:en", "English", "Singapore"),
    ("Israel", "en-PH", "PH", "PH:en", "English", "Philippines"),
    ("Israel", "en-NZ", "NZ", "NZ:en", "English", "New Zealand"),
    # אירופה
    ("Israël", "nl", "NL", "NL:nl", "Dutch", "Netherlands"),
    ("Izrael", "pl", "PL", "PL:pl", "Polish", "Poland"),
    ("Ισραήλ", "el", "GR", "GR:el", "Greek", "Greece"),
    ("Ізраїль", "uk", "UA", "UA:uk", "Ukrainian", "Ukraine"),
    ("Israel", "sv", "SE", "SE:sv", "Swedish", "Sweden"),
    ("Israel", "no", "NO", "NO:no", "Norwegian", "Norway"),
    ("Izrael", "cs", "CZ", "CZ:cs", "Czech", "Czech Republic"),
    ("Izrael", "hu", "HU", "HU:hu", "Hungarian", "Hungary"),
    ("Israel", "ro", "RO", "RO:ro", "Romanian", "Romania"),
    ("Israel", "de", "AT", "AT:de", "German", "Austria"),
    ("Israel", "de", "CH", "CH:de", "German", "Switzerland"),
    ("Israël", "fr", "BE", "BE:fr", "French", "Belgium"),
    # אסיה
    ("イスラエル", "ja", "JP", "JP:ja", "Japanese", "Japan"),
    ("이스라엘", "ko", "KR", "KR:ko", "Korean", "South Korea"),
    ("以色列", "zh-CN", "CN", "CN:zh-Hans", "Chinese", "China"),
    ("以色列", "zh-TW", "TW", "TW:zh-Hant", "Chinese", "Taiwan"),
    ("Israel", "id", "ID", "ID:id", "Indonesian", "Indonesia"),
    ("इज़राइल", "hi", "IN", "IN:hi", "Hindi", "India"),
]
GNEWS_EXTRA_PER_RUN = 10
# מקסימום כותרות שמתורגמות ביום (כ-75 תווים לכותרת; 800 ביום ≈ 1.8 מיליון תווים בחודש, בתוך המכסה החינמית)
# תקציב תרגום חודשי בתווים (Azure חינם עד 2,000,000; משאירים מרווח ביטחון).
# מתחלק אוטומטית בין הימים שנשארו בחודש, כך שיום עמוס מקבל יותר.
MONTHLY_CHAR_BUDGET = 1_650_000  # מרווח ביטחון: Azure סופר קצת יותר מאיתנו (המכסה האמיתית 2 מיליון)
# נובמבר 2026: עברנו זמנית למסלול בתשלום (S1) עד סוף החודש - בערך 2 דולר
MONTHLY_BUDGET_OVERRIDE = {"2026-11": 1_950_000}

# לא להציג כלי תקשורת ישראליים — הרעיון הוא מה כותבים עלינו *בחוץ*
EXCLUDE_SOURCE_COUNTRIES = {"Israel"}

# רק כותרות שמזכירות את ישראל בכותרת עצמה (ולא רק בגוף הכתבה).
# זה משאיר כתבות שבאמת עוסקות בישראל, וגם חוסך הרבה בעלות התרגום.
TITLE_FILTER = True
TITLE_KEYWORDS = [
    # אנגלית ושפות לטיניות
    "israel", "israël", "israele", "izrael", "israil", "i̇srail", "israeli",
    "netanyahu", "netanjahu", "netanyahou", "tel aviv", "tel-aviv", "jerusalem",
    "jérusalem", "gerusalemme", "jerusalén", "kudüs", "idf", "mossad", "knesset",
    "hamas", "hezbollah", "hizbullah", "gaza", "west bank", "cisjordanie", "westjordanland",
    # ערבית / פרסית
    "إسرائيل", "اسرائيل", "الإسرائيلي", "الاحتلال", "نتنياهو", "تل أبيب", "غزة", "القدس",
    "اسرائیل", "نتانیاهو", "غزه",
    # רוסית / אוקראינית
    "израил", "ізраїл", "нетаньяху", "нетаньягу", "тель-авив", "сектор газ", "секторі газ", "иерусалим", "хамас",
    # סינית / יפנית / קוריאנית / הינדי
    "以色列", "内塔尼亚胡", "加沙", "イスラエル", "ネタニヤフ", "ガザ", "이스라엘", "네타냐후", "가자",
    "इज़राइल", "इजराइल", "नेतन्याहू",
    # יוונית / אחרות
    "ισραήλ", "νετανιάχου",
]

# ---- הגבלות עלות ושמירה ----
# מקסימום כותרות חדשות שמתורגמות בריצה אחת (ריצה כל 15 דקות = 96 ריצות ביום)
MAX_NEW_PER_RUN = 200
# כותרות שלא תורגמו מנסים לתרגם שוב רק אם הן מהשעות האחרונות
RETRY_HOURS = 3
# להציג באתר רק כותרות שתורגמו לעברית
HIDE_UNTRANSLATED = True
# כמה ימים לשמור בארכיון
KEEP_DAYS = 30
# בעמוד הראשי: כותרות מ-X השעות האחרונות, עד Y כותרות
HOME_HOURS = 24
HOME_MAX = 400

# ---------- מדריך הקהילה (Jewish Community) ----------
# קישור לטופס גוגל שבו עסקים נרשמים. ריק = הכפתור פותח מייל מוכן אלינו.
COMMUNITY_FORM_URL = ""
# קישור CSV של גיליון התשובות (קובץ > שיתוף > פרסום באינטרנט > CSV).
# רק שורות שבעמודה Approved כתוב בהן yes או כן יופיעו באתר.
COMMUNITY_SHEET_CSV = ""

# ---------- וידאו: ערוצי חדשות ביוטיוב (מזהה ערוץ, שם, מדינה, שפה) ----------
YOUTUBE_CHANNELS = [
    ("UCNye-wNBqNL5ZzHSJj3l8Bg", "Al Jazeera English", "Qatar", "English"),
    ("UCfiwzLy-8yKzIbsmZTzxDgw", "الجزيرة", "Qatar", "Arabic"),
    ("UCknLrEdhRCp1aegoMqRaCZg", "DW News", "Germany", "English"),
    ("UCQfwfsi5VrQ8yKZ-UWmAEFg", "France 24 English", "France", "English"),
    ("UCCCPCZNChQdGa9EkATeye4g", "France 24", "France", "French"),
    ("UCoMdktPbSTixAyNGwb-UYkQ", "Sky News", "United Kingdom", "English"),
    ("UCIJXOvggjKtCagMfxvcCzAA", "سكاي نيوز عربية", "United Arab Emirates", "Arabic"),
    ("UC16niRr50-MSBwiO3YDb3RA", "BBC News", "United Kingdom", "English"),
    ("UC7fWeaHhqgM4Ry-RMpM2YYw", "TRT World", "Turkey", "English"),
    ("UCupvZG-5ko_eiXAupbDfxWw", "CNN", "United States", "English"),
    ("UChqUTb7kYRX8-EiaN3XFrSQ", "Reuters", "United Kingdom", "English"),
    ("UC52X5wxOL_s5yw0dQk7NtgA", "Associated Press", "United States", "English"),
    ("UCeY0bbntWzzVIaj2z3QigXg", "NBC News", "United States", "English"),
    ("UCBi2mrWuNuyYy4gbM6fU18Q", "ABC News", "United States", "English"),
    ("UC8p1vwvWtl6T73JiExfWs1g", "CBS News", "United States", "English"),
    ("UCXIJgqnII2ZOINSWNOGFThA", "Fox News", "United States", "English"),
    ("UC_gUM8rL-Lrg6O3adPW9K1g", "WION", "India", "English"),
    ("UCYPvAwZP8pZhSMW8qs7cVCw", "India Today", "India", "English"),
    ("UCSrZ3UV4jOidv8ppoVuvW9Q", "Euronews", "France", "English"),
    ("UCgrNz-aDmcr2uuto8_DL2jg", "CGTN", "China", "English"),
]
VIDEO_KEEP_DAYS = 7
VIDEO_MAX = 80

# ---------- תגובות באתר (Supabase) ----------
# כתובת הפרויקט ומפתח ה-anon (ציבורי, מותר שיופיע באתר). ריק = אין כפתור תגובות.
SUPABASE_URL = "https://gouvatqjkigjnylxqxfr.supabase.co"
SUPABASE_KEY = "sb_publishable_dv1sqE4AcSsbVHsjUWo5Ug_6oSKOD6w"

# גיבוי תרגום חינמי (MyMemory) - נכנס לפעולה אוטומטית רק אם Azure מפסיק לעבוד
MYMEMORY_EMAIL = "kotvimaleinu@gmail.com"
MYMEMORY_PER_RUN = 60
