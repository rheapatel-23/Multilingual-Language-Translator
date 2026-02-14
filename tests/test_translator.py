import unittest
from unittest.mock import patch, Mock
import requests

from translator.api import translate_text


class TranslateTests(unittest.TestCase):
    @patch("requests.get")
    def test_translate_text_mymemory_success(self, mock_get):
        # Mock successful MyMemory response
        mock_resp = Mock()
        mock_resp.json.return_value = {
            "responseData": {"translatedText": "Hola mundo"},
            "responseStatus": 200
        }
        mock_resp.raise_for_status.return_value = None
        mock_get.return_value = mock_resp

        # Test standard translation
        out = translate_text("Hello world", source="en", target="es")
        self.assertEqual(out, "Hola mundo")
        
        # Verify correct params were sent to MyMemory
        args, kwargs = mock_get.call_args
        params = kwargs.get('params', {})
        self.assertEqual(params['langpair'], "en|es")
        self.assertEqual(params['q'], "Hello world")

    @patch("requests.get")
    def test_translate_text_autodetect(self, mock_get):
        mock_resp = Mock()
        mock_resp.json.return_value = {
            "responseData": {"translatedText": "Guten Tag"},
            "responseStatus": 200
        }
        mock_resp.raise_for_status.return_value = None
        mock_get.return_value = mock_resp

        # Test autodetect
        translate_text("Hello", source="auto", target="de")
        
        # Verify 'autodetect|target' format
        _, kwargs = mock_get.call_args
        self.assertEqual(kwargs['params']['langpair'], "autodetect|de")


if __name__ == "__main__":
    unittest.main()
