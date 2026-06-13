import cv2
import easyocr
import re

reader = easyocr.Reader(['en'])


def is_sensitive(text):

    if "@" in text:
        return True

    digits = re.sub(r"\D", "", text)

    if len(digits) == 10:
        return True

    if len(digits) == 12 and digits.startswith("91"):
        return True

    if re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text):
        return True

    if re.search(r"\d{4}\s?\d{4}\s?\d{4}", text):
        return True

    if re.search(r"(?:\d[ -]*?){13,16}", text):
        return True

    if "password" in text.lower():
        return True

    if "otp" in text.lower():
        return True

    return False


def blur_sensitive_regions(image_path):

    image = cv2.imread(image_path)

    results = reader.readtext(image_path)

    sensitive_boxes = []

    for detection in results:

        bbox = detection[0]
        text = detection[1]

        print("OCR:", text)

        if is_sensitive(text):

            x_min = int(min(p[0] for p in bbox))
            y_min = int(min(p[1] for p in bbox))

            x_max = int(max(p[0] for p in bbox))
            y_max = int(max(p[1] for p in bbox))

            sensitive_boxes.append(
                [x_min, y_min, x_max, y_max]
            )

    # Blur entire line
    for box in sensitive_boxes:

        x_min, y_min, x_max, y_max = box

        line_height = y_max - y_min

        y_min = max(0, y_min - 10)
        y_max = min(
            image.shape[0],
            y_max + 10
        )

        x_min = 0
        x_max = image.shape[1]

        roi = image[
            y_min:y_max,
            x_min:x_max
        ]

        if roi.size > 0:

            blurred = cv2.GaussianBlur(
                roi,
                (99, 99),
                40
            )

            image[
                y_min:y_max,
                x_min:x_max
            ] = blurred

    output_path = "safe_image.png"

    cv2.imwrite(
        output_path,
        image
    )

    return output_path


if __name__ == "__main__":

    output = blur_sensitive_regions(
        "test1.png"
    )

    print(output)