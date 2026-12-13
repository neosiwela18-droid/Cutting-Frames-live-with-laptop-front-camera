# Cutting-Frames-live-with-laptop-front-camera

This script captures frames from your laptop's front camera and saves one image per second to a local folder. It uses OpenCV to open the webcam, checks for errors, then loops continuously: reading a frame, saving it as frame_0001.jpg, frame_0002.jpg, and so on, while showing a live preview. Pressing q stops the loop, releases the camera, and closes the preview window.
