from langchain.tools import tool
import json
import requests


@tool
def get_animal_name(n:int=1):
    """
    Returns n animal names from the Random Animal API.
    """
    url = "https://random-animal-api.vercel.app/api/random-animal"
    params = {
        "count": n
    }
    response = requests.get(url, params=params)
    resp_dict = json.loads(response.text)
    names_list = resp_dict.get("data", [])
    names = "\n".join([f"{i+1}. {name}\n" for i, name in enumerate(names_list)])
    return names

