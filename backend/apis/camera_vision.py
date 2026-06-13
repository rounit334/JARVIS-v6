# backend/apis/camera_vision.py
# IRIS Agent - Camera & Vision (Phase 9)

import cv2
import easyocr
import os
import datetime
import numpy as np
from PIL import Image
import requests
import base64
from pathlib import Path

# Lazy load - only when needed
reader = None

def get_reader():
    global reader
    if reader is None:
        reader = easyocr.Reader(['en'], gpu=False)
    return reader
SCREENSHOTS_DIR = Path("E:/JARVIS/screenshots")
SCREENSHOTS_DIR.mkdir(exist_ok=True)

def take_photo():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        return None, "Camera not available"
    ret, frame = cap.read()
    cap.release()
    if not ret:
        return None, "Failed to capture"
    filename = SCREENSHOTS_DIR / f"photo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    cv2.imwrite(str(filename), frame)
    return str(filename), f"Photo saved: {filename.name}"

def scan_qr_code():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        return "Camera not available"
    detector = cv2.QRCodeDetector()
    result = "No QR code detected"
    for _ in range(30):
        ret, frame = cap.read()
        if not ret:
            break
        data, _, _ = detector.detectAndDecode(frame)
        if data:
            result = f"QR Code: {data}"
            break
    cap.release()
    return result

def read_text_from_image(image_path=None):
    if image_path is None:
        path, msg = take_photo()
        if path is None:
            return msg
        image_path = path
    try:
        results = get_reader().readtext(image_path)
        text = " ".join([r[1] for r in results])
        return text if text else "No text found in image"
    except Exception as e:
        return f"OCR error: {e}"

def identify_objects():
    path, msg = take_photo()
    if path is None:
        return msg
    try:
        net = cv2.dnn.readNet(
            cv2.samples.findFile("yolov3.weights", False) or "",
            cv2.samples.findFile("yolov3.cfg", False) or ""
        )
        return f"Photo taken: {Path(path).name} (YOLO not configured - basic detection only)"
    except:
        return f"Photo saved: {Path(path).name} (Object detection needs YOLO setup)"

def scan_business_card():
    path, _ = take_photo()
    if path is None:
        return "Camera not available"
    text = read_text_from_image(path)
    return f"Business Card Text:\n{text}"

def scan_document_to_pdf(image_path=None):
    if image_path is None:
        path, msg = take_photo()
        if path is None:
            return msg
        image_path = path
    try:
        from PIL import Image as PILImage
        img = PILImage.open(image_path)
        pdf_path = str(image_path).replace(".jpg", ".pdf").replace(".png", ".pdf")
        img.save(pdf_path, "PDF")
        return f"Document saved as PDF: {Path(pdf_path).name}"
    except Exception as e:
        return f"PDF conversion error: {e}"

def detect_faces():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        return "Camera not available"
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    ret, frame = cap.read()
    cap.release()
    if not ret:
        return "Failed to capture"
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    count = len(faces) if faces is not None else 0
    filename = SCREENSHOTS_DIR / f"faces_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    for (x, y, w, h) in (faces or []):
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    cv2.imwrite(str(filename), frame)
    return f"Detected {count} face(s). Saved: {filename.name}"

def detect_hand_gesture():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        return "Camera not available"
    ret, frame = cap.read()
    cap.release()
    if not ret:
        return "Failed to capture"
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower = np.array([0, 20, 70])
    upper = np.array([20, 255, 255])
    mask = cv2.inRange(hsv, lower, upper)
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        largest = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(largest)
        if area > 5000:
            return "Hand gesture detected"
    return "No gesture detected"

def generate_image(prompt):
    try:
        url = f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}"
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            filename = SCREENSHOTS_DIR / f"generated_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            with open(filename, 'wb') as f:
                f.write(response.content)
            return f"Image generated: {filename.name}"
        return "Image generation failed"
    except Exception as e:
        return f"Error: {e}"

def handle_vision_command(command):
    cmd = command.lower()
    if "take photo" in cmd or "click photo" in cmd:
        _, msg = take_photo()
        return msg
    elif "scan qr" in cmd or "read qr" in cmd:
        return scan_qr_code()
    elif "read text" in cmd or "ocr" in cmd:
        return read_text_from_image()
    elif "scan business card" in cmd or "business card" in cmd:
        return scan_business_card()
    elif "scan document" in cmd or "document to pdf" in cmd:
        return scan_document_to_pdf()
    elif "detect face" in cmd or "face detection" in cmd:
        return detect_faces()
    elif "gesture" in cmd or "hand gesture" in cmd:
        return detect_hand_gesture()
    elif "generate image" in cmd or "create image" in cmd:
        prompt = cmd.replace("generate image", "").replace("create image", "").strip()
        return generate_image(prompt or "futuristic AI assistant")
    elif "identify" in cmd or "what do you see" in cmd:
        return identify_objects()
    return None