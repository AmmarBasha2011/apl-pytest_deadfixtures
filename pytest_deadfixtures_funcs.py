"""مولّد تلقائياً — مكتبة pytest_deadfixtures لـ APL.

مكتبة pytest_deadfixtures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_deadfixtures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DEADFIXTURES_FUNCS = {
    "بيتيست_ديدفيكستوريس_بلوجين_افيلابل_فيكستور": "pytest_deadfixtures.plugin.AvailableFixture",
    "بيتيست_ديدفيكستوريس_بلوجين_اكتب_دوكسترينج": "pytest_deadfixtures.plugin.write_docstring",
    "بيتيست_ديدفيكستوريس_بلوجين_اكتب_فيكستوريس": "pytest_deadfixtures.plugin.write_fixtures",
    "بيتيست_ديدفيكستوريس_بلوجين_بيتيست_ادوبتيون": "pytest_deadfixtures.plugin.pytest_addoption",
    "بيتيست_ديدفيكستوريس_بلوجين_بيتيست_سيسيونستارت": "pytest_deadfixtures.plugin.pytest_sessionstart",
    "بيتيست_ديدفيكستوريس_بلوجين_بيتيست_سيسيونفينيش": "pytest_deadfixtures.plugin.pytest_sessionfinish",
    "بيتيست_ديدفيكستوريس_بلوجين_بيتيست_فيكستور_بوست_فيناليزير": "pytest_deadfixtures.plugin.pytest_fixture_post_finalizer",
    "بيتيست_ديدفيكستوريس_بلوجين_بيتيست_كمدلين_مين": "pytest_deadfixtures.plugin.pytest_cmdline_main",
    "بيتيست_ديدفيكستوريس_بلوجين_بيستريلباث": "pytest_deadfixtures.plugin.bestrelpath",
    "بيتيست_ديدفيكستوريس_بلوجين_جلب_باراميتريزيد_فيكستوريس": "pytest_deadfixtures.plugin.get_parametrized_fixtures",
    "بيتيست_ديدفيكستوريس_بلوجين_جلب_بيست_ريلباث": "pytest_deadfixtures.plugin.get_best_relpath",
    "بيتيست_ديدفيكستوريس_بلوجين_جلب_فيكستوريس": "pytest_deadfixtures.plugin.get_fixtures",
    "بيتيست_ديدفيكستوريس_بلوجين_جلب_كل_فيكستور_ديفس": "pytest_deadfixtures.plugin.get_all_fixture_defs",
    "بيتيست_ديدفيكستوريس_بلوجين_جلب_وسيد_فيكستوريسديفس": "pytest_deadfixtures.plugin.get_used_fixturesdefs",
    "بيتيست_ديدفيكستوريس_بلوجين_ديدفيكستوريس_يجنور": "pytest_deadfixtures.plugin.deadfixtures_ignore",
    "بيتيست_ديدفيكستوريس_بلوجين_سام_فيكستور": "pytest_deadfixtures.plugin.same_fixture",
    "بيتيست_ديدفيكستوريس_بلوجين_شو_ديد_فيكستوريس": "pytest_deadfixtures.plugin.show_dead_fixtures",
    "بيتيست_ديدفيكستوريس_بلوجين_كومونباث": "pytest_deadfixtures.plugin.commonpath",
    "بيتيست_ديدفيكستوريس_بلوجين_مخزّن_فيكستور": "pytest_deadfixtures.plugin.CachedFixture",
    "بيتيست_ديدفيكستوريس_بلوجين_هل_يجنوريد_فيكستور": "pytest_deadfixtures.plugin.is_ignored_fixture",
}

PYTEST_DEADFIXTURES_CONSTS = {
    "بيتيست_ديدفيكستوريس_بلوجين_EXIT_CODE_ERROR": "pytest_deadfixtures.plugin.EXIT_CODE_ERROR",
    "بيتيست_ديدفيكستوريس_بلوجين_EXIT_CODE_سوكسيس": "pytest_deadfixtures.plugin.EXIT_CODE_SUCCESS",
    "بيتيست_ديدفيكستوريس_بلوجين_دوبليكات_فيكستوريس_هيدلين": "pytest_deadfixtures.plugin.DUPLICATE_FIXTURES_HEADLINE",
    "بيتيست_ديدفيكستوريس_بلوجين_ونوسيد_فيكستوريس_FOUND_هيدلين": "pytest_deadfixtures.plugin.UNUSED_FIXTURES_FOUND_HEADLINE",
    "بيتيست_ديدفيكستوريس_بلوجين_ونوسيد_فيكستوريس_NOT_FOUND_هيدلين": "pytest_deadfixtures.plugin.UNUSED_FIXTURES_NOT_FOUND_HEADLINE",
    "بيتيست_ديدفيكستوريس_بلوجين_يجنوريد_فيكستوريس_ATTR": "pytest_deadfixtures.plugin.IGNORED_FIXTURES_ATTR",
    "بيتيست_ديدفيكستوريس_بلوجين_يجنوريد_فيكستوريس_هيدلين": "pytest_deadfixtures.plugin.IGNORED_FIXTURES_HEADLINE",
}

IMPORT_MODULES = ['pytest_deadfixtures', 'pytest_deadfixtures.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_deadfixtures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DEADFIXTURES_HELP = [
    "# pytest_deadfixtures - مكتبة pytest_deadfixtures للغة APL",
]

_PYTEST_DEADFIXTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_deadfixtures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DEADFIXTURES_CONSTS:
        return PYTEST_DEADFIXTURES_CONSTS[word]
    if word in PYTEST_DEADFIXTURES_FUNCS:
        return PYTEST_DEADFIXTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DEADFIXTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DEADFIXTURES_TOKEN.sub(_pytest_deadfixtures_replace, text)
