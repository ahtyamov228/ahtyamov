import unittest
from main import QuoteApp

class TestBasic(unittest.TestCase):

    def test_history_add(self):
        app = QuoteApp.__new__(QuoteApp)
        app.history = []
        app.history.append({"text": "test", "author": "me", "theme": "test"})
        self.assertEqual(len(app.history), 1)

if __name__ == "__main__":
    unittest.main()
