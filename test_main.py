import unittest
from main import pencapaian
class T(unittest.TestCase):
    def test_target(self): self.assertEqual(pencapaian(10000000,6000000,4),(60.0,4000000,1000000))
if __name__=="__main__": unittest.main()
