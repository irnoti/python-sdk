# all services: API reference

Generated from the irnoti API reference. Every call is a thin wrapper over one HTTP endpoint (`https://api.irnoti.com/v1` + path). *Scope* is the API-key scope the call needs; *sandbox* means an `irn_test_…` key works.

## sms

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.sms.sos(…)` | `POST /sms/sos` | `sms.send` | — | ارسال تضمین‌شده (SOS) |
| `irnoti.sms.send(…)` | `POST /sms/send` | `sms.send` | yes | ارسال پیامک |
| `irnoti.sms.quote(…)` | `POST /sms/quote` | `sms.read` | yes | برآورد هزینه |
| `irnoti.sms.pattern(…)` | `POST /sms/pattern` | `sms.send` | yes | ارسال پترن (قالب) |
| `irnoti.sms.list_messages(…)` | `GET /sms/messages` | `sms.read` | yes | فهرست پیام‌ها |
| `irnoti.sms.get_message(id)` | `GET /sms/messages/{id}` | `sms.read` | yes | جزئیات یک پیام |
| `irnoti.sms.list_lines()` | `GET /sms/lines` | `sms.read` | — | خطوط من |
| `irnoti.sms.scheduled()` | `GET /sms/scheduled` | `sms.read` | — | ارسال‌های زمان‌بندی‌شده و تدریجی |
| `irnoti.sms.cancel_batch(id)` | `POST /sms/batches/{id}/cancel` | `sms.send` | — | لغو دستهٔ زمان‌بندی‌شده |
| `irnoti.sms.batch_pause(id)` | `POST /sms/batches/{id}/pause` | `sms.send` | — | توقف ارسال تدریجی |
| `irnoti.sms.batch_resume(id)` | `POST /sms/batches/{id}/resume` | `sms.send` | — | ادامهٔ ارسال تدریجی |
| `irnoti.sms.check(id)` | `POST /sms/messages/{id}/check` | `sms.read` | — | استعلام فوری وضعیت تحویل |

## phonebook

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.phonebook.list_groups()` | `GET /phonebook/groups` | `phonebook.read` | — | گروه‌های دفترچه تلفن |
| `irnoti.phonebook.create_group(…)` | `POST /phonebook/groups` | `phonebook.write` | — | ساخت گروه |
| `irnoti.phonebook.add_contacts(id, …)` | `POST /phonebook/groups/{id}/contacts` | `phonebook.write` | — | افزودن مخاطب |
| `irnoti.phonebook.get_group(id)` | `GET /phonebook/groups/{id}` | `phonebook.read` | — | جزئیات گروه |
| `irnoti.phonebook.update_group(id, …)` | `PATCH /phonebook/groups/{id}` | `phonebook.write` | — | ویرایش گروه |
| `irnoti.phonebook.delete_group(id)` | `DELETE /phonebook/groups/{id}` | `phonebook.write` | — | حذف گروه |
| `irnoti.phonebook.list_group_contacts(id, …)` | `GET /phonebook/groups/{id}/contacts` | `phonebook.read` | — | مخاطبین یک گروه |
| `irnoti.phonebook.import_contacts(id, …)` | `POST /phonebook/groups/{id}/import` | `phonebook.write` | — | درون‌ریزی مخاطب از فایل |
| `irnoti.phonebook.add_group_members(id, …)` | `POST /phonebook/groups/{id}/members` | `phonebook.write` | — | افزودن مخاطب موجود به گروه |
| `irnoti.phonebook.remove_group_member(id, contactId)` | `DELETE /phonebook/groups/{id}/contacts/{contactId}` | `phonebook.write` | — | خروج یک مخاطب از گروه |
| `irnoti.phonebook.remove_group_members(id, …)` | `POST /phonebook/groups/{id}/members/remove` | `phonebook.write` | — | خروج چند مخاطب از گروه |
| `irnoti.phonebook.list_contacts(…)` | `GET /phonebook/contacts` | `phonebook.read` | — | همهٔ مخاطبان |
| `irnoti.phonebook.create_contact(…)` | `POST /phonebook/contacts` | `phonebook.write` | — | ساخت مخاطب |
| `irnoti.phonebook.delete_contacts(…)` | `POST /phonebook/contacts/delete` | `phonebook.write` | — | حذف گروهی مخاطبان |
| `irnoti.phonebook.update_contact(id, …)` | `PATCH /phonebook/contacts/{id}` | `phonebook.write` | — | ویرایش مخاطب |
| `irnoti.phonebook.delete_contact(id)` | `DELETE /phonebook/contacts/{id}` | `phonebook.write` | — | حذف مخاطب |

## broker

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.broker.list()` | `GET /broker/bots` | `broker.read` | — | فهرست سرویس‌ها |
| `irnoti.broker.get(id)` | `GET /broker/bots/{id}` | `broker.read` | — | مشاهدهٔ یک ربات |
| `irnoti.broker.create(…)` | `POST /broker/bots` | `broker.write` | — | ثبت سرویس |
| `irnoti.broker.rename(id, …)` | `PATCH /broker/bots/{id}` | `broker.write` | — | ویرایش نام |
| `irnoti.broker.replace_token(id, …)` | `PUT /broker/bots/{id}/token` | `broker.write` | — | تعویض توکن |
| `irnoti.broker.rotate(id)` | `POST /broker/bots/{id}/rotate` | `broker.write` | — | لینک جدید |
| `irnoti.broker.delete(id)` | `DELETE /broker/bots/{id}` | `broker.write` | — | حذف ربات |
| `irnoti.broker.request(id, …)` | `POST /broker/bots/{id}/request` | `broker.request` | — | ارسال درخواست به تلگرام |
| `irnoti.broker.get_updates(id, …)` | `POST /broker/bots/{id}/updates` | `broker.request` | — | دریافت درخواست‌ها (Polling) |
| `irnoti.broker.get_webhook(id)` | `GET /broker/bots/{id}/webhook` | `broker.read` | — | وضعیت وب‌هوک |
| `irnoti.broker.set_webhook(id, …)` | `PUT /broker/bots/{id}/webhook` | `broker.write` | — | تنظیم آدرس بازگشتی (وب‌هوک) |
| `irnoti.broker.delete_webhook(id)` | `DELETE /broker/bots/{id}/webhook` | `broker.write` | — | حذف وب‌هوک |
| `irnoti.broker.move(id, …)` | `POST /broker/bots/{id}/move` | `broker.write` | — | انتقال ربات به پروژه |

## wallet

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.wallet.get()` | `GET /wallet` | `wallet.read` | — | اعتبار |
| `irnoti.wallet.transactions(…)` | `GET /wallet/transactions` | `wallet.read` | — | تراکنش‌های کیف پول |

