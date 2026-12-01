# مكتبة humanfriendly للغة APL

تنسيق مقروء للبشر. كلمات عربية للغة APL تلف حزمة Python الحقيقية `humanfriendly`.

## التثبيت

```
عمار مكتبة تحميل humanfriendly
```

أو من داخل مشروعك:

```apl
استورد humanfriendly
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `humanfriendly`، فلازم تكون متسطبة:

```
pip install humanfriendly
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 88، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيومان_فريندلي_برومبتس_إعادة_محاولة_حد` | `humanfriendly.prompts.retry_limit` | دالة |
| `هيومان_فريندلي_برومبتس_برومبت_فور_تشويك` | `humanfriendly.prompts.prompt_for_choice` | دالة |
| `هيومان_فريندلي_برومبتس_برومبت_فور_كونفيرماتيون` | `humanfriendly.prompts.prompt_for_confirmation` | دالة |
| `هيومان_فريندلي_برومبتس_برومبت_فور_ينبوت` | `humanfriendly.prompts.prompt_for_input` | دالة |
| `هيومان_فريندلي_برومبتس_بريبار_برومبت_نص` | `humanfriendly.prompts.prepare_prompt_text` | دالة |
| `هيومان_فريندلي_برومبتس_بريبار_فريندلي_برومبتس` | `humanfriendly.prompts.prepare_friendly_prompts` | دالة |
| `هيومان_فريندلي_برومبتس_تو_كثير_ينفاليد_ريبليس` | `humanfriendly.prompts.TooManyInvalidReplies` | دالة |
| `هيومان_فريندلي_تابليس_فورمات_بريتي_تابل` | `humanfriendly.tables.format_pretty_table` | دالة |
| `هيومان_فريندلي_تابليس_فورمات_رست_تابل` | `humanfriendly.tables.format_rst_table` | دالة |
| `هيومان_فريندلي_تابليس_فورمات_روبوست_تابل` | `humanfriendly.tables.format_robust_table` | دالة |
| `هيومان_فريندلي_تابليس_فورمات_سمارت_تابل` | `humanfriendly.tables.format_smart_table` | دالة |
| `هيومان_فريندلي_تابليس_نورماليز_كولومنس` | `humanfriendly.tables.normalize_columns` | دالة |
| `هيومان_فريندلي_تابليس_هيغليغت_كولومن_اسم` | `humanfriendly.tables.highlight_column_name` | دالة |
| `هيومان_فريندلي_تيرمينال_سبينيرس_اوتوماتيك_سبينير` | `humanfriendly.terminal.spinners.AutomaticSpinner` | دالة |
| `هيومان_فريندلي_تيرمينال_سبينيرس_سبينير` | `humanfriendly.terminal.spinners.Spinner` | دالة |
| `هيومان_فريندلي_تيرمينال_سبينيرس_سبينير_امسح` | `humanfriendly.terminal.spinners.Spinner.clear` | دالة |
| `هيومان_فريندلي_تيرمينال_سبينيرس_سبينير_ستيب` | `humanfriendly.terminal.spinners.Spinner.step` | دالة |
| `هيومان_فريندلي_تيرمينال_سبينيرس_سبينير_نوم` | `humanfriendly.terminal.spinners.Spinner.sleep` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير` | `humanfriendly.terminal.html.HTMLConverter` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_أغلق` | `humanfriendly.terminal.html.HTMLConverter.close` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_بارس_كولور` | `humanfriendly.terminal.html.HTMLConverter.parse_color` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_بوش_ستيليس` | `humanfriendly.terminal.html.HTMLConverter.push_styles` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_ريسيت` | `humanfriendly.terminal.html.HTMLConverter.reset` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_ريندير_ورل` | `humanfriendly.terminal.html.HTMLConverter.render_url` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_نورماليز_ورل` | `humanfriendly.terminal.html.HTMLConverter.normalize_url` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_بيانات` | `humanfriendly.terminal.html.HTMLConverter.handle_data` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_تشاريف` | `humanfriendly.terminal.html.HTMLConverter.handle_charref` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_ستارتاج` | `humanfriendly.terminal.html.HTMLConverter.handle_starttag` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_ينتيتيريف` | `humanfriendly.terminal.html.HTMLConverter.handle_entityref` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_يندتاج` | `humanfriendly.terminal.html.HTMLConverter.handle_endtag` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_ورلس_طابق` | `humanfriendly.terminal.html.HTMLConverter.urls_match` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_يميت_ستيل` | `humanfriendly.terminal.html.HTMLConverter.emit_style` | دالة |
| `هيومان_فريندلي_تيرمينال_هتمل_هتمل_إلى_انسي` | `humanfriendly.terminal.html.html_to_ansi` | دالة |
| `هيومان_فريندلي_ديبريكاتيون_جلب_الياسيس` | `humanfriendly.deprecation.get_aliases` | دالة |
| `هيومان_فريندلي_ديبريكاتيون_ديبريكاتيد_ارجس` | `humanfriendly.deprecation.deprecated_args` | دالة |
| `هيومان_فريندلي_ديبريكاتيون_ديبريكاتيون_بروكسي` | `humanfriendly.deprecation.DeprecationProxy` | دالة |
| `هيومان_فريندلي_ديبريكاتيون_ديبريكاتيون_بروكسي_ريسولف` | `humanfriendly.deprecation.DeprecationProxy.resolve` | دالة |
| `هيومان_فريندلي_ديبريكاتيون_ديفين_الياسيس` | `humanfriendly.deprecation.define_aliases` | دالة |
| `هيومان_فريندلي_ديبريكاتيون_هل_ميثود` | `humanfriendly.deprecation.is_method` | دالة |
| `هيومان_فريندلي_ديكوراتورس_مخزّن` | `humanfriendly.decorators.cached` | دالة |
| `هيومان_فريندلي_سفينكس_بيبي_رول` | `humanfriendly.sphinx.pypi_role` | دالة |
| `هيومان_فريندلي_سفينكس_حدّث_أسطر` | `humanfriendly.sphinx.update_lines` | دالة |
| `هيومان_فريندلي_سفينكس_ديبريكاتيون_نوت_رد_نداء` | `humanfriendly.sphinx.deprecation_note_callback` | دالة |
| `هيومان_فريندلي_سفينكس_سبيسيال_ميثودس_رد_نداء` | `humanfriendly.sphinx.special_methods_callback` | دالة |
| `هيومان_فريندلي_سفينكس_سيتوب` | `humanfriendly.sphinx.setup` | دالة |
| `هيومان_فريندلي_سفينكس_مان_رول` | `humanfriendly.sphinx.man_role` | دالة |
| `هيومان_فريندلي_سفينكس_وساج_ميساج_رد_نداء` | `humanfriendly.sphinx.usage_message_callback` | دالة |
| `هيومان_فريندلي_سفينكس_ينابل_بيبي_رول` | `humanfriendly.sphinx.enable_pypi_role` | دالة |
| `هيومان_فريندلي_سفينكس_ينابل_ديبريكاتيون_نوتيس` | `humanfriendly.sphinx.enable_deprecation_notes` | دالة |
| `هيومان_فريندلي_سفينكس_ينابل_سبيسيال_ميثودس` | `humanfriendly.sphinx.enable_special_methods` | دالة |
| `هيومان_فريندلي_سفينكس_ينابل_مان_رول` | `humanfriendly.sphinx.enable_man_role` | دالة |
| `هيومان_فريندلي_سفينكس_ينابل_وساج_فورماتينج` | `humanfriendly.sphinx.enable_usage_formatting` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس` | `humanfriendly.case.CaseInsensitiveDict` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_اسحب` | `humanfriendly.case.CaseInsensitiveDict.pop` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_جلب` | `humanfriendly.case.CaseInsensitiveDict.get` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_حدّث` | `humanfriendly.case.CaseInsensitiveDict.update` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي` | `humanfriendly.case.CaseInsensitiveDict.setdefault` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_فرومكيس` | `humanfriendly.case.CaseInsensitiveDict.fromkeys` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_كويرك_مفتاح` | `humanfriendly.case.CaseInsensitiveDict.coerce_key` | دالة |
| `هيومان_فريندلي_كاس_كاس_ينسينسيتيف_مفتاح` | `humanfriendly.case.CaseInsensitiveKey` | دالة |
| `هيومان_فريندلي_كومبات_عند_ماكوس` | `humanfriendly.compat.on_macos` | دالة |
| `هيومان_فريندلي_كومبات_عند_نوافذ` | `humanfriendly.compat.on_windows` | دالة |
| `هيومان_فريندلي_كومبات_كويرك_نص` | `humanfriendly.compat.coerce_string` | دالة |
| `هيومان_فريندلي_كومبات_هل_نص` | `humanfriendly.compat.is_string` | دالة |
| `هيومان_فريندلي_كومبات_هل_ونيكود` | `humanfriendly.compat.is_unicode` | دالة |
| `هيومان_فريندلي_نص_اربط_أسطر` | `humanfriendly.text.join_lines` | دالة |
| `هيومان_فريندلي_نص_بلوراليز` | `humanfriendly.text.pluralize` | دالة |
| `هيومان_فريندلي_نص_بلوراليز_راو` | `humanfriendly.text.pluralize_raw` | دالة |
| `هيومان_فريندلي_نص_تريم_يمبتي_أسطر` | `humanfriendly.text.trim_empty_lines` | دالة |
| `هيومان_فريندلي_نص_توكينيز` | `humanfriendly.text.tokenize` | دالة |
| `هيومان_فريندلي_نص_جينيرات_سلوج` | `humanfriendly.text.generate_slug` | دالة |
| `هيومان_فريندلي_نص_ديدينت` | `humanfriendly.text.dedent` | دالة |
| `هيومان_فريندلي_نص_عشوائي_نص` | `humanfriendly.text.random_string` | دالة |
| `هيومان_فريندلي_نص_فورمات` | `humanfriendly.text.format` | دالة |
| `هيومان_فريندلي_نص_قسّم` | `humanfriendly.text.split` | دالة |
| `هيومان_فريندلي_نص_قسّم_باراجرافس` | `humanfriendly.text.split_paragraphs` | دالة |
| `هيومان_فريندلي_نص_كومباكت` | `humanfriendly.text.compact` | دالة |
| `هيومان_فريندلي_نص_كومباكت_يمبتي_أسطر` | `humanfriendly.text.compact_empty_lines` | دالة |
| `هيومان_فريندلي_نص_كونكاتينات` | `humanfriendly.text.concatenate` | دالة |
| `هيومان_فريندلي_نص_هل_يمبتي_سطر` | `humanfriendly.text.is_empty_line` | دالة |
| `هيومان_فريندلي_وساج_بارس_وساج` | `humanfriendly.usage.parse_usage` | دالة |
| `هيومان_فريندلي_وساج_جد_ميتا_فاريابليس` | `humanfriendly.usage.find_meta_variables` | دالة |
| `هيومان_فريندلي_وساج_ريبلاك_توكينس_رد_نداء` | `humanfriendly.usage.replace_tokens_callback` | دالة |
| `هيومان_فريندلي_وساج_ريبلاك_سبيسيال_توكينس` | `humanfriendly.usage.replace_special_tokens` | دالة |
| `هيومان_فريندلي_وساج_ريندير_باراجراف` | `humanfriendly.usage.render_paragraph` | دالة |
| `هيومان_فريندلي_وساج_ريندير_وساج` | `humanfriendly.usage.render_usage` | دالة |
| `هيومان_فريندلي_وساج_فورمات_وساج` | `humanfriendly.usage.format_usage` | دالة |
| `هيومان_فريندلي_وساج_ينجيكت_وساج` | `humanfriendly.usage.inject_usage` | دالة |
| `هيومان_فريندلي_برومبتس_MAX_محاولات` | `humanfriendly.prompts.MAX_ATTEMPTS` | ثابت |
| `هيومان_فريندلي_برومبتس_هيغليغت_COLOR` | `humanfriendly.prompts.HIGHLIGHT_COLOR` | ثابت |
| `هيومان_فريندلي_تابليس_هيغليغت_COLOR` | `humanfriendly.tables.HIGHLIGHT_COLOR` | ثابت |
| `هيومان_فريندلي_تيرمينال_سبينيرس_ANSI_ERASE_LINE` | `humanfriendly.terminal.spinners.ANSI_ERASE_LINE` | ثابت |
| `هيومان_فريندلي_تيرمينال_سبينيرس_مينيموم_ينتيرفال` | `humanfriendly.terminal.spinners.MINIMUM_INTERVAL` | ثابت |
| `هيومان_فريندلي_تيرمينال_هتمل_ANSI_RESET` | `humanfriendly.terminal.html.ANSI_RESET` | ثابت |
| `هيومان_فريندلي_ديكوراتورس_ريسولتس_اتريبوت` | `humanfriendly.decorators.RESULTS_ATTRIBUTE` | ثابت |
| `هيومان_فريندلي_سفينكس_USAGE_ماركير` | `humanfriendly.sphinx.USAGE_MARKER` | ثابت |
| `هيومان_فريندلي_وساج_START_OF_خيارات_ماركير` | `humanfriendly.usage.START_OF_OPTIONS_MARKER` | ثابت |
| `هيومان_فريندلي_وساج_USAGE_ماركير` | `humanfriendly.usage.USAGE_MARKER` | ثابت |
