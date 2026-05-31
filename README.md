# Media Compression Simulator for Platform Source Forensics

This repository provides Python-based utilities to simulate the lossy compression pipelines of major social media and messaging platforms. The primary use case of this tool is data generation for media forensics, source detection, and machine learning models designed to classify the platform origin of a given image, video, or audio file.

## Project Overview

When media is uploaded to social media platforms, it undergoes proprietary server-side transcoding and resizing. These operations leave behind distinct digital signatures, such as specific compression artifacts, resolution caps, bitrate profiles, and container selections. 

This project simulates those platform-specific behaviors to generate synthetic training datasets. The generated data can be used to train models that extract features (such as container metadata, frame rate variations, visual artifacts, and audio bitrates) and predict which platform compressed the file.

---

## Directory Structure

```text
PLATFORM-SOURCE-FORENSICS/
├── compression/
│   ├── discord.py
│   ├── facebook.py
│   ├── instagram.py
│   ├── reddit.py
│   ├── snapchat.py
│   ├── tiktok.py
│   ├── whatsapp.py
│   ├── x.py
│   └── youtube.py
├── .gitignore
└── README.md
```

---

## Supported Platforms & Media Types

The simulator supports **Image**, **Video**, and **Audio** profiles for the following platforms:

*   **WhatsApp**
*   **YouTube**
*   **TikTok**
*   **Facebook**
*   **Instagram**
*   **Twitter (X)**
*   **Discord**
*   **Snapchat**
*   **Reddit**

---

## Requirements

*   **Python 3.8+**
*   **Pillow** (for image processing)
*   **FFmpeg** (system-level installation required for video and audio transcoding)

Ensure `ffmpeg` is installed on your system and added to your system path.

---

## Installation

```bash
pip install Pillow
```

For Ubuntu/Debian systems:
```bash
sudo apt update
sudo apt install ffmpeg
```

For macOS (using Homebrew):
```bash
brew install ffmpeg
```

---

## Usage

You can import the platform-specific compression functions from the modular subdirectory.

```python
from compression.whatsapp import compress_for_whatsapp
from compression.youtube import compress_for_youtube
from compression.tiktok import compress_for_tiktok
from compression.facebook import compress_for_facebook
from compression.instagram import compress_for_instagram
from compression.x import compress_for_twitter
from compression.discord import compress_for_discord
from compression.snapchat import compress_for_snapchat
from compression.reddit import compress_for_reddit

compress_for_whatsapp("input.mp4", "output_whatsapp.mp4", "video")
compress_for_youtube("input.png", "output_youtube_thumbnail.jpg", "image")
compress_for_tiktok("input.wav", "output_tiktok_audio.m4a", "audio")
```

---

## Simulated Parameters

| Platform | Target Video Spec | Target Image Spec | Target Audio Spec |
| :--- | :--- | :--- | :--- |
| **WhatsApp** | 480p, H.264, 800k bitrate, Mono AAC | Max 1600px, JPEG (Quality: 70) | Opus, 16k bitrate, Mono |
| **YouTube** | 1080p, H.264 (High Profile), 8M bitrate, Stereo AAC | 1280x720, Padded JPEG (Quality: 85) | Stereo AAC, 192k bitrate, 48kHz |
| **TikTok** | 1080x1920 (9:16), H.264, 3M bitrate, Stereo AAC | 1080x1920, Padded JPEG (Quality: 80) | Stereo AAC, 128k bitrate, 44.1kHz |
| **Facebook** | 1080p, H.264, 4M bitrate, Stereo AAC | Max 2048px, JPEG (Quality: 85) | Stereo AAC, 128k bitrate |
| **Instagram** | 1080x1350 (4:5), H.264, 3.5M bitrate, Stereo AAC | Max 1080px, Progressive JPEG (Quality: 85) | Stereo AAC, 128k bitrate |
| **Twitter (X)** | 1080p, H.264, 2M bitrate, Stereo AAC | Max 2048px, JPEG (Quality: 85) | Stereo AAC, 128k bitrate |
| **Discord**| 720p, H.264, 1.5M bitrate, Stereo AAC | Max 2048px, JPEG (Quality: 80) | Stereo Opus, 96k bitrate, 48kHz |
| **Snapchat** | 720x1280 (9:16), H.264 (Veryfast), 1.5M bitrate, Mono AAC | 720x1280, Padded JPEG (Quality: 75) | Mono AAC, 96k bitrate |
| **Reddit** | 1080p, H.264, 3.5M bitrate, Stereo AAC | Max 1920px, JPEG (Quality: 85) | Stereo AAC, 128k bitrate |

---

## Dataset Generation Pipeline

The standard workflow for training your source classifier using this repository:

1. **Source Collection**: Gather high-quality, uncompressed reference media.
2. **Batch Transcoding**: Run the raw dataset through each platform function to produce corresponding compressed variants.
3. **Label Assignment**: Map each output file to its corresponding platform class label.
4. **Feature Extraction**: Extract features such as:
   * Average bitrate and file size ratio
   * Discrete Cosine Transform (DCT) coefficients for images
   * Macroblock allocation and compression noise
   * Audio sample rate and codec signatures
5. **Model Training**: Train a classifier (e.g., Random Forest, SVM, or CNN) to predict the source platform based on these extracted features.