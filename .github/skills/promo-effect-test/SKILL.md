---
name: promo-effect-test
description: Use when the user asks whether promotions (email or homepage feature) or discounts raise demand. Compares the same meal in the same center with and without the promotion, then tests significance.
---
# اختبار أثر العروض
1. أنشئ لكل (center_id, meal_id) متوسط num_orders مع العرض وبدونه، واحتفظ بالأزواج التي لها الحالتان فقط.
2. احسب الرفع = متوسط مع ÷ متوسط بدون − 1 بالنسبة المئوية، وأيضاً الرفع الوسيطي.
3. اختبر الفرق بـ Wilcoxon المزدوج على log(مع/بدون) واذكر قيمة p وعدد الأزواج.
4. للخصم: انحدار log(num_orders) على الخصم والعرضين بعد إزالة متوسط كل زوج، لأن العروض تأتي مع الخصم.
5. اذكر دائماً أن النتيجة ارتباط، وأن العروض قد تتزامن (نسبة التزامن).
6. لا تعدّل data/raw.
