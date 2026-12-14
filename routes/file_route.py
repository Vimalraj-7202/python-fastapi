from fastapi import APIRouter,File,UploadFile,HTTPException
from fastapi.responses import FileResponse
import os
import shutil
router=APIRouter()
UPLOAD_DIR="uploads"
os.makedirs(UPLOAD_DIR,exist_ok=True)
@router.post("/uploadFile")
async def upload_file(file: UploadFile = File(...)):

    filepath = os.path.join(UPLOAD_DIR, file.filename)

    content = await file.read()

    if len(content) > 2 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="File size exceeds 2 MB."
        )

    with open(filepath, "wb") as buffer:
        buffer.write(content)

    return {
        "fileName": file.filename,
        "size": len(content),
        "message": "File uploaded successfully"
    }

@router.get("/downloadFile/{fileName}")
async def download_file(fileName:str):
    file_path=os.path.join(UPLOAD_DIR,fileName)
    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )
    print("File size:", os.path.getsize(file_path))

    return FileResponse(path=file_path,
                        filename=fileName)
