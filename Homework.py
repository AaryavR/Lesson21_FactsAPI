import requests

url = "https://meowfacts.herokuapp.com/"

def get_random_cat_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know {fact_data['data']}")
    else:
        print("Failed to fetch fact.")


def get_book():
    response = requests.get('https://potterapi-fedeperin.vercel.app/en/books')
    books = response.json()
    print(books)

while True:
    user_input = input("Please press 'm' to get a random cat fact, pres 'h' to get random harry potter facts or type 'q' to quit...")
    if user_input.lower() == 'm':
            get_random_cat_fact()
    elif user_input.lower() == 'q':
        break
    elif user_input.lower() == 'h':
        get_book()
    else:
        print("Invalid answer, try again.")