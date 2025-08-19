#csrt_tracker.py
import cv2
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.helper_functions import *

def main():
    tracker_type = 'MEDIANFLOW'
    tracker = tracker_dict[tracker_type]
    input_video = './input/race_car.mp4'
    output_video = f"./output/medianflow_output.mp4"

    cap = cv2.VideoCapture(input_video)
    ok, frame = cap.read()
    if not ok:
        print("Failed to open video")
        sys.exit()

    bbox = (820, 510, 420, 180)
    tracker.init(frame, bbox)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video, fourcc, 20, (width, height))

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        update_tracker(tracker, frame, tracker_type)
        out.write(frame)

    cap.release()
    out.release()

if __name__ == '__main__':
    main()
