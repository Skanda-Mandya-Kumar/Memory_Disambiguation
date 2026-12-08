import unittest
from storeset import StoreSets
class Test(unittest.TestCase):
    def test_merge(self):
        s=StoreSets();s.train(4,8);s.train(12,16);s.train(4,16)
        s.rebuild([(1,8),(2,16)])
        self.assertEqual(s.dependency(12),2)
        s.clear();self.assertIsNone(s.dependency(12))
if __name__=="__main__":unittest.main()
