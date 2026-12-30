import unittest
import numpy as np
from demos.models import *

class Examples(unittest.TestCase):
    def test_normalization(self):
        for t,p in [(0,0),(.9,.2),(np.pi,1.2),(np.pi/2,np.pi)]:
            self.assertAlmostEqual(np.linalg.norm(state(t,p)),1)
    def test_equal_z_probabilities(self):
        for p in np.linspace(0,2*np.pi,9):np.testing.assert_allclose(interference(p)[0],[.5,.5],atol=1e-12)
    def test_interference_formula(self):
        for p in np.linspace(0,2*np.pi,21):self.assertAlmostEqual(interference(p)[1][0],np.cos(p/2)**2)
    def test_opposite_phases(self):
        self.assertAlmostEqual(interference(0)[1][0],1)
        self.assertAlmostEqual(interference(np.pi)[1][0],0)
    def test_sensing_bounds(self):
        p=ramsey(np.linspace(-500,500,1001),.015,.015)
        self.assertTrue(np.all((p>=0)&(p<=1)))
    def test_sensing_zero_time(self):
        np.testing.assert_allclose(ramsey([0,10,20],0,.015),1)
    def test_sensing_decay(self):
        self.assertLess(ramsey(0,.015,.015),ramsey(0,.002,.015))
    def test_invalid_sensing(self):
        with self.assertRaises(ValueError):ramsey(0,.1,0)
    def test_kernel_classical_equivalence(self):
        a=np.linspace(-np.pi,np.pi,21)
        np.testing.assert_allclose(kernel(a),classical_kernel(a),atol=1e-12)
    def test_kernel_diagonal_symmetry_psd(self):
        a=np.linspace(0,np.pi,21);k=kernel(a)
        np.testing.assert_allclose(np.diag(k),1,atol=1e-12)
        np.testing.assert_allclose(k,k.T,atol=1e-12)
        self.assertGreaterEqual(np.linalg.eigvalsh(k)[0],-1e-12)
    def test_kernel_orthogonal(self):
        self.assertAlmostEqual(kernel([0,np.pi])[0,1],0)
if __name__=="__main__":unittest.main()
