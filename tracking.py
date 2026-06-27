import cv2

video_path="Car.mp4"
cap=cv2.VideoCapture(video_path)  # Capture video from the specified file

tracker=cv2.TrackerCSRT_create()  # Create a CSRT tracker object

ret,frame=cap.read()  # Read the first frame from the video

if not ret:
    print("video is not available")
    exit()


bbox=cv2.selectROI("tracking",frame)  # Allow the user to select a region of interest (ROI) for tracking
tracker.init(frame,bbox)  # Initialize the tracker with the selected ROI



while True:
    ret,frame=cap.read()

    if not ret:
        break
    
    success,bbox=tracker.update(frame)  # Update the tracker with the current frame

    if success:
       x=int(bbox[0])
       y=int(bbox[1])
       w=int(bbox[2])
       h=int(bbox[3])

       cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)

       cv2.putText(frame,"Tracking Started",(50,50),cv2.FONT_HERSHEY_SCRIPT_COMPLEX,1,(0,0,0),2)

    else:
        cv2.putText(frame,"Tracking Lost",(50,50),cv2.FONT_HERSHEY_SCRIPT_COMPLEX,1,(0,0,255),2)

    cv2.imshow('my jet project',frame)

    key=cv2.waitKey(1)
    if key==27:  # Exit the loop if the 'Esc' key is pressed
        break   

cap.release()  # Release the video capture object
cv2.destroyAllWindows()  # Close all OpenCV windows