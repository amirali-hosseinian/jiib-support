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
 "mail":'<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.5 7.5l8.5 6 8.5-6"/>',
 "tg":'<path d="M21 4L3 11l6 2.2L18 7l-7.5 7.5V19l3-3.2L17.5 19z"/>',
 "tip":'<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.900c.6.5 1 1.100 1 1.900V16h5v-.2c0-.8.4-1.400 1-1.900A6 6 0 0 0 12 3z"/>',
 "book":'<path d="M4 5.500A2.500 2.500 0 0 1 6.500 3H20v15H6.500A2.500 2.500 0 0 0 4 20.500zM4 20.500A2.500 2.500 0 0 0 6.500 23H20"/>',
 "chev":'<path d="M9 5l7 7-7 7"/>',
 "okay":'<path d="M5 12.5l4.500 4.500L19 7.500"/>',
 "bank":'<path d="M3 10l9-6 9 6M5 10v8M9.500 10v8M14.500 10v8M19 10v8M3 20h18"/>',
 "userplus":'<circle cx="10" cy="8" r="3.500"/><path d="M3.500 20c0-3.500 2.800-6 6.500-6M17 13v6M14 16h6"/>',
 "copy":'<rect x="8" y="8" width="12" height="12" rx="2.500"/><path d="M16 8V6.500A2.500 2.500 0 0 0 13.500 4H6.500A2.500 2.500 0 0 0 4 6.500v7A2.500 2.500 0 0 0 6.500 16H8"/>',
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
<nav aria-label="Footer"><a href="{u(lang,'help')}">{t['f_help']}</a><a href="{SUP[lang]}">{t['f_support']}</a><a href="/privacy/">{t['f_privacy']}</a><a href="{RST[lang]}">{t['f_reset']}</a><a href="https://t.me/JIIB_App" rel="noopener">Telegram</a><a href="mailto:info@jiib.site">info@jiib.site</a></nav></div></footer>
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

def glance(lang):
    G = GS[lang]; ui = G["ui"]; rows = ""
    for slug,en,fa,guide,word in BANKS:
        nm = en if lang=="en" else fa
        c = f'{G["glance_c"]}: <code>{word}</code>' if word else f'{G["glance_c"]}: {G["glance_d"]}'
        extra = f'<span class="gb">{G["glance_blu"]}</span>' if slug=="blu" else ""
        rows += f'<a class="bk" href="{u(lang,"help/"+guide)}"><b>{nm}</b><span>{G["glance_g"][guide]}</span><small>{c}</small>{extra}</a>'
    return f'<section><h2>{G["glance_h"]}</h2><p class="sub">{G["glance_p"]}</p><div class="glance">{rows}</div></section>'

def helpindex(lang):
    t = T[lang]
    paths = "".join(f'<a class="path {c if c!="mint" else ""} rv" href="{u(lang,"help/"+s)}"><span class="tag">{tag}</span><h3>{h}</h3><p>{p}</p></a>' for s,h,p,tag,c in t["paths"])
    before = "".join(f"<li>{x}</li>" for x in t["before_items"])
    body = f'''<main id="main"><div class="wrap doc"><div class="crumbs"><a href="{u(lang)}">{t['crumb_home']}</a> / {t['crumb_help']}</div>
<h1>{t['help_h']}</h1><p class="sub">{t['help_s']}</p><div class="paths">{paths}</div>
{glance(lang)}<section><h2>{t['before']}</h2><ul class="legal">{''.join(f"<li>{x}</li>" for x in t['before_items'])}</ul></section></div></main>'''
    return head(lang, t["help_title"], t["help_desc"], "help") + header(lang,"help",False) + body + footer(lang)


TINT = {"phone-number":"#246b65","bank-name":"#b8860b","account-only":"#874d5d"}
SH = {"automation":(0.39,0.88,0.22,0.09),"message_phone":(0.075,0.30,0.50,0.055),"action":(0.045,0.22,0.91,0.07),
      "input":(0.35,0.46,0.30,0.047),"card":(0.54,0.575,0.09,0.036)}
