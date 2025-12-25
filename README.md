# AI-assisted Vehicle Identification from CCTV Images

This project is an AI-assisted system designed to extract useful vehicle-related leads from CCTV images.  
It focuses on identifying vehicle type, estimating vehicle color, and providing a confidence score to assist investigations such as hit-and-run cases.

This system is *assistive*, not autonomous, and is built with real-world constraints and ethical considerations in mind.

# Problem Statement

In many road accident and hit-and-run cases, CCTV footage is available but manually analyzing it is time-consuming and error-prone.  
This project aims to **reduce investigation time** by automatically extracting basic vehicle attributes from CCTV images.

# What This Project Does

1)Detects vehicle type:
  - Car
  - Motorcycle
  - Bus
  - Truck
2) Estimates vehicle color (coarse categories).
3) Displays detection confidence score.
4) Provides a professional web interface with:
  - Landing page
  - Sticky navigation
  - Scroll-based animations
  - Clean card-based layout

# What This Project Does NOT Do

1)Number plate recognition.
2) Face recognition.
3) Real-time CCTV streaming.
4) Access police or government databases.
5) Make legal or investigative decisions.

# System Design Overview

1. User uploads a CCTV image through the web interface.
2. YOLOv8 detects vehicles in the image.
3. The highest-confidence vehicle is selected.
4. OpenCV-based logic estimates the vehicle color.
5. Results are displayed with confidence indicators.

# Tech Stack
1)Backend
  - Python
  - Flask
2)Computer Vision
  - YOLOv8 (Ultralytics)
  - OpenCV
3)Frontend
  - HTML
  - CSS
  - JavaScript
4)Other
  - Git & GitHub

# Ethical Considerations

1) All outputs are *estimates*, not facts.
2) Designed to assist human judgment, not replace it.
3) Acknowledges limitations of CCTV footage such as:
  - Lighting variation
  - Camera angle
  - Image quality
4) Avoids overclaiming accuracy or automation.

# Limitations

1) Color estimation may vary due to lighting and reflections.
2) Performance depends on CCTV image quality.
3) Single-frame analysis only (no video tracking).
4) Pretrained models used (no custom training).

# How to Run the Project

In Command Prompt
git clone https://github.com/Sai4Nandhan/ai-vehicle-identification-cctv.git
cd ai-vehicle-identification-cctv
pip install -r requirements.txt
python app.py
