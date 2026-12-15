""" startar själva jämförelsen"""
from tools.video_handler import get_video_info
from tools.video_handler import get_frames
from tools.video_handler import save_frames
from tools.frame_visualizer import show_frame
from tools.frame_visualizer import draw_keypoints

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
    frames = get_frames("data/input/sample.mp4", [0, 50, 100])
    for frame in frames:
        show_frame(frames[frame])
    save_frames(frames, "data/frames")
    frames = get_frames("data/input/sample.mp4", [50])
    points = [(640, 360), (700, 400), None, (500, 300)]

    image = draw_keypoints(frames[50], points)
    show_frame(image, "Test")
