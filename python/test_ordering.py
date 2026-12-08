import unittest
from queues import LoadQueue
from rob import ROB
from fence import can_issue,can_retire_fence
class Test(unittest.TestCase):
    def test_queue(self):
        q=LoadQueue(2);self.assertTrue(q.allocate(1,1));q.allocate(2,2);self.assertFalse(q.allocate(3,3));q.squash(1);self.assertEqual(q.older(3),[(1,1)])
    def test_replay(self):
        r=ROB();a=r.dispatch();b=r.dispatch([a]);c=r.dispatch([b]);r.complete(a,1);r.complete(b,2);r.complete(c,3);self.assertEqual(r.replay(a),{a,b,c});self.assertEqual(r.retire(),[])
    def test_fence(self):
        self.assertFalse(can_issue(3,[2],[]));self.assertFalse(can_retire_fence(2,[],False))
if __name__=="__main__":unittest.main()
