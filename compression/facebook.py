import os
import subprocess
from PIL import Image

def compress_for_facebook(input_path, output_path, media_type):
    media_type = media_type.lower().strip()

    if media_type == 'image':
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
                
            max_size = 2048
            width, height = img.size
            if max(width, height) > max_size:
                if width > height:
                    new_width = max_size
                    new_height = int((max_size / width) * height)
                else:
                    new_height = max_size
                    new_width = int((max_size / height) * width)
                img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
            img.save(output_path, "JPEG", quality=85, optimize=True)

    elif media_type == 'video':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-vf', 'scale=w=1920:h=1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-profile:v', 'high',
            '-level:v', '4.0',
            '-pix_fmt', 'yuv420p',
            '-b:v', '4000k',
            '-maxrate', '6000k',
            '-bufsize', '8000k',
            '-c:a', 'aac',
            '-b:a', '128k',
            '-ac', '2',
            '-ar', '44100',
            output_path
        ]
        subprocess.run(command, check=True)

    elif media_type == 'audio':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-c:a', 'aac',
            '-b:a', '128k',
            '-ac', '2',
            '-ar', '44100',
            output_path
        ]
        subprocess.run(command, check=True)

    else:
        raise ValueError("Invalid media_type. Choose 'image', 'video', or 'audio'.")