import os
import shutil
import time
from fastapi import FastAPI, UploadFile, File, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from moviepy import VideoFileClip
from google import genai
from fpdf import FPDF

app = FastAPI()

# Enable CORS so your HTML file can talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "AIzaSyDadVzUtQ6-e-4vbPDTt3zk9pdcR8alT9U"
client = genai.Client(api_key=API_KEY)

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Patna Smart Tutor: Lesson Notes', 0, 1, 'C')

def generate_pdf(text, filename):
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("Arial", size=11)
    clean_text = text.encode('latin-1', 'ignore').decode('latin-1')
    pdf.multi_cell(0, 10, clean_text)
    pdf.output(filename)

@app.post("/process-video/")
async def process_video(file: UploadFile = File(...)):
    # 1. Save uploaded video locally
    temp_video = f"temp_{file.filename}"
    with open(temp_video, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 2. Extract Audio (Saves 99% data for cloud upload)
    audio_path = "distilled_audio.mp3"
    video = VideoFileClip(temp_video)
    video.audio.write_audiofile(audio_path)
    video.close()

    # 3. Upload to Gemini
    gemini_file = client.files.upload(file=audio_path)
    while gemini_file.state == "PROCESSING":
        time.sleep(2)
        gemini_file = client.files.get(name=gemini_file.name)

    # 4. Generate Summary
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=[gemini_file, "Summarize this lesson for a 15-year-old."]
    )
    
    # 5. Create Offline PDF
    pdf_filename = "lesson_notes.pdf"
    generate_pdf(response.text, pdf_filename)

    # Cleanup temp video
    os.remove(temp_video)

    return {
        "summary": response.text,
        "pdf_url": f"http://127.0.0.1:8000/{pdf_filename}"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)