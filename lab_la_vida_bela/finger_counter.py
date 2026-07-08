from __future__ import annotations

from collections.abc import Sequence

THUMB_TIP_ID = 4
THUMB_JOINT_ID = 2
FINGER_TIP_IDS = (8, 12, 16, 20)
FINGER_JOINT_IDS = (6, 10, 14, 18)
EXPECTED_LANDMARKS = 21

Point = tuple[int, int]  # (x, y) pixel coordinates


def normalize_handedness(handedness: str, mirrored: bool = False) -> str:
    """Normalize handedness labels for the coordinate space being evaluated."""
    hand = handedness.lower()
    if hand not in {"left", "right"}:
        raise ValueError("handedness must be 'Left' or 'Right' (case-insensitive).")

    if mirrored:
        return "Left" if hand == "right" else "Right"
    return hand.capitalize()


def count_raised_fingers(
    landmarks: Sequence[Point],
    handedness: str,
    threshold: int = 35,
    mirrored: bool = False,
) -> list[bool]:
    """Return a boolean flag per finger indicating whether it is raised."""
    if len(landmarks) != EXPECTED_LANDMARKS:
        raise ValueError(
            f"Expected {EXPECTED_LANDMARKS} landmarks, got {len(landmarks)}."
        )

    hand = normalize_handedness(handedness, mirrored=mirrored)

    fingers_up: list[bool] = []

    thumb_tip_x = landmarks[THUMB_TIP_ID][0]
    thumb_joint_x = landmarks[THUMB_JOINT_ID][0]
    if hand == "Right":
        thumb_up = thumb_tip_x < thumb_joint_x - threshold
    else:
        thumb_up = thumb_tip_x > thumb_joint_x + threshold
    fingers_up.append(thumb_up)

    for tip_id, joint_id in zip(FINGER_TIP_IDS, FINGER_JOINT_IDS, strict=True):
        tip_y = landmarks[tip_id][1]
        joint_y = landmarks[joint_id][1]
        fingers_up.append(tip_y < joint_y - threshold)

    return fingers_up


def total_raised_fingers(
    landmarks: Sequence[Point],
    handedness: str,
    threshold: int = 35,
    mirrored: bool = False,
) -> int:
    """Return the number of raised fingers for a single hand."""
    return sum(count_raised_fingers(landmarks, handedness, threshold, mirrored))
