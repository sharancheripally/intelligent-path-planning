import unittest
from planner import search
class TestSearch(unittest.TestCase):
    def test_shortest(self):
        self.assertEqual(len(search([[0,0],[0,0]],(0,0),(1,1))),3)
    def test_blocked(self):
        self.assertEqual(search([[0,1],[1,0]],(0,0),(1,1)),[])
if __name__=="__main__": unittest.main()
