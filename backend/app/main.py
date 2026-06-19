from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os

from app.core.llm_adapter import LLMAdapter
from app.core.prompt_manager import PromptManager
from app.core.parser import DocumentParser
from app.services.exporter import HTMLExporter
from app.models.schema import PageSchema

app = FastAPI(title="Doc2Web API")

# Enable CORS for Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Components
llm = LLMAdapter()
prompter = PromptManager(manifest_path="docs/component_manifest.md")
parser = DocumentParser()
exporter = HTMLExporter()

@app.post("/process")
async def process_document(file: UploadFile = File(...)):
    try:
        # 1. Parse
        content = parser.parse(await file.read(), file.filename)
        
        # 2. LLM Structure
        system_prompt = prompter.get_system_prompt()
        json_data = llm.generate_json(system_prompt, content)
        
        # 3. Validate
        validated_data = PageSchema(**json_data).model_dump()
        
        return validated_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/export")
async def export_html(data: dict):
    try:
        html_content = exporter.export(data)
        file_path = "exported_page.html"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        return {"file_path": file_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download")
async def download_html():
    return FileResponse("exported_page.html", filename="index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
