## Filer och mappar

data
- original video
- manual_annotations, mina egna annoteringar

video_handler
- hanterar video och videodata
- väljer ut frames

performance
- beräknar varje modells 
1. Inferenstid, tiden det tog att annotera videon
2. Inferenstid per bildruta
3. FPS, antalet beräknade bildrutor per sekund


# model
model_keypoints
selected_model_keypoints
output_video


## Conda setup

conda env export > system-analysis.yml

conda env create -f system-analysis.yml

conda activate system-analysis

