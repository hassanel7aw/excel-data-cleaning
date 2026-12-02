# Excel Data Cleaning | تنظيف بيانات Excel

Sample project for my Excel data cleaning service. **All data is fictional.**

| File | What it is |
|---|---|
| `messy_sales.xlsx` | Before: 425 rows with duplicates, mixed date formats, spaces, wrong capitalisation, numbers stored as text, blanks |
| `clean_sales.xlsx` | After: 400 rows, one date format, real numbers, a Total formula, filters, frozen header, and a `cleaning_log` sheet that lists every change |
| `clean_sales.py` | The same steps as a pandas script, for repeat jobs |

## Result
- Duplicate orders removed: **25**
- Rows with a missing Qty or City are **flagged, not guessed**: 32
- Every change is listed in the `cleaning_log` sheet so the client can check it.

## الخلاصة
ملف قبل وبعد: إزالة التكرار، توحيد التواريخ والأسماء، تحويل الأرقام المكتوبة كنص لأرقام حقيقية، وورقة سجل تغييرات. القيم الناقصة بتتعلّم ومش بتتخمّن.
