import math
import unittest
from d043 import aim_direction, basis, eye, fov_degrees, local_offset, project_axis, view


class CameraTests(unittest.TestCase):
    def test_axis_order(self):
        self.assertEqual(basis((0, 0, 0, 0)), basis((0, 0, 0, 1)))
        q = (.5, .5, .5, .5)
        self.assertEqual(view((10, 20, 30), (1, 2, 3), q), (18, 27, 9))
        self.assertEqual(basis(q), basis(tuple(-x for x in q)))

    def test_origins(self):
        self.assertEqual(eye((1, 2, 3), (10, 20, 30)), (11, 22, 33))
        self.assertEqual(eye((1, 2, 3), (10, 20, 30), (4, 5, 6)), (5, 7, 9))
        args = (((0,0,-1), (0,1,0), (1,0,0)), (3,4,5), (7,8,9), (10,20,30))
        self.assertEqual(local_offset(*args, 18), (16, -8, 0))
        self.assertEqual(local_offset(*args, 0), (-14, 12, 10))

    def test_projection(self):
        self.assertAlmostEqual(fov_degrees(1), 90)
        self.assertAlmostEqual(fov_degrees(2), 53.13010235)
        self.assertEqual(project_axis(2, 4, 2), 1)
        with self.assertRaises(ValueError):
            fov_degrees(0)

    def test_aim(self):
        for x, y in zip(aim_direction(math.pi/2, 0), (0, 0, -1)):
            self.assertAlmostEqual(x, y)
        self.assertEqual(aim_direction(1, 1, False), (1, 0, 0))
