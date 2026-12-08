"""مولّد تلقائياً — مكتبة datalib_ym لـ APL.

مكتبة datalib_ym للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datalib_ym، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATALIB_YM_FUNCS = {
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس": "datalib_ym.statistics.StatisticalAnalysis",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_بيرفورم_تشي_سكوار": "datalib_ym.statistics.StatisticalAnalysis.perform_chi_square",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_بيرفورم_تيست": "datalib_ym.statistics.StatisticalAnalysis.perform_ttest",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_كالكولات_ستد": "datalib_ym.statistics.StatisticalAnalysis.calculate_std",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_كالكولات_كوريلاتيون": "datalib_ym.statistics.StatisticalAnalysis.calculate_correlation",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_كالكولات_متوسط": "datalib_ym.statistics.StatisticalAnalysis.calculate_mean",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_كالكولات_نمط": "datalib_ym.statistics.StatisticalAnalysis.calculate_mode",
    "داتاليب_يم_إحصاءات_ستاتيستيكال_اناليسيس_كالكولات_وسيط": "datalib_ym.statistics.StatisticalAnalysis.calculate_median",
    "داتاليب_يم_ادفانسيد_اناليسيس_ريجريسيون": "datalib_ym.advanced_analysis.Regression",
    "داتاليب_يم_ادفانسيد_اناليسيس_ريجريسيون_كثير_حدود_ريجريسيون": "datalib_ym.advanced_analysis.Regression.polynomial_regression",
    "داتاليب_يم_ادفانسيد_اناليسيس_ريجريسيون_لينير_ريجريسيون": "datalib_ym.advanced_analysis.Regression.linear_regression",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلاسيفيكاتيون": "datalib_ym.advanced_analysis.Classification",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلاسيفيكاتيون_ديسيسيون_تري": "datalib_ym.advanced_analysis.Classification.decision_tree",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلاسيفيكاتيون_كن": "datalib_ym.advanced_analysis.Classification.knn",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلاسيفيكاتيون_لوجيستيك_ريجريسيون": "datalib_ym.advanced_analysis.Classification.logistic_regression",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلوستيرينج": "datalib_ym.advanced_analysis.Clustering",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلوستيرينج_بكا": "datalib_ym.advanced_analysis.Clustering.pca",
    "داتاليب_يم_ادفانسيد_اناليسيس_كلوستيرينج_كمينس": "datalib_ym.advanced_analysis.Clustering.kmeans",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_ترانسفورمير": "datalib_ym.data_manipulation.DataTransformer",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_ترانسفورمير_نورماليز": "datalib_ym.data_manipulation.DataTransformer.normalize",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_ترانسفورمير_هاندل_ميسينج_قيم": "datalib_ym.data_manipulation.DataTransformer.handle_missing_values",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_لودير": "datalib_ym.data_manipulation.DataLoader",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_لودير_حمّل_كسف": "datalib_ym.data_manipulation.DataLoader.load_csv",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_لودير_ساف_كسف": "datalib_ym.data_manipulation.DataLoader.save_csv",
    "داتاليب_يم_بيانات_مانيبولاتيون_بيانات_لودير_صفّي_بيانات": "datalib_ym.data_manipulation.DataLoader.filter_data",
    "داتاليب_يم_فيسواليزاتيون_بيانات_فيسواليزير": "datalib_ym.visualization.DataVisualizer",
    "داتاليب_يم_فيسواليزاتيون_بيانات_فيسواليزير_بلوت_بار": "datalib_ym.visualization.DataVisualizer.plot_bar",
    "داتاليب_يم_فيسواليزاتيون_بيانات_فيسواليزير_بلوت_سكاتير": "datalib_ym.visualization.DataVisualizer.plot_scatter",
    "داتاليب_يم_فيسواليزاتيون_بيانات_فيسواليزير_بلوت_كوريلاتيون_ماتريكس": "datalib_ym.visualization.DataVisualizer.plot_correlation_matrix",
    "داتاليب_يم_فيسواليزاتيون_بيانات_فيسواليزير_بلوت_هيستوجرام": "datalib_ym.visualization.DataVisualizer.plot_histogram",
}

DATALIB_YM_CONSTS = {
}

IMPORT_MODULES = ['datalib_ym', 'datalib_ym.advanced_analysis', 'datalib_ym.data_manipulation', 'datalib_ym.statistics', 'datalib_ym.visualization']
IMPORT_CHECK = r"(?<![\w.])(?:datalib_ym)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATALIB_YM_HELP = [
    "# datalib_ym - مكتبة datalib_ym للغة APL",
]

_DATALIB_YM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datalib_ym_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATALIB_YM_CONSTS:
        return DATALIB_YM_CONSTS[word]
    if word in DATALIB_YM_FUNCS:
        return DATALIB_YM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATALIB_YM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATALIB_YM_TOKEN.sub(_datalib_ym_replace, text)
