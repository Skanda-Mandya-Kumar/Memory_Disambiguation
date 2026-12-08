import unittest
from agu import effective_address
from tlb import TLB
from store_buffer import StoreBuffer
from memory import Memory
from cache import CacheTiming
class Test(unittest.TestCase):
    def test_agu(self):self.assertEqual(effective_address(0,-1),0xffffffff)
    def test_tlb(self):
        t=TLB();self.assertEqual(t.translate(0x1001,0,{(0,1):3}),0x3001)
    def test_buffer(self):
        m=Memory();b=StoreBuffer();b.enqueue(0,b'ab');b.enqueue(1,b'c');self.assertEqual(b.read(0,2,m),b'ac');b.drain(m);self.assertEqual(m.read(0,2),b'ab')
    def test_cache(self):
        c=CacheTiming(mshrs=1);self.assertEqual(c.request(0,0),20);self.assertEqual(c.request(1,1),20);self.assertIsNone(c.request(64,1));self.assertEqual(c.request(0,20),21)
if __name__=="__main__":unittest.main()
