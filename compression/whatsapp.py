import os
import subprocess
from PIL import Image

def compress_for_whatsapp(input_path, output_path, media_type):
    media_type = media_type.lower().strip()

    if media_type == 'image':
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
                
            max_size = 1600
            width, height = img.size
            if max(width, height) > max_size:
                if width > height:
                    new_width = max_size
                    new_height = int((max_size / width) * height)
                else:
                    new_height = max_size
                    new_width = int((max_size / height) * width)
                img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
            img.save(output_path, "JPEG", quality=70, optimize=True)

    elif media_type == 'video':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-vf', 'scale=w=854:h=480:force_original_aspect_ratio=decrease,pad=854:480:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-profile:v', 'main',
            '-level:v', '3.1',
            '-pix_fmt', 'yuv420p',
            '-b:v', '800k',
            '-maxrate', '1000k',
            '-bufsize', '1500k',
            '-c:a', 'aac',
            '-b:a', '64k',
            '-ac', '1',
            output_path
        ]
        subprocess.run(command, check=True)

    elif media_type == 'audio':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-c:a', 'libopus',
            '-b:a', '16k',
            '-ac', '1',
            '-ar', '16000',
            output_path
        ]
        subprocess.run(command, check=True)

    else:
        raise ValueError("Invalid media_type. Choose 'image', 'video', or 'audio'.")