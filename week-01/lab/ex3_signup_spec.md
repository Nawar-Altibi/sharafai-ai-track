# Exercise 3 - Sign-up screen spec (Arabic learning app, RTL)

## Fields and validation

| # | Field | Component | Required | Validation rule | Error message (AR) | Keyboard / autofill |
|---|---|---|---|---|---|---|
| 1 | الاسم الكامل | TextField | Yes | 3-50 chars, letters (Arabic or Latin) and spaces only | الرجاء إدخال اسمك الكامل (3 أحرف على الأقل) | text, `name` |
| 2 | البريد الجامعي | TextField (LTR inside) | Yes | Valid email format + domain ends with `.edu` or the university domain list | الرجاء استخدام بريدك الجامعي (مثال: name@univ.edu.sy) | email, `email` |
| 3 | كلمة المرور | Password field + show/hide icon | Yes | ≥ 8 chars, 1 letter + 1 digit at least | كلمة المرور يجب أن تكون 8 أحرف على الأقل وتحتوي حرفاً ورقماً | password, `new-password` |
| 4 | تأكيد كلمة المرور | Password field | Yes | Must equal field 3 | كلمتا المرور غير متطابقتين | password |
| 5 | الاختصاص | Dropdown / searchable picker | Yes | Must pick a value from the list | الرجاء اختيار اختصاصك | none |
| 6 | الموافقة على الشروط | Checkbox + link | Yes | Must be checked | يجب الموافقة على الشروط للمتابعة | none |
| 7 | إنشاء حساب | Primary button (full width) | - | Disabled until all fields are valid | - | - |
| 8 | لديك حساب؟ تسجيل الدخول | Text link | - | Navigates to Login | - | - |

Validation timing: validate each field on blur, then live on change after the first error; show the message under the field in red with an icon (not color only).

## Screen states

| State | What the user sees | Behaviour |
|---|---|---|
| Empty | Empty fields with hints, button disabled | Focus on name field is NOT automatic (avoid sudden keyboard) |
| Typing / invalid | Inline errors under the invalid fields | Button stays disabled |
| Loading | Button shows spinner + "جارٍ إنشاء الحساب..." | All inputs disabled, prevent double submit |
| Error (server) | Banner at top: "البريد مسجّل مسبقاً" or "تعذّر الاتصال، حاول مجدداً" | Keep entered data, retry button |
| Success | Check icon + "تم إنشاء حسابك! تحقق من بريدك الجامعي لتفعيل الحساب" | Navigate to email verification screen after 2s or on tap |

## RTL rules

| Item | Rule |
|---|---|
| Layout | Whole screen `Directionality.rtl`; labels and hints right-aligned |
| Email / password input | Text direction LTR inside the field, field itself still aligned to the screen's RTL layout |
| Icons | Back arrow points right; show/hide password icon on the left (end) side |
| Mixed text | English technical terms (e.g. "Computer Science") wrapped with bidi isolation so punctuation does not jump |
| Numbers | Use Western digits (0-9) in email/password, keep consistent across app |

## Accessibility

| Item | Rule |
|---|---|
| Labels | Every field has a visible label + screen-reader label (Semantics / contentDescription) in Arabic |
| Touch targets | ≥ 48×48 dp |
| Contrast | Text ≥ 4.5:1, errors not shown by color only (icon + text) |
| Font scaling | Layout works at 200% text size (scrollable form) |
| Errors | Announced to screen reader when they appear; focus moves to first invalid field on submit |
| Order | Focus order follows visual RTL order: name → email → password → confirm → major → terms → button |
