from django.test import TestCase
from django.urls import reverse


class PageTests(TestCase):
    def test_all_main_pages_load(self):
        page_names = [
            "home",
            "about",
            "projects",
            "project_details",
            "skills",
            "resume",
            "contact",
        ]

        for page_name in page_names:
            with self.subTest(page=page_name):
                response = self.client.get(reverse(page_name))
                self.assertEqual(response.status_code, 200)
