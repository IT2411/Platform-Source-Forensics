import os
import subprocess
from PIL import Image

def compress_for_tiktok(input_path, output_path, media_type):
    media_type = media_type.lower().strip()

    if media_type == 'image':
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
                
            target_size = (1080, 1920)
            img.thumbnail(target_size, Image.Resampling.LANCZOS)
            
            background = Image.new('RGB', target_size, (0, 0, 0))
            offset = ((target_size[0] - img.size[0]) // 2, (target_size[1] - img.size[1]) // 2)
            background.paste(img, offset)
            
            background.save(output_path, "JPEG", quality=80, optimize=True)

    elif media_type == 'video':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-vf', 'scale=w=1080:h=1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-profile:v', 'main',
            '-level:v', '4.0',
            '-pix_fmt', 'yuv420p',
            '-b:v', '3000k',
            '-maxrate', '4500k',
            '-bufsize', '6000k',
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