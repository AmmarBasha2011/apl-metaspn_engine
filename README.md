# مكتبة metaspn_engine للغة APL

مكتبة metaspn_engine للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `metaspn_engine`.

## التثبيت

```
عمار مكتبة تحميل metaspn_engine
```

أو من داخل مشروعك:

```apl
استورد metaspn_engine
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `metaspn_engine`، فلازم تكون متسطبة:

```
pip install metaspn-engine
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 125، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميتاسبن_ينجين_بروتوكولس_اناليزير` | `metaspn_engine.protocols.Analyzer` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_اناليزير_اناليز` | `metaspn_engine.protocols.Analyzer.analyze` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول` | `metaspn_engine.protocols.GameProtocol` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_إنشاء_سيجنال` | `metaspn_engine.protocols.GameProtocol.create_signal` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_بيبيلين` | `metaspn_engine.protocols.GameProtocol.pipeline` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_عند_يميسيون` | `metaspn_engine.protocols.GameProtocol.on_emission` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_فاليدات_سيجنال` | `metaspn_engine.protocols.GameProtocol.validate_signal` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_بروتوكول_ينيتيال_حالة` | `metaspn_engine.protocols.GameProtocol.initial_state` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_سكور` | `metaspn_engine.protocols.GameScore` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور` | `metaspn_engine.protocols.GameSignature` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_بريماري_جام` | `metaspn_engine.protocols.GameSignature.primary_game` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_نورماليز` | `metaspn_engine.protocols.GameSignature.normalize` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_هل_سبيسياليست` | `metaspn_engine.protocols.GameSignature.is_specialist` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_حالة_ستور` | `metaspn_engine.protocols.StateStore` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_حالة_ستور_حمّل` | `metaspn_engine.protocols.StateStore.load` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_حالة_ستور_ساف` | `metaspn_engine.protocols.StateStore.save` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_سكورير` | `metaspn_engine.protocols.Scorer` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_سكورير_سكور` | `metaspn_engine.protocols.Scorer.score` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_سيجنال_ساورك` | `metaspn_engine.protocols.SignalSource` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_سيجنال_ساورك_سيجنالس` | `metaspn_engine.protocols.SignalSource.signals` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_فاليداتور` | `metaspn_engine.protocols.Validator` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_فاليداتور_فاليدات` | `metaspn_engine.protocols.Validator.validate` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_فاليداتيون_نتيجة` | `metaspn_engine.protocols.ValidationResult` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_كونيكتور` | `metaspn_engine.protocols.Connector` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_كونيكتور_كونيكت` | `metaspn_engine.protocols.Connector.connect` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_يميسيون_سينك` | `metaspn_engine.protocols.EmissionSink` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_يميسيون_سينك_أغلق` | `metaspn_engine.protocols.EmissionSink.close` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_يميسيون_سينك_ريسيف` | `metaspn_engine.protocols.EmissionSink.receive` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام` | `metaspn_engine.podcast_game.PodcastGame` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_إنشاء_سيجنال` | `metaspn_engine.podcast_game.PodcastGame.create_signal` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_إنشاء_ينجين` | `metaspn_engine.podcast_game.PodcastGame.create_engine` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_بيبيلين` | `metaspn_engine.podcast_game.PodcastGame.pipeline` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_كومبوت_جام_سيجناتور` | `metaspn_engine.podcast_game.PodcastGame.compute_game_signature` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_جام_ينيتيال_حالة` | `metaspn_engine.podcast_game.PodcastGame.initial_state` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_حالة` | `metaspn_engine.podcast_game.PodcastState` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_بودكاست_ليستين` | `metaspn_engine.podcast_game.PodcastListen` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_تراك_ليستينينج` | `metaspn_engine.podcast_game.track_listening` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_كومبوت_تراجيكتوري` | `metaspn_engine.podcast_game.compute_trajectory` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_كومبوت_ينفلوينك` | `metaspn_engine.podcast_game.compute_influence` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_ليستينينج_إحصاءات` | `metaspn_engine.podcast_game.ListeningStats` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_يميت_ميليستون` | `metaspn_engine.podcast_game.emit_milestone` | دالة |
| `ميتاسبن_ينجين_بودكاست_جام_يميت_ينفلوينك_سيجنال` | `metaspn_engine.podcast_game.emit_influence_signal` | دالة |
| `ميتاسبن_ينجين_بيبيلين_باراليل_بيبيلين` | `metaspn_engine.pipeline.ParallelPipeline` | دالة |
| `ميتاسبن_ينجين_بيبيلين_باراليل_بيبيلين_بروسيس` | `metaspn_engine.pipeline.ParallelPipeline.process` | دالة |
| `ميتاسبن_ينجين_بيبيلين_بيبيلين` | `metaspn_engine.pipeline.Pipeline` | دالة |
| `ميتاسبن_ينجين_بيبيلين_بيبيلين_2` | `metaspn_engine.pipeline.pipeline` | دالة |
| `ميتاسبن_ينجين_بيبيلين_بيبيلين_برانتش` | `metaspn_engine.pipeline.Pipeline.branch` | دالة |
| `ميتاسبن_ينجين_بيبيلين_بيبيلين_بروسيس` | `metaspn_engine.pipeline.Pipeline.process` | دالة |
| `ميتاسبن_ينجين_بيبيلين_بيبيلين_ثين` | `metaspn_engine.pipeline.Pipeline.then` | دالة |
| `ميتاسبن_ينجين_بيبيلين_بيبيلين_صفّي` | `metaspn_engine.pipeline.Pipeline.filter` | دالة |
| `ميتاسبن_ينجين_بيبيلين_ستيب` | `metaspn_engine.pipeline.Step` | دالة |
| `ميتاسبن_ينجين_بيبيلين_فيلتيريد_بيبيلين` | `metaspn_engine.pipeline.FilteredPipeline` | دالة |
| `ميتاسبن_ينجين_بيبيلين_فيلتيريد_بيبيلين_بروسيس` | `metaspn_engine.pipeline.FilteredPipeline.process` | دالة |
| `ميتاسبن_ينجين_بيبيلين_فيلتيريد_بيبيلين_صفّي_محمول` | `metaspn_engine.pipeline.FilteredPipeline.filter_predicate` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_برانتش` | `metaspn_engine.transforms.branch` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_تاب` | `metaspn_engine.transforms.tap` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_تسلسل` | `metaspn_engine.transforms.sequence` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_حدّث_حالة` | `metaspn_engine.transforms.update_state` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_راكم` | `metaspn_engine.transforms.accumulate` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_سجل` | `metaspn_engine.transforms.log` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_صفّي_حسب_ساورك` | `metaspn_engine.transforms.filter_by_source` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_صفّي_سيجنال` | `metaspn_engine.transforms.filter_signal` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_ضبط_حالة` | `metaspn_engine.transforms.set_state` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_طبّق_إلى_يميسيون` | `metaspn_engine.transforms.map_to_emission` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_طبّق_سيجنال` | `metaspn_engine.transforms.map_signal` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_ميرج` | `metaspn_engine.transforms.merge` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_نافذة` | `metaspn_engine.transforms.window` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_نافذة_حالة` | `metaspn_engine.transforms.WindowState` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_وقت_نافذة` | `metaspn_engine.transforms.time_window` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_يدينتيتي` | `metaspn_engine.transforms.identity` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_يميت` | `metaspn_engine.transforms.emit` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_يميت_عند_تشانج` | `metaspn_engine.transforms.emit_on_change` | دالة |
| `ميتاسبن_ينجين_ترانسفورمس_يميت_يف` | `metaspn_engine.transforms.emit_if` | دالة |
| `ميتاسبن_ينجين_ديمو_سوبورت_ديمو_ستاج_سبيك` | `metaspn_engine.demo_support.DemoStageSpec` | دالة |
| `ميتاسبن_ينجين_ديمو_سوبورت_ديمو_ستاج_سبيكس` | `metaspn_engine.demo_support.demo_stage_specs` | دالة |
| `ميتاسبن_ينجين_ديمو_سوبورت_يكسبيكتيد_يميسيون_يدس` | `metaspn_engine.demo_support.expected_emission_ids` | دالة |
| `ميتاسبن_ينجين_كور_حالة` | `metaspn_engine.core.State` | دالة |
| `ميتاسبن_ينجين_كور_حالة_إلى_قاموس` | `metaspn_engine.core.State.to_dict` | دالة |
| `ميتاسبن_ينجين_كور_حالة_جلب_هيستوري` | `metaspn_engine.core.State.get_history` | دالة |
| `ميتاسبن_ينجين_كور_حالة_حدّث` | `metaspn_engine.core.State.update` | دالة |
| `ميتاسبن_ينجين_كور_حالة_فروم_قاموس` | `metaspn_engine.core.State.from_dict` | دالة |
| `ميتاسبن_ينجين_كور_حالة_ينابل_هيستوري` | `metaspn_engine.core.State.enable_history` | دالة |
| `ميتاسبن_ينجين_كور_سيجنال` | `metaspn_engine.core.Signal` | دالة |
| `ميتاسبن_ينجين_كور_سيجنال_إلى_قاموس` | `metaspn_engine.core.Signal.to_dict` | دالة |
| `ميتاسبن_ينجين_كور_سيجنال_فروم_قاموس` | `metaspn_engine.core.Signal.from_dict` | دالة |
| `ميتاسبن_ينجين_كور_سيجنال_ويث_ميتاداتا` | `metaspn_engine.core.Signal.with_metadata` | دالة |
| `ميتاسبن_ينجين_كور_يميسيون` | `metaspn_engine.core.Emission` | دالة |
| `ميتاسبن_ينجين_كور_يميسيون_إلى_قاموس` | `metaspn_engine.core.Emission.to_dict` | دالة |
| `ميتاسبن_ينجين_م_0_ينجيستيون_M_0_ينجيستيون_حالة` | `metaspn_engine.m0_ingestion.M0IngestionState` | دالة |
| `ميتاسبن_ينجين_م_0_ينجيستيون_بويلد_م_0_ينجيستيون_بيبيلين` | `metaspn_engine.m0_ingestion.build_m0_ingestion_pipeline` | دالة |
| `ميتاسبن_ينجين_م_0_ينجيستيون_سوسيال_ينجيستيون_يفينت` | `metaspn_engine.m0_ingestion.SocialIngestionEvent` | دالة |
| `ميتاسبن_ينجين_م_0_ينجيستيون_ماك_م_0_سيجنال` | `metaspn_engine.m0_ingestion.make_m0_signal` | دالة |
| `ميتاسبن_ينجين_م_1_راوتينج_M_1_بروفيل_سيجنال` | `metaspn_engine.m1_routing.M1ProfileSignal` | دالة |
| `ميتاسبن_ينجين_م_1_راوتينج_M_1_راوتينج_حالة` | `metaspn_engine.m1_routing.M1RoutingState` | دالة |
| `ميتاسبن_ينجين_م_1_راوتينج_بويلد_م_1_راوتينج_بيبيلين` | `metaspn_engine.m1_routing.build_m1_routing_pipeline` | دالة |
| `ميتاسبن_ينجين_م_1_راوتينج_ماك_م_1_سيجنال` | `metaspn_engine.m1_routing.make_m1_signal` | دالة |
| `ميتاسبن_ينجين_م_2_ريكومينداتيونس_M_2_ريكومينداتيون_حالة` | `metaspn_engine.m2_recommendations.M2RecommendationState` | دالة |
| `ميتاسبن_ينجين_م_2_ريكومينداتيونس_M_2_ريكومينداتيون_سيجنال` | `metaspn_engine.m2_recommendations.M2RecommendationSignal` | دالة |
| `ميتاسبن_ينجين_م_2_ريكومينداتيونس_بويلد_م_2_ريكومينداتيون_بيبيلين` | `metaspn_engine.m2_recommendations.build_m2_recommendation_pipeline` | دالة |
| `ميتاسبن_ينجين_م_2_ريكومينداتيونس_ريكومينداتيون_كانديدات` | `metaspn_engine.m2_recommendations.RecommendationCandidate` | دالة |
| `ميتاسبن_ينجين_م_2_ريكومينداتيونس_ماك_م_2_سيجنال` | `metaspn_engine.m2_recommendations.make_m2_signal` | دالة |
| `ميتاسبن_ينجين_م_3_ليرنينج_M_3_ليرنينج_حالة` | `metaspn_engine.m3_learning.M3LearningState` | دالة |
| `ميتاسبن_ينجين_م_3_ليرنينج_M_3_محاولة_سيجنال` | `metaspn_engine.m3_learning.M3AttemptSignal` | دالة |
| `ميتاسبن_ينجين_م_3_ليرنينج_بويلد_م_3_ليرنينج_بيبيلين` | `metaspn_engine.m3_learning.build_m3_learning_pipeline` | دالة |
| `ميتاسبن_ينجين_م_3_ليرنينج_ماك_م_3_سيجنال` | `metaspn_engine.m3_learning.make_m3_signal` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين` | `metaspn_engine.engine.Engine` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_إحصاءات` | `metaspn_engine.engine.EngineStats` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_إعداد` | `metaspn_engine.engine.EngineConfig` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بروسيس` | `metaspn_engine.engine.Engine.process` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بروسيس_باتش` | `metaspn_engine.engine.Engine.process_batch` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير` | `metaspn_engine.engine.EngineBuilder` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_بويلد` | `metaspn_engine.engine.EngineBuilder.build` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_بيبيلين` | `metaspn_engine.engine.EngineBuilder.with_pipeline` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_حالة_ملف` | `metaspn_engine.engine.EngineBuilder.with_state_file` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_خطأ_هوك` | `metaspn_engine.engine.EngineBuilder.with_error_hook` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_سيجنال_تراكينج` | `metaspn_engine.engine.EngineBuilder.with_signal_tracking` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_سيجنال_هوك` | `metaspn_engine.engine.EngineBuilder.with_signal_hook` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_يميسيون_تراكينج` | `metaspn_engine.engine.EngineBuilder.with_emission_tracking` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_يميسيون_هوك` | `metaspn_engine.engine.EngineBuilder.with_emission_hook` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_بويلدير_ويث_ينيتيال_حالة` | `metaspn_engine.engine.EngineBuilder.with_initial_state` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_تدفق` | `metaspn_engine.engine.Engine.stream` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_جلب_حالة` | `metaspn_engine.engine.Engine.get_state` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_جلب_سيجنال_هيستوري` | `metaspn_engine.engine.Engine.get_signal_history` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_جلب_يميسيون_هيستوري` | `metaspn_engine.engine.Engine.get_emission_history` | دالة |
| `ميتاسبن_ينجين_ينجين_ينجين_ريسيت_حالة` | `metaspn_engine.engine.Engine.reset_state` | دالة |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G1` | `metaspn_engine.protocols.GameSignature.G1` | ثابت |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G2` | `metaspn_engine.protocols.GameSignature.G2` | ثابت |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G3` | `metaspn_engine.protocols.GameSignature.G3` | ثابت |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G4` | `metaspn_engine.protocols.GameSignature.G4` | ثابت |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G5` | `metaspn_engine.protocols.GameSignature.G5` | ثابت |
| `ميتاسبن_ينجين_بروتوكولس_جام_سيجناتور_G6` | `metaspn_engine.protocols.GameSignature.G6` | ثابت |
