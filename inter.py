from flask import Flask, Response
import requests
import time

app = Flask(__name__)

# In-memory cache
cache = {"content": "", "timestamp": 0}

def fetch_library():
    url = "https://adbpage.com/adblock?v=3&format=js"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.text
    except Exception as e:
        print(f"Error fetching: {e}")
    return cache["content"]

@app.route('/adblock-lib')
def serve_lib():
    # Cache for 5 minutes (300 seconds)
    if time.time() - cache["timestamp"] > 300:
        cache["content"] = fetch_library()
        cache["timestamp"] = time.time()
    
    return Response(cache["content"], mimetype='application/javascript')

if __name__ == "__main__":
    app.run()