import unittest
import numpy as np
import pandas as pd
from communication import communication_matrix


class ReportTests(unittest.TestCase):
    def test_missing_pairs_are_not_zero(self):
        t = pd.DataFrame({'sender':['A','B'],'receiver':['A','B'],'score':[0.,.4]})
        m,c = communication_matrix(t)
        self.assertEqual(m.loc['A','A'],0)
        self.assertTrue(np.isnan(m.loc['A','B']))
        self.assertFalse(c.loc['A','B'])

    def test_duplicates_are_not_silently_averaged(self):
        t = pd.DataFrame({'sender':['A','A'],'receiver':['B','B'],'score':[.2,.5]})
        with self.assertRaises(ValueError):
            communication_matrix(t)


if __name__ == '__main__':
    unittest.main()
