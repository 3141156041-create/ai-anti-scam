
> 🖥️ **图形窗口版**：下载 Releases 的 `ai-anti-scam-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。
🛡️ ai-anti-scam — مساعد مكافحة الاحتيال بالذكاء الاصطناعي

[en](README.md) · [zh](README.zh-CN.md) · [ja](README.ja.md) · [ko](README.ko.md) · [es](README.es.md) · [fr](README.fr.md) · [de](README.de.md) · [pt](README.pt.md) · [ru](README.ru.md) · [ar](README.ar.md)

الصق رسالة مشبوهة أو نص مكالمة لتحصل على درجة المخاطر والعلامات ونوع الاحتيال المحتمل ونصائح واضحة — لمساعدة الوالدين على التوقف والتحقق، خاصة ضد وجه/صوت مستنسخ بالذكاء الاصطناعي.

## الميزات

- 14 علامة: إلحاح، تحويل، رمز تحقق، انتحال، سرية، تهديدات، سياق وجه/صوت IA، استثمار مضمون، تصيد، بطاقات هدايا/عملات رقمية، طوارئ، كلمات مرور، مشاركة شاشة/تحكم عن بعد، تجميد حساب
- مكافأة للتركيبات الكلاسيكية
- درجة 0–100 ومستوى منخفض/متوسط/مرتفع/حرج مع الأدلة
- نوع الاحتيال + نصائح (كلمة سر عائلية، الاتصال برقم معروف، عدم مشاركة الرموز أبدًا)
- 10 لغات واجهة عبر `--lang`؛ كشف باللغات العشر
- بدون تبعيات، دون اتصال تمامًا، JSON ورموز خروج

## الاستخدام

```bash
pip install -e .            # or run without installing: PYTHONPATH=src
ai-anti-scam --demo
ai-anti-scam --lang ar --for-parents "paste suspicious message here"
ai-anti-scam --lang ar --file examples/scam_family.txt
echo "suspicious text" | ai-anti-scam --lang ar --json
PYTHONPATH=src python3 -m ai_anti_scam --lang ar --demo
```

Exit codes: `0` low · `1` medium · `2` high · `3` critical.

```python
from ai_anti_scam import analyze
r = analyze("Mom, it's your son, I had an accident, wire money now, don't tell dad")
print(r.score, r.level, r.scam_type, [s.category for s in r.signals])
```

## العلامات

`urgency` · `transfer` · `verification_code` · `impersonation` · `secrecy` · `threat` · `deepfake` · `investment` · `phishing` · `unusual_payment` · `emergency` · `personal_info` · `remote_control` · `account_freeze`

## للوالدين

توقف، تحقق بنفسك، ثم قرر. اتفق على كلمة سر عائلية؛ في الفيديو/الصوت اطلبها أو إدارة الرأس والتلويح وإجابة سؤال خاص. العائلة الحقيقية لا تستعجل تحويلًا سريًا ولا تطلب رموزًا.

## الحدود

مساعدة قائمة على قواعد: قد تفوت نصوصًا جديدة أو تنبه لرسالة عاجلة حقيقية. لا تتحقق من الهوية ولا تحل محل الشرطة/البنك.

## الاختبارات

```bash
python3 -m unittest discover -s tests -v  # or: python3 -m pytest -q
```

MIT License.
