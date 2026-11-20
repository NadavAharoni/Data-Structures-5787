# מבנה נתונים – 44019.1.1

מכללת ירושלים, מדעי המחשב, מסלול סדיר, תשפ"ז סמסטר א.

- [אתר הקורס](https://nadavaharoni.github.io/Data-Structures-5787/) – המצגת והתרגילים.
- [המצגות של הקורס](https://nadavaharoni.github.io/Data-Structures-5787/slides/data-structures-slides.html) (נפתחות בדפדפן)
- [התרגילים](https://nadavaharoni.github.io/Data-Structures-5787/exercises/exercises.html) (נפתחים בדפדפן)
  הקובץ המקורי הוא [exercises.md](exercises/exercises.md), שממנו נוצר דף האינטרנט.
- [קוד לדוגמה](code/)

אפשר גם להוריד את [קובץ המצגות](slides/data-structures-slides.html) ולפתוח אותו בדפדפן במחשב שלכן.

## למורים: איך נוצרות המצגות

המצגת היא קובץ Markdown אחד, [data-structures-slides.md](slides/data-structures-slides.md), שהתוכנה Quarto הופכת למצגת HTML.
הנוסחאות כתובות ב-LaTeX, והאיורים הם קובצי SVG בתיקייה `slides/media`.
את רוב האיורים, ובהם כל ההנפשות צעד אחר צעד, יוצרים סקריפטים של Python בתיקייה `slides/figure-scripts`.

מה צריך:

- התוכנה [Quarto](https://quarto.org) (נבדק עם גרסה 1.10).
- שפת [Python](https://www.python.org) בגרסה 3.12 ומעלה. הסקריפטים משתמשים רק בספרייה הסטנדרטית.

יצירת המצגת מחדש, מהתיקייה הראשית של המאגר:

```
quarto render slides/data-structures-slides.md
```

יצירת איור מחדש (אפשר להריץ מכל תיקייה):

```
python slides/figure-scripts/make_partition_svg.py
```

הסקריפטים של ההנפשות מדפיסים גם את ה-Markdown של השקופיות, להדבקה במצגת.
התרגילים נוצרים באותה דרך מהקובץ [exercises.md](exercises/exercises.md).
הסקריפט `tools/check_rtl.py` מוצא שורות בעברית ש-GitHub או הדפדפן יציגו בכיוון הלא נכון.
כלים נוספים לכתיבת מסמכים בעברית ב-Quarto נמצאים במאגר [QuartoTools](https://github.com/NadavAharoni/QuartoTools).

## רישיון

המצגות, התרגילים והאיורים מופצים ברישיון [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): מותר להעתיק, לשנות, לתרגם ולהפיץ, בתנאי שמציינים את המקור.

הקוד מופץ ברישיון [MIT](LICENSE): התיקיות `code`, `examples`, `slides/figure-scripts` ו-`tools`, וגם קוד ה-CSS וה-JavaScript של המצגת.
