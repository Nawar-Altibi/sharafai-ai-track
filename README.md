<div align="center">

<img src="project-01-multi-agents/screenshots/n8n-orchestrator.png" alt="الوكيل المنسّق لمشروع مصروفي على n8n" width="100%" />

# مسار الذكاء الصنعي · SharafAI

### من كتابة أمر واضح، إلى بوت يرد، إلى فريق وكلاء يعمل معاً

![n8n](https://img.shields.io/badge/n8n-workflows-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-412991?style=flat-square)
![Telegram](https://img.shields.io/badge/Telegram-bots-26A5E4?style=flat-square&logo=telegram&logoColor=white)
![Python](https://img.shields.io/badge/Python-lab-3776AB?style=flat-square&logo=python&logoColor=white)

<sub>Coursework for the SharafAI track: prompt engineering, a Telegram tutor bot, and a multi-agent expense assistant built on n8n.</sub>

</div>

---

<div dir="rtl">

## الطريق حتى الآن

| | الموضوع | ماذا يوجد فيه |
|:---:|---|---|
| **الأسبوع 1** | هندسة الأوامر بإطار T-C-R-E-I | [خمسة أوامر قبل التحسين وبعده](week-01/prompts.md)، و[حلول تمارين المختبر](week-01/lab/) |
| **الأسبوع 2** | بوت تيليغرام يشرح Dart وFlutter | [الـ Workflow](week-02/workflow.json)، و[تعليمات النظام](week-02/system_prompt.md)، و[نتائج الاختبار](week-02/README.md) |
| **المشروع 1** | «مصروفي»: مساعد مصاريف متعدد الوكلاء | [الشرح الكامل والتشغيل](project-01-multi-agents/README.md) |

## المشروع 1: مصروفي

ترسل مصروفك على تيليغرام نصاً أو صوتاً أو صورة فاتورة. يفهم المنسّق الطلب ويوزّعه على ثلاثة وكلاء، ولا يُكتب شيء في الجدول قبل أن تقول «نعم».

</div>

<div align="center">

<img src="project-01-multi-agents/screenshots/03-expense-confirmed.png" width="78%" alt="مسودة المصروف، ثم التسجيل بعد التأكيد" />

</div>

<div dir="rtl">

- **وكيل التسجيل** يجهّز مسودة، ويكتبها بعد التأكيد فقط، ثم يتحقق الكود من الصف.
- **وكيل التحليل** يحسب المجاميع والسقوف والمتبقي بالكود، لا بالتخمين.
- **وكيل الدليل** يجيب من ملف PDF فقط، ويقول «لا أعرف» إذا غابت المعلومة.

</div>

<details>
<summary><b>معمارية النظام</b></summary>
<br />
<img src="project-01-multi-agents/docs/architecture.png" alt="معمارية مصروفي" width="100%" />
</details>

<div dir="rtl">

## قبل أن تشغّل أي شيء

لا يوجد في هذا المستودع أي مفتاح أو Token. كلها محفوظة في n8n Credentials، وملفات JSON فيها قيم بديلة، والمبالغ كلها تجريبية.

</div>
