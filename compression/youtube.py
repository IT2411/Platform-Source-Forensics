import os
import subprocess
from PIL import Image

def compress_for_youtube(input_path, output_path, media_type):
    media_type = media_type.lower().strip()

    if media_type == 'image':
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
                
            target_size = (1280, 720)
            img.thumbnail(target_size, Image.Resampling.LANCZOS)
            
            background = Image.new('RGB', target_size, (0, 0, 0))
            offset = ((target_size[0] - img.size[0]) // 2, (target_size[1] - img.size[1]) // 2)
            background.paste(img, offset)
            
            background.save(output_path, "JPEG", quality=85, optimize=True, progressive=True)

    elif media_type == 'video':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-vf', 'scale=w=1920:h=1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-profile:v', 'high',
            '-level:v', '4.2',
            '-pix_fmt', 'yuv420p',
            '-b:v', '8000k',
            '-maxrate', '12000k',
            '-bufsize', '16000k',
            '-c:a', 'aac',
            '-b:a', '192k',
            '-ac', '2',
            '-ar', '48000',
            output_path
        ]
        subprocess.run(command, check=True)

    elif media_type == 'audio':
        command = [
            'ffmpeg', '-y',
            '-i', input_path,
            '-c:a', 'aac',
            '-b:a', '192k',
            '-ac', '2',
            '-ar', '48000',
            output_path
        ]
        subprocess.run(command, check=True)

    else:
        raise ValueError("Invalid media_type. Choose 'image', 'video', or 'audio'.")