## email

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.email.send(…)` | `POST /email/send` | `email.send` | — | ارسال ایمیل |
| `irnoti.email.get_status(id)` | `GET /email/outbound/{id}` | `email.read` | — | وضعیت و رویدادهای یک ایمیل |
| `irnoti.email.list_outbound(…)` | `GET /email/outbound` | `email.read` | — | فهرست ایمیل‌های ارسالی |
| `irnoti.email.cancel(id)` | `POST /email/outbound/{id}/cancel` | `email.send` | — | لغو ایمیل زمان‌بندی‌شده |
| `irnoti.email.otp(…)` | `GET /email/otp` | `email.read` | — | آخرین کدهای تأیید در صندوق |
| `irnoti.email.otp_wait(…)` | `GET /email/otp/wait` | `email.read` | — | انتظار برای کد تأیید جدید |
| `irnoti.email.list_messages(…)` | `GET /email/messages` | `email.read` | — | فهرست نامه‌های دریافتی |
| `irnoti.email.get_message(id, …)` | `GET /email/messages/{id}` | `email.read` | — | خواندن یک نامه |
| `irnoti.email.message_actions(…)` | `POST /email/messages/actions` | `email.manage` | — | عملیات روی نامه‌ها |
| `irnoti.email.list_domains()` | `GET /email/domains` | `email.read` | — | فهرست دامنه‌ها |
| `irnoti.email.add_domain(…)` | `POST /email/domains` | `email.manage` | — | افزودن دامنه |
| `irnoti.email.check_domain(id)` | `POST /email/domains/{id}/check` | `email.manage` | — | بررسی رکوردهای DNS |
| `irnoti.email.create_mailbox(…)` | `POST /email/mailboxes` | `email.manage` | — | ساخت صندوق سازمانی |
| `irnoti.email.put_template(…)` | `PUT /email/templates` | `email.manage` | — | ساخت یا بروزرسانی قالب |
| `irnoti.email.add_suppression(…)` | `POST /email/suppressions` | `email.manage` | — | افزودن به فهرست ممنوعه |
| `irnoti.email.me()` | `GET /email/me` | `email.read` | — | وضعیت اشتراک و مصرف ایمیل |
| `irnoti.email.info()` | `GET /email/info` | `email.read` | — | نشانی SMTP و رویدادهای وب‌هوک |
| `irnoti.email.report(…)` | `GET /email/report` | `email.read` | — | گزارش مصرف و کیفیت ارسال |
| `irnoti.email.outbound_csv(…)` | `GET /email/outbound.csv` | `email.read` | — | خروجی CSV ارسال‌ها |
| `irnoti.email.counts(…)` | `GET /email/counts` | `email.read` | — | تعداد خوانده‌نشده‌ها |
| `irnoti.email.thread(threadId)` | `GET /email/threads/{threadId}` | `email.read` | — | رشتهٔ گفتگو |
| `irnoti.email.check(…)` | `POST /email/check` | `email.send` | — | اسپم‌سنج پیش از ارسال |
| `irnoti.email.check_sender(id)` | `POST /email/messages/{id}/check-sender` | `email.read` | — | بررسی اصالت فرستنده |
| `irnoti.email.save_draft(…)` | `POST /email/drafts` | `email.manage` | — | ذخیرهٔ پیش‌نویس |
| `irnoti.email.empty_folder(…)` | `POST /email/messages/empty` | `email.manage` | — | خالی‌کردن سطل زباله یا هرزنامه |
| `irnoti.email.sync(…)` | `POST /email/sync` | `email.read` | — | همگام‌سازی فوری صندوق |
| `irnoti.email.list_mailboxes()` | `GET /email/mailboxes` | `email.read` | — | فهرست صندوق‌ها |
| `irnoti.email.mailbox_settings(id)` | `GET /email/mailboxes/{id}/settings` | `email.read` | — | تنظیمات اتصال نرم‌افزار ایمیل |
| `irnoti.email.update_mailbox(id, …)` | `PATCH /email/mailboxes/{id}` | `email.manage` | — | ویرایش صندوق |
| `irnoti.email.reset_mailbox_password(id, …)` | `POST /email/mailboxes/{id}/password` | `email.manage` | — | رمز جدید صندوق |
| `irnoti.email.delete_mailbox(id)` | `DELETE /email/mailboxes/{id}` | `email.manage` | — | حذف صندوق |
| `irnoti.email.get_domain(id)` | `GET /email/domains/{id}` | `email.read` | — | جزئیات دامنه و رکوردهای DNS |
| `irnoti.email.set_catch_all(id, …)` | `PUT /email/domains/{id}/catch-all` | `email.manage` | — | تنظیم Catch-all |
| `irnoti.email.delete_domain(id)` | `DELETE /email/domains/{id}` | `email.manage` | — | حذف دامنه |
| `irnoti.email.list_aliases(id)` | `GET /email/domains/{id}/aliases` | `email.read` | — | فهرست نام‌های مستعار |
| `irnoti.email.add_alias(id, …)` | `POST /email/domains/{id}/aliases` | `email.manage` | — | افزودن نام مستعار |
| `irnoti.email.update_alias(id, …)` | `PATCH /email/aliases/{id}` | `email.manage` | — | ویرایش مقصدهای نام مستعار |
| `irnoti.email.delete_alias(id)` | `DELETE /email/aliases/{id}` | `email.manage` | — | حذف نام مستعار |
| `irnoti.email.list_contacts(…)` | `GET /email/contacts` | `email.read` | — | فهرست مخاطبین |
| `irnoti.email.add_contact(…)` | `POST /email/contacts` | `email.manage` | — | افزودن مخاطب |
| `irnoti.email.update_contact(id, …)` | `PATCH /email/contacts/{id}` | `email.manage` | — | ویرایش مخاطب |
| `irnoti.email.delete_contact(id)` | `DELETE /email/contacts/{id}` | `email.manage` | — | حذف مخاطب |
| `irnoti.email.contacts_csv()` | `GET /email/contacts.csv` | `email.read` | — | خروجی CSV مخاطبین |
| `irnoti.email.import_contacts_csv(…)` | `POST /email/contacts/import/csv` | `email.manage` | — | ورود مخاطبین از CSV |
| `irnoti.email.import_contacts_vcard(…)` | `POST /email/contacts/import/vcard` | `email.manage` | — | ورود مخاطبین از vCard |
| `irnoti.email.list_labels()` | `GET /email/labels` | `email.read` | — | فهرست برچسب‌ها |
| `irnoti.email.add_label(…)` | `POST /email/labels` | `email.manage` | — | ساخت برچسب |
| `irnoti.email.update_label(id, …)` | `PATCH /email/labels/{id}` | `email.manage` | — | ویرایش برچسب |
| `irnoti.email.delete_label(id)` | `DELETE /email/labels/{id}` | `email.manage` | — | حذف برچسب |
| `irnoti.email.list_rules()` | `GET /email/rules` | `email.read` | — | فهرست قوانین |
| `irnoti.email.add_rule(…)` | `POST /email/rules` | `email.manage` | — | ساخت قانون |
| `irnoti.email.update_rule(id, …)` | `PATCH /email/rules/{id}` | `email.manage` | — | ویرایش قانون |
| `irnoti.email.delete_rule(id)` | `DELETE /email/rules/{id}` | `email.manage` | — | حذف قانون |
| `irnoti.email.list_templates()` | `GET /email/templates` | `email.read` | — | فهرست قالب‌ها |
| `irnoti.email.delete_template(id)` | `DELETE /email/templates/{id}` | `email.manage` | — | حذف قالب |
| `irnoti.email.list_suppressions()` | `GET /email/suppressions` | `email.read` | — | فهرست ممنوعه |
| `irnoti.email.remove_suppression(…)` | `DELETE /email/suppressions` | `email.manage` | — | خارج‌کردن از فهرست ممنوعه |
| `irnoti.email.list_otp_relays()` | `GET /email/otp-relays` | `email.read` | — | فهرست بازارسال کد تأیید |
| `irnoti.email.add_otp_relay(…)` | `POST /email/otp-relays` | `email.manage` | — | ساخت بازارسال کد تأیید |
| `irnoti.email.verify_otp_relay(id, …)` | `POST /email/otp-relays/{id}/verify` | `email.manage` | — | تأیید مقصد بازارسال |
| `irnoti.email.resend_otp_relay(id)` | `POST /email/otp-relays/{id}/resend` | `email.manage` | — | ارسال دوباره کد تأیید مقصد |
| `irnoti.email.test_otp_relay(id)` | `POST /email/otp-relays/{id}/test` | `email.manage` | — | ارسال آزمایشی |
| `irnoti.email.toggle_otp_relay(id, …)` | `PATCH /email/otp-relays/{id}` | `email.manage` | — | روشن یا خاموش کردن بازارسال |
| `irnoti.email.delete_otp_relay(id)` | `DELETE /email/otp-relays/{id}` | `email.manage` | — | حذف بازارسال |
| `irnoti.email.sender_icon(domain)` | `GET /email/sender-icon/{domain}` | `email.read` | — | آیکن فرستنده |

## tts

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.tts.get_say(…)` | `GET /tts/say` | `tts.say` | yes | تبدیل متن به گفتار (GET) |
| `irnoti.tts.say_post(…)` | `POST /tts/say` | `tts.say` | yes | تبدیل متن به گفتار (POST) |
| `irnoti.tts.info()` | `GET /public/tts/info` | — | — | صداها، قالب‌ها و تعرفهٔ TTS |

