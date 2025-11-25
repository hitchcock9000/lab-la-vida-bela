import cv2
import mediapipe as mp
import math

"""
2. Contar dedos levantados
Detecta cuántos dedos están arriba (usa la posición Y de las puntas: 4, 8, 12, 16, 20).
Muestra el número en pantalla: "Dedos: 3"
"""

# CAM SETUP
CAP= cv2.VideoCapture(0)                    # 0 means default camera

# HAND DETECTION MODEL
mp_hands= mp.solutions.hands
mp_draw= mp.solutions.drawing_utils
hands= mp_hands.Hands(
  max_num_hands= 1,
  min_detection_confidence= 0.7,
  min_tracking_confidence= 0.5
)

# TIMES FOR FPS CALCULATION
c_time= 0
p_time= 0

# FINGERS TIP IDS
TIP_IDS= [4, 8, 12, 16, 20]                  # Thumb, Index, Middle, Ring, Pinky

# FINGERS UP DISTANCES
FINGER_UP_THRESHOLD= 35                      # Distance in pixels to consider a finger up

#PICK COLORS
tip_color= (95, 0, 220)                      # PINK
fps_color= (0, 0, 255)                       # RED

# MAIN LOOP
while True:
  sucess, img= CAP.read()
  if not sucess:
    break

  # MIRROR IMAGE CORRECTION
  img= cv2.flip(img, 1)
  h, w, c= img.shape                         # Height, Width, Channels
  
  # RGB CONVERSION
  img_RGB= cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
  result= hands.process(img_RGB)

  """
  FINGERS UP DETECTION

  FINGERS_UP          : 1 for up, 0 for down
  THUMB               : x1, y1
  INDEX               : x2, y2
  MIDDLE              : x3, y3
  RING                : x4, y4
  PINKY               : x5, y5
  """
  x1, y1= 0, 0
  x2, y2= 0, 0
  x3, y3= 0, 0
  x4, y4= 0, 0
  x5, y5= 0, 0

  fingers_up= []

  if result.multi_hand_landmarks:
    for hand_landmarks in result.multi_hand_landmarks:
      # LANDRMARKS DRAWING
      mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

      # TIP COORDINATES
      TIP_IDS= [4, 8, 12, 16, 20]
      finger_tips= []
      for tip_id in TIP_IDS:
          lm= hand_landmarks.landmark[tip_id]
          x, y= int(lm.x*w), int(lm.y*h)
          finger_tips.append((x, y))
      #print(finger_tips)

      # TIP CIRCLE DRAWING
      for i, (x, y) in enumerate(finger_tips):
        cv2.circle(img, (x, y),
                   8, (tip_color), 2)
        

      # FINGERS UP DETECTION
      """
      THUMB           : TIP[4] JOINT[2]
      INDEX           : TIP[8] JOINT[6]
      MIDDLE          : TIP[12] JOINT[10]
      RING            : TIP[16] JOINT[14]
      PINKY           : TIP[20] JOINT[18]
      """
      # THUMB thumb_tip/joint_y
      tty, tjy= hand_landmarks.landmark[4].x *h,  hand_landmarks.landmark[2].x *h
      fingers_up.append(True) if tty < tjy - FINGER_UP_THRESHOLD else fingers_up.append(False)

      # INDEX index_tip/joint_y
      ity, ijy= hand_landmarks.landmark[8].y*h, hand_landmarks.landmark[6].y*h
      fingers_up.append(True) if ity < ijy - FINGER_UP_THRESHOLD else fingers_up.append(False)

      # MIDDLE middle_tip/joint_y
      mty, mtj= hand_landmarks.landmark[12].y*h, hand_landmarks.landmark[10].y*h
      fingers_up.append(True) if mty < mtj - FINGER_UP_THRESHOLD else fingers_up.append(False)

      # RING ring_tip/joint_y
      rty, rjy= hand_landmarks.landmark[16].y*h, hand_landmarks.landmark[14].y*h
      fingers_up.append(True) if rty < rjy - FINGER_UP_THRESHOLD else fingers_up.append(False)

      # PINKY pinky_tip/joint_y
      pty, pjy= hand_landmarks.landmark[20].y*h, hand_landmarks.landmark[18].y*h
      fingers_up.append(True) if pty < pjy - FINGER_UP_THRESHOLD else fingers_up.append(False)

      print(fingers_up)

  # FPS CALCULATION
  c_time= cv2.getTickCount()
  fps= cv2.getTickFrequency() / (c_time - p_time)
  p_time= c_time

  fps_text = f"FPS: {int(fps)}"
  fps_position = (10, 30)
  fps_font = cv2.FONT_HERSHEY_COMPLEX
  fps_font_scale = 1
  fps_thickness = 2

  cv2.putText(
    img,
    fps_text,
    fps_position,
    fps_font,
    fps_font_scale,
    fps_color,
    fps_thickness,
    cv2.LINE_AA
    )
  

  cv2.imshow("Image", img)
  if cv2.waitKey(1) & 0xFF== ord('q'):
    break