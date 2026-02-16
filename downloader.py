
import yt_dlp,uuid,os,subprocess,shutil,tempfile

def _ydl_opts():
    return {"quiet":True}

def get_info(url):
    with yt_dlp.YoutubeDL(_ydl_opts()) as ydl:
        return ydl.extract_info(url,download=False)

def download_video(url,quality):
    tmp=tempfile.mkdtemp()
    out=os.path.join(tmp,"%s.mp4"%uuid.uuid4())
    cmd=["yt-dlp","-f",f"bestvideo[height={quality}]+bestaudio","-o",out,url]
    subprocess.run(cmd,check=True)
    return out

def download_audio(url,bitrate):
    tmp=tempfile.mkdtemp()
    out=os.path.join(tmp,"%s.mp3"%uuid.uuid4())
    subprocess.run(["yt-dlp","-x","--audio-format","mp3","--audio-quality",bitrate,"-o",out,url],check=True)
    return out

def get_thumbnails(url):
    info=get_info(url)
    return [t["url"] for t in info.get("thumbnails",[])]