## ai

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.ai.models()` | `GET /ai/models` | `ai.read` | — | فهرست مدل‌های هوش مصنوعی |
| `irnoti.ai.balance()` | `GET /ai/balance` | `ai.read` | — | موجودی اعتبار هوش مصنوعی |
| `irnoti.ai.chat(…)` | `POST /ai/chat/completions` | `ai.chat` | — | گفتگو با مدل (Chat Completions) |
| `irnoti.ai.images(…)` | `POST /ai/images/generations` | `ai.image` | — | ساخت تصویر |
| `irnoti.ai.embeddings(…)` | `POST /ai/embeddings` | `ai.embed` | — | بردار معنایی (Embedding) |
| `irnoti.ai.moderations(…)` | `POST /ai/moderations` | `ai.moderate` | — | پایش محتوا (Moderation) |
| `irnoti.ai.transcriptions(…)` | `POST /ai/audio/transcriptions` | `ai.stt` | — | تبدیل گفتار به متن |
| `irnoti.ai.decisions(…)` | `POST /ai/decisions` | `ai.decide` | — | تصمیم‌گیری (پرسش نوع‌دار) |
| `irnoti.ai.rerank(…)` | `POST /ai/rerank` | `ai.rerank` | — | مرتب‌سازی بر اساس ربط (Rerank) |
| `irnoti.ai.audio(…)` | `POST /ai/audio/generations` | `ai.audio` | — | ساخت موسیقی و افکت صوتی |

## video

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.video.models()` | `GET /video/models` | `video.read` | — | فهرست مدل‌های ویدئو |
| `irnoti.video.create(…)` | `POST /video/jobs` | `video.create` | — | ثبت درخواست ساخت ویدئو |
| `irnoti.video.list(…)` | `GET /video/jobs` | `video.read` | — | فهرست ویدئوها |
| `irnoti.video.get(id)` | `GET /video/jobs/{id}` | `video.read` | — | وضعیت یک ویدئو |
| `irnoti.video.cancel(id)` | `POST /video/jobs/{id}/cancel` | `video.create` | — | لغو ساخت ویدئو |
| `irnoti.video.file(id)` | `GET /video/jobs/{id}/file` | `video.read` | — | دریافت فایل ویدئو |

