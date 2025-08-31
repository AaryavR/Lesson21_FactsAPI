import requests 

url = "https://meowfacts.herokuapp.com/"

def get_random_technology_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know {fact_data['data']}")
    else:
        print("Failed to fetch fact.")

while True:
    user_input = input("Please Enter to get a random cat fact or type 'q' to quit...")
    if user_input.lower() == 'q':
        break
    get_random_technology_fact()