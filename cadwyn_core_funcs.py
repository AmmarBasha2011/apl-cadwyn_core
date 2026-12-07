"""مولّد تلقائياً — مكتبة cadwyn_core لـ APL.

مكتبة cadwyn_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cadwyn_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CADWYN_CORE_FUNCS = {
    "كادوين_كور_ستروكتور_بيانات_ريسبونس_معلومات": "cadwyn_core.structure.data.ResponseInfo",
    "كادوين_كور_ستروكتور_بيانات_ريسبونس_معلومات_احذف_كوكي": "cadwyn_core.structure.data.ResponseInfo.delete_cookie",
    "كادوين_كور_ستروكتور_بيانات_ريسبونس_معلومات_ضبط_كوكي": "cadwyn_core.structure.data.ResponseInfo.set_cookie",
    "كادوين_كور_ستروكتور_بيانات_ريكويست_معلومات": "cadwyn_core.structure.data.RequestInfo",
    "كادوين_كور_ستروكتور_بيانات_كونفيرت_ريسبونس_إلى_بريفياوس_فيرسيون_فور": "cadwyn_core.structure.data.convert_response_to_previous_version_for",
    "كادوين_كور_ستروكتور_بيانات_كونفيرت_ريكويست_إلى_التالي_فيرسيون_فور": "cadwyn_core.structure.data.convert_request_to_next_version_for",
    "كادوين_كور_ستروكتور_بيانات_ميجراتيد_ريسبونس": "cadwyn_core.structure.data.MigratedResponse",
    "كادوين_كور_ستروكتور_بيانات_ميجراتيد_ريكويست": "cadwyn_core.structure.data.MigratedRequest",
    "كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري": "cadwyn_core.structure.schemas.AlterSchemaInstructionFactory",
    "كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري_فاليداتور": "cadwyn_core.structure.schemas.AlterSchemaInstructionFactory.validator",
    "كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري_فيلد": "cadwyn_core.structure.schemas.AlterSchemaInstructionFactory.field",
    "كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري_هاد": "cadwyn_core.structure.schemas.AlterSchemaInstructionFactory.had",
    "كادوين_كور_ستروكتور_ستشيماس_التير_فاليداتور_ينستروكتيون_فاكتوري": "cadwyn_core.structure.schemas.AlterValidatorInstructionFactory",
    "كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري": "cadwyn_core.structure.schemas.AlterFieldInstructionFactory",
    "كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري_ديدنت_هاف": "cadwyn_core.structure.schemas.AlterFieldInstructionFactory.didnt_have",
    "كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري_هاد": "cadwyn_core.structure.schemas.AlterFieldInstructionFactory.had",
    "كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري_يكسيستيد_اس": "cadwyn_core.structure.schemas.AlterFieldInstructionFactory.existed_as",
    "كادوين_كور_ستروكتور_ستشيماس_ستشيما": "cadwyn_core.structure.schemas.schema",
    "كادوين_كور_ستروكتور_ستشيماس_ستشيما_هاد_ينستروكتيون": "cadwyn_core.structure.schemas.SchemaHadInstruction",
    "كادوين_كور_ستروكتور_ستشيماس_فاليداتور_ديدنت_يكسيست_ينستروكتيون": "cadwyn_core.structure.schemas.ValidatorDidntExistInstruction",
    "كادوين_كور_ستروكتور_ستشيماس_فاليداتور_يكسيستيد_ينستروكتيون": "cadwyn_core.structure.schemas.ValidatorExistedInstruction",
    "كادوين_كور_ستروكتور_ستشيماس_فيلد_تشانجيس": "cadwyn_core.structure.schemas.FieldChanges",
    "كادوين_كور_ستروكتور_ستشيماس_فيلد_ديدنت_هاف_ينستروكتيون": "cadwyn_core.structure.schemas.FieldDidntHaveInstruction",
    "كادوين_كور_ستروكتور_ستشيماس_فيلد_ديدنت_يكسيست_ينستروكتيون": "cadwyn_core.structure.schemas.FieldDidntExistInstruction",
    "كادوين_كور_ستروكتور_ستشيماس_فيلد_هاد_ينستروكتيون": "cadwyn_core.structure.schemas.FieldHadInstruction",
    "كادوين_كور_ستروكتور_ستشيماس_فيلد_يكسيستيد_اس_ينستروكتيون": "cadwyn_core.structure.schemas.FieldExistedAsInstruction",
    "كادوين_كور_ستروكتور_فيرسيونس_جلب_كلس_بيثونباث": "cadwyn_core.structure.versions.get_cls_pythonpath",
    "كادوين_كور_ستروكتور_فيرسيونس_رأس_فيرسيون": "cadwyn_core.structure.versions.HeadVersion",
    "كادوين_كور_ستروكتور_فيرسيونس_فيرسيون": "cadwyn_core.structure.versions.Version",
    "كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_بوندل": "cadwyn_core.structure.versions.VersionBundle",
    "كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_بوندل_فيرسيونيد_ستشيماس": "cadwyn_core.structure.versions.VersionBundle.versioned_schemas",
    "كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_بوندل_فيرسيونيد_ينومس": "cadwyn_core.structure.versions.VersionBundle.versioned_enums",
    "كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_تشانج": "cadwyn_core.structure.versions.VersionChange",
    "كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_تشانج_ويث_سيد_يفيكتس": "cadwyn_core.structure.versions.VersionChangeWithSideEffects",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت": "cadwyn_core.structure.endpoints.endpoint",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_اتريبوتيس_بيلود": "cadwyn_core.structure.endpoints.EndpointAttributesPayload",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_ديدنت_يكسيست_ينستروكتيون": "cadwyn_core.structure.endpoints.EndpointDidntExistInstruction",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_هاد_ينستروكتيون": "cadwyn_core.structure.endpoints.EndpointHadInstruction",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_يكسيستيد_ينستروكتيون": "cadwyn_core.structure.endpoints.EndpointExistedInstruction",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_ينستروكتيون_فاكتوري": "cadwyn_core.structure.endpoints.EndpointInstructionFactory",
    "كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_ينستروكتيون_فاكتوري_هاد": "cadwyn_core.structure.endpoints.EndpointInstructionFactory.had",
    "كادوين_كور_ستروكتور_ينومس_ينوم": "cadwyn_core.structure.enums.enum",
    "كادوين_كور_ستروكتور_ينومس_ينوم_ديدنت_هاف_ميمبيرس_ينستروكتيون": "cadwyn_core.structure.enums.EnumDidntHaveMembersInstruction",
    "كادوين_كور_ستروكتور_ينومس_ينوم_هاد_ميمبيرس_ينستروكتيون": "cadwyn_core.structure.enums.EnumHadMembersInstruction",
    "كادوين_كور_ستروكتور_ينومس_ينوم_ينستروكتيون_فاكتوري": "cadwyn_core.structure.enums.EnumInstructionFactory",
    "كادوين_كور_ستروكتور_ينومس_ينوم_ينستروكتيون_فاكتوري_ديدنت_هاف": "cadwyn_core.structure.enums.EnumInstructionFactory.didnt_have",
    "كادوين_كور_ستروكتور_ينومس_ينوم_ينستروكتيون_فاكتوري_هاد": "cadwyn_core.structure.enums.EnumInstructionFactory.had",
    "كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف": "cadwyn_core.schema_generation.PydanticFieldWrapper",
    "كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_احذف_اتريبوت": "cadwyn_core.schema_generation.PydanticFieldWrapper.delete_attribute",
    "كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_انسخ_فور_موديل": "cadwyn_core.schema_generation.PydanticFieldWrapper.copy_for_model",
    "كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_جلب_تشانجيد_فيلد_اتريبوتيس": "cadwyn_core.schema_generation.PydanticFieldWrapper.get_changed_field_attributes",
    "كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_جلب_فيلد_اتريبوتيس": "cadwyn_core.schema_generation.PydanticFieldWrapper.get_field_attributes",
    "كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_حدّث_اتريبوت": "cadwyn_core.schema_generation.PydanticFieldWrapper.update_attribute",
    "كادوين_كور_ستشيما_جينيراتيون_جلب_موديلس_ثات_راوتيس_ريكويست": "cadwyn_core.schema_generation.get_models_that_routes_request",
    "كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور": "cadwyn_core.schema_generation.SchemaGenerator",
    "كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_تشانج_فيرسيون_من_أساس": "cadwyn_core.schema_generation.SchemaGenerator.change_version_of_base",
    "كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_تشانج_فيرسيون_من_جينيريك_ميتاداتا": "cadwyn_core.schema_generation.SchemaGenerator.change_version_of_generic_metadata",
    "كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_ديبيندينسي_ديفيرس_فروم_رأس": "cadwyn_core.schema_generation.SchemaGenerator.dependency_differs_from_head",
    "كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_فاليداتيس_موديلس_ثات_ديفير_فروم_رأس": "cadwyn_core.schema_generation.SchemaGenerator.validates_models_that_differ_from_head",
    "كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_فيرسيونينج_راوتيس": "cadwyn_core.schema_generation.SchemaGenerator.versioning_routes",
    "كادوين_كور_ستشيما_جينيراتيون_ميجرات_ريسبونس": "cadwyn_core.schema_generation.migrate_response",
    "كادوين_كور_ستشيما_جينيراتيون_ميجرات_ريسبونس_بودي": "cadwyn_core.schema_generation.migrate_response_body",
    "كادوين_كور_ستشيما_جينيراتيون_ميجرات_ريكويست": "cadwyn_core.schema_generation.migrate_request",
    "كادوين_كور_ستشيما_جينيراتيون_هل_اسينك_جين_كالابل": "cadwyn_core.schema_generation.is_async_gen_callable",
    "كادوين_كور_ستشيما_جينيراتيون_هل_جين_كالابل": "cadwyn_core.schema_generation.is_gen_callable",
    "كادوين_كور_ستشيما_جينيراتيون_هل_ريجولار_فونكتيون": "cadwyn_core.schema_generation.is_regular_function",
    "كادوين_كور_ستشيما_جينيراتيون_هل_كوراوتين_كالابل": "cadwyn_core.schema_generation.is_coroutine_callable",
    "كادوين_كور_يكسيبتيونس_ستشيما_جينيراتيون_خطأ": "cadwyn_core.exceptions.SchemaGenerationError",
    "كادوين_كور_يكسيبتيونس_كادوين_خطأ": "cadwyn_core.exceptions.CadwynError",
    "كادوين_كور_يكسيبتيونس_كادوين_رأس_ريكويست_فاليداتيون_خطأ": "cadwyn_core.exceptions.CadwynHeadRequestValidationError",
    "كادوين_كور_يكسيبتيونس_كادوين_ريندير_خطأ": "cadwyn_core.exceptions.CadwynRenderError",
    "كادوين_كور_يكسيبتيونس_كادوين_ستروكتور_خطأ": "cadwyn_core.exceptions.CadwynStructureError",
    "كادوين_كور_يكسيبتيونس_لينتينج_خطأ": "cadwyn_core.exceptions.LintingError",
    "كادوين_كور_يكسيبتيونس_ينفاليد_جينيراتيون_ينستروكتيون_خطأ": "cadwyn_core.exceptions.InvalidGenerationInstructionError",
}

CADWYN_CORE_CONSTS = {
    "كادوين_كور_ستروكتور_بيانات_TYPE_تشيكينج": "cadwyn_core.structure.data.TYPE_CHECKING",
    "كادوين_كور_ستروكتور_ستشيماس_TYPE_تشيكينج": "cadwyn_core.structure.schemas.TYPE_CHECKING",
    "كادوين_كور_ستروكتور_فيرسيونس_TYPE_تشيكينج": "cadwyn_core.structure.versions.TYPE_CHECKING",
    "كادوين_كور_ستروكتور_يندبوينتس_TYPE_تشيكينج": "cadwyn_core.structure.endpoints.TYPE_CHECKING",
    "كادوين_كور_ستشيما_جينيراتيون_EXTRA_FIELD_NAME": "cadwyn_core.schema_generation.EXTRA_FIELD_NAME",
    "كادوين_كور_ستشيما_جينيراتيون_TYPE_تشيكينج": "cadwyn_core.schema_generation.TYPE_CHECKING",
    "كادوين_كور_ستشيما_جينيراتيون_فاليداتور_إعداد_KEY": "cadwyn_core.schema_generation.VALIDATOR_CONFIG_KEY",
}

IMPORT_MODULES = ['cadwyn_core', 'cadwyn_core.exceptions', 'cadwyn_core.schema_generation', 'cadwyn_core.structure.data', 'cadwyn_core.structure.endpoints', 'cadwyn_core.structure.enums', 'cadwyn_core.structure.schemas', 'cadwyn_core.structure.versions']
IMPORT_CHECK = r"(?<![\w.])(?:cadwyn_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CADWYN_CORE_HELP = [
    "# cadwyn_core - مكتبة cadwyn_core للغة APL",
]

_CADWYN_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cadwyn_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CADWYN_CORE_CONSTS:
        return CADWYN_CORE_CONSTS[word]
    if word in CADWYN_CORE_FUNCS:
        return CADWYN_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CADWYN_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CADWYN_CORE_TOKEN.sub(_cadwyn_core_replace, text)