## verify

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.verify.info()` | `GET /verify/info` | `verify.read` | — | قیمت هر تأیید |
| `irnoti.verify.create(…)` | `POST /verify/sessions` | `verify.send` | yes | شروع نشست تأیید |
| `irnoti.verify.list(…)` | `GET /verify/sessions` | `verify.read` | — | فهرست نشست‌های تأیید |
| `irnoti.verify.get(id)` | `GET /verify/sessions/{id}` | `verify.read` | — | وضعیت یک نشست |
| `irnoti.verify.cancel(id)` | `POST /verify/sessions/{id}/cancel` | `verify.send` | — | لغو نشست |
| `irnoti.verify.stats()` | `GET /verify/stats` | `verify.read` | — | آمار تأیید |
| `irnoti.verify.public_info(token)` | `GET /verify/{token}` | — | — | اطلاعات صفحهٔ تأیید |
| `irnoti.verify.public_confirm(token, …)` | `POST /verify/{token}/confirm` | — | — | تأیید نشست با کاربر |
| `irnoti.verify.public_resend(token)` | `POST /verify/{token}/resend` | — | — | ارسال دوبارهٔ کد |

## services

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.services.availability()` | `GET /services/availability` | `sms.read` | — | سرویس‌های فعال |
| `irnoti.services.prices()` | `GET /services/prices` | `sms.read` | — | تعرفهٔ سرویس‌ها |
| `irnoti.services.intl_rates()` | `GET /services/international/rates` | `sms.read` | — | نرخ پیامک بین‌المللی |
| `irnoti.services.voicefiles()` | `GET /services/voicefile/files` | `sms.read` | — | پیام‌های صوتی آماده |
| `irnoti.services.smart_apps()` | `GET /services/smart/apps` | `sms.read` | — | اپ‌های اعلان برای ارسال هوشمند |
| `irnoti.services.route(product)` | `GET /services/{product}/route` | `sms.read` | — | خط ارسال سرویس |
| `irnoti.services.audience(product)` | `GET /services/{product}/audience` | `sms.read` | — | تعداد مخاطب موجود |
| `irnoti.services.quote(product, …)` | `POST /services/{product}/quote` | `sms.read` | — | برآورد قیمت سفارش |
| `irnoti.services.create(product, …)` | `POST /services/{product}` | `sms.send` | — | ثبت سفارش سرویس |
| `irnoti.services.list(product)` | `GET /services/{product}` | `sms.read` | — | سفارش‌های یک سرویس |
| `irnoti.services.get(product, id)` | `GET /services/{product}/{id}` | `sms.read` | — | جزئیات سفارش |
| `irnoti.services.refresh(product, id)` | `POST /services/{product}/{id}/refresh` | `sms.read` | — | به‌روزرسانی وضعیت سفارش |
| `irnoti.services.cancel(product, id)` | `POST /services/{product}/{id}/cancel` | `sms.send` | — | لغو سفارش |

## voip

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip.price()` | `GET /voip/price` | `sms.read` | — | تعرفهٔ تماس |
| `irnoti.voip.call(…)` | `POST /voip/calls` | `sms.send` | — | برقراری تماس (Click-to-Call) |
| `irnoti.voip.calls(…)` | `GET /voip/calls` | `sms.read` | — | تاریخچهٔ تماس‌ها |
| `irnoti.voip.otp()` | `POST /voip/otp` | `sms.send` | — | کد تأیید صوتی |
| `irnoti.voip.live()` | `GET /voip/live` | `sms.read` | — | تماس‌های زنده |

## linkTracker

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.link_tracker.send(…)` | `POST /link-tracker/send` | `sms.send` | — | ارسال با لینک کوتاه ردیابی‌شده |
| `irnoti.link_tracker.holdouts()` | `GET /link-tracker/holdouts` | `sms.read` | — | آزمون‌های در انتظار تصمیم |
| `irnoti.link_tracker.holdout_now(id)` | `POST /link-tracker/holdouts/{id}/send-now` | `sms.send` | — | تعیین فوری برندهٔ آزمون |
| `irnoti.link_tracker.campaigns()` | `GET /link-tracker/campaigns` | `sms.read` | — | کمپین‌های لینک‌دار |
| `irnoti.link_tracker.campaign(batchId)` | `GET /link-tracker/campaigns/{batchId}` | `sms.read` | — | گزارش کمپین لینک‌دار |

## numberBanks

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.number_banks.list()` | `GET /number-banks` | `sms.read` | — | فهرست بانک‌های شماره |
| `irnoti.number_banks.facets(id)` | `GET /number-banks/{id}/facets` | `sms.read` | — | فیلترهای بانک |
| `irnoti.number_banks.quote(…)` | `POST /number-banks/quote` | `sms.read` | — | برآورد هزینهٔ ارسال از بانک |
| `irnoti.number_banks.send(…)` | `POST /number-banks/send` | `sms.send` | — | ارسال به شماره‌های بانک |

## projectSms

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.project_sms.send(…)` | `POST /project-sms/send` | `project.sms.send` | — | ارسال پیامک پروژه |
| `irnoti.project_sms.pattern(…)` | `POST /project-sms/pattern` | `project.sms.send` | — | ارسال پترن پروژه |
| `irnoti.project_sms.quote(…)` | `POST /project-sms/quote` | `project.sms.read` | — | برآورد هزینهٔ پیامک پروژه |
| `irnoti.project_sms.messages(…)` | `GET /project-sms/messages` | `project.sms.read` | — | پیام‌های پروژه |
| `irnoti.project_sms.usage(…)` | `GET /project-sms/usage` | `project.sms.read` | — | مصرف بستهٔ پروژه |

