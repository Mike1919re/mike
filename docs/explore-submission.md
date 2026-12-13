# הגשת Telecom-Experts לספריית Explore של Claude

## מה מוכן בריפו

| רכיב | נתיב | מצב |
|---|---|---|
| מרקטפלייס | `.claude-plugin/marketplace.json` | עובר בדיקה |
| פלאגין | `plugins/telecom-experts/` | עובר `--profile directory` בלי הערות |
| סקיל כתיבה | `skills/hebrew-b2b-writer` | ציבורי, בלי פרטים אישיים |
| סקיל רכש | `skills/telecom-procurement-advisor` | ציבורי, בלי פרטים אישיים |
| אייקון | `.claude-plugin/icon.png` | 1024×1024 PNG |
| רישיון | `LICENSE` + `"license": "MIT"` | קיים |

הסקילים הפרטיים (telecom-voice-he, telecom-content-he ואחרים) **לא** נכללו. יש בהם מספר
וואטסאפ אישי, רשימת לקוחות, מתחרים ופרטי תשתית של האתר, ואסור שיהיו בריפו ציבורי.

## שלבי ההגשה (לפי התיעוד של Anthropic)

פורטל: https://claude.ai/directory/manage ← Submit new ← Plugin bundle
תיעוד: https://claude.com/docs/plugins/submit.md
רשימת בדיקה: https://claude.com/docs/plugins/pre-submission-checklist.md

דרישה: מנוי Claude בתשלום (ב-Team/Enterprise צריך הרשאת Owner או Directory).

1. **Source:** `Mike1919re/mike`, נתיב פלאגין `plugins/telecom-experts`, ענף `main`.
2. **Validate:** הפורטל מריץ את אותה בדיקה שכבר עברה כאן.
3. **Listing details:** נשאב אוטומטית מ-`plugin.json` ומה-README. לבדוק שהאייקון נכון,
   כי הוא ננעל בשמירה הראשונה.
4. **Data handling:** הפלאגין לא אוסף מידע אישי, לא שולח נתונים לשום יעד, לא שומר
   מידע, ולא מיועד לקטינים. סקילים בלבד: אין שרתי MCP, hooks או סקריפטים.
5. **Compliance:** כתובת מייל עסקית ליצירת קשר, ואישור ארבע ההצהרות.
6. **Review and submit:** עדכון גרסאות דרך GitHub push webhook. מומלץ לכבות פרסום
   אוטומטי בהתחלה, כדי לראות כל גרסה לפני שהיא עולה.

## טקסט מוכן לרישום

**Name:** telecom-experts

**Short description:**
Hebrew B2B toolkit: write business content that reads like a human expert, and review telecom quotes, contracts and SLAs for Israeli businesses.

**Long description:**
Built by Telecom-Experts, an Israeli telecom consultancy with 25+ years of field experience.
`hebrew-b2b-writer` writes and edits Hebrew articles, landing pages, social posts and FAQs
without the tell-tale signs of AI text, and checks the output before delivery.
`telecom-procurement-advisor` breaks down telecom quotes and invoices, compares cloud PBX,
SIP-Trunk, PRI, fiber and business internet offers, and checks SLA, commitment and exit
terms before a business signs. No setup or API keys required.

## על ייחודיות השם

לפי רשימת הבדיקה של Anthropic, נחסם שם שכבר בשימוש פלאגין של ארגון אחר (בלי הבדל
באותיות גדולות וקטנות ובפיסוק). כלומר מי שמגיש ראשון תופס את השם בספרייה. זו הסיבה
להגיש מוקדם.
