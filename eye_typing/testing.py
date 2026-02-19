import unittest

import pathlib as pl

from eye_key_1 import *
from eye_key_funcs import *

# unit test case # pyunit
import unittest


class Testing(unittest.TestCase):
    # test function to test equality of two value
    def test_camera(self):
        message = "camera not available"
        print('camera in test', camera)

        self.assertNotEqual(camera, None, message)

    def test_assertIsFile(self):
        path = pl.Path('shape_predictor_68_face_landmarks.dat')

        # if not path:
        #     raise AssertionError("File does not exist: %s" % str(path))
        self.assertEquals((str(path), path.is_file()), (str(path), True))

    def test_keypoints(self):
        a = len(key_points)
        self.assertNotEqual(a, 0, "Key points invalid")

    def test_corners(self):
        l = [(100, 80), (1100, 580), (1100, 80), (100, 580)]
        self.assertListEqual(corners, l, "corners are invalid")

    def test_pupil_corners(self):
        self.assertEqual(len(calibration_cut), 3, "Unable to find pupil corners")

    

unittest.main()

# help(unittest)
