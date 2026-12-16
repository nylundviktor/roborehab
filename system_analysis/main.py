""" startar själva jämförelsen """
from pathlib import Path

from tools.video_handler import get_video_info, get_frames, save_frames, check_frames_exist, load_saved_frames
from tools.frame_visualizer import show_frame
from tools.utils import save_json

# vars
VIDEO_PATH = "data/input/sample.mp4"
FRAMES_DIR = Path("data/frames") / Path(VIDEO_PATH).stem # Path/ dir / filnamn utan tillägg
RESULTS_DIR = Path("data/results") / Path(VIDEO_PATH).stem
FRAMES_PER_VIDEO_SECOND = 1 

# bestäm de frame index som ska sparas och användas
def choose_frame_indices(frame_count, fps, frames_per_second):
    """
    Välj ut frames med ett jämnt tidsintervall.
    Return en list av heltal.
    """
    if fps <= 0:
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

    if check_frames_exist(FRAMES_DIR, indices): 
        print(f"Dessa frames finns redan i {FRAMES_DIR}, skippar.")
    else: # om de angivna framesen inte finns, öppna originalvideo och hämta info
        frames = get_frames(VIDEO_PATH, indices)
        save_frames(frames, FRAMES_DIR) # spara frames, spara över dem som redan finns
        print(f"Sparade {len(frames)} st frames i {FRAMES_DIR}")

    return info, indices

# --- MAIN ---

if __name__ == "__main__":

    # --- PREP ---

    info, indices = prepare_frames()
    """save_json(
        {
            "video_path": VIDEO_PATH,   # the video
            "video_info": info,         # its info (res, fps, frame count, length)
            "frames_per_second": FRAMES_PER_VIDEO_SECOND, # how many frames per sec
            "frame_indices": indices,   # chosen frames
        }, RESULTS_DIR / "prep_info.json")
    """
    print(indices)

    # visa de frames jag ska annotera
    # (annotera med Label Studio)
    frames = load_saved_frames(FRAMES_DIR, indices)
    for index, frame in frames.items():
        show_frame(frame, f"Frame {index}")

  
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
