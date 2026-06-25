# דאשבורד אינטרקטיבי — Git Practice 2

פרויקט לדוגמה של דאשבורד אינטרקטיבי ב-Python, הבנוי עם [Dash](https://dash.plotly.com/) ו-[Plotly](https://plotly.com/python/). האפליקציה מציגה גרף פיזור (scatter plot) על בסיס מערך הנתונים Iris, עם אפשרות לבחור את צירי X ו-Y מתוך תפריטים נפתחים.

## תכונות

- גרף פיזור אינטראקטיבי עם צביעה לפי מין (species)
- בחירה דינמית של משתנים לציר X ולציר Y
- עדכון אוטומטי של הגרף והטקסט המלווה בעת שינוי הבחירה
- ממשק בעברית

## דרישות מערכת

- Python 3.8 ומעלה
- החבילות הבאות:

| חבילה   | שימוש                          |
|---------|--------------------------------|
| `dash`  | מסגרת לבניית האפליקציה         |
| `plotly`| יצירת גרפים אינטראקטיביים      |
| `pandas`| עיבוד נתונים                   |

## התקנה

1. שכפלו את המאגר:

```bash
git clone https://github.com/hazanamit2-cloud/git-practice2.git
cd git-practice2
```

2. (מומלץ) צרו סביבה וירטואלית:

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
# venv\Scripts\activate    # Windows
```

3. התקינו את התלויות:

```bash
pip install dash plotly pandas
```

## הרצה

```bash
python test.py
```

לאחר ההרצה, פתחו בדפדפן:

```
http://127.0.0.1:8050
```

## מבנה הפרויקט

```
git-practice2/
├── test.py      # קוד האפליקציה — הגדרת ה-layout, callbacks והרצת השרת
└── README.md    # קובץ זה
```

## איך זה עובד

1. האפליקציה טוענת את מערך הנתונים **Iris** מ-Plotly Express.
2. שני תפריטים נפתחים (`feature-x`, `feature-y`) מאפשרים לבחור עמודות מספריות.
3. callback מעדכן את גרף הפיזור ואת הטקסט המתאר בכל שינוי בבחירה.

## רישיון

פרויקט לימודי — לשימוש חופשי.
