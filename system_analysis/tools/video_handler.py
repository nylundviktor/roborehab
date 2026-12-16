""" Hantera videofiler och relaterat """

from pathlib import Path
import cv2 as cv

def get_frame_path(out_path, index):
    """ Sökväg till en sparad frame. För att spara och kontrollera"""
    return Path(out_path) / f"frame_{index:06d}.png" # give the file the index name with 0s in front


def check_frames_exist(out_path, indices):
    """ True om alla givna frames redan sparats """
    return all( get_frame_path(out_path, index).exists() for index in indices )


def _open_video(video_path):
    """Öppnar videon och kontrollerar. Returnerar cv2-video."""
    # originalvideons sökväg
    video_path = Path(video_path)

    # kolla att den finns
    if not video_path.exists():
        raise FileNotFoundError(f"Hittar ingen video: {video_path}")

    # öppna video, måste vara str
    cap = cv.VideoCapture(str(video_path))
    # kolla att det går
    if not cap.isOpened():
        raise IOError(f"Kan inte öppna videon: {video_path}")

    return cap
    #then CLOSE with cap.release()


def get_video_info(video_path):
    """Hämta info: upplösning, fps, frames, tid"""
    #öppna videon, stäng sedan!!
    cap = _open_video(video_path)
    try:
        fps = cap.get(cv.CAP_PROP_FPS)
        frame_count = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
        if fps > 0:
            duration_s = frame_count / fps
        else:
            duration_s = 0.0
        info = {
            "width": int(cap.get(cv.CAP_PROP_FRAME_WIDTH)),
            "height": int(cap.get(cv.CAP_PROP_FRAME_HEIGHT)),
            "fps": round(fps,4),
            "frame_count" : frame_count,
            "duration_s": round(duration_s, 4)
        }
    finally:
        cap.release() # stänger video

    return info


def get_frames(video_path, indices):
    """Hämta frames med vissa givna index. 
    Tar emot path och list med flera index. 
    Returnerar en dict med index: bild."""
    cap = _open_video(video_path)
    frames = {}
    try:
        for index in indices:
            cap.set(cv.CAP_PROP_POS_FRAMES, index) # hoppa till angiven frame
            ok, frame = cap.read() # läs frame vid given index. ger false/true och en bild
            if not ok:
                raise IOError(f"Kan inte läsa frame {index} från {video_path}")
            frames[index] = frame

    finally:
        cap.release()

    return frames


def save_frames(frames, out_path="data/frames"):
    """Spara frames som bilder. Tar emot dict med index: bild och mapp att spara i."""
    out_path = Path(out_path)
    out_path.mkdir(parents=True, exist_ok=True)

    for index, frame in frames.items():
        file_path = get_frame_path(out_path, index) # give the file the index name with 0s in front
        ok = cv.imwrite(str(file_path), frame) # write the img
        if not ok:
            raise IOError(f"Kan inte spara {file_path}")

# liknar get_frames, men läser från mapp, inte videon själv
def load_saved_frames(frames_dir, indices):
    """Läs sparade frames från mapp. Return dict med index: bild"""
    frames = {}
    for index in indices:
        file_path = get_frame_path(frames_dir, index)
        image = cv.imread( str(file_path) )
        if image is None:
            raise IOError(f"Kan inte läsa {file_path}")
        frames[index] = image

    return frames
