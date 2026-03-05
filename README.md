# Posture Analysis with Mediapipe

	-This project is a real-time posture analysis system using Python, OpenCV, and Mediapipe. It detects body landmarks from a webcam feed and calculates angles and ratios to determine 	-whether a person is standing or sitting, as well as the alignment of the neck, shoulders, and torso.

## Features

	-Real-time detection of body landmarks using Mediapipe Pose.
	-Calculation of thigh angles and leg ratios to determine posture.
	-Neck, shoulder, and torso alignment checks.
	-Visual feedback with lines and points drawn on the body.
	-Informative overlay displaying posture data.

## Requirements

	-Python 3.8 or higher
	-OpenCV (opencv-python)
	-Mediapipe (mediapipe)
	-Numpy (numpy)

	-You can install the required packages with:
		```bash
		pip install opencv-python mediapipe numpy

## Usage
	
	1. Clone this repository:
		```bash
		git clone https://github.com/<your-username>/posture-analysis.git
		cd posture-analysis

	2. Run the script:
		```bash
		python posture_analysis.py

	3. A window will open showing your webcam feed with:
		-Body landmarks
		-Lines connecting key joints
		-Posture information (standing/sitting, neck tilt, shoulder slope, torso alignment)
		-Press q to exit the program.

## How It Works

	-The system captures webcam frames with OpenCV.
	-Mediapipe Pose detects key body landmarks.
	-Angles and distances are calculated between landmarks:
		-Thigh angle between hip, knee, and a vertical reference.
		-Leg ratio between tibia and femur lengths.
		-Neck tilt relative to vertical reference.
		-Torso alignment between hip center and neck.
	-Based on these metrics, it determines if the person is standing, sitting, or unknown.
	-Results are displayed in real-time on the video feed.

## Visual Output

	-Yellow line: Ideal vertical reference for the torso.
	-Cyan line: Actual torso line from hip center to neck.
	-Green and blue lines: Left leg segments (hip→knee, knee→ankle).
	-Red circle: Neck position.
	-Other landmarks: Visualized by Mediapipe.

## License
	
	-This project is open-source and free to use under the MIT License.