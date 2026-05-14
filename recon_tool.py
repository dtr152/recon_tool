#Script name: Recon_tool.py
#Python Script to determine online presence for usernames
#Author: David R.

#import libraries
import requests

#input username to search for
username = input("What username would you like to search: ")
print(f"Searching for {username} across various platforms...")

#dictionary of platforms to search
platforms = {
    "Twitter": "https://twitter.com/",
    "Instagram": "https://www.instagram.com/",
    "GitHub": "https://github.com/",
    "Reddit": "https://www.reddit.com/user/",
    "Facebook": "https://www.facebook.com/",
    "TikTok": "https://www.tiktok.com/@",
    "LinkedIn": "https://www.linkedin.com/in/",
    "Discord": "https://discord.com/users/",
}


for name, url in platforms.items():
    response = requests.get(url + username)
    if response.status_code == 200:
        print(f"{name}: {url}{username}", " ", "Found")
    else:
        print(f"{name}: {url}{username}", " ", "Not Found")