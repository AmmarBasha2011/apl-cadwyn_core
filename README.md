Last updated: 2026-12-07

# مكتبة cadwyn_core للغة APL

مكتبة cadwyn_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cadwyn_core`.

## التثبيت

```
عمار مكتبة تحميل cadwyn_core
```

أو من داخل مشروعك:

```apl
استورد cadwyn_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cadwyn_core`، فلازم تكون متسطبة:

```
pip install cadwyn-core
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 74، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كادوين_كور_ستروكتور_بيانات_ريسبونس_معلومات` | `cadwyn_core.structure.data.ResponseInfo` | دالة |
| `كادوين_كور_ستروكتور_بيانات_ريسبونس_معلومات_احذف_كوكي` | `cadwyn_core.structure.data.ResponseInfo.delete_cookie` | دالة |
| `كادوين_كور_ستروكتور_بيانات_ريسبونس_معلومات_ضبط_كوكي` | `cadwyn_core.structure.data.ResponseInfo.set_cookie` | دالة |
| `كادوين_كور_ستروكتور_بيانات_ريكويست_معلومات` | `cadwyn_core.structure.data.RequestInfo` | دالة |
| `كادوين_كور_ستروكتور_بيانات_كونفيرت_ريسبونس_إلى_بريفياوس_فيرسيون_فور` | `cadwyn_core.structure.data.convert_response_to_previous_version_for` | دالة |
| `كادوين_كور_ستروكتور_بيانات_كونفيرت_ريكويست_إلى_التالي_فيرسيون_فور` | `cadwyn_core.structure.data.convert_request_to_next_version_for` | دالة |
| `كادوين_كور_ستروكتور_بيانات_ميجراتيد_ريسبونس` | `cadwyn_core.structure.data.MigratedResponse` | دالة |
| `كادوين_كور_ستروكتور_بيانات_ميجراتيد_ريكويست` | `cadwyn_core.structure.data.MigratedRequest` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري` | `cadwyn_core.structure.schemas.AlterSchemaInstructionFactory` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري_فاليداتور` | `cadwyn_core.structure.schemas.AlterSchemaInstructionFactory.validator` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري_فيلد` | `cadwyn_core.structure.schemas.AlterSchemaInstructionFactory.field` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_ستشيما_ينستروكتيون_فاكتوري_هاد` | `cadwyn_core.structure.schemas.AlterSchemaInstructionFactory.had` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_فاليداتور_ينستروكتيون_فاكتوري` | `cadwyn_core.structure.schemas.AlterValidatorInstructionFactory` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري` | `cadwyn_core.structure.schemas.AlterFieldInstructionFactory` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري_ديدنت_هاف` | `cadwyn_core.structure.schemas.AlterFieldInstructionFactory.didnt_have` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري_هاد` | `cadwyn_core.structure.schemas.AlterFieldInstructionFactory.had` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_التير_فيلد_ينستروكتيون_فاكتوري_يكسيستيد_اس` | `cadwyn_core.structure.schemas.AlterFieldInstructionFactory.existed_as` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_ستشيما` | `cadwyn_core.structure.schemas.schema` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_ستشيما_هاد_ينستروكتيون` | `cadwyn_core.structure.schemas.SchemaHadInstruction` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فاليداتور_ديدنت_يكسيست_ينستروكتيون` | `cadwyn_core.structure.schemas.ValidatorDidntExistInstruction` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فاليداتور_يكسيستيد_ينستروكتيون` | `cadwyn_core.structure.schemas.ValidatorExistedInstruction` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فيلد_تشانجيس` | `cadwyn_core.structure.schemas.FieldChanges` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فيلد_ديدنت_هاف_ينستروكتيون` | `cadwyn_core.structure.schemas.FieldDidntHaveInstruction` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فيلد_ديدنت_يكسيست_ينستروكتيون` | `cadwyn_core.structure.schemas.FieldDidntExistInstruction` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فيلد_هاد_ينستروكتيون` | `cadwyn_core.structure.schemas.FieldHadInstruction` | دالة |
| `كادوين_كور_ستروكتور_ستشيماس_فيلد_يكسيستيد_اس_ينستروكتيون` | `cadwyn_core.structure.schemas.FieldExistedAsInstruction` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_جلب_كلس_بيثونباث` | `cadwyn_core.structure.versions.get_cls_pythonpath` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_رأس_فيرسيون` | `cadwyn_core.structure.versions.HeadVersion` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_فيرسيون` | `cadwyn_core.structure.versions.Version` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_بوندل` | `cadwyn_core.structure.versions.VersionBundle` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_بوندل_فيرسيونيد_ستشيماس` | `cadwyn_core.structure.versions.VersionBundle.versioned_schemas` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_بوندل_فيرسيونيد_ينومس` | `cadwyn_core.structure.versions.VersionBundle.versioned_enums` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_تشانج` | `cadwyn_core.structure.versions.VersionChange` | دالة |
| `كادوين_كور_ستروكتور_فيرسيونس_فيرسيون_تشانج_ويث_سيد_يفيكتس` | `cadwyn_core.structure.versions.VersionChangeWithSideEffects` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت` | `cadwyn_core.structure.endpoints.endpoint` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_اتريبوتيس_بيلود` | `cadwyn_core.structure.endpoints.EndpointAttributesPayload` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_ديدنت_يكسيست_ينستروكتيون` | `cadwyn_core.structure.endpoints.EndpointDidntExistInstruction` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_هاد_ينستروكتيون` | `cadwyn_core.structure.endpoints.EndpointHadInstruction` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_يكسيستيد_ينستروكتيون` | `cadwyn_core.structure.endpoints.EndpointExistedInstruction` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_ينستروكتيون_فاكتوري` | `cadwyn_core.structure.endpoints.EndpointInstructionFactory` | دالة |
| `كادوين_كور_ستروكتور_يندبوينتس_يندبوينت_ينستروكتيون_فاكتوري_هاد` | `cadwyn_core.structure.endpoints.EndpointInstructionFactory.had` | دالة |
| `كادوين_كور_ستروكتور_ينومس_ينوم` | `cadwyn_core.structure.enums.enum` | دالة |
| `كادوين_كور_ستروكتور_ينومس_ينوم_ديدنت_هاف_ميمبيرس_ينستروكتيون` | `cadwyn_core.structure.enums.EnumDidntHaveMembersInstruction` | دالة |
| `كادوين_كور_ستروكتور_ينومس_ينوم_هاد_ميمبيرس_ينستروكتيون` | `cadwyn_core.structure.enums.EnumHadMembersInstruction` | دالة |
| `كادوين_كور_ستروكتور_ينومس_ينوم_ينستروكتيون_فاكتوري` | `cadwyn_core.structure.enums.EnumInstructionFactory` | دالة |
| `كادوين_كور_ستروكتور_ينومس_ينوم_ينستروكتيون_فاكتوري_ديدنت_هاف` | `cadwyn_core.structure.enums.EnumInstructionFactory.didnt_have` | دالة |
| `كادوين_كور_ستروكتور_ينومس_ينوم_ينستروكتيون_فاكتوري_هاد` | `cadwyn_core.structure.enums.EnumInstructionFactory.had` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف` | `cadwyn_core.schema_generation.PydanticFieldWrapper` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_احذف_اتريبوت` | `cadwyn_core.schema_generation.PydanticFieldWrapper.delete_attribute` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_انسخ_فور_موديل` | `cadwyn_core.schema_generation.PydanticFieldWrapper.copy_for_model` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_جلب_تشانجيد_فيلد_اتريبوتيس` | `cadwyn_core.schema_generation.PydanticFieldWrapper.get_changed_field_attributes` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_جلب_فيلد_اتريبوتيس` | `cadwyn_core.schema_generation.PydanticFieldWrapper.get_field_attributes` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_بيدانتيك_فيلد_غلاف_حدّث_اتريبوت` | `cadwyn_core.schema_generation.PydanticFieldWrapper.update_attribute` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_جلب_موديلس_ثات_راوتيس_ريكويست` | `cadwyn_core.schema_generation.get_models_that_routes_request` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور` | `cadwyn_core.schema_generation.SchemaGenerator` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_تشانج_فيرسيون_من_أساس` | `cadwyn_core.schema_generation.SchemaGenerator.change_version_of_base` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_تشانج_فيرسيون_من_جينيريك_ميتاداتا` | `cadwyn_core.schema_generation.SchemaGenerator.change_version_of_generic_metadata` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_ديبيندينسي_ديفيرس_فروم_رأس` | `cadwyn_core.schema_generation.SchemaGenerator.dependency_differs_from_head` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_فاليداتيس_موديلس_ثات_ديفير_فروم_رأس` | `cadwyn_core.schema_generation.SchemaGenerator.validates_models_that_differ_from_head` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ستشيما_جينيراتور_فيرسيونينج_راوتيس` | `cadwyn_core.schema_generation.SchemaGenerator.versioning_routes` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ميجرات_ريسبونس` | `cadwyn_core.schema_generation.migrate_response` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ميجرات_ريسبونس_بودي` | `cadwyn_core.schema_generation.migrate_response_body` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_ميجرات_ريكويست` | `cadwyn_core.schema_generation.migrate_request` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_هل_اسينك_جين_كالابل` | `cadwyn_core.schema_generation.is_async_gen_callable` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_هل_جين_كالابل` | `cadwyn_core.schema_generation.is_gen_callable` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_هل_ريجولار_فونكتيون` | `cadwyn_core.schema_generation.is_regular_function` | دالة |
| `كادوين_كور_ستشيما_جينيراتيون_هل_كوراوتين_كالابل` | `cadwyn_core.schema_generation.is_coroutine_callable` | دالة |
| `كادوين_كور_يكسيبتيونس_ستشيما_جينيراتيون_خطأ` | `cadwyn_core.exceptions.SchemaGenerationError` | دالة |
| `كادوين_كور_يكسيبتيونس_كادوين_خطأ` | `cadwyn_core.exceptions.CadwynError` | دالة |
| `كادوين_كور_يكسيبتيونس_كادوين_رأس_ريكويست_فاليداتيون_خطأ` | `cadwyn_core.exceptions.CadwynHeadRequestValidationError` | دالة |
| `كادوين_كور_يكسيبتيونس_كادوين_ريندير_خطأ` | `cadwyn_core.exceptions.CadwynRenderError` | دالة |
| `كادوين_كور_يكسيبتيونس_كادوين_ستروكتور_خطأ` | `cadwyn_core.exceptions.CadwynStructureError` | دالة |
| `كادوين_كور_يكسيبتيونس_لينتينج_خطأ` | `cadwyn_core.exceptions.LintingError` | دالة |
| `كادوين_كور_يكسيبتيونس_ينفاليد_جينيراتيون_ينستروكتيون_خطأ` | `cadwyn_core.exceptions.InvalidGenerationInstructionError` | دالة |
| `كادوين_كور_ستروكتور_بيانات_TYPE_تشيكينج` | `cadwyn_core.structure.data.TYPE_CHECKING` | ثابت |
| `كادوين_كور_ستروكتور_ستشيماس_TYPE_تشيكينج` | `cadwyn_core.structure.schemas.TYPE_CHECKING` | ثابت |
| `كادوين_كور_ستروكتور_فيرسيونس_TYPE_تشيكينج` | `cadwyn_core.structure.versions.TYPE_CHECKING` | ثابت |
| `كادوين_كور_ستروكتور_يندبوينتس_TYPE_تشيكينج` | `cadwyn_core.structure.endpoints.TYPE_CHECKING` | ثابت |
| `كادوين_كور_ستشيما_جينيراتيون_EXTRA_FIELD_NAME` | `cadwyn_core.schema_generation.EXTRA_FIELD_NAME` | ثابت |
| `كادوين_كور_ستشيما_جينيراتيون_TYPE_تشيكينج` | `cadwyn_core.schema_generation.TYPE_CHECKING` | ثابت |
| `كادوين_كور_ستشيما_جينيراتيون_فاليداتور_إعداد_KEY` | `cadwyn_core.schema_generation.VALIDATOR_CONFIG_KEY` | ثابت |
