#!/usr/bin/env python3
"""Generates the static JIIB site pages (EN + FA). Run from anywhere: python3 tools/build.py"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://jiib.site"
STORE = "https://apps.apple.com/app/id6842415091"
SHORTCUT = "https://www.icloud.com/shortcuts/7577fc677f694223bed462932301d192"

ICON = {
 "sms": '<path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H9l-4 3v-3H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/><path d="M8 10h8M8 13h5"/>',
 "bud": '<path d="M5 20V10M12 20V4M19 20v-7"/>',
 "rec": '<path d="M4 12a8 8 0 0 1 14-5.3L20 9M20 4v5h-5M20 12a8 8 0 0 1-14 5.3L4 15M4 20v-5h5"/>',
 "cam": '<path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.5"/>',
 "grp": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6"/><circle cx="17.5" cy="9" r="2.4"/><path d="M17 14c2.5 0 4.5 1.8 4.5 4.5"/>',
 "wid": '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
 "cal": '<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
 "card": '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
 "cloud": '<path d="M7 18a4.5 4.5 0 0 1-.5-9A6 6 0 0 1 18 9.5a4 4 0 0 1-.5 8.5z"/>',
 "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
 "chk":'<path d="M4 6h3M4 12h3M4 18h3M10 6h10M10 12h10M10 18h10"/>',
 "apple": '<path d="M16.4 12.6c0-2.4 2-3.5 2.1-3.6-1.2-1.7-3-1.9-3.6-1.9-1.5-.2-3 .9-3.800.9-.8 0-2-.9-3.300-.9C6 7.100 4.400 8.100 3.600 9.700c-1.800 3.100-.5 7.700 1.300 10.200.9 1.200 1.900 2.600 3.300 2.500 1.300-.1 1.800-.8 3.400-.8 1.500 0 2 .8 3.400.8 1.400 0 2.300-1.200 3.200-2.500 1-1.400 1.400-2.800 1.400-2.900-.1 0-2.700-1-2.700-4.400zM13.900 5.200c.7-.9 1.200-2.100 1.100-3.300-1 0-2.300.7-3 1.600-.7.800-1.200 2-1.100 3.200 1.200.1 2.300-.6 3-1.500z" fill="currentColor" stroke="none"/>',
}
def ic(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

T = {
"en": {
 "dir":"ltr","lang":"en","prefix":"",
 "nav":{"how":"How it works","feat":"Features","banks":"Banks","faq":"FAQ","help":"Setup guides"},
 "store":"Download on the App Store","store_small":"Free for iPhone &amp; iPad",
 "home_title":"JIIB: your bank SMS, logged automatically (iPhone expense tracker)",
 "home_desc":"JIIB logs every bank SMS as an expense or income on your iPhone automatically. Budgets, shared expenses, widget, Jalali dates and Toman, in English and Persian. Free on the App Store.",
 "eyebrow":"Personal finance for iPhone",
 "h1":"Your bank texts you. <em>JIIB logs it</em>",
 "lead":"Every bank SMS becomes an expense or income in JIIB, automatically. No typing, no forgotten purchases. Just pick a category.",
 "meta":["Free, no subscription","Persian &amp; English","Jalali calendar &amp; Toman"],
 "see":"See how it works",
 "toast_t":"Blu Bank · −850,000 T","toast_s":"Pick a category to finish",
 "how_k":"How it works","how_h":"Set it up once. After that, it just works",
 "how_s":"iOS can’t read your texts on its own, so JIIB uses a tiny Shortcuts automation that you create one time per bank. It takes about two minutes.",
 "steps":[("Your bank sends an SMS","Pay with your card as usual. Your bank sends its normal text with the amount and balance."),
          ("A Shortcut passes it to JIIB","A one-time Shortcuts automation watches for texts from your bank and hands the message to JIIB. Nothing else is read."),
          ("JIIB logs it. You pick a category","Amount, type, card and balance are filled in for you. Your phone is unlocked? A category popup appears. Locked? It saves, then notifies you.")],
 "how_note":'Not sure which setup fits your bank? <a href="{help}">Open the setup guides</a>.',
 "sms_from":"Blu Bank","sample_sms":["برداشت ۸۵۰٬۰۰۰ ریال","کارت ۴۱۲۷","مانده ۲٬۴۰۰٬۰۰۰ ریال"],
 "cats":["Food","Transport","Bills","Shopping"],
 "m2":["When I receive a message from","Blu Bank","Run Immediately","Add from Bank SMS"],
 "m3":["Expense","−85,000 T","Blu card · Balance 240,000 T","Pick a category"],
 "show_h":"A calm, clear look at your money",
 "shots":[("01-dashboard","Summary","Balance, month totals and recent activity at a glance."),
          ("16-category-popup","Category popup","Appears the moment a bank SMS arrives."),
          ("12-budgets","Budgets","Monthly or per category. See what’s left."),
          ("11-bank-sms-status","Bank SMS status","Test a sample SMS before the real one arrives.")],
 "feat_k":"Features","feat_h":"Everything you need. Nothing you don’t",
 "feats":[("sms","Automatic SMS logging","Bank texts become transactions with amount, card and balance. Supports Persian and English digits, deposits and withdrawals.","big"),
          ("bud","Budgets","Set a monthly total or per category and watch the bar fill.",""),
          ("cam","Receipts","Attach a photo to any transaction.",""),
          ("grp","Shared expenses","Split costs with friends in groups, in the Splitwise style.",""),
          ("rec","Recurring","Rent, subscriptions and salary add themselves on schedule.",""),
          ("wid","Home Screen widget","Your balance and spending without opening the app.",""),
          ("lock","Face ID &amp; privacy","Lock the app with Face ID. Your data is yours.",""),
          ("cal","Persian &amp; Jalali dates","Full Persian interface, right-to-left layout and the Jalali calendar. Switch to English any time.","big"),
          ("card","Cards &amp; balances","Add each bank card and see its balance, updated from every SMS.",""),
          ("chk","Review inbox","Anything uncategorized waits in one place until you sort it.","")],
 "banks_k":"Supported banks","banks_h":"Works with the SMS your bank already sends",
 "banks_s":"JIIB reads the amount, deposit or withdrawal, and the balance from the text. Rials are converted to Toman for you.",
 "banks":["Blu Bank","Bankino","Mehr Iran (Qarz al-Hasna)","Resalat","Refah","Middle East Bank","Mellat","Saderat"],
 "banks_note":"Tested with real SMS from these banks. Don’t see yours? Many others use similar wording and work too. Send us a sample at <a href=\"mailto:info@jiib.site\">info@jiib.site</a> and we’ll add it.",
 "priv_k":"Privacy","priv_h":"Your money, your business",
 "priv":[("eye","Only the SMS you choose","The automation runs only for the bank you set up. JIIB never reads your other messages."),
         ("cloud","Synced securely","Your records sync through our secure database so you can sign in on a new phone. Never sold, never shared."),
         ("lock","You can leave any time","Delete your account from Settings → Account and your personal records go with it.")],
 "priv_link":'Read the full <a href="{privacy}">privacy policy</a>.',
 "faq_k":"FAQ","faq_h":"Questions people ask",
 "faq":[("Which iPhone do I need?","JIIB needs iOS 16 or later. The one-tap bank shortcut install needs iOS 27; on earlier versions, follow the short manual guide with screenshots."),
        ("My bank’s SMS has no bank name. Will it work?","Yes. If the text comes from a number, you can save it as a contact. If it has only a card or account number, you match on the last 4 digits instead. See the <a href=\"{help}\">setup guides</a> for each case."),
        ("Does JIIB read all my text messages?","No. iOS doesn’t let apps read your texts. Only the messages that match your Shortcuts automation are passed to JIIB, and only from the bank you chose."),
        ("Toman or Rial?","Bank texts are in rials. JIIB converts them and shows everything in Toman, with commas, like 12,000 T."),
        ("What happens when my phone is locked?","JIIB saves the transaction and sends a notification. Tap it to choose a category. Anything uncategorized also waits in Transactions → Review."),
        ("Is JIIB free? Is there an Android version?","JIIB is free, with no subscription. It is available on iPhone and iPad only for now."),
        ("How do I contact you?","Email <a href=\"mailto:info@jiib.site\">info@jiib.site</a> or visit the <a href=\"{support}\">support page</a>.")],
 "band_h":"Stop typing your expenses","band_p":"Download JIIB and set up your first bank in two minutes.",
 "foot":"© 2026 JIIB","f_support":"Support","f_privacy":"Privacy","f_help":"Setup guides","f_reset":"Reset password",
 "lang_label":"Language",
 # help
 "help_title":"Bank SMS setup guides | JIIB","help_desc":"Step-by-step guides to log your bank SMS automatically in JIIB with iPhone Shortcuts. Pick the guide that matches how your bank’s text looks.",
 "help_h":"Set up automatic logging","help_s":"Pick the one that matches how your bank’s text looks. You only do this once per bank. About two minutes.",
 "crumb_home":"Home","crumb_help":"Setup guides",
 "paths":[("phone-number","Sender is a phone number","Texts come from a number like +98 21 …","Can save as contact","mint"),
          ("bank-name","Sender is a name","Texts come from a name, like Blu Bank. This includes one-tap install for Blu.","Name only","sand"),
          ("account-only","Only an account number","The text never names the bank, only your card or account.","No bank name","rose")],
 "before":"Before you start",
 "before_items":["Install JIIB and add your card. Write the <b>Bank Name</b> in Persian exactly as it appears in the SMS, for example <code>بلو</code>.","In JIIB open <b>More → Bank SMS → Set Up Auto-Logging</b> to follow these steps inside the app.","Open the Shortcuts app on your iPhone (it’s pre-installed)."],
 "g":{
  "phone-number":("Sender is a phone number","Your bank’s texts arrive from a phone number such as +98 21 …","phone","path1-en",[
     ("Save the bank’s number","In Messages, open a bank text, tap the number at the top and choose <b>Add to Contacts</b>."),
     ("Open Automation","In Shortcuts, tap <b>Automation</b>, then <b>+</b> and choose <b>Message</b>."),
     ("Set the Sender","Tap <b>Sender</b>, pick the contact you just saved, and turn on <b>Run Immediately</b>."),
     ("Add JIIB’s action","Search for <b>Add from Bank SMS</b> and tap the result with the JIIB icon."),
     ("Connect the message","Tap <b>Message Text</b>, then <b>Select Variable</b>, then <b>Message</b>. Leave the Card field empty so JIIB matches by bank name, or pick a card.")]),
  "bank-name":("Sender is a name","Your bank’s texts arrive from a name like Blu Bank, which can’t be saved as a contact.","name","g-B3-en",[
     ("Open Automation","In Shortcuts, tap <b>Automation</b>, then <b>+</b> and choose <b>Message</b>."),
     ("Leave Sender empty","Don’t pick a Sender. Turn on <b>Run Immediately</b>."),
     ("Use Message Contains","Tap <b>Add Filter</b>, choose <b>Message Contains</b> and type the bank name in Persian, for example <code>بلو</code>."),
     ("Add JIIB’s action","Search for <b>Add from Bank SMS</b> and tap the result with the JIIB icon."),
     ("Connect the message","Tap <b>Message Text</b>, then <b>Select Variable</b>, then <b>Message</b>.")]),
  "account-only":("Only an account number","The text never names the bank. It only shows your card or account number.","acct","g-C3-en",[
     ("Find a word that repeats","Look in a bank text for your last 4 card digits, or a word that is always there, like <code>مانده</code> or <code>برداشت</code>."),
     ("Open Automation","In Shortcuts, tap <b>Automation</b>, then <b>+</b> and choose <b>Message</b>. Leave Sender empty and turn on <b>Run Immediately</b>."),
     ("Use Message Contains","Tap <b>Add Filter</b>, choose <b>Message Contains</b> and enter those digits or that word."),
     ("Add JIIB’s action","Search for <b>Add from Bank SMS</b> and tap the result with the JIIB icon."),
     ("Connect the message and pick your card","Tap <b>Message Text</b>, then <b>Select Variable</b>, then <b>Message</b>. Then tap the Card field and choose your card, since the text has no bank name.")]),
 },
 "blu_h":"Blu Bank on iOS 27: one tap","blu_p":"On iOS 27, JIIB can install the Blu automation for you. In JIIB tap <b>Install Blu Bank Automation</b>, or open the shared shortcut directly.","blu_btn":"Open the Blu shortcut",
 "done_h":"That’s it","done_p":"Next time your bank texts you, JIIB logs it. Use <b>More → Bank SMS Status</b> in the app to test with a sample SMS.",
 "tip":"Tip: when your phone is unlocked, the category popup appears right away. When it’s locked, JIIB saves the transaction and sends a notification.",
 "other_guides":"Other guides",
 "support_title":"Support","other_lang":"فارسی","other_lang_code":"fa",
},
"fa": {
 "dir":"rtl","lang":"fa","prefix":"/fa",
 "nav":{"how":"چطور کار می‌کند","feat":"امکانات","banks":"بانک‌ها","faq":"پرسش‌ها","help":"راهنمای راه‌اندازی"},
 "store":"دریافت از App Store","store_small":"رایگان برای آیفون و آیپد",
 "home_title":"جیب | ثبت خودکار هزینه از پیامک بانک (اپ مدیریت مالی آیفون)",
 "home_desc":"جیب هر پیامک بانکی را روی آیفون به‌صورت خودکار به‌عنوان هزینه یا درآمد ثبت می‌کند. بودجه، دنگ، ویجت، تاریخ شمسی و تومان. فارسی و انگلیسی. رایگان در اپ‌استور.",
 "eyebrow":"مدیریت مالی شخصی برای آیفون",
 "h1":"بانک پیامک می‌دهد، <em>جیب ثبت می‌کند</em>",
 "lead":"هر پیامک بانکی خودش در جیب به یک هزینه یا درآمد تبدیل می‌شود. بدون تایپ، بدون خرج فراموش‌شده. فقط دسته‌بندی را انتخاب کنید.",
 "meta":["رایگان، بدون اشتراک","فارسی و انگلیسی","تقویم شمسی و تومان"],
 "see":"ببینید چطور کار می‌کند",
 "toast_t":"بلو · خرج ۸۵۰٬۰۰۰ تومان","toast_s":"برای تکمیل، دسته‌بندی را انتخاب کنید",
 "how_k":"چطور کار می‌کند","how_h":"یک بار راه بیندازید، بقیه‌اش خودکار است",
 "how_s":"آیفون به‌تنهایی اجازهٔ خواندن پیامک‌ها را به اپ‌ها نمی‌دهد. برای همین جیب از یک اتوماسیون کوچک در برنامهٔ Shortcuts استفاده می‌کند که برای هر بانک فقط یک بار می‌سازید. حدود دو دقیقه طول می‌کشد.",
 "steps":[("بانک پیامک می‌فرستد","مثل همیشه با کارت پرداخت می‌کنید و بانک پیامک معمولی را با مبلغ و مانده می‌فرستد."),
          ("Shortcuts پیامک را به جیب می‌دهد","یک اتوماسیون که فقط یک بار می‌سازید، منتظر پیامک بانک شما می‌ماند و متن آن را به جیب می‌دهد. هیچ پیامک دیگری خوانده نمی‌شود."),
          ("جیب ثبت می‌کند، شما دسته‌بندی می‌کنید","مبلغ، نوع تراکنش، کارت و مانده خودکار پر می‌شود. گوشی باز است؟ پنجرهٔ دسته‌بندی نشان داده می‌شود. قفل است؟ ثبت می‌شود و اعلان می‌گیرید.")],
 "how_note":'نمی‌دانید کدام روش به بانک شما می‌خورد؟ <a href="{help}">راهنمای راه‌اندازی</a> را ببینید.',
 "sms_from":"بلو بانک","sample_sms":["برداشت ۸۵۰٬۰۰۰ ریال","کارت ۴۱۲۷","مانده ۲٬۴۰۰٬۰۰۰ ریال"],
 "cats":["خوراک","حمل‌ونقل","قبوض","خرید"],
 "m2":["وقتی پیامکی برسد از","بلو بانک","اجرای فوری","Add from Bank SMS"],
 "m3":["هزینه","۸۵٬۰۰۰ تومان","کارت بلو · مانده ۲۴۰٬۰۰۰ تومان","دسته‌بندی را انتخاب کنید"],
 "show_h":"نگاهی آرام و روشن به پول شما",
 "shots":[("01-dashboard","خلاصه","موجودی، جمع ماه و تراکنش‌های اخیر در یک نگاه."),
          ("16-category-popup","پنجرهٔ دسته‌بندی","لحظه‌ای که پیامک بانک می‌رسد باز می‌شود."),
          ("12-budgets","بودجه‌ها","ماهانه یا برای هر دسته. ببینید چقدر مانده."),
          ("11-bank-sms-status","وضعیت پیامک بانک","پیش از پیامک واقعی، با یک نمونه امتحان کنید.")],
 "feat_k":"امکانات","feat_h":"هرچه لازم دارید. نه بیشتر",
 "feats":[("sms","ثبت خودکار از پیامک","پیامک بانک با مبلغ، کارت و مانده تبدیل به تراکنش می‌شود. ارقام فارسی و انگلیسی، واریز و برداشت پشتیبانی می‌شود.","big"),
          ("bud","بودجه","بودجهٔ ماهانه یا برای هر دسته بگذارید و پر شدن نوار را ببینید.",""),
          ("cam","رسید","به هر تراکنش یک عکس پیوست کنید.",""),
          ("grp","دنگ و خرج مشترک","هزینه‌ها را در گروه با دوستانتان تقسیم کنید.",""),
          ("rec","تکرارشونده","اجاره، اشتراک و حقوق سر وقت خودشان ثبت می‌شوند.",""),
          ("wid","ویجت صفحهٔ اصلی","موجودی و خرج را بدون باز کردن اپ ببینید.",""),
          ("lock","Face ID و حریم خصوصی","اپ را با Face ID قفل کنید. داده‌ها مال خودتان است.",""),
          ("cal","فارسی و تاریخ شمسی","رابط کاملاً فارسی، چیدمان راست‌به‌چپ و تقویم شمسی. هر وقت خواستید انگلیسی کنید.","big"),
          ("card","کارت‌ها و موجودی","هر کارت بانکی را اضافه کنید و موجودی‌اش را با هر پیامک به‌روز ببینید.",""),
          ("chk","صندوق بازبینی","هر چیزی که هنوز دسته ندارد، یک‌جا منتظر می‌ماند تا مرتبش کنید.","")],
 "banks_k":"بانک‌های پشتیبانی‌شده","banks_h":"با همان پیامکی که بانک‌تان می‌فرستد کار می‌کند",
 "banks_s":"جیب مبلغ، واریز یا برداشت و مانده را از متن پیامک می‌خواند و ریال را برای شما به تومان تبدیل می‌کند.",
 "banks":["بلو","بانکینو","قرض‌الحسنه مهر ایران","رسالت","رفاه","خاورمیانه","ملت","صادرات"],
 "banks_note":"با پیامک واقعی همین بانک‌ها آزمایش شده است. بانک شما نیست؟ بسیاری از بانک‌ها قالب مشابهی دارند و جواب می‌دهند. یک نمونه به <a href=\"mailto:info@jiib.site\">info@jiib.site</a> بفرستید تا اضافه کنیم.",
 "priv_k":"حریم خصوصی","priv_h":"پول شما، موضوع خصوصی شماست",
 "priv":[("eye","فقط پیامکی که خودتان انتخاب می‌کنید","اتوماسیون فقط برای بانکی که راه انداخته‌اید کار می‌کند. جیب پیامک‌های دیگر شما را نمی‌خواند."),
         ("cloud","همگام‌سازی امن","اطلاعات شما از طریق پایگاه داده‌مان همگام می‌شود تا روی گوشی جدید هم وارد شوید. هرگز فروخته یا به اشتراک گذاشته نمی‌شود."),
         ("lock","هر وقت خواستید بروید","از تنظیمات ← حساب، حسابتان را حذف کنید تا اطلاعات شخصی‌تان هم پاک شود.")],
 "priv_link":'<a href="{privacy}">سیاست حریم خصوصی</a> را کامل بخوانید (انگلیسی).',
 "faq_k":"پرسش‌ها","faq_h":"سؤال‌هایی که زیاد می‌پرسند",
 "faq":[("به چه آیفونی نیاز دارم؟","جیب به iOS 16 یا جدیدتر نیاز دارد. نصب یک‌ضربهٔ میان‌بر بانک به iOS 27 نیاز دارد؛ در نسخه‌های قدیمی‌تر راهنمای کوتاه دستی با تصویر را دنبال کنید."),
        ("پیامک بانک من اسم بانک ندارد. کار می‌کند؟","بله. اگر پیامک از یک شماره می‌آید، شماره را در مخاطبین ذخیره کنید. اگر فقط شمارهٔ کارت یا حساب دارد، با چهار رقم آخر تطبیق بدهید. برای هر حالت <a href=\"{help}\">راهنمای راه‌اندازی</a> را ببینید."),
        ("جیب همهٔ پیامک‌های من را می‌خواند؟","نه. iOS به اپ‌ها اجازهٔ خواندن پیامک نمی‌دهد. فقط پیامک‌هایی که با اتوماسیون Shortcuts شما می‌خوانند و فقط از بانکی که انتخاب کرده‌اید به جیب می‌رسد."),
        ("تومان یا ریال؟","پیامک بانک‌ها به ریال است. جیب آن را تبدیل می‌کند و همه‌چیز را با تومان و جداکنندهٔ هزارگان نشان می‌دهد، مثل ۱۲٬۰۰۰ تومان."),
        ("وقتی گوشی قفل است چه می‌شود؟","جیب تراکنش را ذخیره می‌کند و اعلان می‌فرستد. روی آن بزنید و دسته‌بندی را انتخاب کنید. موارد بدون دسته هم در تراکنش‌ها ← بازبینی می‌مانند."),
        ("جیب رایگان است؟ نسخهٔ اندروید دارد؟","جیب رایگان است و اشتراک ندارد. فعلاً فقط برای آیفون و آیپد منتشر شده است."),
        ("چطور با شما تماس بگیرم؟","به <a href=\"mailto:info@jiib.site\">info@jiib.site</a> ایمیل بزنید یا <a href=\"{support}\">صفحهٔ پشتیبانی</a> را ببینید.")],
 "band_h":"دیگر هزینه‌ها را دستی ننویسید","band_p":"جیب را نصب کنید و اولین بانک را در دو دقیقه راه بیندازید.",
 "foot":"© ۲۰۲۶ جیب","f_support":"پشتیبانی","f_privacy":"حریم خصوصی","f_help":"راهنمای راه‌اندازی","f_reset":"بازیابی رمز عبور",
 "lang_label":"زبان",
 "help_title":"راهنمای راه‌اندازی پیامک بانک | جیب","help_desc":"راهنمای قدم‌به‌قدم برای ثبت خودکار پیامک بانک در جیب با Shortcuts آیفون. راهنمایی را انتخاب کنید که با شکل پیامک بانک شما بخواند.",
 "help_h":"راه‌اندازی ثبت خودکار","help_s":"راهنمایی را انتخاب کنید که با شکل پیامک بانک شما یکی است. برای هر بانک فقط یک بار لازم است و حدود دو دقیقه طول می‌کشد.",
 "crumb_home":"خانه","crumb_help":"راهنمای راه‌اندازی",
 "paths":[("phone-number","فرستنده یک شماره است","پیامک از شماره‌ای مثل ‎+98 21 …‎ می‌آید","قابل ذخیره در مخاطبین","mint"),
          ("bank-name","فرستنده یک نام است","پیامک از یک نام می‌آید، مثل «بلو بانک». نصب یک‌ضربهٔ بلو هم همین‌جاست.","فقط نام","sand"),
          ("account-only","فقط شمارهٔ حساب","پیامک اصلاً اسم بانک ندارد، فقط شمارهٔ کارت یا حساب.","بدون نام بانک","rose")],
 "before":"قبل از شروع",
 "before_items":["جیب را نصب و کارتتان را اضافه کنید. <b>نام بانک</b> را فارسی و دقیقاً مثل پیامک بنویسید، مثلاً <code>بلو</code>.","در جیب به <b>بیشتر ← پیامک بانک ← راه‌اندازی ثبت خودکار</b> بروید تا همین مراحل را داخل اپ ببینید.","برنامهٔ Shortcuts (میان‌برها) را در آیفون باز کنید؛ از قبل نصب است."],
 "g":{
  "phone-number":("فرستنده یک شماره است","پیامک‌های بانک شما از یک شماره مثل ‎+98 21 …‎ می‌آید.","phone","g-chooser-fa",[
     ("شمارهٔ بانک را ذخیره کنید","در Messages یک پیامک بانک را باز کنید، روی شماره بالای صفحه بزنید و <b>Add to Contacts</b> را انتخاب کنید."),
     ("Automation را باز کنید","در Shortcuts روی <b>Automation</b> بزنید، بعد <b>+</b> و <b>Message</b> را انتخاب کنید."),
     ("فرستنده را تعیین کنید","روی <b>Sender</b> بزنید، مخاطبی که ذخیره کردید را انتخاب کنید و <b>Run Immediately</b> را روشن کنید."),
     ("اکشن جیب را اضافه کنید","عبارت <b>Add from Bank SMS</b> را جست‌وجو کنید و روی نتیجه‌ای که آیکون جیب دارد بزنید."),
     ("پیامک را وصل کنید","روی <b>Message Text</b> بزنید، بعد <b>Select Variable</b> و بعد <b>Message</b>. فیلد Card را خالی بگذارید تا جیب با نام بانک تطبیق بدهد، یا یک کارت انتخاب کنید.")]),
  "bank-name":("فرستنده یک نام است","پیامک‌های بانک شما از یک نام مثل «بلو بانک» می‌آید که در مخاطبین ذخیره نمی‌شود.","name","g-B3-fa",[
     ("Automation را باز کنید","در Shortcuts روی <b>Automation</b> بزنید، بعد <b>+</b> و <b>Message</b> را انتخاب کنید."),
     ("Sender را خالی بگذارید","فرستنده را انتخاب نکنید. فقط <b>Run Immediately</b> را روشن کنید."),
     ("از Message Contains استفاده کنید","روی <b>Add Filter</b> بزنید، <b>Message Contains</b> را انتخاب کنید و نام بانک را فارسی بنویسید، مثلاً <code>بلو</code>."),
     ("اکشن جیب را اضافه کنید","عبارت <b>Add from Bank SMS</b> را جست‌وجو کنید و روی نتیجه‌ای که آیکون جیب دارد بزنید."),
     ("پیامک را وصل کنید","روی <b>Message Text</b> بزنید، بعد <b>Select Variable</b> و بعد <b>Message</b>.")]),
  "account-only":("فقط شمارهٔ حساب","پیامک اسم بانک ندارد و فقط شمارهٔ کارت یا حساب را نشان می‌دهد.","acct","g-C3-en",[
     ("کلمه‌ای که تکرار می‌شود را پیدا کنید","در یک پیامک بانک دنبال چهار رقم آخر کارت بگردید، یا کلمه‌ای که همیشه هست، مثل <code>مانده</code> یا <code>برداشت</code>."),
     ("Automation را باز کنید","در Shortcuts روی <b>Automation</b> بزنید، بعد <b>+</b> و <b>Message</b>. Sender را خالی بگذارید و <b>Run Immediately</b> را روشن کنید."),
     ("از Message Contains استفاده کنید","روی <b>Add Filter</b> بزنید، <b>Message Contains</b> را انتخاب کنید و همان ارقام یا کلمه را وارد کنید."),
     ("اکشن جیب را اضافه کنید","عبارت <b>Add from Bank SMS</b> را جست‌وجو کنید و روی نتیجه‌ای که آیکون جیب دارد بزنید."),
     ("پیامک را وصل کنید و کارت را انتخاب کنید","روی <b>Message Text</b> بزنید، بعد <b>Select Variable</b> و بعد <b>Message</b>. سپس روی فیلد Card بزنید و کارتتان را انتخاب کنید، چون پیامک نام بانک ندارد.")]),
 },
 "blu_h":"بلو در iOS 27: فقط یک ضربه","blu_p":"در iOS 27 جیب می‌تواند اتوماسیون بلو را برایتان نصب کند. در جیب روی <b>Install Blu Bank Automation</b> بزنید یا میان‌بر اشتراکی را مستقیم باز کنید.","blu_btn":"باز کردن میان‌بر بلو",
 "done_h":"تمام","done_p":"دفعهٔ بعد که بانک پیامک بدهد، جیب ثبتش می‌کند. با <b>بیشتر ← وضعیت پیامک بانک</b> در اپ می‌توانید با یک پیامک نمونه امتحان کنید.",
 "tip":"نکته: وقتی گوشی باز است، پنجرهٔ دسته‌بندی فوراً نشان داده می‌شود. وقتی قفل است، جیب تراکنش را ذخیره می‌کند و اعلان می‌فرستد.",
 "other_guides":"راهنماهای دیگر",
 "support_title":"پشتیبانی","other_lang":"English","other_lang_code":"en",
}}

SUP = {"en":"/support/","fa":"/fa/support/"}
RST = {"en":"/resetpassword","fa":"/fa/resetpassword"}

def url(lang, path=""):
    p = T[lang]["prefix"] + "/" + path
    return p if p.endswith("/") or not path else p
def u(lang, path=""):
    base = T[lang]["prefix"] + "/"
    if path == "resetpassword": return T[lang]["prefix"] + "/resetpassword"
    return base + (path + "/" if path else "")

def head(lang, title, desc, path, og_img="/assets/img/og.jpg", extra=""):
    t = T[lang]; other = "fa" if lang=="en" else "en"
    return f'''<!doctype html>
<html lang="{t['lang']}" dir="{t['dir']}" class="nojs"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer"><meta name="theme-color" content="#223d43">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{u(lang,path)}">
<link rel="alternate" hreflang="en" href="{SITE}{u('en',path)}">
<link rel="alternate" hreflang="fa" href="{SITE}{u('fa',path)}">
<link rel="alternate" hreflang="x-default" href="{SITE}{u('en',path)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="JIIB">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{u(lang,path)}"><meta property="og:image" content="{SITE}{og_img}">
<meta property="og:locale" content="{'fa_IR' if lang=='fa' else 'en_US'}"><meta property="og:locale:alternate" content="{'en_US' if lang=='fa' else 'fa_IR'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6842415091">
<link rel="icon" href="/icon.png"><link rel="apple-touch-icon" href="/icon.png">
<link rel="preload" href="/assets/fonts/vazirmatn.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script>{extra}
</head><body>
<a class="skip" href="#main">{'Skip to content' if lang=='en' else 'رفتن به محتوا'}</a>
'''

def header(lang, path, home):
    t = T[lang]; other = "fa" if lang=="en" else "en"
    pre = "" if home else u(lang)
    n = t["nav"]
    links = (f'<a class="hide-m" href="{pre}#how">{n["how"]}</a><a class="hide-m" href="{pre}#features">{n["feat"]}</a>'
             f'<a class="hide-m" href="{pre}#banks">{n["banks"]}</a><a class="hide-m" href="{pre}#faq">{n["faq"]}</a>'
             f'<a class="keep" href="{u(lang,"help")}">{n["help"]}</a>')
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{u(lang)}"><img src="/assets/img/logo-180.png" width="38" height="38" alt="">JIIB</a>
<nav class="nav" aria-label="Main">{links}
<span class="lang" role="group" aria-label="{t['lang_label']}"><a href="{u('en',path)}" hreflang="en" lang="en" {'aria-current="true"' if lang=='en' else ''}>EN</a><a href="{u('fa',path)}" hreflang="fa" lang="fa" {'aria-current="true"' if lang=='fa' else ''}>فا</a></span></nav>
</div></header>
'''

def footer(lang):
    t = T[lang]
    return f'''<footer><div class="wrap"><span>{t['foot']}</span>
<nav aria-label="Footer"><a href="{u(lang,'help')}">{t['f_help']}</a><a href="{SUP[lang]}">{t['f_support']}</a><a href="/privacy/">{t['f_privacy']}</a><a href="{RST[lang]}">{t['f_reset']}</a><a href="mailto:info@jiib.site">info@jiib.site</a></nav></div></footer>
</body></html>
'''

def phone(img, alt, cls=""):
    return f'<div class="phone {cls}"><img src="/assets/img/{img}.jpg" alt="{html.escape(alt)}" loading="lazy" decoration="async"></div>'

def store_btn(lang, cls="primary"):
    t=T[lang]; return f'<a class="btn {cls}" href="{STORE}">{ic("apple")}<span>{t["store"]}</span></a>'

def home(lang):
    t = T[lang]
    pf = "" if lang=="fa" else "en-"
    hero_img = pf+"01-dashboard"
    popup = pf+"16-category-popup"
    hero = f'''<main id="main"><div class="wrap"><section class="hero" style_="">
<div class="in"><div>
<span class="eyebrow">{t['eyebrow']}</span>
<h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<div class="cta">{store_btn(lang)}<a class="btn ghost" href="#how">{t['see']}</a></div>
<div class="meta">{''.join(f"<span>{m}</span>" for m in t['meta'])}</div></div>
<div class="stage" aria-hidden="false"><img class="leaf" src="/assets/img/ginkgo.png" alt="" width="420" height="420">
<div class="phone a"><img src="/assets/img/{hero_img}.jpg" alt="{'JIIB summary screen' if lang=='en' else 'صفحهٔ خلاصهٔ جیب'}" fetchpriority="high"></div>
<div class="phone b"><img src="/assets/img/{popup}.jpg" alt="{'JIIB category popup' if lang=='en' else 'پنجرهٔ دسته‌بندی جیب'}"></div>
<div class="toast"><span class="dot">{ic('sms')}</span><span><b>{t['toast_t']}</b><small>{t['toast_s']}</small></span></div></div>
</div></section></div>'''
    s = t["steps"]
    cats = "".join(f"<span>{c}</span>" for c in t["cats"])
    how = f'''<section id="how"><div class="wrap"><div class="head rv"><h2>{t['how_h']}</h2><p class="sub">{t['how_s']}</p></div>
<div class="steps">
<div class="step rv"><div class="n">{'۱' if lang=='fa' else '1'}</div><h3>{s[0][0]}</h3><p>{s[0][1]}</p><div class="mini m1"><div class="from">{t['sms_from']}</div><div class="bubble">{t['sample_sms'][0]}<br>{t['sample_sms'][1]}<br>{t['sample_sms'][2]}</div></div></div>
<div class="step rv"><div class="n">{'۲' if lang=='fa' else '2'}</div><h3>{s[1][0]}</h3><p>{s[1][1]}</p><div class="mini m2"><div class="row">{t['m2'][0]}</div><div class="row"><span class="tagx">{t['m2'][1]}</span></div><div class="row sw"><span>{t['m2'][2]}</span><i class="tog"></i></div><span class="pill"><i></i>{t['m2'][3]}</span></div></div>
<div class="step rv"><div class="n">{'۳' if lang=='fa' else '3'}</div><h3>{s[2][0]}</h3><p>{s[2][1]}</p><div class="mini m3"><div class="tx"><span class="amt"><small>{t['m3'][0]}</small><b>{t['m3'][1]}</b></span><small>{t['m3'][2]}</small></div><small class="pick">{t['m3'][3]}</small><div class="cats">{cats}</div></div></div>
</div><p class="note rv">{t['how_note'].format(help=u(lang,'help'))}</p></div></section>'''
    shots = "".join(f'<figure class="rv"><div class="phone"><img src="/assets/img/{("" if lang=="fa" else "en-")+i}.jpg" alt="{n}" loading="lazy" decoding="async"></div><figcaption>{n}<small>{d}</small></figcaption></figure>' for i,n,d in t["shots"])
    show = f'<section id="screens"><div class="wrap"><div class="head rv"><h2>{t["show_h"]}</h2></div><div class="show">{shots}</div></div></section>'
    cards = "".join(f'<div class="card {c} rv"><div class="ic">{ic(k)}</div><h3>{h}</h3><p>{p}</p></div>' for k,h,p,c in t["feats"])
    feats = f'<section id="features"><div class="wrap"><div class="head rv"><h2>{t["feat_h"]}</h2></div><div class="grid">{cards}</div></div></section>'
    chips = "".join(f'<span class="chip">{b}</span>' for b in t["banks"])
    banks = f'<section id="banks"><div class="wrap"><div class="banks rv"><div><h2>{t["banks_h"]}</h2><p class="sub">{t["banks_s"]}</p></div><div><div class="chips">{chips}</div><small>{t["banks_note"]}</small></div></div></div></section>'
    pc = "".join(f'<div class="card rv"><div class="ic">{ic(k)}</div><h3>{h}</h3><p>{p}</p></div>' for k,h,p in t["priv"])
    priv = f'<section id="privacy"><div class="wrap"><div class="head rv"><h2>{t["priv_h"]}</h2></div><div class="priv">{pc}</div><p class="note rv">{t["priv_link"].format(privacy="/privacy/")}</p></div></section>'
    faqs = "".join(f'<details class="rv"><summary>{q}</summary><p>{a.format(help=u(lang,"help"),support=SUP[lang])}</p></details>' for q,a in t["faq"])
    faq = f'<section id="faq"><div class="wrap"><div class="head rv"><h2>{t["faq_h"]}</h2></div><div class="faq">{faqs}</div></div></section>'
    band = f'<div class="wrap"><div class="band rv"><div><h2>{t["band_h"]}</h2><p>{t["band_p"]}</p></div>{store_btn(lang)}</div></div></main>'
    ld = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"MobileApplication","name":"JIIB","operatingSystem":"iOS","applicationCategory":"FinanceApplication","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"url":"https://apps.apple.com/app/id6842415091","inLanguage":["en","fa"]}</script>'''
    return head(lang, t["home_title"], t["home_desc"], "") .replace("</head>", ld+"</head>") + header(lang,"",True) + hero + how + show + feats + banks + priv + faq + band + footer(lang)

def helpindex(lang):
    t = T[lang]
    paths = "".join(f'<a class="path {c if c!="mint" else ""} rv" href="{u(lang,"help/"+s)}"><span class="tag">{tag}</span><h3>{h}</h3><p>{p}</p></a>' for s,h,p,tag,c in t["paths"])
    before = "".join(f"<li>{x}</li>" for x in t["before_items"])
    body = f'''<main id="main"><div class="wrap doc"><div class="crumbs"><a href="{u(lang)}">{t['crumb_home']}</a> / {t['crumb_help']}</div>
<h1>{t['help_h']}</h1><p class="sub">{t['help_s']}</p><div class="paths">{paths}</div>
<section><h2>{t['before']}</h2><ul class="legal">{''.join(f"<li>{x}</li>" for x in t['before_items'])}</ul></section></div></main>'''
    return head(lang, t["help_title"], t["help_desc"], "help") + header(lang,"help",False) + body + footer(lang)

def helppage(lang, slug):
    t = T[lang]; h, intro, kind, shot, steps = t["g"][slug]
    lis = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in steps)
    extra = ""
    if slug == "bank-name":
        extra = f'<div class="tip"><b>{t["blu_h"]}</b><br>{t["blu_p"]} <a class="kbd" href="{SHORTCUT}">{t["blu_btn"]}</a></div>'
    others = "".join(f'<a class="path {c if c!="mint" else ""}" href="{u(lang,"help/"+s)}"><span class="tag">{tag}</span><h3>{hh}</h3></a>' for s,hh,p,tag,c in t["paths"] if s!=slug)
    title = f"{h} | {t['crumb_help']} | JIIB"
    body = f'''<main id="main"><div class="wrap doc"><div class="crumbs"><a href="{u(lang)}">{t['crumb_home']}</a> / <a href="{u(lang,'help')}">{t['crumb_help']}</a> / {h}</div>
<h1>{h}</h1><p class="sub">{intro}</p>
<div class="guide"><div><ol>{lis}</ol>{extra}<div class="tip">{t['tip']}</div><h2 class="sh">{t['done_h']}</h2><p class="sub">{t['done_p']}</p></div>
<aside><div class="phone"><img src="/assets/img/{shot}.jpg" alt="{html.escape(h)}" loading="lazy"></div></aside></div>
<section><h2>{t['other_guides']}</h2><div class="paths">{others}</div></section></div></main>'''
    return head(lang, title, intro, "help/"+slug) + header(lang,"help/"+slug,False) + body + footer(lang)

def write(rel, content):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p,"w",encoding="utf-8").write(content)


FA_SUPPORT = """<main id="main"><div class="wrap doc"><div class="crumbs"><a href="/fa/">خانه</a> / پشتیبانی</div>
<h1>پشتیبانی</h1>
<div class="legal"><p>دربارهٔ جیب سؤال یا پیشنهادی دارید؟ به <a href="mailto:info@jiib.site">info@jiib.site</a> ایمیل بزنید. برای گزارش مشکل، نسخهٔ iOS و نسخهٔ جیب و آنچه رخ داده را بنویسید. رمز عبور، پیوندهای بازیابی، شمارهٔ کارت و اطلاعات مالی‌تان را برای کسی نفرستید.</p>
<h2>راه‌اندازی ثبت خودکار</h2><p>برای ثبت خودکار پیامک بانک، <a href="/fa/help/">راهنمای راه‌اندازی</a> را ببینید.</p>
<h2>ورود به حساب</h2><p>با نام کاربری یا ایمیل و رمز عبور جیب وارد شوید. اگر رمز عبورتان را فراموش کرده‌اید، با ایمیل ثبت‌شده <a href="/fa/resetpassword">پیوند بازیابی درخواست کنید</a>.</p>
<h2>حذف حساب</h2><p>در جیب به تنظیمات ← حساب ← حذف حساب بروید و تأیید کنید. حساب و اطلاعات شخصی مرتبط با آن حذف می‌شود. ورودی‌های گروه‌های مشترک ممکن است برای دیگر اعضای گروه باقی بماند. اگر نمی‌توانید وارد شوید، به پشتیبانی ایمیل بزنید.</p></div></div></main>"""

FA_RESET = """<main id="main"><div class="wrap doc"><article class="resetbox">
<img src="/assets/img/ginkgo.png" class="mark" alt="" width="64" height="64"><h1 id="title">بازیابی رمز عبور</h1>
<p id="message" aria-live="polite">نشانی ایمیلی را که برای جیب استفاده می‌کنید وارد کنید. پیوند را در همین مرورگر و روی همین دستگاه باز کنید.</p>
<noscript>برای بازیابی رمز عبور، جاوااسکریپت را فعال کنید.</noscript>
<form id="request" hidden><label>نشانی ایمیل<input name="email" type="email" autocomplete="email" required maxlength="254" placeholder="you@example.com" dir="ltr"></label><button>ارسال پیوند بازیابی</button></form>
<form id="change" hidden><label>رمز عبور جدید<input type="password" name="password" autocomplete="new-password" minlength="6" required placeholder="دست‌کم ۶ نویسه"></label>
<label>تکرار رمز عبور جدید<input type="password" name="confirm" autocomplete="new-password" required></label><button>به‌روزرسانی رمز عبور</button></form>
<p id="error" role="alert"></p>
<a hidden id="again" href="/fa/resetpassword">درخواست پیوند جدید</a>
<p class="small">کمک می‌خواهید؟ <a href="/fa/support/">با پشتیبانی تماس بگیرید</a></p></article></div></main>
<script src="/public-config.js"></script><script src="/reset.js"></script>"""

def write_fa_extras():
    write("fa/support/index.html", head("fa","پشتیبانی | جیب","پشتیبانی جیب: ورود، بازیابی رمز عبور، حذف حساب و تماس با ما.","support") + header("fa","support",False) + FA_SUPPORT + footer("fa"))
    write("fa/resetpassword.html", head("fa","بازیابی رمز عبور | جیب","","resetpassword", extra='<meta name="robots" content="noindex">') + header("fa","resetpassword",False) + FA_RESET + footer("fa"))

write_fa_extras()

for lang in ("en","fa"):
    pre = "" if lang=="en" else "fa/"
    write(pre+"index.html", home(lang))
    write(pre+"help/index.html", helpindex(lang))
    for s in ("phone-number","bank-name","account-only"):
        write(f"{pre}help/{s}/index.html", helppage(lang, s))

# sitemap + robots
urls = []
for lang in ("en","fa"):
    urls += [u(lang), u(lang,"help")] + [u(lang,"help/"+s) for s in ("phone-number","bank-name","account-only")]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for lang in ("en","fa"):
    for path in ["", "help", "help/phone-number", "help/bank-name", "help/account-only"]:
        sm += f'<url><loc>{SITE}{u(lang,path)}</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE}{u("en",path)}"/><xhtml:link rel="alternate" hreflang="fa" href="{SITE}{u("fa",path)}"/></url>\n'
sm += '<url><loc>https://jiib.site/fa/support/</loc></url><url><loc>https://jiib.site/support/</loc></url><url><loc>https://jiib.site/privacy/</loc></url>\n</urlset>\n'
write("sitemap.xml", sm)
write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /health\nDisallow: /resetpassword\nDisallow: /fa/resetpassword\nSitemap: https://jiib.site/sitemap.xml\n")
print("built")
