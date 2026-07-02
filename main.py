'''Code : 1'''


# import face_recognition
# import cv2
# import numpy as np
# import csv
# from datetime import datetime


# video_capture = cv2.VideoCapture(0)

# # Load known Faces 
# abc = face_recognition.load_image_file("Faces/abc.jpg")
# abc_encoding = face_recognition.face_encodings(abc)[0]

# xyz = face_recognition.load_image_file("Faces/xyz.jpg")
# xyz_encoding = face_recognition.face_encodings(xyz)[0]

# qrs = face_recognition.load_image_file("Faces/qrs.jpg")
# qrs_encoding = face_recognition.face_encodings(qrs)[0]


# known_face_encodings = [abc_encoding , xyz_encoding , qrs_encoding]
# known_face_names = ["abc" , "xyz" , "qrs"]


# # List of expected Students


# List_Students = known_face_names.copy()



# face_locations = []
# face_encodings = []


# # Get the current Date and Time

# now = datetime.now()
# current_date = now.strftime("%Y-%m-%d")


# f = open(f"{current_date}.csv" , "w+" , newline="")
# lnwriter = csv.writer(f)

# while True:
#     _, frame = video_capture.read()
#     small_frame = cv2.resize(frame , (0,0), fx = 0.25, fy = 0.25)
#     rgb_small_frame = cv2.cvtColor(small_frame , cv2.COLOR_BGR2RGB)


# # Recognize Faces

#     face_locations = face_recognition.face_locations(rgb_small_frame)
#     face_encodings = face_recognition.face_encodings(rgb_small_frame , face_locations)


#     for face_encodings in face_encodings:
#         matches = face_recognition.compare_faces(known_face_encodings , face_encodings)
#         face_distance = face_recognition.face_distance(known_face_encodings , face_encodings)
#         best_match_index = np.argmin(face_distance)
        
#         if (matches[best_match_index]):
#             name = known_face_names[best_match_index]
        
        
#         # Add the text if the Person is Present
#         if List_Students in known_face_names:
#             font = cv2.FONT_HERSHEY_SIMPLEX
#             bottomLeftCornerOfText = (10 , 100)
#             fontScale = 1.5
#             fontColor = (255 , 0, 0)
#             thickness = 3
#             lineType = 2
#             cv2.putText(frame , name + "Present" , bottomLeftCornerOfText , font , fontScale, fontColor , thickness , lineType)
            
            
#             if name in List_Students:
#                 List_Students.remove(name)
#                 current_time = now.strftime("%H:%M:%S")
#                 lnwriter.writerow([name , current_time])
                
                
        
        
#         cv2.imshow("Attendance" , frame)
#         if cv2.waitKey(2) & 0xFF == ord("q"):
#             break
            
            
#     video_capture.release()
#     cv2.destroyAllWindows()
#     f.close()


'''Code : 2'''


# import face_recognition
# import cv2
# import numpy as np
# import csv
# from datetime import datetime

# video_capture = cv2.VideoCapture(0)

# # Load known Faces
# abc = face_recognition.load_image_file("Faces/abc.jpg")
# abc_encoding = face_recognition.face_encodings(abc)[0]

# xyz = face_recognition.load_image_file("Faces/xyz.jpg")
# xyz_encoding = face_recognition.face_encodings(xyz)[0]

# qrs = face_recognition.load_image_file("Faces/qrs.jpg")
# qrs_encoding = face_recognition.face_encodings(qrs)[0]

# known_face_encodings = [abc_encoding, xyz_encoding, qrs_encoding]
# known_face_names = ["abc", "xyz", "qrs"]

# # List of expected Students
# List_Students = known_face_names.copy()

# face_locations = []
# face_encodings = []

# # Get the current Date
# current_date = datetime.now().strftime("%Y-%m-%d")

# f = open(f"{current_date}.csv", "w+", newline="")
# lnwriter = csv.writer(f)

# while True:
#     _, frame = video_capture.read()
#     small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
#     rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

#     # Recognize Faces
#     face_locations = face_recognition.face_locations(rgb_small_frame)
#     face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

#     for face_encoding in face_encodings:  # ✅ fixed loop variable
#         matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
#         face_distance = face_recognition.face_distance(known_face_encodings, face_encoding)
#         best_match_index = np.argmin(face_distance)

#         if matches[best_match_index]:
#             name = known_face_names[best_match_index]

#             # ✅ Correct check
#             if name in List_Students:
#                 font = cv2.FONT_HERSHEY_SIMPLEX
#                 bottomLeftCornerOfText = (10, 100)
#                 fontScale = 1.5
#                 fontColor = (255, 0, 0)
#                 thickness = 3
#                 lineType = 2
#                 cv2.putText(frame, name + " Present", bottomLeftCornerOfText,
#                             font, fontScale, fontColor, thickness, lineType)

#                 List_Students.remove(name)

#                 # ✅ update time each loop
#                 now = datetime.now()
#                 current_time = now.strftime("%H:%M:%S")
#                 lnwriter.writerow([name, current_time])

#     # Show video feed
#     cv2.imshow("Attendance", frame)

#     # Exit condition
#     if cv2.waitKey(2) & 0xFF == ord("q"):
#         break

# video_capture.release()
# cv2.destroyAllWindows()
# f.close()



'''Code : 3'''

import face_recognition
import cv2
import numpy as np
import csv
from datetime import datetime

video_capture = cv2.VideoCapture(0)

# Load known Faces
# abc = face_recognition.load_image_file("Faces/abc.jpg")
# abc_encoding = face_recognition.face_encodings(abc)[0]

xyz = face_recognition.load_image_file("Faces/xyz.jpg")
xyz_encoding = face_recognition.face_encodings(xyz)[0]

qrs = face_recognition.load_image_file("Faces/qrs.jpg")
qrs_encoding = face_recognition.face_encodings(qrs)[0]

known_face_encodings = [       xyz_encoding, qrs_encoding]
known_face_names = [   "xyz", "qrs"]

# Copy student list
List_Students = known_face_names.copy()

# Create CSV file
current_date = datetime.now().strftime("%Y-%m-%d")
f = open(f"{current_date}.csv", "w+", newline="")
lnwriter = csv.writer(f)

while True:
    ret, frame = video_capture.read()
    if not ret:
        break

    # Resize frame for faster recognition
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # Detect all faces in the frame
    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding, face_location in zip(face_encodings, face_locations):
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        face_distance = face_recognition.face_distance(known_face_encodings, face_encoding)
        best_match_index = np.argmin(face_distance)

        name = "Unknown"

        if matches[best_match_index]:
            name = known_face_names[best_match_index]

            # Mark attendance only once
            if name in List_Students:
                List_Students.remove(name)
                now = datetime.now()
                current_time = now.strftime("%H:%M:%S")
                lnwriter.writerow([name, current_time])

        # Draw rectangle around face
        top, right, bottom, left = [v * 4 for v in face_location]  # scale back up
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)

        # Label with name + status
        cv2.putText(frame, f"{name} Present", (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    # Show video
    cv2.imshow("Attendance System", frame)

    # Quit with 'q'
    if cv2.waitKey(2) & 0xFF == ord("q"):
        break

video_capture.release()
cv2.destroyAllWindows()
f.close()
