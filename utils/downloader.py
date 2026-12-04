import yt_dlp
import os
import asyncio

async def download_audio(query, video_id):
    os.makedirs("downloads", exist_ok=True)
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'downloads/{video_id}.%(ext)s',
        'quiet': True,
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    
    # Search agar direct ID nahi hai
    if not video_id:
        query = f"ytsearch1:{query}"
    
    loop = asyncio.get_event_loop()
    def _download():
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(query, download=True)
            if 'entries' in info:
                info = info['entries'][0]
            return info
    
    info = await loop.run_in_executor(None, _download)
    video_id = info.get('id')
    title = info.get('title', 'Unknown')
    duration = info.get('duration', 0)
    path = f"downloads/{video_id}.mp3"
    
    return {
        "id": video_id,
        "title": title,
        "duration": duration,
        "file_path": path,
        "url": f"https://youtube.com/watch?v={video_id}"
    }
