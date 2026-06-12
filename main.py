from src.downloader import download_video

print("=== YT Downloader ===")

url = input("Enter YouTube URL: ").strip()

if not url:
    print("Error: Please enter a URL.")
else:
    try:
        download_video(url)
        print("Download Complete!")
    except Exception as e:
        print("Error:", e)