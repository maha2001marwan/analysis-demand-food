# تحليل الطلب — Sufra Express

تحليل بيانات طلبات الوجبات لمساعدة الشركة على فهم تغير الطلب، وتركيزه حسب الفئة والمركز، وارتباطه بالعروض والخصومات، وتحديد الوجبات الأعلى تذبذباً.

## المستودع

[المستودع العام على GitHub](https://github.com/maha2001marwan/analysis-demand-food)

## بنية المشروع

- `data/raw/`: ملفات البيانات محلياً فقط؛ مجلد `data/` مستثنى من Git.
- `notebooks/analysis.ipynb`: التحليل وإنتاج النتائج والرسوم والتنبؤ الاختياري.
- `docs/results.json`: الأرقام المصدرية للتقرير، ويُعاد إنشاؤه من الدفتر.
- `reports/report.md`: التقرير، و`reports/figures/`: الرسوم، و`reports/test_predictions.csv`: تنبؤات الاختبار.
- `docs/decisions_cleaning.csv` و`docs/priority_meals.csv`: قرارات التنظيف وقائمة الوجبات ذات أولوية المخزون.

## إعداد البيانات

ضع الملفات الأربعة `train.csv` و`meal_info.csv` و`fulfilment_center_info.csv` و`test.csv` داخل `data/raw/`. لا تغيّر الملفات الخام.

## تثبيت الحزم وتشغيل التحليل

من مجلد المشروع في PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Set-Location notebooks
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
Set-Location ..
python scripts/export_deliverables.py
```

ينفذ الأمر كل الخلايا بالترتيب ويحفظ مخرجات التشغيل في الدفتر، ويحدّث `docs/results.json` والرسوم والتنبؤات. ثم ينشئ الأمر الأخير نسخ HTML وWord وPowerPoint من التقرير والنتائج. يمكن فتح `reports/report.html` في المتصفح وطباعته إلى PDF.

## النتائج والحدود

راجع [التقرير](reports/report.md)؛ كل أرقامه مأخوذة من `docs/results.json`. نتائج العروض والخصومات ارتباطات رصدية ولا تثبت السببية.