# (id, title, body, visual, chips, blu); visual = ("shot", image, callout key|None) | ("contact",) | ("contains",)
GS = {
"en":{
 "automation":("Open Automation","In Shortcuts, tap <b>Automation</b>, then <b>+</b>."),
 "action":("Add JIIB’s action","Search for <b>Add from Bank SMS</b> and tap the result with the JIIB icon."),
 "input":("Connect the message","Tap <b>Message Text</b>, then <b>Select Variable</b>, then <b>Message</b>."),
 "save":("Save the bank’s number","In Messages, tap the number at the top of a bank text and choose <b>Add to Contacts</b>."),
 "msg_phone":("Choose Message, set Sender","Tap <b>Message</b>, pick your saved contact as Sender, and turn on <b>Run Immediately</b>."),
 "msg_empty":("Choose Message, leave Sender empty","Tap <b>Message</b> and turn on <b>Run Immediately</b>. Don’t pick a Sender."),
 "contains_name":("Use “Message Contains” instead of Sender","First tap <b>Add Filter</b>, then choose <b>Message Contains</b>. Tap a word below to copy it, then paste it."),
 "contains_acct":("Use “Message Contains” instead of Sender","First tap <b>Add Filter</b>, then choose <b>Message Contains</b>. Use the last 4 digits of your card, or a fixed word. Tap to copy."),
 "card":("Pick your card","In JIIB’s action, tap the arrow and choose your card. The text has no bank name."),
 "ui":{"step":"Step {n} of {total}","all":"All done","next":"Next","back":"Back","finish":"Finish","copy":"Tap to copy","copied":"Copied","empty":"Leave empty","contact":"My Bank","mobile":"mobile","addc":"Add to Contacts",
       "done_h":"You’re all set","done_p":"Next time your bank texts you, JIIB logs it. If your phone is unlocked, a category popup appears. If it’s locked, you get a notification.",
       "done_n":"Turn off any older automation for the same texts, so nothing is logged twice.","blu":"Install Blu Bank Automation","goto":"Other setup guides","prog":"Setup steps"},
 "chips":{"bank-name":["بلو","برداشت"],"account-only":["1234","برداشت","مانده"]},
 "title":{"phone-number":("Sender is a phone number","The text comes from a number, like +98 21 …"),"bank-name":("Sender is a name","The text comes from a name, like Blu Bank."),"account-only":("No bank name in the message","Only your card or account number is shown.")},
 "glance_h":"Your bank at a glance","glance_p":"Find your bank, then follow the guide shown next to it.",
 "glance_g":{"bank-name":"Sender is a name","account-only":"No bank name in the message"},
 "glance_c":"Message Contains","glance_d":"last 4 digits of your account","glance_blu":"One-tap install on iOS 27",
},
"fa":{
 "automation":("باز کردن Automation","در Shortcuts روی <b>Automation</b> و بعد <b>+</b> بزنید."),
 "action":("افزودن اکشن JIIB","عبارت <b>Add from Bank SMS</b> را جست‌وجو کنید و نتیجه‌ای را بزنید که آیکون JIIB دارد."),
 "input":("پیامک را وصل کنید","روی <b>Message Text</b> بزنید، بعد <b>Select Variable</b> و بعد <b>Message</b>."),
 "save":("شماره بانک را ذخیره کنید","در Messages روی شماره بالای یک پیامک بانک بزنید و <b>Add to Contacts</b> را انتخاب کنید."),
 "msg_phone":("Message را انتخاب کنید و Sender را بگذارید","روی <b>Message</b> بزنید، مخاطب ذخیره‌شده را به‌عنوان Sender انتخاب کنید و <b>Run Immediately</b> را روشن کنید."),
 "msg_empty":("Message را انتخاب کنید و Sender را خالی بگذارید","روی <b>Message</b> بزنید و <b>Run Immediately</b> را روشن کنید. Sender را انتخاب نکنید."),
 "contains_name":("به جای Sender از «Message Contains» استفاده کنید","اول روی <b>Add Filter</b> بزنید و بعد <b>Message Contains</b> را انتخاب کنید. روی یک کلمه بزنید تا کپی شود و آن را بچسبانید."),
 "contains_acct":("به جای Sender از «Message Contains» استفاده کنید","اول روی <b>Add Filter</b> بزنید و بعد <b>Message Contains</b> را انتخاب کنید. ۴ رقم آخر کارت یا یک کلمه ثابت را وارد کنید. برای کپی بزنید."),
 "card":("کارت خود را انتخاب کنید","در اکشن جیب روی فلش بزنید و کارتتان را انتخاب کنید. پیامک نام بانک ندارد."),
 "ui":{"step":"مرحله {n} از {total}","all":"تمام شد","next":"بعدی","back":"قبلی","finish":"پایان","copy":"برای کپی زدن بزنید","copied":"کپی شد","empty":"خالی بگذارید","contact":"بانک من","mobile":"موبایل","addc":"افزودن به مخاطبین",
       "done_h":"همه‌چیز آماده است","done_p":"دفعه بعد که بانک برایتان پیامک بفرستد، جیب آن را ثبت می‌کند. اگر گوشی باز باشد، پنجره انتخاب دسته‌بندی می‌آید. اگر قفل باشد، یک اعلان می‌گیرید.",
       "done_n":"اتوماسیون‌های قدیمی‌ای را که برای همین پیامک‌ها ساخته‌اید خاموش کنید تا چیزی دو بار ثبت نشود.","blu":"نصب اتوماسیون بلوبانک","goto":"راهنماهای دیگر","prog":"مراحل راه‌اندازی"},
 "chips":{"bank-name":["بلو","برداشت"],"account-only":["1234","برداشت","مانده"]},
 "title":{"phone-number":("فرستنده یک شماره تلفن است","پیامک از یک شماره می‌آید، مثل ۰۲۱…"),"bank-name":("فرستنده یک نام است","پیامک از یک نام می‌آید، مثل «بلو بانک»."),"account-only":("نام بانک در پیامک نیست","فقط شماره کارت یا حساب شما نوشته شده است.")},
 "glance_h":"بانک شما، یک‌نگاه","glance_p":"بانکتان را پیدا کنید و راهنمایی را که کنارش آمده دنبال کنید.",
 "glance_g":{"bank-name":"فرستنده یک نام است","account-only":"نام بانک در پیامک نیست"},
 "glance_c":"Message Contains","glance_d":"۴ رقم آخر حساب شما","glance_blu":"نصب یک‌ضربه‌ای در iOS 27",
}}
BANKS = [  # slug, en, fa, guide, contains
 ("blu","Blu Bank","بلوبانک","bank-name","بلو"),
 ("refah","Refah Bank","بانک رفاه","bank-name","بانک رفاه"),
 ("khavarmianeh","Middle East Bank","بانک خاورمیانه","bank-name","بانک خاورمیانه"),
 ("mellat","Mellat Bank","بانک ملت","account-only",None),
 ("mehr","Mehr Iran Bank","بانک مهر ایران","account-only",None)]

