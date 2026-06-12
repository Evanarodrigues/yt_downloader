from src.downloader import download_video

print("=== YT Downloader ===")

url = input("Enter YouTube URL: ")

download_video(url)

print("Download Complete!")