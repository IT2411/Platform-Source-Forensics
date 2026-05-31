import os
from pathlib import Path

from compression.discord import compress_for_discord
from compression.facebook import compress_for_facebook
from compression.instagram import compress_for_instagram
from compression.reddit import compress_for_reddit
from compression.snapchat import compress_for_snapchat
from compression.tiktok import compress_for_tiktok
from compression.whatsapp import compress_for_whatsapp
from compression.x import compress_for_twitter
from compression.youtube import compress_for_youtube

PLATFORMS = {
    "whatsapp": compress_for_whatsapp,
    "youtube": compress_for_youtube,
    "tiktok": compress_for_tiktok,
    "facebook": compress_for_facebook,
    "instagram": compress_for_instagram,
    "twitter": compress_for_twitter,
    "discord": compress_for_discord,
    "snapchat": compress_for_snapchat,
    "reddit": compress_for_reddit
}

EXTENSIONS = {
    "image": {p: "jpg" for p in PLATFORMS},
    "video": {p: "mp4" for p in PLATFORMS},
    "audio": {
        "whatsapp": "ogg",
        "youtube": "m4a",
        "tiktok": "m4a",
        "facebook": "m4a",
        "instagram": "m4a",
        "twitter": "m4a",
        "discord": "ogg",
        "snapchat": "m4a",
        "reddit": "m4a"
    }
}

def process_compression_chain(input_path, media_type, current_chain, max_depth, output_root):
    if len(current_chain) >= max_depth:
        return

    for platform_name, compress_func in PLATFORMS.items():
        if len(current_chain) > 0 and current_chain[-1] == platform_name:
            continue

        new_chain = current_chain + [platform_name]
        chain_name = "_".join(new_chain)
        
        step_dir = os.path.join(output_root, f"step_{len(new_chain)}", chain_name, media_type)
        os.makedirs(step_dir, exist_ok=True)

        input_file_path = Path(input_path)
        base_name = input_file_path.stem
        target_ext = EXTENSIONS[media_type][platform_name]
        output_file_path = os.path.join(step_dir, f"{base_name}.{target_ext}")

        try:
            compress_func(str(input_path), output_file_path, media_type)
            process_compression_chain(output_file_path, media_type, new_chain, max_depth, output_root)
        except Exception as e:
            print(f"Error processing {input_path} through chain {chain_name}: {e}")

def run_pipeline(real_media_dir, generated_data_dir, max_depth=3):
    subfolders = ["image", "video", "audio"]
    
    for media_type in subfolders:
        source_dir = os.path.join(real_media_dir, media_type)
        if not os.path.exists(source_dir):
            continue

        for filename in os.listdir(source_dir):
            input_file_path = os.path.join(source_dir, filename)
            if os.path.isdir(input_file_path) or filename.startswith('.'):
                continue
                
            process_compression_chain(
                input_path=input_file_path,
                media_type=media_type,
                current_chain=[],
                max_depth=max_depth,
                output_root=generated_data_dir
            )

if __name__ == "__main__":
    run_pipeline(
        real_media_dir="real_media",
        generated_data_dir="generated_data",
        max_depth=3
    )