def fnum(lang, x):
    x = str(x)
    return x.translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")) if lang=="fa" else x

def gvisual(lang, vis, slug):
    g = GS[lang]["ui"]
    if vis[0]=="shot":
        c = SH[vis[2]] if vis[2] else None
        co = f'<i class="co co-{vis[2]}"></i>' if c else ""
        return f'<div class="pframe"><div class="shot"><img src="/assets/img/sh-{vis[1]}.jpg" alt="" width="520" height="1130" loading="lazy" decoding="async">{co}</div></div>'
    if vis[0]=="contact":
        return f'<div class="pframe"><div class="mock mcontact"><span class="av">{ic("bank")}</span><b>{g["contact"]}</b><div class="fld"><small>{g["mobile"]}</small><span dir="ltr">+98 21 …</span></div><span class="addc">{ic("userplus")}<span>{g["addc"]}</span></span></div></div>'
    word = GS[lang]["chips"][slug][0]
    return (f'<div class="pframe"><div class="mock mcont" dir="ltr"><div class="wh"><b>When I receive a message where</b></div>'
            f'<div class="dim"><span class="pl g">Sender</span> is <span class="pl g">Sender</span></div><small class="lv">{g["empty"]}</small>'
            f'<div class="fil"><span class="pl">Message</span> contains <span class="pl">{fnum(lang,word)}</span><em>2</em></div>'
            f'<div class="up">↑</div><div class="fil add"><span class="plus">＋</span><b>Add Filter</b><em>1</em></div></div></div>')

