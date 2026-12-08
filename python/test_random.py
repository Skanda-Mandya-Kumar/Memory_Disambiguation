import random,unittest
from operation import Op
from engine import Engine
from reference import execute
class RandomTests(unittest.TestCase):
    def test_random(self):
        r=random.Random(42)
        for _ in range(50):
            t=[]
            for i in range(100):
                n=r.choice([1,2,4,8]);t.append(Op(i%12*4,r.choice(["L","S"]),r.randrange(16),n,r.randrange(1<<(8*n)),r.randrange(8),r.randrange(8)))
            for mode in ("conservative","aggressive","counter","storeset"):
                self.assertEqual(Engine(mode,4,16).run(t),execute(t))
if __name__=="__main__":unittest.main()
