from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

COMMENTS_FILE = os.path.join(os.path.dirname(__file__), 'comments.json')

# load existing comments from file
if os.path.exists(COMMENTS_FILE):
    with open(COMMENTS_FILE, 'r', encoding='utf-8') as f:
        try:
            comments = json.load(f)
        except Exception:
            comments = []
else:
    comments = []

@app.route('/', methods=['GET', 'POST'])
def index():
    global comments
    if request.method == 'POST':
        name = request.form.get('name', 'Anonymous').strip()
        text = request.form.get('comment', '').strip()
        if text:
            comments.append({'name': name or 'Anonymous', 'text': text})
            with open(COMMENTS_FILE, 'w', encoding='utf-8') as f:
                json.dump(comments, f, ensure_ascii=False, indent=2)
        return redirect(url_for('index'))

    # links placeholders
    links = {
        'facebook': 'https://www.facebook.com/share/1BQoQtCVrV/',
        'instagram': 'https://www.instagram.com/_ba7el_?igsh=MWp1aXVsZDVqbTk1Yw==',
        'whatsapp': 'https://wa.me/01010928213'
    }
    return render_template('index.html', links=links, comments=comments)

if __name__ == '__main__':
    app.run(debug=True)
