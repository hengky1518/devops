import unittest
from unittest.mock import patch

import app as guestbook


class GuestbookTest(unittest.TestCase):
    def setUp(self):
        settings = patch.multiple(
            guestbook,
            REDIS_HOST=None,
            redis_client=None,
            _memory_entries=[],
            _memory_visits=0,
        )
        settings.start()
        self.addCleanup(settings.stop)
        self.client = guestbook.app.test_client()

    def test_health(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_add_and_read(self):
        response = self.client.post(
            "/add", data={"name": "student", "message": "hello"}
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers["Location"], "/")

        response = self.client.get("/api/entries")
        self.assertEqual(response.status_code, 200)
        entries = response.get_json()
        self.assertEqual(entries["count"], 1)
        self.assertEqual(entries["entries"][0]["name"], "student")
        self.assertEqual(entries["entries"][0]["message"], "hello")
