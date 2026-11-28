import json
from datetime import datetime, timezone, date
import requests
import dotenv
import os

dotenv.load_dotenv()

def todaysWordle(): 
    datee = date.today()
    url = f"https://www.nytimes.com/svc/wordle/v2/{datee:%Y-%m-%d}.json"
    response = requests.get(url).json()
    wordle = response['solution']
    return wordle

def getMoon():
    return requests.get("https://api.apiverve.com/v1/moonphases?today=true", headers={"x-api-key": os.getenv("API_KEY")}).json()["data"]["phaseEmoji"]


varss = {"wordle": todaysWordle(), "moon": getMoon()}

if datetime.now(timezone.utc).hour == 0 and datetime.now(timezone.utc).minute == 0: 
    with open("vars.json", "w") as file:
        file.write(json.dumps(varss))

def get_vars():
    with open("vars.json", "r") as file:
        return json.load(file)