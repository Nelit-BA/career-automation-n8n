from unittest import TestCase
from monitor_demo import process, POSTS

class MonitorDemoTests(TestCase):
    def test_select_and_skip(self):
        result = process(POSTS, {POSTS[2].url})
        self.assertEqual(len(result["saved"]), 1)
        self.assertEqual(result["excluded"], [POSTS[1].url])
        self.assertEqual(result["duplicates"], [POSTS[2].url])
        self.assertEqual(len(result["simulated_alerts"]), 1)

    def test_repeated_input(self):
        result = process([POSTS[0], POSTS[0]], set())
        self.assertEqual(len(result["saved"]), 1)
        self.assertEqual(len(result["duplicates"]), 1)
