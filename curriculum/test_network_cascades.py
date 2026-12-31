import unittest

from network_cascades import PATH, STAR, size_counts


class CascadeLabTest(unittest.TestCase):
    def test_path_end(self):
        self.assertEqual(size_counts(PATH, 0), {1: 2, 2: 1, 4: 1})

    def test_path_interior(self):
        self.assertEqual(size_counts(PATH, 1), {2: 1, 4: 1})

    def test_star_seeds(self):
        self.assertEqual(size_counts(STAR, 1), {1: 2, 4: 1})
        self.assertEqual(size_counts(STAR, 0), {4: 1})
