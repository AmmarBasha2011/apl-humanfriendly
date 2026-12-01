"""مولّد تلقائياً — مكتبة humanfriendly لـ APL.

تنسيق مقروء للبشر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية humanfriendly، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUMANFRIENDLY_FUNCS = {
    "هيومان_فريندلي_برومبتس_إعادة_محاولة_حد": "humanfriendly.prompts.retry_limit",
    "هيومان_فريندلي_برومبتس_برومبت_فور_تشويك": "humanfriendly.prompts.prompt_for_choice",
    "هيومان_فريندلي_برومبتس_برومبت_فور_كونفيرماتيون": "humanfriendly.prompts.prompt_for_confirmation",
    "هيومان_فريندلي_برومبتس_برومبت_فور_ينبوت": "humanfriendly.prompts.prompt_for_input",
    "هيومان_فريندلي_برومبتس_بريبار_برومبت_نص": "humanfriendly.prompts.prepare_prompt_text",
    "هيومان_فريندلي_برومبتس_بريبار_فريندلي_برومبتس": "humanfriendly.prompts.prepare_friendly_prompts",
    "هيومان_فريندلي_برومبتس_تو_كثير_ينفاليد_ريبليس": "humanfriendly.prompts.TooManyInvalidReplies",
    "هيومان_فريندلي_تابليس_فورمات_بريتي_تابل": "humanfriendly.tables.format_pretty_table",
    "هيومان_فريندلي_تابليس_فورمات_رست_تابل": "humanfriendly.tables.format_rst_table",
    "هيومان_فريندلي_تابليس_فورمات_روبوست_تابل": "humanfriendly.tables.format_robust_table",
    "هيومان_فريندلي_تابليس_فورمات_سمارت_تابل": "humanfriendly.tables.format_smart_table",
    "هيومان_فريندلي_تابليس_نورماليز_كولومنس": "humanfriendly.tables.normalize_columns",
    "هيومان_فريندلي_تابليس_هيغليغت_كولومن_اسم": "humanfriendly.tables.highlight_column_name",
    "هيومان_فريندلي_تيرمينال_سبينيرس_اوتوماتيك_سبينير": "humanfriendly.terminal.spinners.AutomaticSpinner",
    "هيومان_فريندلي_تيرمينال_سبينيرس_سبينير": "humanfriendly.terminal.spinners.Spinner",
    "هيومان_فريندلي_تيرمينال_سبينيرس_سبينير_امسح": "humanfriendly.terminal.spinners.Spinner.clear",
    "هيومان_فريندلي_تيرمينال_سبينيرس_سبينير_ستيب": "humanfriendly.terminal.spinners.Spinner.step",
    "هيومان_فريندلي_تيرمينال_سبينيرس_سبينير_نوم": "humanfriendly.terminal.spinners.Spinner.sleep",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير": "humanfriendly.terminal.html.HTMLConverter",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_أغلق": "humanfriendly.terminal.html.HTMLConverter.close",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_بارس_كولور": "humanfriendly.terminal.html.HTMLConverter.parse_color",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_بوش_ستيليس": "humanfriendly.terminal.html.HTMLConverter.push_styles",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_ريسيت": "humanfriendly.terminal.html.HTMLConverter.reset",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_ريندير_ورل": "humanfriendly.terminal.html.HTMLConverter.render_url",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_نورماليز_ورل": "humanfriendly.terminal.html.HTMLConverter.normalize_url",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_بيانات": "humanfriendly.terminal.html.HTMLConverter.handle_data",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_تشاريف": "humanfriendly.terminal.html.HTMLConverter.handle_charref",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_ستارتاج": "humanfriendly.terminal.html.HTMLConverter.handle_starttag",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_ينتيتيريف": "humanfriendly.terminal.html.HTMLConverter.handle_entityref",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_هاندل_يندتاج": "humanfriendly.terminal.html.HTMLConverter.handle_endtag",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_ورلس_طابق": "humanfriendly.terminal.html.HTMLConverter.urls_match",
    "هيومان_فريندلي_تيرمينال_هتمل_HTML_كونفيرتير_يميت_ستيل": "humanfriendly.terminal.html.HTMLConverter.emit_style",
    "هيومان_فريندلي_تيرمينال_هتمل_هتمل_إلى_انسي": "humanfriendly.terminal.html.html_to_ansi",
    "هيومان_فريندلي_ديبريكاتيون_جلب_الياسيس": "humanfriendly.deprecation.get_aliases",
    "هيومان_فريندلي_ديبريكاتيون_ديبريكاتيد_ارجس": "humanfriendly.deprecation.deprecated_args",
    "هيومان_فريندلي_ديبريكاتيون_ديبريكاتيون_بروكسي": "humanfriendly.deprecation.DeprecationProxy",
    "هيومان_فريندلي_ديبريكاتيون_ديبريكاتيون_بروكسي_ريسولف": "humanfriendly.deprecation.DeprecationProxy.resolve",
    "هيومان_فريندلي_ديبريكاتيون_ديفين_الياسيس": "humanfriendly.deprecation.define_aliases",
    "هيومان_فريندلي_ديبريكاتيون_هل_ميثود": "humanfriendly.deprecation.is_method",
    "هيومان_فريندلي_ديكوراتورس_مخزّن": "humanfriendly.decorators.cached",
    "هيومان_فريندلي_سفينكس_بيبي_رول": "humanfriendly.sphinx.pypi_role",
    "هيومان_فريندلي_سفينكس_حدّث_أسطر": "humanfriendly.sphinx.update_lines",
    "هيومان_فريندلي_سفينكس_ديبريكاتيون_نوت_رد_نداء": "humanfriendly.sphinx.deprecation_note_callback",
    "هيومان_فريندلي_سفينكس_سبيسيال_ميثودس_رد_نداء": "humanfriendly.sphinx.special_methods_callback",
    "هيومان_فريندلي_سفينكس_سيتوب": "humanfriendly.sphinx.setup",
    "هيومان_فريندلي_سفينكس_مان_رول": "humanfriendly.sphinx.man_role",
    "هيومان_فريندلي_سفينكس_وساج_ميساج_رد_نداء": "humanfriendly.sphinx.usage_message_callback",
    "هيومان_فريندلي_سفينكس_ينابل_بيبي_رول": "humanfriendly.sphinx.enable_pypi_role",
    "هيومان_فريندلي_سفينكس_ينابل_ديبريكاتيون_نوتيس": "humanfriendly.sphinx.enable_deprecation_notes",
    "هيومان_فريندلي_سفينكس_ينابل_سبيسيال_ميثودس": "humanfriendly.sphinx.enable_special_methods",
    "هيومان_فريندلي_سفينكس_ينابل_مان_رول": "humanfriendly.sphinx.enable_man_role",
    "هيومان_فريندلي_سفينكس_ينابل_وساج_فورماتينج": "humanfriendly.sphinx.enable_usage_formatting",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس": "humanfriendly.case.CaseInsensitiveDict",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_اسحب": "humanfriendly.case.CaseInsensitiveDict.pop",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_جلب": "humanfriendly.case.CaseInsensitiveDict.get",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_حدّث": "humanfriendly.case.CaseInsensitiveDict.update",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_ضبط_افتراضي": "humanfriendly.case.CaseInsensitiveDict.setdefault",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_فرومكيس": "humanfriendly.case.CaseInsensitiveDict.fromkeys",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_قاموس_كويرك_مفتاح": "humanfriendly.case.CaseInsensitiveDict.coerce_key",
    "هيومان_فريندلي_كاس_كاس_ينسينسيتيف_مفتاح": "humanfriendly.case.CaseInsensitiveKey",
    "هيومان_فريندلي_كومبات_عند_ماكوس": "humanfriendly.compat.on_macos",
    "هيومان_فريندلي_كومبات_عند_نوافذ": "humanfriendly.compat.on_windows",
    "هيومان_فريندلي_كومبات_كويرك_نص": "humanfriendly.compat.coerce_string",
    "هيومان_فريندلي_كومبات_هل_نص": "humanfriendly.compat.is_string",
    "هيومان_فريندلي_كومبات_هل_ونيكود": "humanfriendly.compat.is_unicode",
    "هيومان_فريندلي_نص_اربط_أسطر": "humanfriendly.text.join_lines",
    "هيومان_فريندلي_نص_بلوراليز": "humanfriendly.text.pluralize",
    "هيومان_فريندلي_نص_بلوراليز_راو": "humanfriendly.text.pluralize_raw",
    "هيومان_فريندلي_نص_تريم_يمبتي_أسطر": "humanfriendly.text.trim_empty_lines",
    "هيومان_فريندلي_نص_توكينيز": "humanfriendly.text.tokenize",
    "هيومان_فريندلي_نص_جينيرات_سلوج": "humanfriendly.text.generate_slug",
    "هيومان_فريندلي_نص_ديدينت": "humanfriendly.text.dedent",
    "هيومان_فريندلي_نص_عشوائي_نص": "humanfriendly.text.random_string",
    "هيومان_فريندلي_نص_فورمات": "humanfriendly.text.format",
    "هيومان_فريندلي_نص_قسّم": "humanfriendly.text.split",
    "هيومان_فريندلي_نص_قسّم_باراجرافس": "humanfriendly.text.split_paragraphs",
    "هيومان_فريندلي_نص_كومباكت": "humanfriendly.text.compact",
    "هيومان_فريندلي_نص_كومباكت_يمبتي_أسطر": "humanfriendly.text.compact_empty_lines",
    "هيومان_فريندلي_نص_كونكاتينات": "humanfriendly.text.concatenate",
    "هيومان_فريندلي_نص_هل_يمبتي_سطر": "humanfriendly.text.is_empty_line",
    "هيومان_فريندلي_وساج_بارس_وساج": "humanfriendly.usage.parse_usage",
    "هيومان_فريندلي_وساج_جد_ميتا_فاريابليس": "humanfriendly.usage.find_meta_variables",
    "هيومان_فريندلي_وساج_ريبلاك_توكينس_رد_نداء": "humanfriendly.usage.replace_tokens_callback",
    "هيومان_فريندلي_وساج_ريبلاك_سبيسيال_توكينس": "humanfriendly.usage.replace_special_tokens",
    "هيومان_فريندلي_وساج_ريندير_باراجراف": "humanfriendly.usage.render_paragraph",
    "هيومان_فريندلي_وساج_ريندير_وساج": "humanfriendly.usage.render_usage",
    "هيومان_فريندلي_وساج_فورمات_وساج": "humanfriendly.usage.format_usage",
    "هيومان_فريندلي_وساج_ينجيكت_وساج": "humanfriendly.usage.inject_usage",
}

HUMANFRIENDLY_CONSTS = {
    "هيومان_فريندلي_برومبتس_MAX_محاولات": "humanfriendly.prompts.MAX_ATTEMPTS",
    "هيومان_فريندلي_برومبتس_هيغليغت_COLOR": "humanfriendly.prompts.HIGHLIGHT_COLOR",
    "هيومان_فريندلي_تابليس_هيغليغت_COLOR": "humanfriendly.tables.HIGHLIGHT_COLOR",
    "هيومان_فريندلي_تيرمينال_سبينيرس_ANSI_ERASE_LINE": "humanfriendly.terminal.spinners.ANSI_ERASE_LINE",
    "هيومان_فريندلي_تيرمينال_سبينيرس_مينيموم_ينتيرفال": "humanfriendly.terminal.spinners.MINIMUM_INTERVAL",
    "هيومان_فريندلي_تيرمينال_هتمل_ANSI_RESET": "humanfriendly.terminal.html.ANSI_RESET",
    "هيومان_فريندلي_ديكوراتورس_ريسولتس_اتريبوت": "humanfriendly.decorators.RESULTS_ATTRIBUTE",
    "هيومان_فريندلي_سفينكس_USAGE_ماركير": "humanfriendly.sphinx.USAGE_MARKER",
    "هيومان_فريندلي_وساج_START_OF_خيارات_ماركير": "humanfriendly.usage.START_OF_OPTIONS_MARKER",
    "هيومان_فريندلي_وساج_USAGE_ماركير": "humanfriendly.usage.USAGE_MARKER",
}

IMPORT_MODULES = ['humanfriendly', 'humanfriendly.case', 'humanfriendly.compat', 'humanfriendly.decorators', 'humanfriendly.deprecation', 'humanfriendly.prompts', 'humanfriendly.sphinx', 'humanfriendly.tables', 'humanfriendly.terminal.html', 'humanfriendly.terminal.spinners', 'humanfriendly.text', 'humanfriendly.usage']
IMPORT_CHECK = r"(?<![\w.])(?:humanfriendly)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUMANFRIENDLY_HELP = [
    "# humanfriendly - تنسيق مقروء للبشر",
]

_HUMANFRIENDLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _humanfriendly_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUMANFRIENDLY_CONSTS:
        return HUMANFRIENDLY_CONSTS[word]
    if word in HUMANFRIENDLY_FUNCS:
        return HUMANFRIENDLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUMANFRIENDLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUMANFRIENDLY_TOKEN.sub(_humanfriendly_replace, text)
