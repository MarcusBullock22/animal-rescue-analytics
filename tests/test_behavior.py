import os
from unittest import TestCase
from unittest.mock import patch


class ShelterTests(TestCase):
    def test_demo_filters(self):
        with patch.dict(os.environ, {"MONGODB_URI": ""}):
            from app import FILTERS, app, candidates

            self.assertEqual(app.server.test_client().get("/").status_code, 200)
            self.assertEqual(len(candidates("All")), 3)
            for key in FILTERS:
                self.assertIsInstance(candidates(key), list)
