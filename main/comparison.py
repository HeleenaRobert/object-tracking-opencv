import cv2
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.helper_functions import *

def run_tracker(tracker_names, video_spec, output_file):
    video_cap = cv2.VideoCapture(video_spec.video_filename)
    if not video_cap.isOpened():
        print("Could not open video")
        sys.exit()

    width = int(video_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(video_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(video_cap.get(cv2.CAP_PROP_FPS))
    resolution_specs = resolution_dict[video_spec.res]
    output_dims = get_output_video_dims(tracker_names, resolution_specs)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video_out = cv2.VideoWriter(output_file, fourcc, fps, output_dims)

    ok, frame = video_cap.read()
    if not ok:
        print("Cannot read video file")
        sys.exit()
    frame = cv2.resize(frame, resolution_specs)

    trackers = get_trackers(tracker_names, tracker_dict)
    initialize_trackers(trackers, frame, video_spec.bbox)

    while True:
        ok, frame = video_cap.read()
        if not ok:
            break
        frame = cv2.resize(frame, resolution_specs)
        result = align_frames(get_tracker_results(trackers, frame, tracker_names))
        video_out.write(result)

    video_cap.release()
    video_out.release()

if __name__ == "__main__":
    video_obj = VideoSpec('./input/race_car.mp4', '480p', (370, 225, 180, 80))
    run_tracker(['BOOSTING', 'CSRT'], video_obj, './output/comparison_output.mp4')