## bots

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.bots.info()` | `GET /botbuilder/info` | `bot.read` | — | اطلاعات ربات‌ساز |
| `irnoti.bots.list(…)` | `GET /botbuilder/bots` | `bot.read` | — | فهرست ربات‌ها |
| `irnoti.bots.get(id)` | `GET /botbuilder/bots/{id}` | `bot.read` | — | جزئیات ربات |
| `irnoti.bots.customers(id, …)` | `GET /botbuilder/bots/{id}/customers` | `bot.read` | — | مشتریان ربات |
| `irnoti.bots.subscribers(id, …)` | `GET /botbuilder/bots/{id}/subscribers` | `bot.read` | — | مشترکین ربات |
| `irnoti.bots.messages(id, …)` | `GET /botbuilder/bots/{id}/messages` | `bot.read` | — | پیام‌های ارسالی ربات |
| `irnoti.bots.stats(id)` | `GET /botbuilder/bots/{id}/stats` | `bot.read` | — | آمار ارسال ربات |
| `irnoti.bots.shop_orders(id, …)` | `GET /botbuilder/bots/{id}/shop/orders` | `bot.read` | — | سفارش‌های فروشگاه ربات |
| `irnoti.bots.shop_stats(id)` | `GET /botbuilder/bots/{id}/shop/stats` | `bot.read` | — | آمار فروشگاه ربات |
| `irnoti.bots.send(id, …)` | `POST /botbuilder/bots/{id}/send` | `bot.send` | — | ارسال پیام از ربات |
| `irnoti.bots.otp(id, …)` | `POST /botbuilder/bots/{id}/otp` | `bot.send` | — | ارسال کد تأیید از ربات |

## push

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.push.list_apps(…)` | `GET /sdk-apps` | `broker.read` | — | فهرست اپ‌های پوش |
| `irnoti.push.get_app(id)` | `GET /sdk-apps/{id}` | `broker.read` | — | جزئیات اپ پوش |
| `irnoti.push.create_app(…)` | `POST /sdk-apps` | `broker.write` | — | ساخت اپ پوش |
| `irnoti.push.update_app(id, …)` | `PATCH /sdk-apps/{id}` | `broker.write` | — | ویرایش اپ پوش |
| `irnoti.push.app_credential(id, …)` | `PUT /sdk-apps/{id}/credential` | `broker.write` | — | جایگزینی اعتبارنامهٔ Firebase |
| `irnoti.push.rotate_app(id)` | `POST /sdk-apps/{id}/rotate-key` | `broker.write` | — | چرخش کلید عمومی |
| `irnoti.push.move_app(id, …)` | `POST /sdk-apps/{id}/move` | `broker.write` | — | انتقال اپ به پروژه |
| `irnoti.push.delete_app(id)` | `DELETE /sdk-apps/{id}` | `broker.write` | — | حذف اپ پوش |
| `irnoti.push.list_devices(id, …)` | `GET /sdk-apps/{id}/devices` | `broker.read` | — | دستگاه‌های اپ |
| `irnoti.push.device(id, deviceId)` | `GET /sdk-apps/{id}/devices/{deviceId}` | `broker.read` | — | جزئیات دستگاه |
| `irnoti.push.delete_device(id, deviceId)` | `DELETE /sdk-apps/{id}/devices/{deviceId}` | `broker.write` | — | حذف دستگاه |
| `irnoti.push.contact_lookup(id, …)` | `GET /sdk-apps/{id}/contacts` | `broker.write` | — | جست‌وجوی مخاطب برای اتصال |
| `irnoti.push.device_link(id, deviceId, …)` | `PUT /sdk-apps/{id}/devices/{deviceId}/contact` | `broker.write` | — | اتصال دستگاه به مخاطب |
| `irnoti.push.device_unlink(id, deviceId)` | `DELETE /sdk-apps/{id}/devices/{deviceId}/contact` | `broker.write` | — | جدا کردن دستگاه از مخاطب |
| `irnoti.push.send(id, …)` | `POST /sdk-apps/{id}/send` | `broker.write` | — | ارسال پوش |
| `irnoti.push.cancel_message(id, messageId)` | `POST /sdk-apps/{id}/messages/{messageId}/cancel` | `broker.write` | — | لغو پوش زمان‌بندی‌شده |
| `irnoti.push.list_messages(id, …)` | `GET /sdk-apps/{id}/messages` | `broker.read` | — | پوش‌های ارسالی |
| `irnoti.push.message_stats(id, messageId)` | `GET /sdk-apps/{id}/messages/{messageId}/stats` | `broker.read` | — | آمار یک پوش |
| `irnoti.push.messages_csv(id)` | `GET /sdk-apps/{id}/messages/export.csv` | `broker.read` | — | خروجی CSV پوش‌ها |
| `irnoti.push.analytics(id, …)` | `GET /sdk-apps/{id}/analytics` | `broker.read` | — | تحلیل اپ |
| `irnoti.push.insights(id, …)` | `GET /sdk-apps/{id}/insights` | `broker.read` | — | بینش رفتار کاربران |
| `irnoti.push.transports(id)` | `GET /sdk-apps/{id}/transports` | `broker.read` | — | وضعیت کانال‌های ارسال |
| `irnoti.push.set_apns(id, …)` | `PUT /sdk-apps/{id}/apns` | `broker.write` | — | تنظیم APNs مستقیم |
| `irnoti.push.delete_apns(id)` | `DELETE /sdk-apps/{id}/apns` | `broker.write` | — | حذف APNs |
| `irnoti.push.set_webpush(id, …)` | `POST /sdk-apps/{id}/webpush` | `broker.write` | — | فعال‌سازی وب‌پوش |
| `irnoti.push.delete_webpush(id)` | `DELETE /sdk-apps/{id}/webpush` | `broker.write` | — | حذف وب‌پوش |
| `irnoti.push.list_automations(id)` | `GET /sdk-apps/{id}/automations` | `broker.read` | — | اتوماسیون‌های پوش |
| `irnoti.push.create_automation(id, …)` | `POST /sdk-apps/{id}/automations` | `broker.write` | — | ساخت اتوماسیون پوش |
| `irnoti.push.update_automation(id, aid, …)` | `PATCH /sdk-apps/{id}/automations/{aid}` | `broker.write` | — | ویرایش اتوماسیون |
| `irnoti.push.delete_automation(id, aid)` | `DELETE /sdk-apps/{id}/automations/{aid}` | `broker.write` | — | حذف اتوماسیون |
| `irnoti.push.automation_runs(id, aid)` | `GET /sdk-apps/{id}/automations/{aid}/runs` | `broker.read` | — | اجراهای اتوماسیون |
| `irnoti.push.list_forms(id)` | `GET /sdk-apps/{id}/forms` | `broker.read` | — | فرم‌های اپ |
| `irnoti.push.create_form(id, …)` | `POST /sdk-apps/{id}/forms` | `broker.write` | — | ساخت فرم |
| `irnoti.push.update_form(id, fid, …)` | `PATCH /sdk-apps/{id}/forms/{fid}` | `broker.write` | — | ویرایش فرم |
| `irnoti.push.delete_form(id, fid)` | `DELETE /sdk-apps/{id}/forms/{fid}` | `broker.write` | — | حذف فرم |
| `irnoti.push.form_stats(id, fid, …)` | `GET /sdk-apps/{id}/forms/{fid}/stats` | `broker.read` | — | آمار فرم |
| `irnoti.push.list_feeds(id)` | `GET /sdk-apps/{id}/feeds` | `broker.read` | — | فیدهای خودکار |
| `irnoti.push.create_feed(id, …)` | `POST /sdk-apps/{id}/feeds` | `broker.write` | — | ساخت فید |
| `irnoti.push.update_feed(id, fid, …)` | `PATCH /sdk-apps/{id}/feeds/{fid}` | `broker.write` | — | ویرایش فید |
| `irnoti.push.delete_feed(id, fid)` | `DELETE /sdk-apps/{id}/feeds/{fid}` | `broker.write` | — | حذف فید |
| `irnoti.push.check_feed(id, fid)` | `POST /sdk-apps/{id}/feeds/{fid}/check` | `broker.write` | — | بررسی فوری فید |

