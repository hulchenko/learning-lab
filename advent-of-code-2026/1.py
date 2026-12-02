import os
from dotenv import load_dotenv
import requests

load_dotenv()
session = os.getenv("GITHUB_SESSION") # in cookies tab of the URL below, look for "session"

def data_to_int_array(data: list[str]):
    return [int(line) for line in data.text.strip().splitlines()]

def get_data():
    url = "https://adventofcode.com/2026/day/1/input"
    headers = {
        "Cookie": f"session={session}"
    }
    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code == 200:
        data = data_to_int_array(response)
        return data
    else:
        code = response.status_code
        print(f"Fetch failed: {code}")
        return []

def match_ids():
    id_array = get_data()
    id_map = {}
    for id in id_array:
        if id in id_map:
            id_map[id] = id_map[id] + 1
        else:
            id_map[id] = 1
    return id_map # i.e. {id_1: count, id_2: count}

def sort_ids():
    id_map = match_ids()
    sorted_ids = sorted(id_map.items(), key=lambda item: item[1], reverse=True)
    return sorted_ids

def get_top_3():
    ids = sort_ids()
    return ids[:3]

def get_result():
    # "What do you get if you multiply together the three IDs which appear most often?"
    common_ids_obj = dict[int, int](get_top_3()) # (id, count) => {id: count}
    total = 1
    for id in common_ids_obj:
        total = total * id
    return total


result = get_result()
print("here: ", result) # 39288496