""" startar själva jämförelsen"""
from tools.video_handler import get_video_info
from tools.video_handler import get_frames
from tools.video_handler import save_frames

# --- PREP ---

# om frames inte finns, öppna originalvideo och hämta info
# bestäm de frame index som ska användas
# spara frames
# frame_vis - visa de frames jag ska annotera
# (annotera med Label Studio)

# --- PROGRAM ---
# bestäm med tangent att 
# - köra modell, 
# - visa frames, 
# - utvärdera

# kör modeller
# performance - mäter körningen

# mediapipe_pose

# frame_vis - visa frames och keypoints

# evaluation - jämför modellens keypoints med mina


# test
if __name__ == "__main__":
    info = get_video_info("data/input/sample.mp4")
    print(info)
    frames = get_frames("data/input/sample.mp4", [1, 50, 100])
    for index, frame in frames.items():
        print(index, frame.shape)
    frames = get_frames("data/input/sample.mp4", [0, 50, 100])
    save_frames(frames, "data/frames")
