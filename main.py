import requests
import random

def fetch_random_post():
   
    random_id = random.randint(1, 100)
    
    
    post_id = random_id
    
   
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    
    print(f"Запит до API за постом №{post_id}...")

    try:
        
        response = requests.get(url)
        response.raise_for_status()
        
        
        data = response.json()
        
        
        print("\n--- Отримані дані ---")
        print(f"Номер айді: {data.get('id')}")
        print(f"Титул: {data.get('title')}")
        print(f"Тіло: {data.get('body')}")
        
    except Exception as e:
        print(f"Сталася помилка при роботі з API: {e}")

if __name__ == "__main__":
    fetch_random_post()