import unittest
import numpy as np
from lab import v5


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=1e-9)


class ChapterV5(unittest.TestCase):
    def test_experiment(self):
        r = v5()
        check(r['rows'], [[0, 1, 1, 1], [1, .8, 0, 0],
                          [2, .16, .16, 0], [3, .128, .128, 0]])


if __name__ == "__main__":
    unittest.main()
