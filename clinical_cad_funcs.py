"""مولّد تلقائياً — مكتبة clinical_cad لـ APL.

مكتبة clinical_cad للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clinical_cad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLINICAL_CAD_FUNCS = {
    "كلينيكال_كاد_كاد_إنشاء_فيسواليزاتيونس": "clinical_cad.cad.create_visualizations",
    "كلينيكال_كاد_كاد_بارس_ارجس": "clinical_cad.cad.parse_args",
    "كلينيكال_كاد_كاد_بريور_سجل_ودس_فور_زيرو_عدد": "clinical_cad.cad.prior_log_odds_for_zero_count",
    "كلينيكال_كاد_كاد_به_فدر": "clinical_cad.cad.bh_fdr",
    "كلينيكال_كاد_كاد_بوتستراب_نورماليزيد_واي": "clinical_cad.cad.bootstrap_normalized_wae",
    "كلينيكال_كاد_كاد_تدفق_عدد_توكينس": "clinical_cad.cad.stream_count_tokens",
    "كلينيكال_كاد_كاد_توكينيز": "clinical_cad.cad.tokenize",
    "كلينيكال_كاد_كاد_جد_لابيل_كولومن": "clinical_cad.cad.find_label_column",
    "كلينيكال_كاد_كاد_حمّل_ستوبوردس": "clinical_cad.cad.load_stopwords",
    "كلينيكال_كاد_كاد_حمّل_فوكاب": "clinical_cad.cad.load_vocab",
    "كلينيكال_كاد_كاد_سويب_كاتيجوريس_حسب_ب": "clinical_cad.cad.sweep_categories_by_p",
    "كلينيكال_كاد_كاد_سويب_كاتيجوريس_حسب_ديسبلاسيمينت": "clinical_cad.cad.sweep_categories_by_displacement",
    "كلينيكال_كاد_كاد_شغّل_بيبيلين": "clinical_cad.cad.run_pipeline",
    "كلينيكال_كاد_كاد_كاتيجوريز_كلمة_ستاتيستيكال": "clinical_cad.cad.categorize_word_statistical",
    "كلينيكال_كاد_كاد_كومبوت_ديفيرسيتي_اناليسيس": "clinical_cad.cad.compute_diversity_analysis",
    "كلينيكال_كاد_كاد_كومبوت_ريبيتيتيفينيس": "clinical_cad.cad.compute_repetitiveness",
    "كلينيكال_كاد_كاد_كومبوت_سجل_ودس_اند_فار": "clinical_cad.cad.compute_log_odds_and_var",
    "كلينيكال_كاد_كاد_كومبوت_ليكسيكال_فيرنيس": "clinical_cad.cad.compute_lexical_fairness",
    "كلينيكال_كاد_كاد_كومبوت_نورماليزيد_واي": "clinical_cad.cad.compute_normalized_wae",
    "كلينيكال_كاد_كاد_ماك_ديمو_بيانات": "clinical_cad.cad.make_demo_data",
    "كلينيكال_كاد_كاد_مين": "clinical_cad.cad.main",
}

CLINICAL_CAD_CONSTS = {
}

IMPORT_MODULES = ['clinical_cad', 'clinical_cad.cad']
IMPORT_CHECK = r"(?<![\w.])(?:clinical_cad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLINICAL_CAD_HELP = [
    "# clinical_cad - مكتبة clinical_cad للغة APL",
]

_CLINICAL_CAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clinical_cad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLINICAL_CAD_CONSTS:
        return CLINICAL_CAD_CONSTS[word]
    if word in CLINICAL_CAD_FUNCS:
        return CLINICAL_CAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLINICAL_CAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLINICAL_CAD_TOKEN.sub(_clinical_cad_replace, text)
