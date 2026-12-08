"""مولّد تلقائياً — مكتبة metaspn_engine لـ APL.

مكتبة metaspn_engine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية metaspn_engine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

METASPN_ENGINE_FUNCS = {
    "ميتاسبن_ينجين_بروتوكولس_اناليزير": "metaspn_engine.protocols.Analyzer",
    "ميتاسبن_ينجين_بروتوكولس_اناليزير_اناليز": "metaspn_engine.protocols.Analyzer.analyze",
    "ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول": "metaspn_engine.protocols.GameProtocol",
    "ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_إنشاء_سيجنال": "metaspn_engine.protocols.GameProtocol.create_signal",
    "ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_بيبيلين": "metaspn_engine.protocols.GameProtocol.pipeline",
    "ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_عند_يميسيون": "metaspn_engine.protocols.GameProtocol.on_emission",
    "ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_فاليدات_سيجنال": "metaspn_engine.protocols.GameProtocol.validate_signal",
    "ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_ينيتيال_حالة": "metaspn_engine.protocols.GameProtocol.initial_state",
    "ميتاسبن_ينجين_بروتوكولس_جام_سكور": "metaspn_engine.protocols.GameScore",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور": "metaspn_engine.protocols.GameSignature",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_بريماري_جام": "metaspn_engine.protocols.GameSignature.primary_game",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_نورماليز": "metaspn_engine.protocols.GameSignature.normalize",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_هل_سبيسياليست": "metaspn_engine.protocols.GameSignature.is_specialist",
    "ميتاسبن_ينجين_بروتوكولس_حالة_ستور": "metaspn_engine.protocols.StateStore",
    "ميتاسبن_ينجين_بروتوكولس_حالة_ستور_حمّل": "metaspn_engine.protocols.StateStore.load",
    "ميتاسبن_ينجين_بروتوكولس_حالة_ستور_ساف": "metaspn_engine.protocols.StateStore.save",
    "ميتاسبن_ينجين_بروتوكولس_سكورير": "metaspn_engine.protocols.Scorer",
    "ميتاسبن_ينجين_بروتوكولس_سكورير_سكور": "metaspn_engine.protocols.Scorer.score",
    "ميتاسبن_ينجين_بروتوكولس_سيجنال_ساورك": "metaspn_engine.protocols.SignalSource",
    "ميتاسبن_ينجين_بروتوكولس_سيجنال_ساورك_سيجنالس": "metaspn_engine.protocols.SignalSource.signals",
    "ميتاسبن_ينجين_بروتوكولس_فاليداتور": "metaspn_engine.protocols.Validator",
    "ميتاسبن_ينجين_بروتوكولس_فاليداتور_فاليدات": "metaspn_engine.protocols.Validator.validate",
    "ميتاسبن_ينجين_بروتوكولس_فاليداتيون_نتيجة": "metaspn_engine.protocols.ValidationResult",
    "ميتاسبن_ينجين_بروتوكولس_كونيكتور": "metaspn_engine.protocols.Connector",
    "ميتاسبن_ينجين_بروتوكولس_كونيكتور_كونيكت": "metaspn_engine.protocols.Connector.connect",
    "ميتاسبن_ينجين_بروتوكولس_يميسيون_سينك": "metaspn_engine.protocols.EmissionSink",
    "ميتاسبن_ينجين_بروتوكولس_يميسيون_سينك_أغلق": "metaspn_engine.protocols.EmissionSink.close",
    "ميتاسبن_ينجين_بروتوكولس_يميسيون_سينك_ريسيف": "metaspn_engine.protocols.EmissionSink.receive",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام": "metaspn_engine.podcast_game.PodcastGame",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_إنشاء_سيجنال": "metaspn_engine.podcast_game.PodcastGame.create_signal",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_إنشاء_ينجين": "metaspn_engine.podcast_game.PodcastGame.create_engine",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_بيبيلين": "metaspn_engine.podcast_game.PodcastGame.pipeline",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_كومبوت_جام_سيجناتور": "metaspn_engine.podcast_game.PodcastGame.compute_game_signature",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_ينيتيال_حالة": "metaspn_engine.podcast_game.PodcastGame.initial_state",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_حالة": "metaspn_engine.podcast_game.PodcastState",
    "ميتاسبن_ينجين_بودكاست_جام_بودكاست_ليستين": "metaspn_engine.podcast_game.PodcastListen",
    "ميتاسبن_ينجين_بودكاست_جام_تراك_ليستينينج": "metaspn_engine.podcast_game.track_listening",
    "ميتاسبن_ينجين_بودكاست_جام_كومبوت_تراجيكتوري": "metaspn_engine.podcast_game.compute_trajectory",
    "ميتاسبن_ينجين_بودكاست_جام_كومبوت_ينفلوينك": "metaspn_engine.podcast_game.compute_influence",
    "ميتاسبن_ينجين_بودكاست_جام_ليستينينج_إحصاءات": "metaspn_engine.podcast_game.ListeningStats",
    "ميتاسبن_ينجين_بودكاست_جام_يميت_ميليستون": "metaspn_engine.podcast_game.emit_milestone",
    "ميتاسبن_ينجين_بودكاست_جام_يميت_ينفلوينك_سيجنال": "metaspn_engine.podcast_game.emit_influence_signal",
    "ميتاسبن_ينجين_بيبيلين_باراليل_بيبيلين": "metaspn_engine.pipeline.ParallelPipeline",
    "ميتاسبن_ينجين_بيبيلين_باراليل_بيبيلين_بروسيس": "metaspn_engine.pipeline.ParallelPipeline.process",
    "ميتاسبن_ينجين_بيبيلين_بيبيلين": "metaspn_engine.pipeline.Pipeline",
    "ميتاسبن_ينجين_بيبيلين_بيبيلين_2": "metaspn_engine.pipeline.pipeline",
    "ميتاسبن_ينجين_بيبيلين_بيبيلين_برانتش": "metaspn_engine.pipeline.Pipeline.branch",
    "ميتاسبن_ينجين_بيبيلين_بيبيلين_بروسيس": "metaspn_engine.pipeline.Pipeline.process",
    "ميتاسبن_ينجين_بيبيلين_بيبيلين_ثين": "metaspn_engine.pipeline.Pipeline.then",
    "ميتاسبن_ينجين_بيبيلين_بيبيلين_صفّي": "metaspn_engine.pipeline.Pipeline.filter",
    "ميتاسبن_ينجين_بيبيلين_ستيب": "metaspn_engine.pipeline.Step",
    "ميتاسبن_ينجين_بيبيلين_فيلتيريد_بيبيلين": "metaspn_engine.pipeline.FilteredPipeline",
    "ميتاسبن_ينجين_بيبيلين_فيلتيريد_بيبيلين_بروسيس": "metaspn_engine.pipeline.FilteredPipeline.process",
    "ميتاسبن_ينجين_بيبيلين_فيلتيريد_بيبيلين_صفّي_محمول": "metaspn_engine.pipeline.FilteredPipeline.filter_predicate",
    "ميتاسبن_ينجين_ترانسفورمس_برانتش": "metaspn_engine.transforms.branch",
    "ميتاسبن_ينجين_ترانسفورمس_تاب": "metaspn_engine.transforms.tap",
    "ميتاسبن_ينجين_ترانسفورمس_تسلسل": "metaspn_engine.transforms.sequence",
    "ميتاسبن_ينجين_ترانسفورمس_حدّث_حالة": "metaspn_engine.transforms.update_state",
    "ميتاسبن_ينجين_ترانسفورمس_راكم": "metaspn_engine.transforms.accumulate",
    "ميتاسبن_ينجين_ترانسفورمس_سجل": "metaspn_engine.transforms.log",
    "ميتاسبن_ينجين_ترانسفورمس_صفّي_حسب_ساورك": "metaspn_engine.transforms.filter_by_source",
    "ميتاسبن_ينجين_ترانسفورمس_صفّي_سيجنال": "metaspn_engine.transforms.filter_signal",
    "ميتاسبن_ينجين_ترانسفورمس_ضبط_حالة": "metaspn_engine.transforms.set_state",
    "ميتاسبن_ينجين_ترانسفورمس_طبّق_إلى_يميسيون": "metaspn_engine.transforms.map_to_emission",
    "ميتاسبن_ينجين_ترانسفورمس_طبّق_سيجنال": "metaspn_engine.transforms.map_signal",
    "ميتاسبن_ينجين_ترانسفورمس_ميرج": "metaspn_engine.transforms.merge",
    "ميتاسبن_ينجين_ترانسفورمس_نافذة": "metaspn_engine.transforms.window",
    "ميتاسبن_ينجين_ترانسفورمس_نافذة_حالة": "metaspn_engine.transforms.WindowState",
    "ميتاسبن_ينجين_ترانسفورمس_وقت_نافذة": "metaspn_engine.transforms.time_window",
    "ميتاسبن_ينجين_ترانسفورمس_يدينتيتي": "metaspn_engine.transforms.identity",
    "ميتاسبن_ينجين_ترانسفورمس_يميت": "metaspn_engine.transforms.emit",
    "ميتاسبن_ينجين_ترانسفورمس_يميت_عند_تشانج": "metaspn_engine.transforms.emit_on_change",
    "ميتاسبن_ينجين_ترانسفورمس_يميت_يف": "metaspn_engine.transforms.emit_if",
    "ميتاسبن_ينجين_ديمو_سوبورت_ديمو_ستاج_سبيك": "metaspn_engine.demo_support.DemoStageSpec",
    "ميتاسبن_ينجين_ديمو_سوبورت_ديمو_ستاج_سبيكس": "metaspn_engine.demo_support.demo_stage_specs",
    "ميتاسبن_ينجين_ديمو_سوبورت_يكسبيكتيد_يميسيون_يدس": "metaspn_engine.demo_support.expected_emission_ids",
    "ميتاسبن_ينجين_كور_حالة": "metaspn_engine.core.State",
    "ميتاسبن_ينجين_كور_حالة_إلى_قاموس": "metaspn_engine.core.State.to_dict",
    "ميتاسبن_ينجين_كور_حالة_جلب_هيستوري": "metaspn_engine.core.State.get_history",
    "ميتاسبن_ينجين_كور_حالة_حدّث": "metaspn_engine.core.State.update",
    "ميتاسبن_ينجين_كور_حالة_فروم_قاموس": "metaspn_engine.core.State.from_dict",
    "ميتاسبن_ينجين_كور_حالة_ينابل_هيستوري": "metaspn_engine.core.State.enable_history",
    "ميتاسبن_ينجين_كور_سيجنال": "metaspn_engine.core.Signal",
    "ميتاسبن_ينجين_كور_سيجنال_إلى_قاموس": "metaspn_engine.core.Signal.to_dict",
    "ميتاسبن_ينجين_كور_سيجنال_فروم_قاموس": "metaspn_engine.core.Signal.from_dict",
    "ميتاسبن_ينجين_كور_سيجنال_ويث_ميتاداتا": "metaspn_engine.core.Signal.with_metadata",
    "ميتاسبن_ينجين_كور_يميسيون": "metaspn_engine.core.Emission",
    "ميتاسبن_ينجين_كور_يميسيون_إلى_قاموس": "metaspn_engine.core.Emission.to_dict",
    "ميتاسبن_ينجين_م_0_ينجيستيون_M_0_ينجيستيون_حالة": "metaspn_engine.m0_ingestion.M0IngestionState",
    "ميتاسبن_ينجين_م_0_ينجيستيون_بويلد_م_0_ينجيستيون_بيبيلين": "metaspn_engine.m0_ingestion.build_m0_ingestion_pipeline",
    "ميتاسبن_ينجين_م_0_ينجيستيون_سوسيال_ينجيستيون_يفينت": "metaspn_engine.m0_ingestion.SocialIngestionEvent",
    "ميتاسبن_ينجين_م_0_ينجيستيون_ماك_م_0_سيجنال": "metaspn_engine.m0_ingestion.make_m0_signal",
    "ميتاسبن_ينجين_م_1_راوتينج_M_1_بروفيل_سيجنال": "metaspn_engine.m1_routing.M1ProfileSignal",
    "ميتاسبن_ينجين_م_1_راوتينج_M_1_راوتينج_حالة": "metaspn_engine.m1_routing.M1RoutingState",
    "ميتاسبن_ينجين_م_1_راوتينج_بويلد_م_1_راوتينج_بيبيلين": "metaspn_engine.m1_routing.build_m1_routing_pipeline",
    "ميتاسبن_ينجين_م_1_راوتينج_ماك_م_1_سيجنال": "metaspn_engine.m1_routing.make_m1_signal",
    "ميتاسبن_ينجين_م_2_ريكومينداتيونس_M_2_ريكومينداتيون_حالة": "metaspn_engine.m2_recommendations.M2RecommendationState",
    "ميتاسبن_ينجين_م_2_ريكومينداتيونس_M_2_ريكومينداتيون_سيجنال": "metaspn_engine.m2_recommendations.M2RecommendationSignal",
    "ميتاسبن_ينجين_م_2_ريكومينداتيونس_بويلد_م_2_ريكومينداتيون_بيبيلين": "metaspn_engine.m2_recommendations.build_m2_recommendation_pipeline",
    "ميتاسبن_ينجين_م_2_ريكومينداتيونس_ريكومينداتيون_كانديدات": "metaspn_engine.m2_recommendations.RecommendationCandidate",
    "ميتاسبن_ينجين_م_2_ريكومينداتيونس_ماك_م_2_سيجنال": "metaspn_engine.m2_recommendations.make_m2_signal",
    "ميتاسبن_ينجين_م_3_ليرنينج_M_3_ليرنينج_حالة": "metaspn_engine.m3_learning.M3LearningState",
    "ميتاسبن_ينجين_م_3_ليرنينج_M_3_محاولة_سيجنال": "metaspn_engine.m3_learning.M3AttemptSignal",
    "ميتاسبن_ينجين_م_3_ليرنينج_بويلد_م_3_ليرنينج_بيبيلين": "metaspn_engine.m3_learning.build_m3_learning_pipeline",
    "ميتاسبن_ينجين_م_3_ليرنينج_ماك_م_3_سيجنال": "metaspn_engine.m3_learning.make_m3_signal",
    "ميتاسبن_ينجين_ينجين_ينجين": "metaspn_engine.engine.Engine",
    "ميتاسبن_ينجين_ينجين_ينجين_إحصاءات": "metaspn_engine.engine.EngineStats",
    "ميتاسبن_ينجين_ينجين_ينجين_إعداد": "metaspn_engine.engine.EngineConfig",
    "ميتاسبن_ينجين_ينجين_ينجين_بروسيس": "metaspn_engine.engine.Engine.process",
    "ميتاسبن_ينجين_ينجين_ينجين_بروسيس_باتش": "metaspn_engine.engine.Engine.process_batch",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير": "metaspn_engine.engine.EngineBuilder",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_بويلد": "metaspn_engine.engine.EngineBuilder.build",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_بيبيلين": "metaspn_engine.engine.EngineBuilder.with_pipeline",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_حالة_ملف": "metaspn_engine.engine.EngineBuilder.with_state_file",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_خطأ_هوك": "metaspn_engine.engine.EngineBuilder.with_error_hook",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_سيجنال_تراكينج": "metaspn_engine.engine.EngineBuilder.with_signal_tracking",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_سيجنال_هوك": "metaspn_engine.engine.EngineBuilder.with_signal_hook",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_يميسيون_تراكينج": "metaspn_engine.engine.EngineBuilder.with_emission_tracking",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_يميسيون_هوك": "metaspn_engine.engine.EngineBuilder.with_emission_hook",
    "ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_ينيتيال_حالة": "metaspn_engine.engine.EngineBuilder.with_initial_state",
    "ميتاسبن_ينجين_ينجين_ينجين_تدفق": "metaspn_engine.engine.Engine.stream",
    "ميتاسبن_ينجين_ينجين_ينجين_جلب_حالة": "metaspn_engine.engine.Engine.get_state",
    "ميتاسبن_ينجين_ينجين_ينجين_جلب_سيجنال_هيستوري": "metaspn_engine.engine.Engine.get_signal_history",
    "ميتاسبن_ينجين_ينجين_ينجين_جلب_يميسيون_هيستوري": "metaspn_engine.engine.Engine.get_emission_history",
    "ميتاسبن_ينجين_ينجين_ينجين_ريسيت_حالة": "metaspn_engine.engine.Engine.reset_state",
}

METASPN_ENGINE_CONSTS = {
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G1": "metaspn_engine.protocols.GameSignature.G1",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G2": "metaspn_engine.protocols.GameSignature.G2",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G3": "metaspn_engine.protocols.GameSignature.G3",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G4": "metaspn_engine.protocols.GameSignature.G4",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G5": "metaspn_engine.protocols.GameSignature.G5",
    "ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G6": "metaspn_engine.protocols.GameSignature.G6",
}

IMPORT_MODULES = ['metaspn_engine', 'metaspn_engine.core', 'metaspn_engine.demo_support', 'metaspn_engine.engine', 'metaspn_engine.m0_ingestion', 'metaspn_engine.m1_routing', 'metaspn_engine.m2_recommendations', 'metaspn_engine.m3_learning', 'metaspn_engine.pipeline', 'metaspn_engine.podcast_game', 'metaspn_engine.protocols', 'metaspn_engine.transforms']
IMPORT_CHECK = r"(?<![\w.])(?:metaspn_engine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

METASPN_ENGINE_HELP = [
    "# metaspn_engine - مكتبة metaspn_engine للغة APL",
]

_METASPN_ENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _metaspn_engine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in METASPN_ENGINE_CONSTS:
        return METASPN_ENGINE_CONSTS[word]
    if word in METASPN_ENGINE_FUNCS:
        return METASPN_ENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def METASPN_ENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _METASPN_ENGINE_TOKEN.sub(_metaspn_engine_replace, text)
