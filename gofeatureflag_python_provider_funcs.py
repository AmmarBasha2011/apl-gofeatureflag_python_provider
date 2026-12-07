"""مولّد تلقائياً — مكتبة gofeatureflag_python_provider لـ APL.

مكتبة gofeatureflag_python_provider للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gofeatureflag_python_provider، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOFEATUREFLAG_PYTHON_PROVIDER_FUNCS = {
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_جلب_بروفيدير_هوكس": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.get_provider_hooks",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_جلب_ميتاداتا": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.get_metadata",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_بولين_ديتيلس": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_boolean_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_بولين_ديتيلس_اسينك": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_boolean_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_عشري_ديتيلس": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_float_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_عشري_ديتيلس_اسينك": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_float_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_نص_ديتيلس": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_string_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_نص_ديتيلس_اسينك": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_string_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_وبجيكت_ديتيلس": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_object_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_وبجيكت_ديتيلس_اسينك": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_object_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_ينتيجير_ديتيلس": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_integer_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ريسولف_ينتيجير_ديتيلس_اسينك": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.resolve_integer_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_شوتدون": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.shutdown",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_موديل_بوست_ينيت": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.model_post_init",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_جو_فيتور_علم_بروفيدير_ينيتياليز": "gofeatureflag_python_provider.provider.GoFeatureFlagProvider.initialize",
    "جوفيتوريفلاج_بيثون_بروفيدير_بروفيدير_كومبينيد_ميتاكلاس": "gofeatureflag_python_provider.provider.CombinedMetaclass",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_أساس_موديل": "gofeatureflag_python_provider.options.BaseModel",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_جو_فيتور_علم_خيارات": "gofeatureflag_python_provider.options.GoFeatureFlagOptions",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_جو_فيتور_علم_خيارات_جلب_سجل_ليفيل_صحيح": "gofeatureflag_python_provider.options.GoFeatureFlagOptions.get_log_level_int",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_جو_فيتور_علم_خيارات_جلب_واسم_بول_حجم": "gofeatureflag_python_provider.options.GoFeatureFlagOptions.get_wasm_pool_size",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_جو_فيتور_علم_خيارات_جلب_يكسبورتير_ميتاداتا": "gofeatureflag_python_provider.options.GoFeatureFlagOptions.get_exporter_metadata",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_يفالواتيون_نوع": "gofeatureflag_python_provider.options.EvaluationType",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_ابي_جو_فيتور_علم_ابي": "gofeatureflag_python_provider.services.api.GoFeatureFlagApi",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_ابي_جو_فيتور_علم_ابي_ريتريف_علم_كونفيجوراتيون": "gofeatureflag_python_provider.services.api.GoFeatureFlagApi.retrieve_flag_configuration",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_ابي_جو_فيتور_علم_ابي_سيند_يفينت_إلى_بيانات_كوليكتور": "gofeatureflag_python_provider.services.api.GoFeatureFlagApi.send_event_to_data_collector",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريسبونس_علم_كونفيجوراتيون_علم_إعداد_ريسبونس": "gofeatureflag_python_provider.services.model.response_flag_configuration.FlagConfigResponse",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_بيانات_كوليكتور_ريكويست_بيانات_كوليكتور": "gofeatureflag_python_provider.services.model.request_data_collector.RequestDataCollector",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_بيانات_كوليكتور_فيتور_يفينت": "gofeatureflag_python_provider.services.model.request_data_collector.FeatureEvent",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_علم_كونفيجوراتيون_علم_إعداد_ريكويست": "gofeatureflag_python_provider.services.model.request_flag_configuration.FlagConfigRequest",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_علم_يفالواتيون_جو_فيتور_علم_يفالواتيون_كونتيكست": "gofeatureflag_python_provider.services.model.request_flag_evaluation.GoFeatureFlagEvaluationContext",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_علم_يفالواتيون_جو_فيتور_علم_يفالواتيون_كونتيكست_هاش": "gofeatureflag_python_provider.services.model.request_flag_evaluation.GoFeatureFlagEvaluationContext.hash",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_علم_يفالواتيون_ريكويست_علم_يفالواتيون": "gofeatureflag_python_provider.services.model.request_flag_evaluation.RequestFlagEvaluation",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_موديل_ريكويست_علم_يفالواتيون_كونفيرت_يفالواتيون_كونتيكست": "gofeatureflag_python_provider.services.model.request_flag_evaluation.convert_evaluation_context",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_وفريب_بويلد_وفريب_بروفيدير": "gofeatureflag_python_provider.services.ofrep.build_ofrep_provider",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_يفينت_بوبليشير": "gofeatureflag_python_provider.services.event_publisher.EventPublisher",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_يفينت_بوبليشير_أضف_يفينت": "gofeatureflag_python_provider.services.event_publisher.EventPublisher.add_event",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_يفينت_بوبليشير_إيقاف": "gofeatureflag_python_provider.services.event_publisher.EventPublisher.stop",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_يفينت_بوبليشير_بدء": "gofeatureflag_python_provider.services.event_publisher.EventPublisher.start",
    "جوفيتوريفلاج_بيثون_بروفيدير_ميتاداتا_جو_فيتور_علم_ميتاداتا": "gofeatureflag_python_provider.metadata.GoFeatureFlagMetadata",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_بيانات_كوليكتور_بيانات_كوليكتور_هوك": "gofeatureflag_python_provider.hooks.data_collector.DataCollectorHook",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_بيانات_كوليكتور_بيانات_كوليكتور_هوك_بعد": "gofeatureflag_python_provider.hooks.data_collector.DataCollectorHook.after",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_بيانات_كوليكتور_بيانات_كوليكتور_هوك_خطأ": "gofeatureflag_python_provider.hooks.data_collector.DataCollectorHook.error",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_ينريتش_يفالواتيون_كونتيكست_ينريتش_يفالواتيون_كونتيكست_هوك": "gofeatureflag_python_provider.hooks.enrich_evaluation_context.EnrichEvaluationContextHook",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_ينريتش_يفالواتيون_كونتيكست_ينريتش_يفالواتيون_كونتيكست_هوك_قبل": "gofeatureflag_python_provider.hooks.enrich_evaluation_context.EnrichEvaluationContextHook.before",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_موديل_علم_كونتيكست_واسم_علم_كونتيكست": "gofeatureflag_python_provider.wasm.model.flag_context.WasmFlagContext",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_موديل_يفالواتيون_ريسبونس_واسم_يفالواتيون_ريسبونس": "gofeatureflag_python_provider.wasm.model.evaluation_response.WasmEvaluationResponse",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_موديل_ينبوت_واسم_ينبوت": "gofeatureflag_python_provider.wasm.model.input.WasmInput",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يرورس_بول_مهلة_واسم_بول_مهلة_خطأ": "gofeatureflag_python_provider.wasm.errors.pool_timeout.WasmPoolTimeoutError",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يرورس_فونكتيون_نوت_فاوند_واسم_فونكتيون_نوت_فاوند_خطأ": "gofeatureflag_python_provider.wasm.errors.function_not_found.WasmFunctionNotFoundError",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يرورس_نوت_لوديد_واسم_نوت_لوديد_خطأ": "gofeatureflag_python_provider.wasm.errors.not_loaded.WasmNotLoadedError",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يرورس_يفالواتيون_تراب_واسم_يفالواتيون_تراب_خطأ": "gofeatureflag_python_provider.wasm.errors.evaluation_trap.WasmEvaluationTrapError",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يرورس_ينفاليد_نتيجة_واسم_ينفاليد_نتيجة_خطأ": "gofeatureflag_python_provider.wasm.errors.invalid_result.WasmInvalidResultError",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يفالوات_واسم_يفالوات_واسم": "gofeatureflag_python_provider.wasm.evaluate_wasm.EvaluateWasm",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يفالوات_واسم_يفالوات_واسم_ديسبوس": "gofeatureflag_python_provider.wasm.evaluate_wasm.EvaluateWasm.dispose",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يفالوات_واسم_يفالوات_واسم_يفالوات": "gofeatureflag_python_provider.wasm.evaluate_wasm.EvaluateWasm.evaluate",
    "جوفيتوريفلاج_بيثون_بروفيدير_واسم_يفالوات_واسم_يفالوات_واسم_ينيتياليز": "gofeatureflag_python_provider.wasm.evaluate_wasm.EvaluateWasm.initialize",
    "جوفيتوريفلاج_بيثون_بروفيدير_وتيلس_كونتيكست_كيند": "gofeatureflag_python_provider.utils.context_kind",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_بولين_ديتيلس": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_boolean_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_بولين_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_boolean_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_عشري_ديتيلس": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_float_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_عشري_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_float_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_نص_ديتيلس": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_string_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_نص_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_string_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_وبجيكت_ديتيلس": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_object_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_وبجيكت_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_object_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_ينتيجير_ديتيلس": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_integer_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ريسولف_ينتيجير_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.resolve_integer_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_شوتدون": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.shutdown",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_هل_علم_تراكابل": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.is_flag_trackable",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ريموت_يفالواتور_ريموت_يفالواتور_ينيتياليز": "gofeatureflag_python_provider.evaluator.remote_evaluator.RemoteEvaluator.initialize",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_بولين_ديتيلس": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_boolean_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_بولين_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_boolean_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_عشري_ديتيلس": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_float_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_عشري_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_float_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_نص_ديتيلس": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_string_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_نص_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_string_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_وبجيكت_ديتيلس": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_object_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_وبجيكت_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_object_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_ينتيجير_ديتيلس": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_integer_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ريسولف_ينتيجير_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.resolve_integer_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_شوتدون": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.shutdown",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_هل_علم_تراكابل": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.is_flag_trackable",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_مجرد_يفالواتور_مجرد_يفالواتور_ينيتياليز": "gofeatureflag_python_provider.evaluator.abstract_evaluator.AbstractEvaluator.initialize",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_وتيل_تشانجيد_علم_مفاتيح": "gofeatureflag_python_provider.evaluator.util.changed_flag_keys",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_وتيل_مطابقات_نوع": "gofeatureflag_python_provider.evaluator.util.matches_type",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_بولين_ديتيلس": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_boolean_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_بولين_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_boolean_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_عشري_ديتيلس": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_float_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_عشري_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_float_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_نص_ديتيلس": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_string_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_نص_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_string_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_وبجيكت_ديتيلس": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_object_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_وبجيكت_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_object_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_ينتيجير_ديتيلس": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_integer_details",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ريسولف_ينتيجير_ديتيلس_اسينك": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.resolve_integer_details_async",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_شوتدون": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.shutdown",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_هل_علم_تراكابل": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.is_flag_trackable",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ين_بروسيس_يفالواتور_ينيتياليز": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.InProcessEvaluator.initialize",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode",
    "جوفيتوريفلاج_بيثون_بروفيدير_يكسيبتيونس_بيانات_كوليكتور_خطأ": "gofeatureflag_python_provider.exceptions.DataCollectorError",
    "جوفيتوريفلاج_بيثون_بروفيدير_يكسيبتيونس_جو_فيتور_علم_سيرفيك_خطأ": "gofeatureflag_python_provider.exceptions.GoFeatureFlagServiceError",
    "جوفيتوريفلاج_بيثون_بروفيدير_يكسيبتيونس_علم_كونفيجوراتيون_ونافيلابل_خطأ": "gofeatureflag_python_provider.exceptions.FlagConfigurationUnavailableError",
    "جوفيتوريفلاج_بيثون_بروفيدير_يكسيبتيونس_وناوثوريزيد_خطأ": "gofeatureflag_python_provider.exceptions.UnauthorizedError",
}

GOFEATUREFLAG_PYTHON_PROVIDER_CONSTS = {
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_يفالواتيون_نوع_ريموت": "gofeatureflag_python_provider.options.EvaluationType.REMOTE",
    "جوفيتوريفلاج_بيثون_بروفيدير_خيارات_يفالواتيون_نوع_ينبروسيس": "gofeatureflag_python_provider.options.EvaluationType.INPROCESS",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_ابي_افتراضي_NUM_POOLS": "gofeatureflag_python_provider.services.api.DEFAULT_NUM_POOLS",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_ابي_افتراضي_مهلة_ثوانٍ": "gofeatureflag_python_provider.services.api.DEFAULT_TIMEOUT_SECONDS",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_وفريب_افتراضي_مهلة_ثوانٍ": "gofeatureflag_python_provider.services.ofrep.DEFAULT_TIMEOUT_SECONDS",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_افتراضي_FLUSH_ينتيرفال_MS": "gofeatureflag_python_provider.services.event_publisher.DEFAULT_FLUSH_INTERVAL_MS",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_افتراضي_MAX_بيندينج_يفينتس": "gofeatureflag_python_provider.services.event_publisher.DEFAULT_MAX_PENDING_EVENTS",
    "جوفيتوريفلاج_بيثون_بروفيدير_سيرفيسيس_يفينت_بوبليشير_افتراضي_شوتدون_مهلة_ثوانٍ": "gofeatureflag_python_provider.services.event_publisher.DEFAULT_SHUTDOWN_TIMEOUT_SECONDS",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_بيانات_كوليكتور_ساورك_ينبروسيس": "gofeatureflag_python_provider.hooks.data_collector.SOURCE_INPROCESS",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_بيانات_كوليكتور_فيرسيون_KEY": "gofeatureflag_python_provider.hooks.data_collector.VERSION_KEY",
    "جوفيتوريفلاج_بيثون_بروفيدير_هوكس_بيانات_كوليكتور_يفالواتيد_ريموتيلي_KEY": "gofeatureflag_python_provider.hooks.data_collector.EVALUATED_REMOTELY_KEY",
    "جوفيتوريفلاج_بيثون_بروفيدير_وتيلس_انونيماوس_اتريبوت": "gofeatureflag_python_provider.utils.ANONYMOUS_ATTRIBUTE",
    "جوفيتوريفلاج_بيثون_بروفيدير_وتيلس_كونتيكست_KIND_USER": "gofeatureflag_python_provider.utils.CONTEXT_KIND_USER",
    "جوفيتوريفلاج_بيثون_بروفيدير_وتيلس_كونتيكست_KIND_انونيماوس_USER": "gofeatureflag_python_provider.utils.CONTEXT_KIND_ANONYMOUS_USER",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود_FLAG_NOT_FOUND": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode.FLAG_NOT_FOUND",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود_PARSE_ERROR": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode.PARSE_ERROR",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود_TYPE_ميسماتش": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode.TYPE_MISMATCH",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود_تارجيتينج_KEY_ميسينج": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode.TARGETING_KEY_MISSING",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود_جينيرال": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode.GENERAL",
    "جوفيتوريفلاج_بيثون_بروفيدير_يفالواتور_ينبروسيس_يفالواتور_ينجين_خطأ_كود_ينفاليد_كونتيكست": "gofeatureflag_python_provider.evaluator.inprocess_evaluator.EngineErrorCode.INVALID_CONTEXT",
}

IMPORT_MODULES = ['gofeatureflag_python_provider', 'gofeatureflag_python_provider.evaluator.abstract_evaluator', 'gofeatureflag_python_provider.evaluator.inprocess_evaluator', 'gofeatureflag_python_provider.evaluator.remote_evaluator', 'gofeatureflag_python_provider.evaluator.util', 'gofeatureflag_python_provider.exceptions', 'gofeatureflag_python_provider.hooks.data_collector', 'gofeatureflag_python_provider.hooks.enrich_evaluation_context', 'gofeatureflag_python_provider.metadata', 'gofeatureflag_python_provider.options', 'gofeatureflag_python_provider.provider', 'gofeatureflag_python_provider.services.api', 'gofeatureflag_python_provider.services.event_publisher', 'gofeatureflag_python_provider.services.model.request_data_collector', 'gofeatureflag_python_provider.services.model.request_flag_configuration', 'gofeatureflag_python_provider.services.model.request_flag_evaluation', 'gofeatureflag_python_provider.services.model.response_flag_configuration', 'gofeatureflag_python_provider.services.ofrep', 'gofeatureflag_python_provider.utils', 'gofeatureflag_python_provider.wasm.errors.evaluation_trap', 'gofeatureflag_python_provider.wasm.errors.function_not_found', 'gofeatureflag_python_provider.wasm.errors.invalid_result', 'gofeatureflag_python_provider.wasm.errors.not_loaded', 'gofeatureflag_python_provider.wasm.errors.pool_timeout', 'gofeatureflag_python_provider.wasm.evaluate_wasm', 'gofeatureflag_python_provider.wasm.model.evaluation_response', 'gofeatureflag_python_provider.wasm.model.flag_context', 'gofeatureflag_python_provider.wasm.model.input']
IMPORT_CHECK = r"(?<![\w.])(?:gofeatureflag_python_provider)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOFEATUREFLAG_PYTHON_PROVIDER_HELP = [
    "# gofeatureflag_python_provider - مكتبة gofeatureflag_python_provider للغة APL",
]

_GOFEATUREFLAG_PYTHON_PROVIDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gofeatureflag_python_provider_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOFEATUREFLAG_PYTHON_PROVIDER_CONSTS:
        return GOFEATUREFLAG_PYTHON_PROVIDER_CONSTS[word]
    if word in GOFEATUREFLAG_PYTHON_PROVIDER_FUNCS:
        return GOFEATUREFLAG_PYTHON_PROVIDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOFEATUREFLAG_PYTHON_PROVIDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOFEATUREFLAG_PYTHON_PROVIDER_TOKEN.sub(_gofeatureflag_python_provider_replace, text)
