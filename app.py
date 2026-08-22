from flask import Flask, jsonify
import os
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "message": "Dynamic Intelligent Coding Projects Database is running via Termux & Render!"
    })

@app.route('/sync-github')
def sync_github():
    # Placeholder for your GitHub API integration logic
    # You can fetch your repositories using requests.get('https://api.github.com/users/YOUR_USERNAME/repos')
    return jsonify({"status": "success", "info": "Sync endpoint ready for GitHub webhooks."})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
