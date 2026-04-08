import feedparser
import requests
import json
import time
import os

WEBHOOK_URL = "https://discord.com/api/webhooks/1491232190158344446/WNezgHXhcIwPSnVpqJG623RS_wXWI91RisGyZ96oaegDRi3D2sPds0rJPvGMh71sP4yU"
CHANNEL_ID = "UCaFU_wmBUJcvkF5OBk5r8iw"
LAST_VIDEO_FILE = "last_video.txt"

def get_latest_video():
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
    feed = feedparser.parse(url)
    if feed.entries:
        return feed.entries[0]
    return None

def get_last_seen():
    if os.path.exists(LAST_VIDEO_FILE):
        with open(LAST_VIDEO_FILE, "r") as f:
            return f.read().strip()
    return None

def save_last_seen(video_id):
    with open(LAST_VIDEO_FILE, "w") as f:
        f.write(video_id)

def send_to_discord(video):
    message = {
        "content": f"New video posted!\n**{video.title}**\n{video.link}"
    }
    requests.post(WEBHOOK_URL, json=message)

while True:
    video = get_latest_video()
    if video:
        last_seen = get_last_seen()
        if video.id != last_seen:
            send_to_discord(video)
            save_last_seen(video.id)
    time.sleep(60)  # checks every 1 minute