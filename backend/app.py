from fastapi import FastAPI, UploadFile, File
from detector import scan_image
from blur import blur_sensitive_regions
from fastapi.responses import FileResponse
import shutil

app = FastAPI()

# Scan Endpoint
@app.post("/scan")
async def scan(file: UploadFile = File(...)):

    filepath = file.filename

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = scan_image(filepath)

    return result


# Blur Endpoint
@app.post("/blur")
async def blur(file: UploadFile = File(...)):

    filepath = file.filename

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    safe_image = blur_sensitive_regions(filepath)

    return FileResponse(
        safe_image,
        media_type="image/png",
        filename="safe_image.png"
    )