def gsteps(lang, slug):
    G = GS[lang]; names = G
    shot = lambda n,c: ("shot",n,c)
    if slug=="phone-number":
        raw = [("save",("contact",)),("automation",shot("automation","automation")),("msg_phone",shot("message","message_phone")),("action",shot("action","action")),("input",shot("input","input"))]
    elif slug=="bank-name":
        raw = [("automation",shot("automation","automation")),("msg_empty",shot("message",None)),("contains_name",("contains",)),("action",shot("action","action")),("input",shot("input","input"))]
    else:
        raw = [("automation",shot("automation","automation")),("msg_empty",shot("message",None)),("contains_acct",("contains",)),("action",shot("action","action")),("input",shot("input","input")),("card",shot("input","card"))]
    return raw

def helppage(lang, slug):
    t = T[lang]; G = GS[lang]; ui = G["ui"]
    h, intro = G["title"][slug]
    raw = gsteps(lang, slug); n = len(raw); tint = TINT[slug]
    secs = []
    for i,(key,vis) in enumerate(raw, 1):
        title, body = G[key]
        chips = ""
        if key.startswith("contains"):
            chips = '<div class="chips2"><small>%s</small><div>%s</div></div>' % (ui["copy"], "".join(f'<button type="button" class="cp" data-copy="{w}">{ic("copy")}<span>{fnum(lang,w)}</span></button>' for w in G["chips"][slug]))
        blu = f'<a class="blu" href="{SHORTCUT}">{ic("sms")}<span>{ui["blu"]}</span></a>' if (key=="msg_empty" and slug=="bank-name") else ""
        secs.append(f'<section class="gstep" id="step-{i}" data-step="{i}" tabindex="-1" aria-label="{html.escape(title)}"><div class="num">{fnum(lang,i)}</div><h2>{title}</h2><p>{body}</p>{chips}{gvisual(lang,vis,slug)}{blu}</section>')
    store = f'<a class="btn primary" href="{STORE}">{ic("apple")}<span>{t["store"]}</span></a>'
    secs.append(f'<section class="gstep done" id="step-{n+1}" data-step="{n+1}" tabindex="-1" aria-label="{ui["done_h"]}"><div class="okc">{ic("okay")}</div><h2>{ui["done_h"]}</h2><p>{ui["done_p"]}</p><p class="small">{ui["done_n"]}</p><div class="dact">{store}<a class="btn dark" href="{u(lang,"help")}">{ui["goto"]}</a></div></section>')
    others = "".join(f'<a class="path {c if c!="mint" else ""}" href="{u(lang,"help/"+s)}"><span class="tag">{tag}</span><h3>{hh}</h3></a>' for s,hh,p,tag,c in t["paths"] if s!=slug)
    title = f"{h} | {t['crumb_help']} | JIIB"
    ctl = (f'<div class="gctl"><button type="button" class="gbtn back" hidden>{ic("chev")}<span>{ui["back"]}</span></button>'
           f'<button type="button" class="gbtn next"><span>{ui["next"]}</span>{ic("chev")}</button></div>')
    body = f'''<main id="main"><div class="wrap doc"><div class="crumbs"><a href="{u(lang)}">{t['crumb_home']}</a> / <a href="{u(lang,'help')}">{t['crumb_help']}</a> / {h}</div>
<h1>{h}</h1><p class="sub">{intro}</p>
<div class="gwrap t-{slug}" data-total="{n}" data-step="{html.escape(ui['step'])}" data-all="{ui['all']}" data-next="{ui['next']}" data-finish="{ui['finish']}" data-copied="{ui['copied']}" data-fa="{1 if lang=='fa' else 0}">
<div class="gcard"><div class="gprog"><span class="gl" aria-live="polite">{ui['step'].replace('{n}',fnum(lang,1)).replace('{total}',fnum(lang,n))}</span><div class="gbar" role="progressbar" aria-label="{ui['prog']}" aria-valuemin="1" aria-valuemax="{n+1}" aria-valuenow="1"><i></i></div></div>
<div class="gsteps">{"".join(secs)}</div>{ctl}</div><div class="gtoast" role="status" aria-live="polite"></div></div>
<section><h2>{t['other_guides']}</h2><div class="paths">{others}</div></section></div></main>
<script src="/assets/guide.js" defer></script>'''
    return head(lang, title, intro, "help/"+slug) + header(lang,"help/"+slug,False) + body + footer(lang)

