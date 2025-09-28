from En_text_normalizer import normalize_text
from Fa_text_normalizer import clean_text


noisy_text = """
Hey!!! 😵‍💫 This is a t3st ... text دئلاتعئلا with random123 numbers like 456,<div>
  <h1>⚡  AI Agent ⚡</h1>
emails: crazy.email@abc.com, support@xyz.net
Links: https://weird-link and http://test.org
Some junk $$$ ### *** between words!!!
Arabic: مرحبا بالعالم
Multiple     spaces and <p>, <div>, <a>
line breaks.
"""

print("📄 Original noisy text:")
print(noisy_text)


print("\n🧹 Conservative normalization:")
normalized_conservative = normalize_text(
    noisy_text,
    mode='conservative',
    url_mode='keep',
    email_mode='keep',
    phone_mode='keep',
    lowercase=False,
    expand_contr=False
)
print(normalized_conservative)


print("\n🧼 Aggressive normalization:")
normalized_aggressive = normalize_text(
    noisy_text,
    mode='aggressive',
    url_mode='keep',
    email_mode='keep',
    phone_mode='keep',
    lowercase=True,
    expand_contr=True
)
print(normalized_aggressive)


sample_fa_text = """
<div>
  <h1>⚡ گزارش هفتگی پروژه AI Agent ⚡</h1>

  <p>در این هفته، ما موفق شدیم <b>مدل پردازش زبان طبیعی</b> را برای داده‌های فارسی و انگلیسی fine-tune کنیم. 
  کلمات ترکیب شده مانند `Task45` یا `پروژه۷۸۹` باید اصلاح شوند.</p>

  <p>تست کشیدگی حروف و ایموجی: عااااالیییی 😎🚀، تلاش تیم 💪💻</p>

  <p>اعداد فارسی و انگلیسی: ۰۱۲۳۴۵۶۷۸۹ و 0123456789 باید استاندارد شوند.</p>

  <p>ایمیل‌های تیم: ai.team+2025@company-domain.com و lead.researcher@org.edu باید بدون تغییر باقی بمانند.</p>

  <p>لینک مستندات: https://docs.company.com/projects/ai-agent?version=2.0 و 
     نسخه تست: http://test-env.org:8080/run?task=5</p>

  <p>نویسه‌های عربی: كليه سرويس‌ها به صورت يکپارچه ارائه مي‌شوند.</p>

  <p>علامت‌ها و نویسه‌های اضافی: $$$ /// *** !!! ~~~ ### @@@ &&& ===</p>

  <p>ترکیب متن فارسی و انگلیسی: این سیستم قادر به پردازش text‌های پیچیده است و قابلیت استخراج اطلاعات را دارد.</p>

  <p>فاصله‌ها و نیم‌فاصله‌ها: این     جمله نیم‌فاصله دارد: کتاب‌ها، می‌روم، خانه‌ام</p>
</div>
"""


print("\n Normalized Text (FA):")
normalized_fa = clean_text(sample_fa_text)
print(normalized_fa)


if __name__ == '__main__':
    pass
