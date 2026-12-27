from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged
from odoo.tools.translate import code_translations

from .common import ServiceHubFixtureMixin


@tagged("post_install", "-at_install")
class TestI18n(ServiceHubFixtureMixin, TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_service_hub()
        cls.env["res.lang"]._activate_lang("zh_TW")

    def test_url_error_follows_user_language(self):
        for lang, text in (
            ("en_US", "must use http:// or https://"),
            ("zh_TW", "服務網址必須使用 http:// 或 https://"),
        ):
            with self.subTest(lang=lang), self.assertRaises(ValidationError) as cm:
                self.service.with_context(lang=lang).url = "ftp://files.example.com"
            self.assertIn(text, str(cm.exception))

    def test_portal_sort_labels_are_translated(self):
        terms = code_translations.get_python_translations("woow_service_hub", "zh_TW")
        self.assertEqual(terms.get("Name"), "名稱")
        self.assertEqual(terms.get("Category"), "分類")
