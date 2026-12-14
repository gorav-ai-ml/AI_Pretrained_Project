
import cv2


class FaceDetection:

    def __init__(self):
        self.camera = None

        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades
            + "haarcascade_frontalface_default.xml"
        )

    def detect_face(self):
        try:
            self.camera = cv2.VideoCapture(0)

            if not self.camera.isOpened():
                return "Camera open nahi ho paya."

            print("AURA: Camera start ho gaya. Q press karke band karein.")

            while True:
                success, frame = self.camera.read()

                if not success:
                    return "Camera se video nahi mil raha."

                gray = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2GRAY
                )

                faces = self.face_cascade.detectMultiScale(
                    gray,
                    scaleFactor=1.2,
                    minNeighbors=5,
                    minSize=(60, 60)
                )

                for (x, y, w, h) in faces:
                    cv2.rectangle(
                        frame,
                        (x, y),
                        (x + w, y + h),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        "Face Detected",
                        (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )

                cv2.imshow("AURA Face Detection", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            return "Face detection session complete."

        except Exception as error:
            return f"Face detection error: {error}"

        finally:
            if self.camera is not None:
                self.camera.release()

            cv2.destroyAllWindows()
