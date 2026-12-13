import os 
import cv2 as cv
import time

folder = r'C:\Users\siwel\OneDrive\Documents\MEGA\code\odd\cv2\neo_face'
os.makedirs(folder, exist_ok=True)
capture = cv.VideoCapture(0, cv.CAP_DSHOW)

if not capture.isOpened():
    print('Error 0.1')
    exit()

frame_count = 0      
last = 0    
interval = 1.0
 
while True:
    success, frame = capture.read()
    if not success:
        print('Error 0.2')
        break
    
    current_time = time.time()
    if current_time - last >= interval:
        last = current_time
        frame_count += 1
        file_name = os.path.join(folder, f'frame_{frame_count:04d}.jpg')
        cv.imshow('Live Feed', frame)
        cv.imwrite(file_name, frame)
        print(f'Frame Count: {frame_count}')
        
    if cv.waitKey(1) & 0xFF == ord('q'):
        break
    
capture.release()
cv.destroyAllWindows()
print(f'Done Loading {frame_count} Frames')
