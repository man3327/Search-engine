import requests
import json
import time
HEADERS = {
    "User-Agent": "SearchEngineProject/1.0 (learning project; manvendras087@gmail.com)"
}
TOPICS = [
    "Python (programming language)", "JavaScript", "Machine learning",
    "Artificial intelligence", "Database", "Cloud computing",
    "Football", "Basketball", "Cricket", "Olympic Games",
    "World War II", "Ancient Rome", "French Revolution", "Cold War",
    "Solar System", "Black hole", "Quantum mechanics", "Evolution",
    "Photosynthesis", "DNA",
    "Mount Everest", "Amazon rainforest", "Great Barrier Reef", "Sahara",
    "Leonardo da Vinci", "William Shakespeare", "Albert Einstein", "Marie Curie",
    "Jazz", "Classical music", "Film industry", "Video game",
    "Coffee", "Pizza", "Sushi", "Chocolate",
    "Bicycle", "Automobile", "Airplane", "Internet",
]

def fetch_summary(title):
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title.replace(' ', '_')}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return {
                "title": data.get("title", title),
                "text": data.get("extract", "")
            }
        else:
            print(f"Error fetching summary for {title}: Status code {response.status_code}")
            return None
    except requests.RequestException as e:
        print(f"Error fetching {title}: {e}")
        return None
def fetch_all(topics):
    documents = []
    for i,topic in enumerate(topics):
        print(f"Fetching {i+1}/{len(topics)}: {topic}")
        doc = fetch_summary(topic)
        if doc and doc["text"]:
            documents.append(doc)
        time.sleep(0.3)
    return documents

if __name__ == "__main__":
    docs = fetch_all(TOPICS)
    print(f"\nSuccessfully fetched {len(docs)} documents")

    with open("documents.json", "w", encoding = "utf-8") as f:
        json.dump(docs , f,indent =2,ensure_ascii = False)
    print("Saved to documents.json")