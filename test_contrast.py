import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "social-media-studio/scripts"))
from contrast import ratio, revise

class ContrastTests(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(ratio("#000000","#FFFFFF"),21)
        self.assertLess(ratio("#777777","#FFFFFF"),4.5)
        for a,b in [("302133","FAF3E6"),("183B38","F1F4ED"),("521D15","FFF1D5"),("F4F8FF","101B2A")]:
            self.assertGreaterEqual(ratio("#"+a,"#"+b),4.5)

    def test_repair(self):
        src = ":root{--ink:#BBBBBB;--paper:#FAF3E6;}"
        fixed,old,new = revise(src,["#FFFFFF","#302133"],4.5)
        self.assertLess(old,4.5)
        self.assertGreaterEqual(new,4.5)
        self.assertEqual(fixed,src.replace("#BBBBBB","#302133"))
        self.assertEqual(revise(fixed,[],4.5)[0],fixed)
        with self.assertRaises(ValueError):
            revise(src,["#FFFFFF"],4.5)
        with self.assertRaises(ValueError):
            revise(src+src,["#302133"],4.5)

