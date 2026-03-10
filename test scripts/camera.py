import cv2
import libcamera
import numpy as np

camera_manager = libcamera.CameraManager()

camera_config = camera_manager.configurations()[0]

camera = camera_manager.create_camera(camera_config)

camera.open()

while True:
	
	buffer = camera.capture()
	frame_data = np.frombuffer(buffer.data, dtype=np.uint8)
	frame = cv2.imdecode(frame_data,cv2.IMREAD_COLOR)

	cv2.imshow('kamera', frame)

	if cv2.waitKey(1) & 0xFF == ord('q'):
		break

camera.close()
cv2.destroyAllWindows()
