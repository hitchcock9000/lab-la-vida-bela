from __future__ import annotations

import cv2
import mediapipe as mp

from lab_la_vida_bela.config import DEFAULT_CONFIG, AppConfig
from lab_la_vida_bela.finger_counter import total_raised_fingers

TIP_IDS = (4, 8, 12, 16, 20)
TIP_COLOR = (95, 0, 220)
FPS_COLOR = (0, 0, 255)
COUNT_COLOR = (0, 255, 0)


def main(config: AppConfig = DEFAULT_CONFIG) -> int:
    cap = cv2.VideoCapture(config.camera_index)
    if not cap.isOpened():
        print("Could not open the camera.")
        return 1

    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    hands = mp_hands.Hands(
        max_num_hands=config.max_num_hands,
        min_detection_confidence=config.min_detection_confidence,
        min_tracking_confidence=config.min_tracking_confidence,
    )

    previous_tick = cv2.getTickCount()

    try:
        while True:
            success, image = cap.read()
            if not success:
                break

            image = cv2.flip(image, 1)
            height, width, _ = image.shape
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            result = hands.process(rgb_image)

            finger_count = 0

            if result.multi_hand_landmarks:
                handedness_list = result.multi_handedness or []

                for index, hand_landmarks in enumerate(result.multi_hand_landmarks):
                    mp_draw.draw_landmarks(
                        image,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                    )

                    tip_points = []
                    landmarks_px = []
                    for landmark in hand_landmarks.landmark:
                        x_pos = int(landmark.x * width)
                        y_pos = int(landmark.y * height)
                        landmarks_px.append((x_pos, y_pos))

                    for tip_id in TIP_IDS:
                        tip_points.append(landmarks_px[tip_id])

                    for x_pos, y_pos in tip_points:
                        cv2.circle(image, (x_pos, y_pos), 8, TIP_COLOR, 2)

                    hand_label = "Right"
                    if index < len(handedness_list):
                        hand_label = handedness_list[index].classification[0].label

                    finger_count = total_raised_fingers(
                        landmarks_px,
                        hand_label,
                        config.finger_up_threshold,
                        mirrored=True,
                    )

            current_tick = cv2.getTickCount()
            elapsed = current_tick - previous_tick
            fps = cv2.getTickFrequency() / elapsed if elapsed else 0
            previous_tick = current_tick

            cv2.putText(
                image,
                f"FPS: {int(fps)}",
                (10, 30),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                FPS_COLOR,
                2,
                cv2.LINE_AA,
            )
            cv2.putText(
                image,
                f"Fingers: {finger_count}",
                (10, 70),
                cv2.FONT_HERSHEY_COMPLEX,
                1,
                COUNT_COLOR,
                2,
                cv2.LINE_AA,
            )

            cv2.imshow("Image", image)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        hands.close()
        cap.release()
        cv2.destroyAllWindows()

    return 0