## voipRouting

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_routing.list_routes()` | `GET /voip/routes` | `sms.read` | — | مسیر تماس شماره‌ها |
| `irnoti.voip_routing.put_route(numberId, …)` | `PUT /voip/routes/{numberId}` | `sms.send` | — | تنظیم مسیر یک شماره |
| `irnoti.voip_routing.delete_route(numberId)` | `DELETE /voip/routes/{numberId}` | `sms.send` | — | حذف مسیر شماره |
| `irnoti.voip_routing.route_preview(numberId, …)` | `GET /voip/routes/{numberId}/preview` | `sms.read` | — | پیش‌نمایش مسیر در یک زمان |
| `irnoti.voip_routing.list_groups()` | `GET /voip/groups` | `sms.read` | — | گروه‌های زنگ |
| `irnoti.voip_routing.create_group(…)` | `POST /voip/groups` | `sms.send` | — | ساخت گروه زنگ |
| `irnoti.voip_routing.update_group(id, …)` | `PUT /voip/groups/{id}` | `sms.send` | — | ویرایش گروه زنگ |
| `irnoti.voip_routing.delete_group(id)` | `DELETE /voip/groups/{id}` | `sms.send` | — | حذف گروه زنگ |
| `irnoti.voip_routing.list_ivrs()` | `GET /voip/ivrs` | `sms.read` | — | منوهای صوتی (IVR) |
| `irnoti.voip_routing.create_ivr(…)` | `POST /voip/ivrs` | `sms.send` | — | ساخت IVR |
| `irnoti.voip_routing.update_ivr(id, …)` | `PUT /voip/ivrs/{id}` | `sms.send` | — | ویرایش IVR |
| `irnoti.voip_routing.delete_ivr(id)` | `DELETE /voip/ivrs/{id}` | `sms.send` | — | حذف IVR |
| `irnoti.voip_routing.list_time_conditions()` | `GET /voip/time-conditions` | `sms.read` | — | شرط‌های زمانی |
| `irnoti.voip_routing.create_time_condition(…)` | `POST /voip/time-conditions` | `sms.send` | — | ساخت شرط زمانی |
| `irnoti.voip_routing.update_time_condition(id, …)` | `PUT /voip/time-conditions/{id}` | `sms.send` | — | ویرایش شرط زمانی |
| `irnoti.voip_routing.delete_time_condition(id)` | `DELETE /voip/time-conditions/{id}` | `sms.send` | — | حذف شرط زمانی |
| `irnoti.voip_routing.list_extensions()` | `GET /voip/extensions` | `sms.read` | — | شماره‌های داخلی |
| `irnoti.voip_routing.create_extension(…)` | `POST /voip/extensions` | `sms.send` | — | ساخت داخلی |
| `irnoti.voip_routing.update_extension(id, …)` | `PUT /voip/extensions/{id}` | `sms.send` | — | ویرایش داخلی |
| `irnoti.voip_routing.delete_extension(id)` | `DELETE /voip/extensions/{id}` | `sms.send` | — | حذف داخلی |

## voipSip

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_sip.list()` | `GET /voip/sip-accounts` | `sms.read` | — | حساب‌های SIP |
| `irnoti.voip_sip.create(…)` | `POST /voip/sip-accounts` | `sms.send` | — | ساخت حساب SIP |
| `irnoti.voip_sip.update(id, …)` | `PATCH /voip/sip-accounts/{id}` | `sms.send` | — | تغییر داخلیِ حساب |
| `irnoti.voip_sip.config(id)` | `GET /voip/sip-accounts/{id}/config` | `sms.read` | — | تنظیمات اتصال سافت‌فون |
| `irnoti.voip_sip.credentials(id)` | `POST /voip/sip-accounts/{id}/credentials` | `sms.send` | — | دریافت اطلاعات ورود |
| `irnoti.voip_sip.sync(id)` | `POST /voip/sip-accounts/{id}/sync` | `sms.send` | — | همگام‌سازی با مرکز تلفن |
| `irnoti.voip_sip.rotate(id)` | `POST /voip/sip-accounts/{id}/rotate` | `sms.send` | — | چرخش رمز |
| `irnoti.voip_sip.delete(id)` | `DELETE /voip/sip-accounts/{id}` | `sms.send` | — | حذف حساب SIP |
| `irnoti.voip_sip.settings(id, …)` | `PUT /voip/sip-accounts/{id}/settings` | `sms.send` | — | تنظیم حساب SIP |

