import requests
import os
import zipfile
import asyncio
import aiohttp
from urllib.parse import urlparse
download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
]

download_folder="data_downloads_async"

def ensure_download_dir():
    os.makedirs(download_folder,exist_ok=True)

def file_name_url(url):
    return os.path.basename(urlparse(url).path) 

def unzip_clean(zip_path):
    try:
        with zipfile.ZipFile(zip_path,"r") as z:
            z.extractall(download_folder)
        os.remove(zip_path)
    except zipfile.BadZipFile:
        print(f"ERROR bad zip : {zip_path}")

async def download_file(session,url):
    file_name =file_name_url(url)
    zip_path=os.path.join(download_folder,file_name)
    try:
        async with session.get(url,timeout=10) as resp:
            if resp.status != 200:
                print(f"ERROR {url} returned {resp.status}")
                return
            with open(zip_path,"wb") as f:
                f.write(await resp.read())
        unzip_clean(zip_path)
    except Exception as e:
        print(f"ERROR Failed {url}: {e}")



async def main(download_uris):
    ensure_download_dir()
    async with aiohttp.ClientSession() as session:
        taask=[download_file(session,url) for url in download_uris]
        await asyncio.gather(*taask)

if __name__ == "__main__":
    
    asyncio.run(main(download_uris))
