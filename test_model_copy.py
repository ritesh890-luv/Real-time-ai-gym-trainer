
import mediapipe as mp

model_path = r"C:\FitAI_Test\pose_landmarker_full.task"

try:
    options = mp.tasks.vision.PoseLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(
            model_asset_path=model_path
        ),
        running_mode=mp.tasks.vision.RunningMode.VIDEO
    )

    landmarker = mp.tasks.vision.PoseLandmarker.create_from_options(
        options
    )

    print("SUCCESS: Model loaded from C drive!")
    landmarker.close()

except Exception as e:
    print("FAILED:", repr(e))
