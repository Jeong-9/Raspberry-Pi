import cv2
from flask import Flask, render_template, Response

app = Flask(__name__)

def generate_frames():
    cap = cv2.VideoCapture(0)
    print("### Flask: VideoCapture 생성, isOpened =", cap.isOpened())

    if not cap.isOpened():
        print("### Flask: /dev/video0 open 실패")
        return

    while True:
        success, frame = cap.read()
        if not success:
            print("### Flask: frame read 실패")
            break

        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            print("### Flask: imencode 실패")
            continue

        frame_bytes = buffer.tobytes()
        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n'
        )

    cap.release()
    print("### Flask: cap.release() 호출")

@app.route('/')
def index():
    return """
    <h1>Flask 서버 연결 성공</h1>
    <p><a href="/test">/test 페이지 이동</a></p>
    <p><a href="/video_feed">/video_feed 직접 열기</a></p>
    """

@app.route('/test')
def test():
    return "test 페이지 정상 응답"

@app.route('/video_feed')
def video_feed():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
