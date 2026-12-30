import sys,unittest; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'cad'))
import pages,rig
class Rig(unittest.TestCase):
    def test_nothing_overlaps_or_leaves_the_space(self): self.assertEqual((rig.K.overlaps(rig.P),rig.K.outside(rig.P,(0,1.25,0),(78,24.25,26))),([],[]))
    def test_the_fork_reaches_everything_without_a_hit(self): self.assertEqual(rig.motion(),[])
    def test_every_drawn_part_has_a_page(self): self.assertEqual(pages.problems(),[])
    def test_the_shake_model_matches_the_textbook_beam(self):
        try: import shake
        except ImportError: self.skipTest("needs numpy")
        shake.selftest()
    def test_a_part_without_a_page_is_found(self):
        rig.P.append(dict(rig.P[0],g='mystery'))
        try: self.assertEqual(pages.problems(),['no page for mystery'])
        finally: rig.P.pop()
if __name__=='__main__': unittest.main()
