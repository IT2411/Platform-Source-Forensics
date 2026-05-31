import os
import subprocess
from PIL import Image

def compress_for_instagram(input_path, output_path, media_type):
    media_type = media_type.lower().strip()

    if media_type == 'image':
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
                
            target_width = 1080
            width, height = img.size
            if width > target_width:
                ratio = target_width / float(width)
                target_height = int(float(height) * float(ratio))
                img = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
                
            img.save(output_path, "JPEG", quality=85, optimize=True, progressive=True)

    elif media_type == 'video':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-vf', 'scale=w=1080:h=1350:force_original_aspect_ratio=decrease,pad=1080:1350:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-profile:v', 'main',
            '-level:v', '4.0',
            '-pix_fmt', 'yuv420p',
            '-b:v', '3500k',
            '-maxrate', '5000k',
            '-bufsize', '7000k',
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