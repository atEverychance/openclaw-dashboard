from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def index():
    gh_token = os.environ.get('GH_TOKEN', 'not-set')
    return render_template('index.html', gh_token=gh_token)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
