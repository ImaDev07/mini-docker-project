from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def hello():
    return "<h3>Учебный сервер студента</h3><p>Группа: 09-2А/P</p>"

@app.route('/info')
def info():
    return jsonify({
        'ime': datetime.now().isoformat(),
        'author': 'Iman Tushaeva',
        'status': 'работает'
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8123)
