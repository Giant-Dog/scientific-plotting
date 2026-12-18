"""Run from any directory. Works on generated data only."""
from pathlib import Path
import sys
import tempfile
import unittest
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from gallery import render,comparison
from paper import statistics,decisions,fields,three_rules,style


class Cases(unittest.TestCase):
    def tearDown(self):
        plt.close('all')

    def test_denominators(self):
        a=np.array([[0,0,1,1,1],[1,0,1,0,1]])
        np.testing.assert_allclose(statistics(a)[:,0],[.5,1/3,.6])
        for bad in [np.zeros((2,5)),[[0,1],[1,np.nan]]]:
            with self.assertRaises(ValueError):
                statistics(bad)

    def test_timing(self):
        with self.assertRaises(ValueError):
            decisions([[0,1,0,0]]*4,.5,4)
        s=np.array([[0,0,1,1,1,1,0,0]]*2+[[0,0,0,0,1,1,1,1],[1]*8])
        with style():
            f=decisions(s,.5,4)
            self.assertEqual(f.axes[0].get_xlim(),(0,2))
            self.assertEqual(f.axes[1].containers[-1][0].get_height(),.5)

    def test_print_gap(self):
        with style():
            f=comparison(np.ones((2,3,4)))
            for ax in f.axes:
                a,b=[v[0] for v in ax.containers[:2]]
                gap=b.get_x()-a.get_x()-a.get_width()
                self.assertGreater(gap*ax.bbox.width/4.08*72/f.dpi-a.get_linewidth(),1)

    def test_scale(self):
        data=np.arange(60).reshape(3,4,5)
        with style():
            f=fields(data,[0,5,0,4],list('ABC'),(5,52))
            for ax,z in zip(f.axes,data):
                im=ax.images[0]
                self.assertEqual(im.get_clim(),(5,52))
                self.assertEqual(im.origin,'lower')
                np.testing.assert_array_equal(im.get_array(),z)

    def test_rules(self):
        ax=plt.subplots()[1]
        three_rules(ax,['A','B'],[['1','2']],[.5,.5])
        self.assertEqual([l.get_linewidth() for l in ax.lines],[1.5,.75,1.5])

    def test_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            a,b=Path(tmp)/'a',Path(tmp)/'b'
            render(a,['png','pdf','svg'])
            render(b,['png'])
            self.assertEqual(len(list(a.glob('*.png'))),7)
            for x in a.glob('*.png'):
                self.assertTrue(x.with_suffix('.pdf').read_bytes().startswith(b'%PDF'))
                self.assertIn('<svg',x.with_suffix('.svg').read_text('utf8'))
                with Image.open(x) as one, Image.open(b/x.name) as two:
                    self.assertEqual(one.size,two.size)
                    self.assertEqual(one.tobytes(),two.tobytes())


if __name__=='__main__':
    unittest.main(verbosity=2)
