import unittest

from lab_la_vida_bela.finger_counter import (
    count_raised_fingers,
    total_raised_fingers,
)


class FingerCounterTests(unittest.TestCase):
    def make_default_landmarks(self):
        return [(100, 200) for _ in range(21)]

    def test_counts_all_fingers_down_for_right_hand(self):
        landmarks = self.make_default_landmarks()
        landmarks[4] = (110, 200)
        landmarks[2] = (100, 200)
        landmarks[8] = (100, 200)
        landmarks[6] = (100, 180)
        landmarks[12] = (100, 200)
        landmarks[10] = (100, 180)
        landmarks[16] = (100, 200)
        landmarks[14] = (100, 180)
        landmarks[20] = (100, 200)
        landmarks[18] = (100, 180)

        self.assertEqual(
            count_raised_fingers(landmarks, "Right", threshold=15),
            [False, False, False, False, False],
        )
        self.assertEqual(total_raised_fingers(landmarks, "Right", threshold=15), 0)

    def test_counts_index_finger_up_for_right_hand(self):
        landmarks = self.make_default_landmarks()
        landmarks[4] = (110, 200)
        landmarks[2] = (100, 200)
        landmarks[8] = (100, 120)
        landmarks[6] = (100, 180)

        self.assertEqual(
            count_raised_fingers(landmarks, "Right", threshold=15),
            [False, True, False, False, False],
        )
        self.assertEqual(total_raised_fingers(landmarks, "Right", threshold=15), 1)

    def test_counts_thumb_up_for_left_hand(self):
        landmarks = self.make_default_landmarks()
        landmarks[4] = (150, 200)
        landmarks[2] = (100, 200)

        self.assertEqual(
            count_raised_fingers(landmarks, "Left", threshold=15),
            [True, False, False, False, False],
        )

    def test_counts_thumb_up_for_mirrored_right_hand(self):
        landmarks = self.make_default_landmarks()
        landmarks[4] = (150, 200)
        landmarks[2] = (100, 200)

        self.assertEqual(
            count_raised_fingers(landmarks, "Right", threshold=15, mirrored=True),
            [True, False, False, False, False],
        )

    def test_rejects_unexpected_landmark_count(self):
        with self.assertRaises(ValueError):
            count_raised_fingers([(0, 0)] * 20, "Right")

    def test_rejects_invalid_handedness(self):
        with self.assertRaises(ValueError):
            count_raised_fingers(self.make_default_landmarks(), "Unknown")


if __name__ == "__main__":
    unittest.main()
