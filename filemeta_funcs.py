"""مولّد تلقائياً — مكتبة filemeta لـ APL.

مكتبة filemeta للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية filemeta، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILEMETA_FUNCS = {
    "مكتبة_داتاباس_أغلق_دب_ينجين": "filemeta.database.close_db_engine",
    "مكتبة_داتاباس_جلب_دب": "filemeta.database.get_db",
    "مكتبة_داتاباس_جلب_ينجين": "filemeta.database.get_engine",
    "مكتبة_داتاباس_ينيت_دب": "filemeta.database.init_db",
    "مكتبة_موديلس_تاج": "filemeta.models.Tag",
    "مكتبة_موديلس_تاج_جلب_تيبيد_قيمة": "filemeta.models.Tag.get_typed_value",
    "مكتبة_موديلس_ملف": "filemeta.models.File",
    "مكتبة_موديلس_ملف_إلى_قاموس": "filemeta.models.File.to_dict",
    "مكتبة_موديلس_وسير": "filemeta.models.User",
    "مكتبة_موديلس_وسير_إلى_قاموس": "filemeta.models.User.to_dict",
    "مكتبة_ميتاداتا_ماناجير_أضف_ملف_ميتاداتا": "filemeta.metadata_manager.add_file_metadata",
    "مكتبة_ميتاداتا_ماناجير_احذف_ملف_ميتاداتا": "filemeta.metadata_manager.delete_file_metadata",
    "مكتبة_ميتاداتا_ماناجير_جلب_ملف_ميتاداتا": "filemeta.metadata_manager.get_file_metadata",
    "مكتبة_ميتاداتا_ماناجير_حدّث_ملف_تاجس": "filemeta.metadata_manager.update_file_tags",
    "مكتبة_ميتاداتا_ماناجير_رينام_ملف_ينتري": "filemeta.metadata_manager.rename_file_entry",
    "مكتبة_ميتاداتا_ماناجير_سيرتش_فيليس": "filemeta.metadata_manager.search_files",
    "مكتبة_ميتاداتا_ماناجير_سيرتش_فيليس_حسب_كريتيريا": "filemeta.metadata_manager.search_files_by_criteria",
    "مكتبة_ميتاداتا_ماناجير_فاليدات_ملف_ميتاداتا": "filemeta.metadata_manager.validate_file_metadata",
    "مكتبة_ميتاداتا_ماناجير_قائمة_اند_سيرتش_تاجس": "filemeta.metadata_manager.list_and_search_tags",
    "مكتبة_ميتاداتا_ماناجير_قائمة_فيليس": "filemeta.metadata_manager.list_files",
    "مكتبة_ميتاداتا_ماناجير_ينيت_دب": "filemeta.metadata_manager.init_db",
    "مكتبة_وتيلس_بارس_تاج_قيمة": "filemeta.utils.parse_tag_value",
    "مكتبة_وتيلس_بارس_تاريخ_نص": "filemeta.utils.parse_date_string",
    "مكتبة_وتيلس_كونفيرت_هومان_ريدابل_إلى_بايتات": "filemeta.utils.convert_human_readable_to_bytes",
    "مكتبة_وتيلس_ينفير_ميتاداتا": "filemeta.utils.infer_metadata",
}

FILEMETA_CONSTS = {
}

IMPORT_MODULES = ['filemeta', 'filemeta.database', 'filemeta.metadata_manager', 'filemeta.models', 'filemeta.utils']
IMPORT_CHECK = r"(?<![\w.])(?:filemeta)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILEMETA_HELP = [
    "# filemeta - مكتبة filemeta للغة APL",
]

_FILEMETA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _filemeta_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILEMETA_CONSTS:
        return FILEMETA_CONSTS[word]
    if word in FILEMETA_FUNCS:
        return FILEMETA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILEMETA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILEMETA_TOKEN.sub(_filemeta_replace, text)
