import yt_dlp
from moviepy import VideoFileClip # Updated for newer MoviePy versions
import os
import random

def download_video(url, output_folder="downloads"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': f'{output_folder}/%(id)s.%(ext)s',
        'quiet': True,
        'no_warnings': True
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            return filename
    except Exception as e:
        raise Exception(f"Download Error: {str(e)}")

def create_short(video_path, duration=60):
    try:
        clip = VideoFileClip(video_path)
        total_duration = clip.duration
        
        if total_duration < duration:
            raise Exception("Video is too short!")

        # Random start time
        max_start = total_duration - duration
        start_time = random.uniform(0, max_start)
        end_time = start_time + duration
        
        subclip = clip.subclip(start_time, end_time)
        
        # Resize to Vertical 9:16
        w, h = subclip.size
        target_height = 1920
        scale_factor = target_height / h
        resized_clip = subclip.resize(scale_factor)
        
        final_w, final_h = resized_clip.size
        x_center = final_w / 2
        y_center = final_h / 2
        
        cropped_clip = resized_clip.crop(
            x1=x_center - 540, # 1080/2
            y1=y_center - 960, # 1920/2
            width=1080,
            height=1920
        )
        
        base_name = os.path.basename(video_path).replace('.mp4', '_short.mp4')
        output_path = os.path.join("downloads", base_name)
        
        cropped_clip.write_videofile(
            output_path, 
            codec="libx264", 
            audio_codec="aac",
            fps=30,
            preset='ultrafast'
        )
        
        clip.close()
        subclip.close()
        resized_clip.close()
        cropped_clip.close()
        
        return output_path

    except Exception as e:
        raise Exception(f"Editing Error: {str(e)}")