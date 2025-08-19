import cv2
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.helper_functions import *

# Set default tracker type
tracker_type = 'BOOSTING'
tracker = tracker_dict[tracker_type]
video_input_file_name = './input/race_car.mp4'
video_output_file_name = f"./output/{os.path.splitext(os.path.basename(video_input_file_name))[0]}_{tracker_type}.mp4"

video_cap = cv2.VideoCapture(video_input_file_name)
ok, frame = video_cap.read()
if not ok:
    print("Could not open video")
    sys.exit()

bbox = (820, 510, 420, 180)
tracker.init(frame, bbox)

width = int(video_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps_write = 20
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video_out = cv2.VideoWriter(video_output_file_name, fourcc, fps_write, (width, height))

while True:
    ok, frame = video_cap.read()
    if not ok:
        break
    update_tracker(tracker, frame, tracker_type)
    video_out.write(frame)

video_cap.release()
video_out.release()