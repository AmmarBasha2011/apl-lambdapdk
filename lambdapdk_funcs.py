"""مولّد تلقائياً — مكتبة lambdapdk لـ APL.

مكتبة lambdapdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lambdapdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAMBDAPDK_FUNCS = {
    "لامبدابدك_اساب_7_اساب7بدك": "lambdapdk.asap7.ASAP7PDK",
    "لامبدابدك_جت_2_ن_تارجيت_جت_2_ن_ديمو": "lambdapdk.gt2n.target.gt2n_demo",
    "لامبدابدك_جت_2_ن_جت2نبدك": "lambdapdk.gt2n.GT2NPDK",
    "لامبدابدك_جف_180_GF180_3LM_1TM_11K_7_ت": "lambdapdk.gf180.GF180_3LM_1TM_11K_7t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_11K_9_ت": "lambdapdk.gf180.GF180_3LM_1TM_11K_9t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_30K_7_ت": "lambdapdk.gf180.GF180_3LM_1TM_30K_7t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_30K_9_ت": "lambdapdk.gf180.GF180_3LM_1TM_30K_9t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_6K_7_ت": "lambdapdk.gf180.GF180_3LM_1TM_6K_7t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_6K_9_ت": "lambdapdk.gf180.GF180_3LM_1TM_6K_9t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_9K_7_ت": "lambdapdk.gf180.GF180_3LM_1TM_9K_7t",
    "لامبدابدك_جف_180_GF180_3LM_1TM_9K_9_ت": "lambdapdk.gf180.GF180_3LM_1TM_9K_9t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_11K_7_ت": "lambdapdk.gf180.GF180_4LM_1TM_11K_7t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_11K_9_ت": "lambdapdk.gf180.GF180_4LM_1TM_11K_9t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_30K_7_ت": "lambdapdk.gf180.GF180_4LM_1TM_30K_7t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_30K_9_ت": "lambdapdk.gf180.GF180_4LM_1TM_30K_9t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_6K_7_ت": "lambdapdk.gf180.GF180_4LM_1TM_6K_7t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_6K_9_ت": "lambdapdk.gf180.GF180_4LM_1TM_6K_9t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_9K_7_ت": "lambdapdk.gf180.GF180_4LM_1TM_9K_7t",
    "لامبدابدك_جف_180_GF180_4LM_1TM_9K_9_ت": "lambdapdk.gf180.GF180_4LM_1TM_9K_9t",
    "لامبدابدك_جف_180_GF180_5LM_1TM_11K_7_ت": "lambdapdk.gf180.GF180_5LM_1TM_11K_7t",
    "لامبدابدك_جف_180_GF180_5LM_1TM_11K_9_ت": "lambdapdk.gf180.GF180_5LM_1TM_11K_9t",
    "لامبدابدك_جف_180_GF180_5LM_1TM_9K_7_ت": "lambdapdk.gf180.GF180_5LM_1TM_9K_7t",
    "لامبدابدك_جف_180_GF180_5LM_1TM_9K_9_ت": "lambdapdk.gf180.GF180_5LM_1TM_9K_9t",
    "لامبدابدك_جف_180_GF180_6LM_1TM_9K_7_ت": "lambdapdk.gf180.GF180_6LM_1TM_9K_7t",
    "لامبدابدك_جف_180_GF180_6LM_1TM_9K_9_ت": "lambdapdk.gf180.GF180_6LM_1TM_9K_9t",
    "لامبدابدك_جلب_بدك_ناميس": "lambdapdk.get_pdk_names",
    "لامبدابدك_جلب_بدكس": "lambdapdk.get_pdks",
    "لامبدابدك_جلب_دوكس_كوديورل": "lambdapdk.get_docs_codeurl",
    "لامبدابدك_جلب_ليب_ناميس": "lambdapdk.get_lib_names",
    "لامبدابدك_جلب_ليبس": "lambdapdk.get_libs",
    "لامبدابدك_سكي_130_سكي_130_PDK": "lambdapdk.sky130.Sky130PDK",
    "لامبدابدك_فريبدك_45_فري_PDK_45_PDK": "lambdapdk.freepdk45.FreePDK45PDK",
    "لامبدابدك_لامبدا_PDK": "lambdapdk.LambdaPDK",
    "لامبدابدك_لامبدا_ليبراري": "lambdapdk.LambdaLibrary",
    "لامبدابدك_وتيلس_فورمات_فيريلوج": "lambdapdk.utils.format_verilog",
    "لامبدابدك_يكسبراوت_55_تارجيت_يكس_55_ديمو": "lambdapdk.icsprout55.target.ics55_demo",
    "لامبدابدك_يكسبراوت_55_يكس5بدك": "lambdapdk.icsprout55.ICS55PDK",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_3ML_0400": "lambdapdk.interposer.Interposer_3ML_0400",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_3ML_0400_2000": "lambdapdk.interposer.Interposer_3ML_0400_2000",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_3ML_0800": "lambdapdk.interposer.Interposer_3ML_0800",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_3ML_2000": "lambdapdk.interposer.Interposer_3ML_2000",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_4ML_0400": "lambdapdk.interposer.Interposer_4ML_0400",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_4ML_0400_2000": "lambdapdk.interposer.Interposer_4ML_0400_2000",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_4ML_0800": "lambdapdk.interposer.Interposer_4ML_0800",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_4ML_2000": "lambdapdk.interposer.Interposer_4ML_2000",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_5ML_0400": "lambdapdk.interposer.Interposer_5ML_0400",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_5ML_0400_2000": "lambdapdk.interposer.Interposer_5ML_0400_2000",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_5ML_0800": "lambdapdk.interposer.Interposer_5ML_0800",
    "لامبدابدك_ينتيربوسير_ينتيربوسير_5ML_2000": "lambdapdk.interposer.Interposer_5ML_2000",
    "لامبدابدك_يهب_130_يهب130بدك": "lambdapdk.ihp130.IHP130PDK",
}

LAMBDAPDK_CONSTS = {
}

IMPORT_MODULES = ['lambdapdk', 'lambdapdk.asap7', 'lambdapdk.freepdk45', 'lambdapdk.gf180', 'lambdapdk.gt2n', 'lambdapdk.gt2n.target', 'lambdapdk.icsprout55', 'lambdapdk.icsprout55.target', 'lambdapdk.ihp130', 'lambdapdk.interposer', 'lambdapdk.sky130', 'lambdapdk.utils']
IMPORT_CHECK = r"(?<![\w.])(?:lambdapdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAMBDAPDK_HELP = [
    "# lambdapdk - مكتبة lambdapdk للغة APL",
]

_LAMBDAPDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lambdapdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAMBDAPDK_CONSTS:
        return LAMBDAPDK_CONSTS[word]
    if word in LAMBDAPDK_FUNCS:
        return LAMBDAPDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAMBDAPDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAMBDAPDK_TOKEN.sub(_lambdapdk_replace, text)
