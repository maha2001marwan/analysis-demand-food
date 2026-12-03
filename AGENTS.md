# AGENTS.md demand analysis

## وصف المشروع
تحليل طلبات شركة توصيل وجبات (اسم افتراضي: Sufra Express) لمعرفة أين يتركز الطلب، وهل تنفع العروض والخصومات، وأي الوجبات متذبذبة وتحتاج مخزوناً احتياطياً.

## البيانات (في data/raw، لا تُعدَّل ولا تُرفع إلى GitHub)
- train.csv: طلبات كل وجبة في كل مركز لكل أسبوع (145 أسبوعاً). الأعمدة: week, center_id, meal_id, checkout_price, base_price, emailer_for_promotion, homepage_featured, num_orders.
- meal_info.csv: category, cuisine لكل meal_id.
- fulfilment_center_info.csv: center_type, op_area (وغيرها) لكل center_id.
- test.csv: الأسابيع 146–155 بدون الطلبات (للتنبؤ الاختياري).

## قواعد العمل
1. اتبع .github/instructions/*.instructions.md (الكود + التقرير).
2. كل رقم في التقرير يجب أن يأتي من results.json الناتج عن notebooks/analysis.ipynb.
3. لا تقل "يسبب" إلا بدليل؛ الارتباط لا يثبت السبب.
4. اطبع عدد الصفوف بعد كل ربط أو حذف.
5. الرسوم في reports/figures، عنوان كل رسم يذكر النتيجة لا الموضوع.
