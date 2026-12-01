import unittest
from security import detect, DEMO
class SecurityTests(unittest.TestCase):
    def test_alert(self): self.assertEqual(len(detect(DEMO)),1)
    def test_window(self): self.assertEqual(detect(DEMO,window=5),[])
    def test_allowed(self): self.assertEqual(detect([dict(e,action='allowed') for e in DEMO]),[])