def write(rel, content):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p,"w",encoding="utf-8").write(content)


SUPPORT = {
"en":{"title":"Support | JIIB","desc":"Get help with JIIB: email or Telegram, quick answers, setup guides and account help.",
 "crumb":"Support","h":"How can we help?","sub":"Write to us any time. A real person reads every message.",
 "mail_h":"Email","mail_p":"Best for bug reports and account questions.","mail_b":"Send an email","mail_s":"JIIB support",
 "tg_h":"Telegram","tg_p":"Best for quick questions and bank SMS samples.","tg_b":"Message on Telegram",
 "reply":"Usually within a day",
 "tip_h":"Before you write","tip_p":"A few details help us answer faster:","tip":["Your iPhone model and iOS version","Your JIIB version","The bank name, and a masked SMS sample if it is about a bank text"],
 "tip_n":"Never send your password, reset links, full card numbers or other private financial details.",
 "faq_h":"Quick answers",
 "faq":[("The bank SMS isn’t being logged","Open More → Bank SMS and paste your SMS into the sample tester to see how JIIB reads it. Then check that your Shortcuts automation is on and set to Run Immediately, that the sender matches your bank, and that the bank name on your card is written exactly as it appears in the SMS."),
        ("My bank’s SMS has no bank name","You can still set it up. Save the sender number as a contact, or match on the last 4 digits of the card or account instead. The <a href=\"{help}\">setup guides</a> cover each case."),
        ("Which iOS version do I need?","JIIB needs iOS 16 or later. The one-tap shortcut install needs iOS 27. On earlier versions, use the manual guide in the <a href=\"{help}\">setup guides</a>."),
        ("Toman or Rial?","Bank texts are in rials. JIIB converts them and shows everything in Toman, with commas, like 12,000 T."),
        ("My password reset link doesn’t work","Open the link in the same browser and on the same device where you asked for it, and use it soon after it arrives. If it still fails, <a href=\"{reset}\">request a new link</a>.")],
 "guide_h":"Setup guides","guide_p":"Step-by-step help, with screenshots, to connect your bank’s SMS to JIIB.","guide_b":"Open the setup guides",
 "acc_h":"Account","acc":"Forgot your password? <a href=\"{reset}\">Request a reset link</a>. To delete your account, open Settings → Account → Delete Account in JIIB and confirm. Your account and personal records are deleted, but shared group entries may remain visible to other group members. If you can’t sign in, email us."},
"fa":{"title":"پشتیبانی | جیب","desc":"کمک برای جیب: ایمیل یا تلگرام، پاسخ سریع به سؤال‌ها، راهنمای راه‌اندازی و کمک برای حساب.",
 "crumb":"پشتیبانی","h":"چطور می‌توانیم کمک کنیم؟","sub":"هر وقت خواستید برایمان بنویسید. هر پیام را یک آدم واقعی می‌خواند.",
 "mail_h":"ایمیل","mail_p":"مناسب گزارش مشکل و سؤال دربارهٔ حساب.","mail_b":"ارسال ایمیل","mail_s":"پشتیبانی جیب",
 "tg_h":"تلگرام","tg_p":"مناسب سؤال‌های سریع و نمونهٔ پیامک بانک.","tg_b":"پیام در تلگرام",
 "reply":"معمولاً ظرف یک روز",
 "tip_h":"قبل از نوشتن","tip_p":"این چند مورد کمک می‌کند سریع‌تر جواب بدهیم:","tip":["مدل آیفون و نسخهٔ iOS","نسخهٔ جیب","نام بانک، و اگر مشکل مربوط به پیامک بانک است، یک نمونه پیامک با اعداد پوشانده‌شده"],
 "tip_n":"هرگز رمز عبور، پیوند بازیابی، شمارهٔ کامل کارت یا اطلاعات مالی خصوصی‌تان را نفرستید.",
 "faq_h":"پاسخ‌های سریع",
 "faq":[("پیامک بانک ثبت نمی‌شود","به بیشتر ← پیامک بانک بروید و پیامکتان را در بخش آزمایش نمونه بچسبانید تا ببینید جیب آن را چطور می‌خواند. بعد بررسی کنید که اتوماسیون میان‌بر روشن و روی «اجرای فوری» باشد، فرستنده با بانک‌تان بخواند و نام بانکِ کارت دقیقاً همان‌طور که در پیامک آمده نوشته شده باشد."),
        ("پیامک بانک من نام بانک ندارد","باز هم می‌شود راه‌اندازی کرد. شمارهٔ فرستنده را در مخاطبین ذخیره کنید، یا به‌جای آن با ۴ رقم آخر کارت یا حساب تطبیق دهید. هر حالت در <a href=\"{help}\">راهنمای راه‌اندازی</a> توضیح داده شده است."),
        ("به چه نسخه‌ای از iOS نیاز دارم؟","جیب به iOS 16 یا جدیدتر نیاز دارد. نصب یک‌ضربهٔ میان‌بر به iOS 27 نیاز دارد. در نسخه‌های قدیمی‌تر از راهنمای دستی در <a href=\"{help}\">راهنمای راه‌اندازی</a> استفاده کنید."),
        ("تومان یا ریال؟","پیامک بانک‌ها به ریال است. جیب آن را تبدیل می‌کند و همه‌چیز را به تومان و با جداکنندهٔ هزارگان نشان می‌دهد، مثل ۱۲٬۰۰۰ تومان."),
        ("پیوند بازیابی رمز عبور کار نمی‌کند","پیوند را در همان مرورگر و همان دستگاهی باز کنید که درخواست داده‌اید، و کمی بعد از رسیدن از آن استفاده کنید. اگر باز هم کار نکرد، <a href=\"{reset}\">پیوند تازه درخواست کنید</a>.")],
 "guide_h":"راهنمای راه‌اندازی","guide_p":"راهنمای قدم‌به‌قدم و تصویری برای وصل کردن پیامک بانک به جیب.","guide_b":"باز کردن راهنما",
 "acc_h":"حساب","acc":"رمز عبورتان را فراموش کرده‌اید؟ <a href=\"{reset}\">پیوند بازیابی بگیرید</a>. برای حذف حساب در جیب به تنظیمات ← حساب ← حذف حساب بروید و تأیید کنید. حساب و اطلاعات شخصی‌تان حذف می‌شود، اما ورودی‌های گروه‌های مشترک ممکن است برای دیگر اعضای گروه باقی بماند. اگر نمی‌توانید وارد شوید، به ما ایمیل بزنید."}}

