
from fastapi import FastAPI,HTTPException
from downloader import get_info,download_video,download_audio,get_thumbnails
app=FastAPI()

@app.post("/api/info")
async def info(url:str):
    return get_info(url)

@app.post("/api/download/video")
async def vid(url:str,quality:str):
    return {"file":download_video(url,quality)}

@app.post("/api/download/audio")
async def aud(url:str,bitrate:str="192"):
    return {"file":download_audio(url,bitrate)}

@app.post("/api/thumbnail")
async def thumb(url:str):
    return {"files":get_thumbnails(url)}
