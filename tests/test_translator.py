import unittest
from unittest.mock import patch, Mock

from translator.api import translate_text


class TranslateTests(unittest.TestCase):
    @patch("translator.engines.libre.requests.post")
    def test_translate_text_parses_translated_text(self, mock_post):
        mock_resp = Mock()
        mock_resp.json.return_value = {"translatedText": "Hola mundo"}
        mock_resp.raise_for_status.return_value = None
        mock_post.return_value = mock_resp

        out = translate_text("Hello world", source="en", target="es", api_url="https://example.test/translate")
        self.assertEqual(out, "Hola mundo")


if __name__ == "__main__":
    unittest.main()
