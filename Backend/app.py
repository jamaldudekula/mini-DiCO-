from fastapi import FastAPI, UploadFile, File, HTTPException
import shutil
import os
from caption_model import generate_caption
from PIL import Image
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "BLIP Caption API running"}


@app.post("/caption")
async def caption_image(file: UploadFile = File(...)):
    temp_image_path = f"temp_{file.filename}"
    try:
        with open(temp_image_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        caption = generate_caption(temp_image_path)

        # Get image dimensions safely
        with Image.open(temp_image_path) as image:
            width, height = image.size

        return {
            "filename": file.filename,
            "caption": caption,
            "width": width,
            "height": height
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(temp_image_path):
            os.remove(temp_image_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=10000)