def supportpage(lang):
    t = SUPPORT[lang]; home_t = "Home" if lang=="en" else "خانه"
    fm = dict(help=u(lang,"help"), reset=RST[lang])
    faqs = "".join(f'<details class="rv"><summary>{q}</summary><p>{a.format(**fm)}</p></details>' for q,a in t["faq"])
    tips = "".join(f"<li>{x}</li>" for x in t["tip"])
    return f'''<main id="main"><div class="wrap">
<section class="shero"><div class="crumbs"><a href="{u(lang)}">{home_t}</a> / {t["crumb"]}</div><h1>{t["h"]}</h1><p>{t["sub"]}</p></section>
<div class="contact">
<div class="cc mail rv"><div class="ic">{ic("mail")}</div><h2>{t["mail_h"]}</h2><p class="addr" dir="ltr">info@jiib.site</p><p>{t["mail_p"]}</p><small>{t["reply"]}</small>
<a class="btn primary" href="mailto:info@jiib.site?subject={html.escape(t["mail_s"].replace(" ","%20"))}">{ic("mail")}<span>{t["mail_b"]}</span></a></div>
<div class="cc tg rv"><div class="ic">{ic("tg")}</div><h2>{t["tg_h"]}</h2><p class="addr" dir="ltr">@JIIB_App</p><p>{t["tg_p"]}</p><small>{t["reply"]}</small>
<a class="btn tgbtn" href="https://t.me/JIIB_App" rel="noopener">{ic("tg")}<span>{t["tg_b"]}</span></a></div>
</div>
<section class="sec"><div class="head rv"><h2>{t["faq_h"]}</h2></div><div class="faq wide">{faqs}</div></section>
<section class="sec two"><div class="tipbox rv"><div class="ic">{ic("tip")}</div><h3>{t["tip_h"]}</h3><p>{t["tip_p"]}</p><ul>{tips}</ul><p class="warn">{t["tip_n"]}</p></div>
<div class="guidebox rv"><div class="ic">{ic("book")}</div><h3>{t["guide_h"]}</h3><p>{t["guide_p"]}</p><a class="btn primary" href="{u(lang,"help")}"><span>{t["guide_b"]}</span></a></div></section>
<section class="sec"><div class="accbox rv"><h3>{t["acc_h"]}</h3><p>{t["acc"].format(**fm)}</p></div></section>
</div></main>'''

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
    for lg in ("en","fa"):
        write(("" if lg=="en" else "fa/")+"support/index.html", head(lg,SUPPORT[lg]["title"],SUPPORT[lg]["desc"],"support") + header(lg,"support",False) + supportpage(lg) + footer(lg))
    write("fa/resetpassword.html", head("fa","بازیابی رمز عبور | جیب","","resetpassword", extra='<meta name="robots" content="noindex">') + header("fa","resetpassword",False) + FA_RESET + footer("fa"))

write_fa_extras()

def write_privacy():
    body = open(os.path.join(ROOT,"tools","privacy-body.html"),encoding="utf-8").read()
    page = ('<main id="main"><div class="wrap doc"><div class="crumbs"><a href="/">Home</a> / Privacy</div><h1>Privacy Policy</h1><div class="legal">'
            + body + '</div></div></main>')
    write("privacy/index.html", head("en","Privacy Policy | JIIB","How JIIB handles your data.","privacy").replace('<link rel="alternate" hreflang="fa" href="https://jiib.site/fa/privacy/">','').replace('<link rel="alternate" hreflang="en" href="https://jiib.site/privacy/">','').replace('<link rel="canonical" href="https://jiib.site/privacy/">','<link rel="canonical" href="https://jiib.site/privacy/">') + header("en","privacy",False).replace('href="/fa/privacy/"','href="/fa/"') + page + footer("en"))
write_privacy()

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