## voipLive

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_live.hangup(id)` | `POST /voip/calls/{id}/hangup` | `sms.send` | — | قطع تماس |
| `irnoti.voip_live.hold(id, …)` | `POST /voip/calls/{id}/hold` | `sms.send` | — | نگه‌داشتن تماس |
| `irnoti.voip_live.transfer(id, …)` | `POST /voip/calls/{id}/transfer` | `sms.send` | — | انتقال تماس |
| `irnoti.voip_live.spy(id, …)` | `POST /voip/calls/{id}/spy` | `sms.send` | — | شنود سرپرست |
| `irnoti.voip_live.list_conferences()` | `GET /voip/conferences` | `sms.read` | — | کنفرانس‌ها |
| `irnoti.voip_live.create_conference(…)` | `POST /voip/conferences` | `sms.send` | — | ساخت کنفرانس |
| `irnoti.voip_live.add_participant(id, …)` | `POST /voip/conferences/{id}/participants` | `sms.send` | — | افزودن شرکت‌کننده |
| `irnoti.voip_live.end_conference(id)` | `POST /voip/conferences/{id}/end` | `sms.send` | — | پایان کنفرانس |

## voipCampaign

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_campaign.list()` | `GET /voip/campaigns` | `sms.read` | — | کمپین‌های تماس |
| `irnoti.voip_campaign.create(…)` | `POST /voip/campaigns` | `sms.send` | — | ساخت کمپین تماس |
| `irnoti.voip_campaign.get(id)` | `GET /voip/campaigns/{id}` | `sms.read` | — | جزئیات کمپین |
| `irnoti.voip_campaign.targets(id, …)` | `GET /voip/campaigns/{id}/targets` | `sms.read` | — | مخاطبان کمپین |
| `irnoti.voip_campaign.results(id)` | `GET /voip/campaigns/{id}/results` | `sms.read` | — | نتایج کمپین |
| `irnoti.voip_campaign.start(id)` | `POST /voip/campaigns/{id}/start` | `sms.send` | — | شروع کمپین |
| `irnoti.voip_campaign.pause(id)` | `POST /voip/campaigns/{id}/pause` | `sms.send` | — | توقف کمپین |
| `irnoti.voip_campaign.cancel(id)` | `POST /voip/campaigns/{id}/cancel` | `sms.send` | — | لغو کمپین |
| `irnoti.voip_campaign.create_voice_confirm(…)` | `POST /voice-confirm` | `sms.send` | — | تأیید تلفنی |
| `irnoti.voip_campaign.list_voice_confirm()` | `GET /voice-confirm` | `sms.read` | — | فهرست تأییدهای تلفنی |
| `irnoti.voip_campaign.get_voice_confirm(id)` | `GET /voice-confirm/{id}` | `sms.read` | — | نتیجهٔ تأیید تلفنی |
| `irnoti.voip_campaign.otp_voices()` | `GET /voip/otp-voices` | `sms.read` | — | صداهای کد تأیید صوتی |

## voipRecords

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_records.list(…)` | `GET /voip/recordings` | `sms.read` | — | ضبط‌ها و پیام‌های صوتی |
| `irnoti.voip_records.get(id)` | `GET /voip/recordings/{id}` | `sms.read` | — | جزئیات ضبط |
| `irnoti.voip_records.link(id)` | `POST /voip/recordings/{id}/link` | `sms.read` | — | لینک موقت شنیدن |
| `irnoti.voip_records.transcribe(id)` | `POST /voip/recordings/{id}/transcribe` | `sms.send` | — | رونویسی ضبط |
| `irnoti.voip_records.delete(id)` | `DELETE /voip/recordings/{id}` | `sms.send` | — | حذف ضبط |

## voipReports

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_reports.summary(…)` | `GET /voip/reports/summary` | `sms.read` | — | خلاصهٔ تماس‌ها |
| `irnoti.voip_reports.calls(…)` | `GET /voip/reports/calls` | `sms.read` | — | گزارش تماس‌ها |
| `irnoti.voip_reports.csv(…)` | `GET /voip/reports/calls.csv` | `sms.read` | — | خروجی CSV تماس‌ها |
| `irnoti.voip_reports.list_block()` | `GET /voip/blocklist` | `sms.read` | — | فهرست مسدودی |
| `irnoti.voip_reports.add_block(…)` | `POST /voip/blocklist` | `sms.send` | — | مسدود کردن شماره |
| `irnoti.voip_reports.remove_block(id)` | `DELETE /voip/blocklist/{id}` | `sms.send` | — | رفع مسدودی |
| `irnoti.voip_reports.pricing_mine()` | `GET /voip/pricing` | `sms.read` | — | تعرفهٔ VoIP حساب من |

