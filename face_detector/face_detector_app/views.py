import cv2
from django.http import StreamingHttpResponse
from django.views.generic import View

def gen_frames():
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    cap = cv2.VideoCapture(0)
    while True:
        success, frame = cap.read()
        if not success:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 5)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

class VideoFeedView(View):
    def get(self, request, *args, **kwargs):
        return StreamingHttpResponse(
            gen_frames(),
            content_type='multipart/x-mixed-replace; boundary=frame'
        )

class IndexView(TemplateView):
    template_name = 'face_detector_app/index.html'
