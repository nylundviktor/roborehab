""" startar själva jämförelsen """
import numpy as np
from pathlib import Path

from tools.video_handler import get_video_info, get_frames, save_frames, check_frames_exist

# --- PREP ---

# vars
VIDEO_PATH = "data/input/sample.mp4"
FRAMES_DIR = Path("data/frames") / Path(VIDEO_PATH).stem # Path/ dir / filnamn utan tillägg
FRAMES_PER_VIDEO_SECOND = 1 

# bestäm de frame index som ska sparas och användas
def choose_frame_indices(frame_count, fps, frames_per_second):
    """
    Välj ut frames med ett jämnt tidsintervall.
    Return en list av heltal.
    """
    if fps < 0:
        raise ValueError("fps måste vara över 0.")
    # antal frames mellan varje sparad frame
    step = fps / frames_per_second
    indices = []
    i = 0
    while round(i * step) < frame_count: # repeat så länge current frame är mindre än antalet frames som finns
        indices.append( round(i * step) )
        i += 1
    return indices


def prepare_frames():
    """Välj ut frames och spara dem om de inte finns. Return info och index"""
    info = get_video_info(VIDEO_PATH)
    indices = choose_frame_indices( info["frame_count"], info["fps"], FRAMES_PER_VIDEO_SECOND )

    if check_frames_exist(FRAMES_DIR, indices): # om de angivna framesen inte finns, öppna originalvideo och hämta info
        print(f"Dessa frames finns redan i {FRAMES_DIR}, skippar.")
    else:
        frames = get_frames(VIDEO_PATH, indices)
        save_frames(frames, FRAMES_DIR) # spara frames, spara över dem som redan finns
        print(f"Sparade {len(frames)} st frames i {FRAMES_DIR}")

    return info, indices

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
    info, indices = prepare_frames()
    print(indices)