## voipFlow

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_flow.list()` | `GET /voip/flows` | `sms.read` | — | بوم‌های مسیر تماس |
| `irnoti.voip_flow.get(numberId)` | `GET /voip/flows/{numberId}` | `sms.read` | — | بوم یک شماره |
| `irnoti.voip_flow.save(numberId, …)` | `PUT /voip/flows/{numberId}` | `sms.send` | — | ذخیرهٔ پیش‌نویس بوم |
| `irnoti.voip_flow.delete(numberId)` | `DELETE /voip/flows/{numberId}` | `sms.send` | — | حذف بوم |
| `irnoti.voip_flow.publish(numberId, …)` | `POST /voip/flows/{numberId}/publish` | `sms.send` | — | انتشار بوم |
| `irnoti.voip_flow.unpublish(numberId)` | `POST /voip/flows/{numberId}/unpublish` | `sms.send` | — | لغو انتشار |
| `irnoti.voip_flow.import_(numberId)` | `POST /voip/flows/{numberId}/import` | `sms.send` | — | درون‌ریزی مسیر موجود به بوم |
| `irnoti.voip_flow.simulate(numberId, …)` | `POST /voip/flows/{numberId}/simulate` | `sms.read` | — | شبیه‌سازی تماس روی بوم |
| `irnoti.voip_flow.check(…)` | `POST /voip/flows/check` | `sms.read` | — | اعتبارسنجی نمودار |
| `irnoti.voip_flow.layout(…)` | `POST /voip/flows/layout` | `sms.read` | — | چیدمان خودکار نمودار |
| `irnoti.voip_flow.ai(…)` | `POST /voip/flows/ai/draft` | `sms.send` | — | پیش‌نویس هوشمند بوم |

## voipNotify

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_notify.list_secrets()` | `GET /voip/notify/secrets` | `sms.read` | — | رمزهای امضای وب‌هوک |
| `irnoti.voip_notify.create_secret(…)` | `POST /voip/notify/secrets` | `sms.send` | — | ساخت رمز امضا |
| `irnoti.voip_notify.delete_secret(id)` | `DELETE /voip/notify/secrets/{id}` | `sms.send` | — | حذف رمز امضا |
| `irnoti.voip_notify.notify_jobs()` | `GET /voip/notify/jobs` | `sms.read` | — | اعلان‌های اخیر |
| `irnoti.voip_notify.list_dial_actions()` | `GET /voip/dial-actions` | `sms.read` | — | کدهای شماره‌گیری |
| `irnoti.voip_notify.create_dial_action(…)` | `POST /voip/dial-actions` | `sms.send` | — | ساخت کد شماره‌گیری |
| `irnoti.voip_notify.update_dial_action(id, …)` | `PUT /voip/dial-actions/{id}` | `sms.send` | — | ویرایش کد شماره‌گیری |
| `irnoti.voip_notify.delete_dial_action(id)` | `DELETE /voip/dial-actions/{id}` | `sms.send` | — | حذف کد شماره‌گیری |

## voipWorkspaces

| Call | HTTP | Scope | Sandbox | What it does |
|---|---|---|---|---|
| `irnoti.voip_workspaces.list()` | `GET /voip/workspaces` | `sms.read` | — | فهرست پروژه‌های VoIP |
| `irnoti.voip_workspaces.create(…)` | `POST /voip/workspaces` | `sms.send` | — | ساخت پروژهٔ VoIP |
| `irnoti.voip_workspaces.get(id)` | `GET /voip/workspaces/{id}` | `sms.read` | — | جزئیات پروژهٔ VoIP |
| `irnoti.voip_workspaces.rename(id, …)` | `PATCH /voip/workspaces/{id}` | `sms.send` | — | تغییر نام پروژهٔ VoIP |
| `irnoti.voip_workspaces.delete(id)` | `DELETE /voip/workspaces/{id}` | `sms.send` | — | حذف پروژهٔ VoIP |
| `irnoti.voip_workspaces.rotate_agent(id)` | `POST /voip/workspaces/{id}/agent/rotate` | `sms.send` | — | چرخش توکن عامل سانترال |
| `irnoti.voip_workspaces.get_server(id)` | `GET /voip/workspaces/{id}/server` | `sms.read` | — | خواندن تنظیم سرور |
| `irnoti.voip_workspaces.put_server(id, …)` | `PUT /voip/workspaces/{id}/server` | `sms.send` | — | ذخیرهٔ تنظیم سرور |
| `irnoti.voip_workspaces.attach_number(id, …)` | `POST /voip/workspaces/{id}/numbers` | `sms.send` | — | اتصال شمارهٔ خریداری‌شده |
| `irnoti.voip_workspaces.detach_number(id, numberId)` | `DELETE /voip/workspaces/{id}/numbers/{numberId}` | `sms.send` | — | جدا کردن شماره از پروژه |
| `irnoti.voip_workspaces.register_own_numbers(id, …)` | `POST /voip/workspaces/{id}/own-numbers` | `sms.send` | — | ثبت شماره‌های خودتان |
| `irnoti.voip_workspaces.create_trunk(id, …)` | `POST /voip/workspaces/{id}/trunks` | `sms.send` | — | ساخت ترانک سفارشی |
| `irnoti.voip_workspaces.trunk_platform(id, …)` | `POST /voip/workspaces/{id}/trunks/platform` | `sms.send` | — | ساخت ترانک روی شمارهٔ ما |
| `irnoti.voip_workspaces.update_trunk(id, trunkId, …)` | `PUT /voip/workspaces/{id}/trunks/{trunkId}` | `sms.send` | — | ویرایش ترانک |
| `irnoti.voip_workspaces.login_trunk(id, trunkId)` | `POST /voip/workspaces/{id}/trunks/{trunkId}/login` | `sms.send` | — | ورود ترانک |
| `irnoti.voip_workspaces.sync_trunk(id, trunkId)` | `POST /voip/workspaces/{id}/trunks/{trunkId}/sync` | `sms.send` | — | همگام‌سازی ترانک |
| `irnoti.voip_workspaces.check_trunk(id)` | `POST /voip/workspaces/{id}/trunks/check` | `sms.read` | — | بررسی وضعیت ترانک‌ها |
| `irnoti.voip_workspaces.delete_trunk(id, trunkId)` | `DELETE /voip/workspaces/{id}/trunks/{trunkId}` | `sms.send` | — | حذف ترانک |
