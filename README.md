# Kaggle Intro to Programming — the exercises as a small library

## English

**Course:** Kaggle Learn: Intro to Programming (completed 30 December 2026).

**What was built:** The five lessons' exercises rewritten as testable functions: births per day and per year from a per-minute rate, the house-cost and ring-engraving functions from the functions and data-types lessons, letter grades with conditionals, and the Titanic exercise reduced to a tiny CSV with survived and minors fractions.

**How to run it:**
```bash
python3 -m unittest -v
```

**What was tested:** 6 unit tests covering the arithmetic, both cost functions, the grade boundaries, the CSV fractions and the empty-input guard. All passing.

## العربية

**الكورس:** Kaggle Learn: Intro to Programming (خلص ٣٠ ديسمبر ٢٠٢٦).

**اللي اتبني:** تمارين الدروس الخمسة كمكتبة دوال قابلة للاختبار: عدد المواليد في اليوم والسنة من معدل الدقيقة، دوال تكلفة البيت وحفر الخاتم من درسي الدوال وأنواع البيانات، تقديرات الحروف بالشروط، وتمرين Titanic على ملف CSV صغير بنسب الناجين والقُصّر.

**طريقة التشغيل:**
```bash
python3 -m unittest -v
```

**اللي اتجرب:** ٦ اختبارات: الحسابات، دالتَي التكلفة، حدود التقديرات، نسب الـCSV، وحماية الإدخال الفاضي. كلها ناجحة.

## Interview question

**Q: What is the difference between a function that returns a value and one that prints it, and why does every exercise here return?**

A: A function that prints has one output, text on the screen, and nothing else can use it. A function that returns hands the value back to whoever called it, so that value can be compared, combined and reused without anyone parsing printed text. Every exercise here returns its result (`births_per_day` returns the number of births, it does not print it), which is why the six tests can assert on the values directly instead of capturing stdout.

## سؤال مقابلة

**س: إيه الفرق بين دالة بترجّع قيمة ودالة بتطبع، وليه كل التمارين هنا بترجّع؟**

ج: الدالة اللي بتطبع مخرجها حاجة واحدة، نص على الشاشة، ومفيش حاجة تانية تقدر تستخدمه. الدالة اللي بترجّع بتسلّم القيمة للي ناداها، فتقدر تقارنها وتجمعها وتعيد استخدامها من غير ما حد يفكّ النص المطبوع. كل تمرين هنا بيرجّع نتيجته (`births_per_day` بيرجّع عدد المواليد، مش بيطبعه)، وعشان كده الست اختبارات بتقارن القيم على طول من غير ما تلتقط الـstdout.
