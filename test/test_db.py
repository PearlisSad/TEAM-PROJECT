from app import *
import unittest

class TestStringMethods(unittest.TestCase):
    
    def test_get_data(self):
        with app.app_context():
            print(db.query)

if __name__ == '__main__':
    unittest.main()