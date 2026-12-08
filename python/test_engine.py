import unittest
from operation import Op
from engine import Engine
class Test(unittest.TestCase):
    def test_violation(self):
        t=[Op(0,"S",100,value=42,address_delay=4),Op(4,"L",100)]
        for mode in ("conservative","aggressive","counter","storeset"):
            e=Engine(mode);self.assertEqual(e.run(t),{1:42})
            self.assertEqual(e.stats["violations"],int(mode!="conservative"))
    def test_partial(self):
        t=[Op(0,"S",100,4,0x11223344),Op(4,"S",101,1,0xaa),Op(8,"L",100)]
        self.assertEqual(Engine(width=3).run(t),{2:0x1122aa44})
    def test_youngest(self):
        t=[Op(0,"S",100,value=1,address_delay=5),Op(4,"S",100,value=2),Op(8,"L",100)]
        e=Engine(width=3);self.assertEqual(e.run(t),{2:2});self.assertEqual(e.stats["violations"],0)
if __name__=="__main__":unittest.main()
