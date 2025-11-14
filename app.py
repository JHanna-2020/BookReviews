from re import search

import requests
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def get_books():
    # --- 1. Define what to search for ---
    query = request.args.get('query')
    books_list = []
    if query:
        api_url = f"https://openlibrary.org/search.json?title={query}&fields=key,title,author_name,cover_i,subject"
        response = requests.get(api_url)
        if response.status_code == 200:
            data = response.json()
            books_list = data.get('docs', [])

            
    # --- 3. Get the list of books ---
    # The list is under the 'docs' key

    # --- 4. Pass the list directly to the template ---
    return render_template('index.html', books=books_list, search_query=query)

if __name__ == '__main__':
    app.run(debug=True)