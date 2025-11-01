from flask import Flask, render_template, jsonify
import os
import logging

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/status')
def status():
    return jsonify({
        "status": "running",
        "service": "Telegram Grabber",
        "version": "1.0"
    })

@app.route('/logs')
def get_logs():
    try:
        with open('logs/bot.log', 'r', encoding='utf-8') as f:
            lines = f.readlines()[-50:]
            return "<br>".join(lines)
    except Exception as e:
        return f"Error reading logs: {e}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False)