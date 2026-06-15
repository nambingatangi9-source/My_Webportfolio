import base64
from pathlib import Path

video_path = Path("assets/project_presentation.mp4")

print("Checking video path:", video_path.resolve())

if not video_path.exists():
    print("❌ Video NOT found!")
else:
    print("✔ Video found, encoding...")

    video_b64 = base64.b64encode(video_path.read_bytes()).decode()

    output_file = Path("video_base64.txt")
    output_file.write_text(video_b64)

    print("✔ SUCCESS: video_base64.txt created at:")
    print(output_file.resolve())