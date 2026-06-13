import easyocr
import re

reader = easyocr.Reader(['en'])


def scan_image(image_path):

    results = reader.readtext(image_path)

    extracted_text = ""

    for item in results:
        extracted_text += item[1] + " "

    print("\nOCR TEXT:")
    print(extracted_text)

    detected = []

    risk_score = 0

    # EMAIL
    if "@" in extracted_text:
        detected.append("Email")
        risk_score += 20

    # PHONE NUMBER
    digits = re.findall(r'\d+', extracted_text)

    for num in digits:

        if len(num) == 10:
            detected.append("Phone Number")
            risk_score += 20
            break

        if len(num) == 12 and num.startswith("91"):
            detected.append("Phone Number")
            risk_score += 20
            break

    # OTP
    otp_match = re.search(r'\b\d{4,8}\b', extracted_text)

    if otp_match:
        detected.append("OTP")
        risk_score += 10

    # PAN

    pan_pattern = r'[A-Z]{5}[0-9]{4}[A-Z]'

    if re.search(
        pan_pattern,
        extracted_text
    ):
        detected.append("PAN")
        risk_score += 20

    # Aadhaar

    aadhaar_pattern = r'\b\d{4}\s?\d{4}\s?\d{4}\b'

    if re.search(
        aadhaar_pattern,
        extracted_text
    ):
        detected.append("Aadhaar")
        risk_score += 20

    # Credit Card

    card_pattern = r'\b(?:\d[ -]*?){13,16}\b'

    if re.search(
        card_pattern,
        extracted_text
    ):
        detected.append("Credit Card")
        risk_score += 30

    # Password Detection

    if (
        "password" in extracted_text.lower()
        or "passwd" in extracted_text.lower()
    ):

        detected.append("Password")
        risk_score += 30

    # UPI Detection

    upi_pattern = r'[\w.-]+@(?:upi|paytm|ybl|oksbi|okicici)'

    if re.search(
        upi_pattern,
        extracted_text,
        re.IGNORECASE
    ):
        detected.append("UPI ID")
        risk_score += 20

    # Confidence Score

    confidence = 90

    if len(detected) >= 3:
        confidence = 95

    if len(detected) >= 5:
        confidence = 99

    if risk_score > 100:
        risk_score = 100

    # Risk Level

    if risk_score >= 70:
        risk_level = "HIGH"

    elif risk_score >= 40:
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    return {

        "text": extracted_text,

        "detected": detected,

        "risk_score": risk_score,

        "risk_level": risk_level,

        "confidence": confidence
    }