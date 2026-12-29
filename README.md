Last updated: 2026-12-19

# مكتبة pytest_xflaky للغة APL

مكتبة pytest_xflaky للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_xflaky`.

## التثبيت

```
عمار مكتبة تحميل pytest_xflaky
```

أو من داخل مشروعك:

```apl
استورد pytest_xflaky
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_xflaky`، فلازم تكون متسطبة:

```
pip install pytest-xflaky
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 33، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بايتست_إكس_فليكي_أضف_مزخرف_أضف_ديكوراتورس` | `pytest_xflaky.add_decorator.add_decorators` | دالة |
| `بايتست_إكس_فليكي_أضف_مزخرف_أضف_مزخرف_إلى_فونكتيون` | `pytest_xflaky.add_decorator.add_decorator_to_function` | دالة |
| `بايتست_إكس_فليكي_أضف_مزخرف_بارس_ريبورت_ملف` | `pytest_xflaky.add_decorator.parse_report_file` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين` | `pytest_xflaky.plugin.Plugin` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_اكتيون_ريبورت` | `pytest_xflaky.plugin.Plugin.action_report` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_اكتيون_فيكس` | `pytest_xflaky.plugin.Plugin.action_fix` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_اكتيون_كوليكت` | `pytest_xflaky.plugin.Plugin.action_collect` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_xflaky.plugin.Plugin.pytest_terminal_summary` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_بيتيست_سيسيونفينيش` | `pytest_xflaky.plugin.Plugin.pytest_sessionfinish` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_تشيك_جسونريبورت` | `pytest_xflaky.plugin.Plugin.check_jsonreport` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بلوجين_ماك_ريبورتس_دير` | `pytest_xflaky.plugin.Plugin.make_reports_dir` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بيتيست_ادوبتيون` | `pytest_xflaky.plugin.pytest_addoption` | دالة |
| `بايتست_إكس_فليكي_بلوجين_بيتيست_كونفيجور` | `pytest_xflaky.plugin.pytest_configure` | دالة |
| `بايتست_إكس_فليكي_بلوجين_تيست` | `pytest_xflaky.plugin.Test` | دالة |
| `بايتست_إكس_فليكي_بلوجين_تيست_جلب_فيلينام` | `pytest_xflaky.plugin.Test.get_filename` | دالة |
| `بايتست_إكس_فليكي_بلوجين_جيت_هوب_ريبورت_وريتير` | `pytest_xflaky.plugin.GitHubReportWriter` | دالة |
| `بايتست_إكس_فليكي_بلوجين_جيت_هوب_ريبورت_وريتير_أغلق` | `pytest_xflaky.plugin.GitHubReportWriter.close` | دالة |
| `بايتست_إكس_فليكي_بلوجين_جيت_هوب_ريبورت_وريتير_اكتب` | `pytest_xflaky.plugin.GitHubReportWriter.write` | دالة |
| `بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير` | `pytest_xflaky.plugin.FlakyTestFinder` | دالة |
| `بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير_تكرار_بارس_ملف` | `pytest_xflaky.plugin.FlakyTestFinder.iter_parse_file` | دالة |
| `بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير_شغّل` | `pytest_xflaky.plugin.FlakyTestFinder.run` | دالة |
| `بايتست_إكس_فليكي_بلوجين_فلاكي_تيست_فيندير_كوليكت_تيستس` | `pytest_xflaky.plugin.FlakyTestFinder.collect_tests` | دالة |
| `بايتست_إكس_فليكي_بلوجين_كسفلاكي_اكتيون` | `pytest_xflaky.plugin.XflakyAction` | دالة |
| `بايتست_إكس_فليكي_بلوجين_كسفلاكي_اكتيون_فروم_إعداد` | `pytest_xflaky.plugin.xflaky_action_from_config` | دالة |
| `بايتست_إكس_فليكي_بلوجين_ميب_فلاكي_تيست` | `pytest_xflaky.plugin.MaybeFlakyTest` | دالة |
| `بايتست_إكس_فليكي_بلوجين_ميب_فلاكي_تيست_هل_فلاكي` | `pytest_xflaky.plugin.MaybeFlakyTest.is_flaky` | دالة |
| `بايتست_إكس_فليكي_بلوجين_نص_ملف_ريبورت_وريتير` | `pytest_xflaky.plugin.TextFileReportWriter` | دالة |
| `بايتست_إكس_فليكي_بلوجين_نص_ملف_ريبورت_وريتير_أغلق` | `pytest_xflaky.plugin.TextFileReportWriter.close` | دالة |
| `بايتست_إكس_فليكي_بلوجين_نص_ملف_ريبورت_وريتير_اكتب` | `pytest_xflaky.plugin.TextFileReportWriter.write` | دالة |
| `بايتست_إكس_فليكي_جيثوب_بلام_جلب_بلام_اوتبوت` | `pytest_xflaky.github_blame.get_blame_output` | دالة |
| `بايتست_إكس_فليكي_جيثوب_بلام_جيثوب_بلام` | `pytest_xflaky.github_blame.GithubBlame` | دالة |
| `بايتست_إكس_فليكي_جيثوب_بلام_جيثوب_بلام_بلام` | `pytest_xflaky.github_blame.GithubBlame.blame` | دالة |
| `بايتست_إكس_فليكي_جيثوب_بلام_جيثوب_بلام_جلب_جيثوب_وسير` | `pytest_xflaky.github_blame.GithubBlame.get_github_user` | دالة |
