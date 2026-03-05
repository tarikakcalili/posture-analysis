import cv2
import mediapipe as mp
import numpy as np
import math

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

def angle_between(p1, p2, p3):
    a = np.array(p1)
    b = np.array(p2)
    c = np.array(p3)

    ba = a - b
    bc = c - b

    cosine = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
    cosine = np.clip(cosine, -1.0, 1.0)
    return math.degrees(math.acos(cosine))


def draw_info_panel(frame, texts):
    x, y = 10, 25
    for text in texts:
        cv2.putText(frame, text, (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (0, 0, 0), 4, cv2.LINE_AA)
        cv2.putText(frame, text, (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (255, 255, 255), 1, cv2.LINE_AA)
        y += 22


while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb)

    info_texts = []

    if results.pose_landmarks:
        lm = results.pose_landmarks.landmark

        ls = lm[mp_pose.PoseLandmark.LEFT_SHOULDER]
        rs = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER]
        lh = lm[mp_pose.PoseLandmark.LEFT_HIP]
        rh = lm[mp_pose.PoseLandmark.RIGHT_HIP]
        lk = lm[mp_pose.PoseLandmark.LEFT_KNEE]
        la = lm[mp_pose.PoseLandmark.LEFT_ANKLE]
        nose = lm[mp_pose.PoseLandmark.NOSE]

        left_shoulder = (ls.x * w, ls.y * h)
        right_shoulder = (rs.x * w, rs.y * h)
        left_hip = (lh.x * w, lh.y * h)
        right_hip = (rh.x * w, rh.y * h)
        left_knee = (lk.x * w, lk.y * h)
        left_ankle = (la.x * w, la.y * h)
        nose_pt = (nose.x * w, nose.y * h)

        neck = (
            (left_shoulder[0] + right_shoulder[0]) / 2,
            (left_shoulder[1] + right_shoulder[1]) / 2
        )

        hip_center = (
            (left_hip[0] + right_hip[0]) / 2,
            (left_hip[1] + right_hip[1]) / 2
        )

        thigh_angle = angle_between(
            left_knee,
            left_hip,
            (left_hip[0], left_hip[1] - 100)
        )

        femur_len = np.linalg.norm(
            np.array(left_hip) - np.array(left_knee)
        )

        tibia_len = np.linalg.norm(
            np.array(left_knee) - np.array(left_ankle)
        )

        leg_ratio = tibia_len / (femur_len + 1e-6)

        info_texts.append(f"thigh_angle: {thigh_angle:.1f}")
        info_texts.append(f"leg_ratio: {leg_ratio:.2f}")

        if leg_ratio > 1.50:
            posture_state = "Oturuyor"

        elif thigh_angle >= 150:
            posture_state = "Ayakta"

        elif 60 <= thigh_angle <= 120:
            posture_state = "Oturuyor"

        else:
            posture_state = "Bilinmiyor"

        info_texts.append(f"Durum: {posture_state}")

        neck_tilt = angle_between(
            (neck[0], neck[1] - 100),
            neck,
            nose_pt
        )

        info_texts.append(
            f"Boyun: {'Yamuk' if neck_tilt > 15 else 'Normal'} ({neck_tilt:.1f})"
        )

        shoulder_diff = abs(left_shoulder[1] - right_shoulder[1])
        info_texts.append("Omuzlar: Egik" if shoulder_diff > 20 else "Omuzlar: Duz")

        torso_ref = (hip_center[0], hip_center[1] - 100)

        torso_angle = angle_between(
            torso_ref,
            hip_center,
            neck
        )

        info_texts.append("Govde: Egik" if torso_angle > 12 else "Govde: Duz")

        p_hip  = tuple(map(int, hip_center))
        p_ref  = tuple(map(int, torso_ref))
        p_neck = tuple(map(int, neck))

        cv2.line(frame, p_hip, p_ref, (0, 255, 255), 3)  

        cv2.line(frame, p_hip, p_neck, (255, 255, 0), 3)  


        cv2.line(frame, tuple(map(int, left_hip)),
                 tuple(map(int, left_knee)), (0, 255, 0), 4)

        cv2.line(frame, tuple(map(int, left_knee)),
                 tuple(map(int, left_ankle)), (255, 0, 0), 4)

        cv2.circle(frame, tuple(map(int, neck)), 6, (0, 0, 255), -1)
        cv2.circle(frame, tuple(map(int, left_hip)), 6, (255, 0, 0), -1)
        cv2.circle(frame, tuple(map(int, left_knee)), 6, (0, 255, 0), -1)

        mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    draw_info_panel(frame, info_texts)
    cv2.imshow("Postur Analizi - Final", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
