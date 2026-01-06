import requests
import os
import zipfile

download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
]

download_folder="data_downloads"
os.makedirs(download_folder,exist_ok=True)


def download_file(url):
    try:
        filename=url.split("/")[-1]
        zip_path=os.path.join(download_folder,filename)
        print(f"Downloading {url} to {zip_path}")

        with requests.get(url,stream=True) as r:
            r.raise_for_status()
            with open(zip_path,"wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
    
        print(f"Extracting {filename} ...")
        with zipfile.ZipFile(zip_path,"r") as zip_ref:
            zip_ref.extractall(download_folder)
    
        os.remove(zip_path)
    except zipfile.BadZipFile as e:
        print(f"Error extracting {filename}: {e}\n")
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")

def main():
    for url in download_uris:
        download_file(url)

if __name__ == "__main__":
    main()
