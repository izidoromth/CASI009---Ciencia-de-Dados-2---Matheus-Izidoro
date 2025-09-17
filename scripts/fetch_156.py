import argparse
import requests
import os

def fetch_156_data(start_year, end_year):
    for year in range(start_year, end_year+1):
        for month in range(1, 12+1):
            fetch_url = f"https://dadosabertos.c3sl.ufpr.br/curitiba/156/{year}-{month:02d}-01_156_-_Base_de_Dados.csv"
            local_filename = f"data/raw/{year}-{month:02d}-01_156_-_Base_de_Dados.csv"
            if os.path.exists(local_filename):
                print("File previously downloaded.")
                continue
            try:
                response = requests.get(fetch_url)
                response.raise_for_status()

                with open(local_filename, 'wb') as f:
                    f.write(response.content)
                print(f"CSV downloaded successfully to {local_filename}")

            except requests.exceptions.RequestException as e:
                continue

if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("start_year", type=int)
    parser.add_argument("end_year", type=int)

    args = parser.parse_args()
    
    fetch_156_data(args.start_year, args.end_year)