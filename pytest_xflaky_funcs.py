"""مولّد تلقائياً — مكتبة pytest_xflaky لـ APL.

مكتبة pytest_xflaky للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_xflaky، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_XFLAKY_FUNCS = {
    "بايتست_إكس_فليكي_أضف_مزخرف_أضف_ديكوراتورس": "pytest_xflaky.add_decorator.add_decorators",
    "بايتست_إكس_فليكي_أضف_مزخرف_أضف_مزخرف_إلى_فونكتيون": "pytest_xflaky.add_decorator.add_decorator_to_function",
    "بايتست_إكس_فليكي_أضف_مزخرف_بارس_ريبورت_ملف": "pytest_xflaky.add_decorator.parse_report_file",
    "بايتست_إكس_فليكي_بلوجين_بلوجين": "pytest_xflaky.plugin.Plugin",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_اكتيون_ريبورت": "pytest_xflaky.plugin.Plugin.action_report",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_اكتيون_فيكس": "pytest_xflaky.plugin.Plugin.action_fix",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_اكتيون_كوليكت": "pytest_xflaky.plugin.Plugin.action_collect",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_xflaky.plugin.Plugin.pytest_terminal_summary",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_بيتيست_سيسيونفينيش": "pytest_xflaky.plugin.Plugin.pytest_sessionfinish",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_تشيك_جسونريبورت": "pytest_xflaky.plugin.Plugin.check_jsonreport",
    "بايتست_إكس_فليكي_بلوجين_بلوجين_ماك_ريبورتس_دير": "pytest_xflaky.plugin.Plugin.make_reports_dir",
    "بايتست_إكس_فليكي_بلوجين_بيتيست_ادوبتيون": "pytest_xflaky.plugin.pytest_addoption",
    "بايتست_إكس_فليكي_بلوجين_بيتيست_كونفيجور": "pytest_xflaky.plugin.pytest_configure",
    "بايتست_إكس_فليكي_بلوجين_تيست": "pytest_xflaky.plugin.Test",
    "بايتست_إكس_فليكي_بلوجين_تيست_جلب_فيلينام": "pytest_xflaky.plugin.Test.get_filename",
    "بايتست_إكس_فليكي_بلوجين_جيت_هوب_ريبورت_وريتير": "pytest_xflaky.plugin.GitHubReportWriter",
    "بايتست_إكس_فليكي_بلوجين_جيت_هوب_ريبورت_وريتير_أغلق": "pytest_xflaky.plugin.GitHubReportWriter.close",
    "بايتست_إكس_فليكي_بلوجين_جيت_هوب_ريبورت_وريتير_اكتب": "pytest_xflaky.plugin.GitHubReportWriter.write",
    "بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير": "pytest_xflaky.plugin.FlakyTestFinder",
    "بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير_تكرار_بارس_ملف": "pytest_xflaky.plugin.FlakyTestFinder.iter_parse_file",
    "بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير_شغّل": "pytest_xflaky.plugin.FlakyTestFinder.run",
    "بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير_كوليكت_تيستس": "pytest_xflaky.plugin.FlakyTestFinder.collect_tests",
    "بايتست_إكس_فليكي_بلوجين_كسفلاكي_اكتيون": "pytest_xflaky.plugin.XflakyAction",
    "بايتست_إكس_فليكي_بلوجين_كسفلاكي_اكتيون_فروم_إعداد": "pytest_xflaky.plugin.xflaky_action_from_config",
    "بايتست_إكس_فليكي_بلوجين_ميب_فلاكي_تيست": "pytest_xflaky.plugin.MaybeFlakyTest",
    "بايتست_إكس_فليكي_بلوجين_ميب_فلاكي_تيست_هل_فلاكي": "pytest_xflaky.plugin.MaybeFlakyTest.is_flaky",
    "بايتست_إكس_فليكي_بلوجين_نص_ملف_ريبورت_وريتير": "pytest_xflaky.plugin.TextFileReportWriter",
    "بايتست_إكس_فليكي_بلوجين_نص_ملف_ريبورت_وريتير_أغلق": "pytest_xflaky.plugin.TextFileReportWriter.close",
    "بايتست_إكس_فليكي_بلوجين_نص_ملف_ريبورت_وريتير_اكتب": "pytest_xflaky.plugin.TextFileReportWriter.write",
    "بايتست_إكس_فليكي_جيثوب_بلام_جلب_بلام_اوتبوت": "pytest_xflaky.github_blame.get_blame_output",
    "بايتست_إكس_فليكي_جيثوب_بلام_جيثوب_بلام": "pytest_xflaky.github_blame.GithubBlame",
    "بايتست_إكس_فليكي_جيثوب_بلام_جيثوب_بلام_بلام": "pytest_xflaky.github_blame.GithubBlame.blame",
    "بايتست_إكس_فليكي_جيثوب_بلام_جيثوب_بلام_جلب_جيثوب_وسير": "pytest_xflaky.github_blame.GithubBlame.get_github_user",
}

PYTEST_XFLAKY_CONSTS = {
}

IMPORT_MODULES = ['pytest_xflaky', 'pytest_xflaky.add_decorator', 'pytest_xflaky.github_blame', 'pytest_xflaky.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_xflaky)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_XFLAKY_HELP = [
    "# pytest_xflaky - مكتبة pytest_xflaky للغة APL",
]

_PYTEST_XFLAKY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_xflaky_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_XFLAKY_CONSTS:
        return PYTEST_XFLAKY_CONSTS[word]
    if word in PYTEST_XFLAKY_FUNCS:
        return PYTEST_XFLAKY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_XFLAKY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_XFLAKY_TOKEN.sub(_pytest_xflaky_replace, text)
